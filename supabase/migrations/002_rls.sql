-- Segurança por linha
alter table public.settings enable row level security;
alter table public.profiles enable row level security;
alter table public.modules enable row level security;
alter table public.lessons enable row level security;
alter table public.progress enable row level security;
alter table public.notes enable row level security;
alter table public.quiz_results enable row level security;
alter table public.checklist enable row level security;
alter table public.documents enable row level security;
alter table public.coupons enable row level security;
alter table public.orders enable row level security;
alter table public.announcements enable row level security;
alter table public.groups enable row level security;
alter table public.posts enable row level security;
alter table public.replies enable row level security;
alter table public.likes enable row level security;
alter table public.reports enable row level security;
alter table public.requests enable row level security;

-- Definições: leitura das públicas por quem tem sessão; admin gere
create policy settings_read on public.settings for select to authenticated
  using (key in ('prices','methods','protection','payment_info') or public.is_admin());
create policy settings_admin on public.settings for all to authenticated using (public.is_admin()) with check (public.is_admin());

-- Perfis
create policy profiles_self_read on public.profiles for select to authenticated using (id = auth.uid() or public.is_admin());
create policy profiles_self_update on public.profiles for update to authenticated using (id = auth.uid() or public.is_admin()) with check (id = auth.uid() or public.is_admin());
create policy profiles_admin_delete on public.profiles for delete to authenticated using (public.is_admin());

-- Conteúdos: todos com sessão veem o catálogo publicado (títulos); vídeos e ficheiros ficam no Storage protegido
create policy modules_read on public.modules for select to authenticated using (published or public.is_admin());
create policy modules_admin on public.modules for all to authenticated using (public.is_admin()) with check (public.is_admin());
create policy lessons_read on public.lessons for select to authenticated using (published or public.is_admin());
create policy lessons_admin on public.lessons for all to authenticated using (public.is_admin()) with check (public.is_admin());

-- Dados do aluno: o próprio; admin lê
create policy progress_own on public.progress for all to authenticated
  using (user_id = auth.uid() or public.is_admin())
  with check (user_id = auth.uid() and public.module_access((select module_id from public.lessons l where l.code = lesson_code)));
create policy notes_own on public.notes for all to authenticated using (user_id = auth.uid()) with check (user_id = auth.uid());
create policy quiz_own on public.quiz_results for all to authenticated using (user_id = auth.uid() or public.is_admin()) with check (user_id = auth.uid());
create policy checklist_own on public.checklist for all to authenticated using (user_id = auth.uid() or public.is_admin()) with check (user_id = auth.uid());

-- Documentos: o aluno (Dossiê Pronto ou acima) envia e vê os seus; admin verifica
create policy documents_read on public.documents for select to authenticated using (user_id = auth.uid() or public.is_admin());
create policy documents_insert on public.documents for insert to authenticated with check (user_id = auth.uid() and public.my_rank() >= 2);
create policy documents_admin on public.documents for update to authenticated using (public.is_admin()) with check (public.is_admin());
create policy documents_delete on public.documents for delete to authenticated using (user_id = auth.uid() or public.is_admin());

-- Cupões: só admin (a validação passa por quote_order)
create policy coupons_admin on public.coupons for all to authenticated using (public.is_admin()) with check (public.is_admin());

-- Encomendas: criadas por create_order; o aluno vê as suas; admin gere
create policy orders_read on public.orders for select to authenticated using (user_id = auth.uid() or public.is_admin());
create policy orders_admin on public.orders for update to authenticated using (public.is_admin()) with check (public.is_admin());
create policy orders_admin_ins on public.orders for insert to authenticated with check (public.is_admin());

-- Avisos
create policy ann_read on public.announcements for select to authenticated using (true);
create policy ann_admin on public.announcements for all to authenticated using (public.is_admin()) with check (public.is_admin());

