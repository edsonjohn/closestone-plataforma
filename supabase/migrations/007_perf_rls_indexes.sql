-- Regras de segurança mais rápidas: auth.uid() avaliado uma vez por consulta
do $$
declare r record; q text; c text; s text;
begin
  for r in select schemaname, tablename, policyname, qual, with_check from pg_policies
           where schemaname in ('public','storage') and (qual ~ 'auth\.uid\(\)' or with_check ~ 'auth\.uid\(\)') loop
    q := regexp_replace(r.qual, '(?<!select )auth\.uid\(\)', '(select auth.uid())', 'g');
    c := regexp_replace(r.with_check, '(?<!select )auth\.uid\(\)', '(select auth.uid())', 'g');
    s := format('alter policy %I on %I.%I', r.policyname, r.schemaname, r.tablename);
    if q is not null then s := s || format(' using (%s)', q); end if;
    if c is not null then s := s || format(' with check (%s)', c); end if;
    execute s;
  end loop;
end $$;
create index if not exists likes_user_idx on public.likes(user_id);
create index if not exists notes_lesson_idx on public.notes(lesson_code);
create index if not exists orders_user_idx on public.orders(user_id);
create index if not exists orders_confirmed_by_idx on public.orders(confirmed_by);
create index if not exists progress_lesson_idx on public.progress(lesson_code);
create index if not exists quiz_module_idx on public.quiz_results(module_id);
create index if not exists posts_group_idx on public.posts(group_id, created_at desc);
create index if not exists posts_user_idx on public.posts(user_id);
create index if not exists replies_post_idx on public.replies(post_id);
create index if not exists replies_user_idx on public.replies(user_id);
create index if not exists reports_user_idx on public.reports(user_id);
create index if not exists requests_user_idx on public.requests(user_id);
create index if not exists documents_user_idx2 on public.documents(user_id);
