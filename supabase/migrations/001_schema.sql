-- CloseStone plataforma: esquema base
create extension if not exists pgcrypto;

-- Definições globais (preços, métodos, proteções)
create table public.settings (
  key text primary key,
  value jsonb not null,
  updated_at timestamptz not null default now()
);

-- Planos: ordem = nível
create or replace function public.plan_rank(p text) returns int language sql immutable as $$
  select case p when 'Primeiro Passo' then 0 when 'Método CloseStone' then 1
    when 'Dossiê Pronto' then 2 when 'Consultoria Premium' then 3 else -1 end
$$;

create table public.profiles (
  id uuid primary key references auth.users(id) on delete cascade,
  email text not null,
  name text not null default '',
  country text not null default 'Moçambique',
  role text not null default 'student' check (role in ('student','admin')),
  badge text not null default 'Aluno' check (badge in ('Aluno','Veterano','Moderador','Equipa')),
  plan text check (plan in ('Primeiro Passo','Método CloseStone','Dossiê Pronto','Consultoria Premium')),
  access_until timestamptz,
  member_until timestamptz,
  level text not null default 'Licenciatura',
  destination text not null default 'Portugal',
  start_term text not null default 'Setembro 2027',
  onboarded boolean not null default false,
  prefs jsonb not null default '{"saver":false,"mail":true,"wa":true,"consent":true}',
  state jsonb not null default '{}',
  phone text,
  blocked boolean not null default false,
  created_at timestamptz not null default now(),
  last_seen timestamptz not null default now()
);

create or replace function public.is_admin() returns boolean
language sql stable security definer set search_path = public as $$
  select exists(select 1 from public.profiles where id = auth.uid() and role = 'admin')
$$;

-- Plano ativo do utilizador atual (nulo se expirou)
create or replace function public.my_rank() returns int
language sql stable security definer set search_path = public as $$
  select coalesce((select case when access_until is null or access_until > now() then plan_rank(plan) else -1 end
    from public.profiles where id = auth.uid()), -1)
$$;
create or replace function public.is_member() returns boolean
language sql stable security definer set search_path = public as $$
  select coalesce((select member_until > now() from public.profiles where id = auth.uid()), false)
$$;

-- Bloquear alterações a campos privilegiados por quem não é admin
create or replace function public.profiles_guard() returns trigger language plpgsql as $$
begin
  if not public.is_admin() and auth.uid() is not null then
    if new.role is distinct from old.role or new.badge is distinct from old.badge
       or new.plan is distinct from old.plan or new.access_until is distinct from old.access_until
       or new.member_until is distinct from old.member_until or new.blocked is distinct from old.blocked
       or new.email is distinct from old.email or new.id is distinct from old.id then
      raise exception 'Sem permissão para alterar estes campos';
    end if;
  end if;
  return new;
end $$;
create trigger profiles_guard before update on public.profiles for each row execute function public.profiles_guard();

-- Criar perfil ao registar
create or replace function public.handle_new_user() returns trigger
language plpgsql security definer set search_path = public as $$
declare admins jsonb;
begin
  select value into admins from public.settings where key = 'admin_emails';
  insert into public.profiles (id, email, name, country, role, badge)
  values (new.id, lower(new.email),
          coalesce(new.raw_user_meta_data->>'name', split_part(new.email,'@',1)),
          coalesce(nullif(new.raw_user_meta_data->>'country',''), 'Moçambique'),
          case when admins ? lower(new.email) then 'admin' else 'student' end,
          case when admins ? lower(new.email) then 'Equipa' else 'Aluno' end);
  return new;
end $$;
create trigger on_auth_user_created after insert on auth.users for each row execute function public.handle_new_user();

-- Conteúdos
create table public.modules (
  id text primary key,
  name text not null,
  label text not null,
  min_plan int not null default 0,
  alt boolean not null default false,
  sort int not null default 0,
  published boolean not null default true
);
create table public.lessons (
  code text primary key,
  module_id text not null references public.modules(id) on delete cascade,
  title text not null,
  minutes int not null default 10,
  material text not null default 'Material da aula',
  sheet boolean not null default false,
  summary text,
  sort int not null default 0,
  published boolean not null default true,
  video_path text,
  material_path text,
  updated_at timestamptz not null default now()
);
create index on public.lessons(module_id, sort);

create or replace function public.module_access(mid text) returns boolean
language sql stable security definer set search_path = public as $$
  select public.is_admin() or exists(
    select 1 from public.modules m where m.id = mid and m.published and (
      case when m.id = 'VP' then public.my_rank() >= 2 or public.is_member()
           else public.my_rank() >= m.min_plan end))
$$;