-- Comunidade
create policy groups_read on public.groups for select to authenticated using (public.community_access() and (active or public.is_admin()));
create policy groups_admin on public.groups for all to authenticated using (public.is_admin()) with check (public.is_admin());
create policy posts_read on public.posts for select to authenticated using (public.is_admin() or (public.group_access(group_id) and (not hidden or user_id = auth.uid())));
create policy posts_insert on public.posts for insert to authenticated with check (public.group_access(group_id));
create policy posts_update on public.posts for update to authenticated using (public.is_admin()) with check (public.is_admin());
create policy posts_delete on public.posts for delete to authenticated using (user_id = auth.uid() or public.is_admin());
create policy replies_read on public.replies for select to authenticated using (public.is_admin() or exists(select 1 from public.posts p where p.id = post_id and public.group_access(p.group_id) and not p.hidden) and (not hidden or user_id = auth.uid()));
create policy replies_insert on public.replies for insert to authenticated with check (exists(select 1 from public.posts p where p.id = post_id and public.group_access(p.group_id) and not p.hidden));
create policy replies_update on public.replies for update to authenticated using (public.is_admin()) with check (public.is_admin());
create policy replies_delete on public.replies for delete to authenticated using (user_id = auth.uid() or public.is_admin());
create policy likes_read on public.likes for select to authenticated using (public.community_access());
create policy likes_own on public.likes for insert to authenticated with check (user_id = auth.uid() and public.community_access());
create policy likes_del on public.likes for delete to authenticated using (user_id = auth.uid());
create policy reports_ins on public.reports for insert to authenticated with check (user_id = auth.uid());
create policy reports_admin on public.reports for select to authenticated using (public.is_admin() or user_id = auth.uid());
create policy reports_admin_upd on public.reports for update to authenticated using (public.is_admin()) with check (public.is_admin());

-- Pedidos
create policy requests_own on public.requests for select to authenticated using (user_id = auth.uid() or public.is_admin());
create policy requests_ins on public.requests for insert to authenticated with check (user_id = auth.uid());
create policy requests_admin on public.requests for update to authenticated using (public.is_admin()) with check (public.is_admin());

-- Funções que o cliente pode chamar
revoke execute on function public.create_order(text,text,text,text,text,text) from public, anon;
grant execute on function public.create_order(text,text,text,text,text,text) to authenticated;
revoke execute on function public.quote_order(text,text,text,text) from public, anon;
grant execute on function public.quote_order(text,text,text,text) to authenticated;
revoke execute on function public.handle_new_user() from public, anon, authenticated;
revoke execute on function public.orders_apply() from public, anon, authenticated;
revoke execute on function public.stamp_author() from public, anon, authenticated;

-- Ficheiros
insert into storage.buckets (id, name, public, file_size_limit) values
  ('videos','videos',false, 52428800),
  ('materials','materials',false, 52428800),
  ('documents','documents',false, 15728640),
  ('proofs','proofs',false, 10485760)
on conflict (id) do nothing;

-- videos/<módulo>/<aula>.mp4 e materials/<módulo>/<aula>/<ficheiro>: lê quem tem acesso ao módulo; admin gere
create policy cs_media_read on storage.objects for select to authenticated
  using (bucket_id in ('videos','materials') and public.module_access(split_part(name,'/',1)));
create policy cs_media_admin on storage.objects for all to authenticated
  using (bucket_id in ('videos','materials') and public.is_admin())
  with check (bucket_id in ('videos','materials') and public.is_admin());
-- documents/<utilizador>/... e proofs/<utilizador>/...: o próprio e o admin
create policy cs_own_read on storage.objects for select to authenticated
  using (bucket_id in ('documents','proofs') and (split_part(name,'/',1) = auth.uid()::text or public.is_admin()));
create policy cs_own_ins on storage.objects for insert to authenticated
  with check (bucket_id in ('documents','proofs') and split_part(name,'/',1) = auth.uid()::text);
create policy cs_own_del on storage.objects for delete to authenticated
  using (bucket_id in ('documents','proofs') and (split_part(name,'/',1) = auth.uid()::text or public.is_admin()));
