-- Studio Dúchas database setup (version 2, December 2026)
-- Run once in Supabase: SQL Editor -> New query -> paste all of this -> Run.
-- Safe to run again: it only adds what's missing.
-- Only the account hello@studioduchas.com can read or change anything.

-- ---------- 1. Website enquiries ----------
create table if not exists public.enquiries (
  id            uuid primary key default gen_random_uuid(),
  created_at    timestamptz not null default now(),
  first_name    text not null check (char_length(first_name) <= 100),
  last_name     text check (char_length(last_name) <= 100),
  email         text not null check (char_length(email) <= 200),
  interests     text[] not null default '{}',
  message       text check (char_length(message) <= 5000),
  wants_news    boolean not null default false,
  source        text not null default 'website',
  status        text not null default 'new',
  notes         text,
  updated_at    timestamptz not null default now()
);
alter table public.enquiries drop constraint if exists enquiries_status_check;
alter table public.enquiries add constraint enquiries_status_check
  check (status in ('new','tracked','contacted','call booked','quoted','won','lost','archived'));
alter table public.enquiries enable row level security;

-- The public website may only ADD an enquiry. It can never read, change or delete one.
drop policy if exists "website can insert" on public.enquiries;
create policy "website can insert" on public.enquiries
  for insert to anon
  with check (status = 'new' and notes is null and source = 'website');

drop policy if exists "studio can read" on public.enquiries;
create policy "studio can read" on public.enquiries
  for select to authenticated using ((auth.jwt() ->> 'email') = 'hello@studioduchas.com');
drop policy if exists "studio can update" on public.enquiries;
create policy "studio can update" on public.enquiries
  for update to authenticated
  using ((auth.jwt() ->> 'email') = 'hello@studioduchas.com')
  with check ((auth.jwt() ->> 'email') = 'hello@studioduchas.com');
drop policy if exists "studio can delete" on public.enquiries;
create policy "studio can delete" on public.enquiries
  for delete to authenticated using ((auth.jwt() ->> 'email') = 'hello@studioduchas.com');

-- ---------- 2. Saved data from the private tools ----------
-- One row per saved item (for example quotes, invoices, projects, contacts).
create table if not exists public.studio_data (
  key         text primary key check (char_length(key) <= 100),
  data        jsonb,
  updated_at  timestamptz not null default now()
);
alter table public.studio_data enable row level security;

drop policy if exists "studio owns its data" on public.studio_data;
create policy "studio owns its data" on public.studio_data
  for all to authenticated
  using ((auth.jwt() ->> 'email') = 'hello@studioduchas.com')
  with check ((auth.jwt() ->> 'email') = 'hello@studioduchas.com');

-- ---------- 3. Access for the API (automatic grants are off in this project) ----------
grant usage on schema public to anon, authenticated;
grant insert on public.enquiries to anon;
grant select, insert, update, delete on public.enquiries to authenticated;
grant select, insert, update, delete on public.studio_data to authenticated;

-- ---------- 4. Keep updated_at current on enquiries ----------
create or replace function public.touch_updated_at() returns trigger
language plpgsql set search_path = '' as $$ begin new.updated_at = now(); return new; end $$;
drop trigger if exists enquiries_touch on public.enquiries;
create trigger enquiries_touch before update on public.enquiries
  for each row execute function public.touch_updated_at();

-- ---------- Feedback from clients who didn't go ahead (added 18 Dec 2026) ----------
create table if not exists public.feedback (
  id          uuid primary key default gen_random_uuid(),
  created_at  timestamptz not null default now(),
  token       text check (char_length(token) <= 40),
  reason      text not null check (char_length(reason) <= 100),
  comment     text check (char_length(comment) <= 1000)
);
alter table public.feedback enable row level security;

drop policy if exists "website can send feedback" on public.feedback;
create policy "website can send feedback" on public.feedback
  for insert to anon with check (true);
drop policy if exists "studio can read feedback" on public.feedback;
create policy "studio can read feedback" on public.feedback
  for select to authenticated using ((auth.jwt() ->> 'email') = 'hello@studioduchas.com');
drop policy if exists "studio can delete feedback" on public.feedback;
create policy "studio can delete feedback" on public.feedback
  for delete to authenticated using ((auth.jwt() ->> 'email') = 'hello@studioduchas.com');

grant insert on public.feedback to anon;
grant select, delete on public.feedback to authenticated;
