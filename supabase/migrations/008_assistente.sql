-- Assistente IA da CloseStone e novo plano "Método + Assistente IA"
-- O plano novo dá o mesmo acesso às aulas que o Método CloseStone (rank 1) e junta o assistente.

create or replace function public.plan_rank(p text) returns int language sql immutable set search_path = public as $$
  select case p when 'Primeiro Passo' then 0 when 'Método CloseStone' then 1 when 'Método + Assistente IA' then 1
    when 'Dossiê Pronto' then 2 when 'Consultoria Premium' then 3 else -1 end
$$;

-- ordem de compra (para subir de plano e calcular a diferença)
create or replace function public.plan_order(p text) returns numeric language sql immutable set search_path = public as $$
  select case p when 'Primeiro Passo' then 0 when 'Método CloseStone' then 1 when 'Método + Assistente IA' then 1.5
    when 'Dossiê Pronto' then 2 when 'Consultoria Premium' then 3 else -1 end
$$;

alter table public.profiles drop constraint if exists profiles_plan_check;
alter table public.profiles add constraint profiles_plan_check
  check (plan in ('Primeiro Passo','Método CloseStone','Método + Assistente IA','Dossiê Pronto','Consultoria Premium'));

-- preços do plano novo
update public.settings set value = jsonb_set(jsonb_set(jsonb_set(value,
  '{MZ,Método + Assistente IA}', '2990'::jsonb),
  '{AO,Método + Assistente IA}', '39900'::jsonb),
  '{BR,Método + Assistente IA}', '447'::jsonb)
where key = 'prices';

create or replace function public.quote_order(p_plan text, p_kind text, p_country text, p_coupon text default null)
returns jsonb language plpgsql stable security definer set search_path = public as $function$
declare prices jsonb; cur text; acc timestamptz; c text; base numeric; curp numeric; pct int := 0; cp public.coupons;
begin
  select value into prices from settings where key = 'prices';
  select plan, access_until into cur, acc from profiles where id = auth.uid();
  c := case when p_plan = 'Membro CloseStone' then 'EU' else coalesce(nullif(p_country,''),'MZ') end;
  if c not in ('MZ','AO','BR','EU') then raise exception 'País inválido'; end if;
  if p_plan = 'Membro CloseStone' then base := (prices->'EU'->>'Membro CloseStone')::numeric;
  else
    if plan_order(p_plan) not between 0 and 2 then raise exception 'Plano inválido'; end if;
    base := (prices->c->>p_plan)::numeric;
    if p_kind = 'upgrade' and cur is not null and (acc is null or acc > now()) then
      if plan_order(p_plan) <= plan_order(cur) then raise exception 'Escolhe um plano acima do teu'; end if;
      curp := coalesce((prices->c->>cur)::numeric, 0);
      base := greatest(base - curp, 0);
    elsif p_kind = 'renew' then
      if cur is distinct from p_plan then raise exception 'Só podes renovar o teu plano atual'; end if;
      base := round(base * 0.5);
    end if;
  end if;
  if base is null then raise exception 'Preço não definido'; end if;
  if nullif(trim(p_coupon),'') is not null then
    select * into cp from coupons where code = upper(trim(p_coupon));
    if cp.code is null or not cp.active or (cp.expires_at is not null and cp.expires_at < now())
       or (cp.max_uses is not null and cp.uses >= cp.max_uses) then raise exception 'Cupão inválido ou expirado'; end if;
    pct := cp.pct;
  end if;
  return jsonb_build_object('country', c,
    'currency', case c when 'MZ' then 'MZN' when 'AO' then 'AOA' when 'BR' then 'BRL' else 'EUR' end,
    'base', base, 'pct', pct, 'discount', round(base*pct/100), 'amount', base - round(base*pct/100));
end $function$;

-- quem pode usar o assistente
create or replace function public.has_assistant(uid uuid) returns boolean language sql stable security definer set search_path = public as $$
  select exists(select 1 from profiles p where p.id = uid and (p.role = 'admin' or (
    p.plan in ('Método + Assistente IA','Dossiê Pronto','Consultoria Premium')
    and (p.access_until is null or p.access_until > now()))))
$$;

-- documentos gerados pelo assistente (um por tipo e aluno)
create table if not exists public.assistant_docs (
  user_id uuid not null references public.profiles(id) on delete cascade,
  kind text not null check (kind in ('intake','plan','strategy','cv','letter')),
  content jsonb not null default '{}'::jsonb,
  updated_at timestamptz not null default now(),
  primary key (user_id, kind)
);
alter table public.assistant_docs enable row level security;
create policy assistant_docs_select on public.assistant_docs for select using (user_id = (select auth.uid()) or public.is_admin());
create policy assistant_docs_insert on public.assistant_docs for insert with check (user_id = (select auth.uid()) and kind in ('intake','cv','letter'));
create policy assistant_docs_update on public.assistant_docs for update using (user_id = (select auth.uid())) with check (user_id = (select auth.uid()));

-- registo de gerações (limite mensal e custos)
create table if not exists public.assistant_log (
  id bigint generated always as identity primary key,
  user_id uuid not null references public.profiles(id) on delete cascade,
  kind text not null,
  created_at timestamptz not null default now()
);
create index if not exists assistant_log_user_time on public.assistant_log (user_id, created_at desc);
alter table public.assistant_log enable row level security;
create policy assistant_log_select on public.assistant_log for select using (user_id = (select auth.uid()) or public.is_admin());