-- Progresso do aluno
create table public.progress (
  user_id uuid not null references public.profiles(id) on delete cascade,
  lesson_code text not null references public.lessons(code) on delete cascade,
  done boolean not null default false,
  position int not null default 0,
  updated_at timestamptz not null default now(),
  primary key (user_id, lesson_code)
);
create table public.notes (
  user_id uuid not null references public.profiles(id) on delete cascade,
  lesson_code text not null references public.lessons(code) on delete cascade,
  body text not null default '',
  updated_at timestamptz not null default now(),
  primary key (user_id, lesson_code)
);
create table public.quiz_results (
  user_id uuid not null references public.profiles(id) on delete cascade,
  module_id text not null references public.modules(id) on delete cascade,
  score int not null, total int not null,
  created_at timestamptz not null default now(),
  primary key (user_id, module_id)
);
create table public.checklist (
  user_id uuid not null references public.profiles(id) on delete cascade,
  item text not null,
  status text not null check (status in ('ok','rev')),
  updated_at timestamptz not null default now(),
  primary key (user_id, item)
);

-- Documentos do Dossiê
create table public.documents (
  id uuid primary key default gen_random_uuid(),
  user_id uuid not null references public.profiles(id) on delete cascade,
  item text not null,
  file_name text not null,
  path text not null,
  size_bytes bigint,
  mime text,
  status text not null default 'rev' check (status in ('rev','ok','fix')),
  agent_note text,
  admin_note text,
  created_at timestamptz not null default now(),
  reviewed_at timestamptz
);
create index on public.documents(user_id, item, created_at desc);
create or replace function public.documents_guard() returns trigger language plpgsql as $$
begin
  if not public.is_admin() and auth.uid() is not null then
    if tg_op = 'INSERT' then new.status := 'rev'; new.admin_note := null; new.agent_note := null; new.reviewed_at := null;
    elsif new.status is distinct from old.status or new.admin_note is distinct from old.admin_note
       or new.agent_note is distinct from old.agent_note or new.user_id is distinct from old.user_id then
      raise exception 'Sem permissão';
    end if;
  end if;
  return new;
end $$;
create trigger documents_guard before insert or update on public.documents for each row execute function public.documents_guard();

-- Cupões e encomendas
create table public.coupons (
  code text primary key,
  pct int not null check (pct between 1 and 90),
  active boolean not null default true,
  uses int not null default 0,
  max_uses int,
  expires_at timestamptz,
  created_at timestamptz not null default now()
);
create table public.orders (
  id uuid primary key default gen_random_uuid(),
  ref text not null unique default upper(substr(replace(gen_random_uuid()::text,'-',''),1,8)),
  user_id uuid not null references public.profiles(id) on delete cascade,
  plan text not null,
  kind text not null check (kind in ('new','upgrade','renew','membro','manual')),
  country text not null,
  currency text not null,
  base numeric not null,
  discount numeric not null default 0,
  amount numeric not null,
  method text not null,
  phone text,
  coupon text,
  status text not null default 'pending' check (status in ('pending','paid','cancelled')),
  note text,
  proof_path text,
  created_at timestamptz not null default now(),
  paid_at timestamptz,
  confirmed_by uuid references public.profiles(id)
);
create index on public.orders(created_at desc);

-- Preço de uma compra (fonte única de verdade, no servidor)
create or replace function public.quote_order(p_plan text, p_kind text, p_country text, p_coupon text default null)
returns jsonb language plpgsql stable security definer set search_path = public as $$
declare prices jsonb; cur text; c text; base numeric; curp numeric; pct int := 0; cp public.coupons;
begin
  select value into prices from settings where key = 'prices';
  select plan into cur from profiles where id = auth.uid();
  c := case when p_plan = 'Membro CloseStone' then 'EU' else coalesce(nullif(p_country,''),'MZ') end;
  if c not in ('MZ','AO','BR','EU') then raise exception 'País inválido'; end if;
  if p_plan = 'Membro CloseStone' then base := (prices->'EU'->>'Membro CloseStone')::numeric;
  else
    if plan_rank(p_plan) not between 0 and 2 then raise exception 'Plano inválido'; end if;
    base := (prices->c->>p_plan)::numeric;
    if p_kind = 'upgrade' and cur is not null then
      curp := coalesce((prices->c->>cur)::numeric, 0);
      if plan_rank(p_plan) <= plan_rank(cur) then raise exception 'Escolhe um plano acima do teu'; end if;
      base := base - curp;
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
end $$;

create or replace function public.create_order(p_plan text, p_kind text, p_country text, p_method text, p_phone text default null, p_coupon text default null)
returns public.orders language plpgsql security definer set search_path = public as $$
declare q jsonb; o public.orders;
begin
  if auth.uid() is null then raise exception 'Inicia sessão'; end if;
  q := quote_order(p_plan, p_kind, p_country, p_coupon);
  insert into orders (user_id, plan, kind, country, currency, base, discount, amount, method, phone, coupon)
  values (auth.uid(), p_plan, case when p_plan='Membro CloseStone' then 'membro' else p_kind end,
          q->>'country', q->>'currency', (q->>'base')::numeric, (q->>'discount')::numeric, (q->>'amount')::numeric,
          left(p_method,60), left(p_phone,30), nullif(upper(trim(p_coupon)),''))
  returning * into o;
  return o;
end $$;

-- Confirmar pagamento ativa o plano (só admin)
create or replace function public.orders_apply() returns trigger
language plpgsql security definer set search_path = public as $$
declare p public.profiles;
begin
  if tg_op = 'UPDATE' and new.status = 'paid' and old.status <> 'paid' then
    select * into p from profiles where id = new.user_id;
    if new.kind = 'membro' then
      update profiles set member_until = greatest(coalesce(member_until, now()), now()) + interval '12 months' where id = new.user_id;
    elsif new.kind = 'renew' then
      update profiles set access_until = greatest(coalesce(access_until, now()), now()) + interval '12 months' where id = new.user_id;
    elsif new.kind = 'upgrade' then
      update profiles set plan = new.plan, access_until = greatest(coalesce(access_until, now()), now() + interval '12 months') where id = new.user_id;
    else
      update profiles set plan = new.plan, access_until = now() + interval '12 months' where id = new.user_id;
    end if;
    if new.coupon is not null then update coupons set uses = uses + 1 where code = new.coupon; end if;
    new.paid_at := now(); new.confirmed_by := auth.uid();
  end if;
  return new;
end $$;
create trigger orders_apply before update on public.orders for each row execute function public.orders_apply();

-- Avisos
create table public.announcements (
  id uuid primary key default gen_random_uuid(),
  title text not null,
  body text not null,
  audience text not null default 'Todos',
  created_at timestamptz not null default now()
);

-- Comunidade
create table public.groups (
  id text primary key,
  name text not null,
  descr text not null default '',
  min_plan int not null default 1,
  active boolean not null default true,
  sort int not null default 0
);
create or replace function public.community_access() returns boolean
language sql stable security definer set search_path = public as $$
  select public.is_admin() or public.my_rank() >= 1 or public.is_member()
$$;
create or replace function public.group_access(gid text) returns boolean
language sql stable security definer set search_path = public as $$
  select public.is_admin() or exists(select 1 from public.groups g where g.id = gid and g.active
     and (public.my_rank() >= g.min_plan or (public.is_member() and g.min_plan <= 2)))
$$;
create table public.posts (
  id uuid primary key default gen_random_uuid(),
  group_id text not null references public.groups(id) on delete cascade,
  user_id uuid not null references public.profiles(id) on delete cascade,
  author_name text not null default '',
  author_badge text not null default 'Aluno',
  author_country text not null default '',
  body text not null check (length(body) between 1 and 4000),
  pinned boolean not null default false,
  hidden boolean not null default false,
  created_at timestamptz not null default now()
);
create table public.replies (
  id uuid primary key default gen_random_uuid(),
  post_id uuid not null references public.posts(id) on delete cascade,
  user_id uuid not null references public.profiles(id) on delete cascade,
  author_name text not null default '',
  author_badge text not null default 'Aluno',
  body text not null check (length(body) between 1 and 2000),
  hidden boolean not null default false,
  created_at timestamptz not null default now()
);
create table public.likes (
  post_id uuid not null references public.posts(id) on delete cascade,
  user_id uuid not null references public.profiles(id) on delete cascade,
  primary key (post_id, user_id)
);
create table public.reports (
  id uuid primary key default gen_random_uuid(),
  post_id uuid not null references public.posts(id) on delete cascade,
  user_id uuid not null references public.profiles(id) on delete cascade,
  reason text,
  resolved boolean not null default false,
  created_at timestamptz not null default now(),
  unique (post_id, user_id)
);
create or replace function public.stamp_author() returns trigger
language plpgsql security definer set search_path = public as $$
declare p public.profiles;
begin
  select * into p from profiles where id = auth.uid();
  if p.id is null then return new; end if;
  new.user_id := p.id; new.author_name := p.name; new.author_badge := p.badge;
  if tg_table_name = 'posts' then
    new.author_country := p.country;
    if not p.role = 'admin' then new.pinned := false; new.hidden := false; end if;
  else
    if not p.role = 'admin' then new.hidden := false; end if;
  end if;
  return new;
end $$;
create trigger posts_stamp before insert on public.posts for each row execute function public.stamp_author();
create trigger replies_stamp before insert on public.replies for each row execute function public.stamp_author();

-- Pedidos RGPD e propostas Premium
create table public.requests (
  id uuid primary key default gen_random_uuid(),
  user_id uuid not null references public.profiles(id) on delete cascade,
  kind text not null check (kind in ('export','delete','premium','contact')),
  message text,
  status text not null default 'open' check (status in ('open','done')),
  created_at timestamptz not null default now()
);
