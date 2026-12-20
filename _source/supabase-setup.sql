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

-- ---------- 5. Photo and receipt backup (Supabase Storage) ----------
-- A private bucket. Only the studio's own signed-in account can see or change the files.
insert into storage.buckets (id, name, public, file_size_limit, allowed_mime_types)
values ('studio-files', 'studio-files', false, 10485760, array['image/jpeg','image/png','image/webp'])
on conflict (id) do update set public = false;

drop policy if exists "studio can read files" on storage.objects;
create policy "studio can read files" on storage.objects
  for select to authenticated
  using (bucket_id = 'studio-files' and (auth.jwt() ->> 'email') = 'hello@studioduchas.com');
drop policy if exists "studio can add files" on storage.objects;
create policy "studio can add files" on storage.objects
  for insert to authenticated
  with check (bucket_id = 'studio-files' and (auth.jwt() ->> 'email') = 'hello@studioduchas.com');
drop policy if exists "studio can change files" on storage.objects;
create policy "studio can change files" on storage.objects
  for update to authenticated
  using (bucket_id = 'studio-files' and (auth.jwt() ->> 'email') = 'hello@studioduchas.com')
  with check (bucket_id = 'studio-files' and (auth.jwt() ->> 'email') = 'hello@studioduchas.com');
drop policy if exists "studio can delete files" on storage.objects;
create policy "studio can delete files" on storage.objects
  for delete to authenticated
  using (bucket_id = 'studio-files' and (auth.jwt() ->> 'email') = 'hello@studioduchas.com');

-- ---------- 6. Mailing list ----------
-- People join from the website footer or the contact form tickbox. The website can only call
-- subscribe() and unsubscribe(); it can never read the list. Only the studio's sign-in can.
create table if not exists public.subscribers (
  id              uuid primary key default gen_random_uuid(),
  email           text not null check (char_length(email) between 3 and 200),
  name            text check (char_length(name) <= 100),
  source          text check (char_length(source) <= 60),
  consent         text check (char_length(consent) <= 300),
  created_at      timestamptz not null default now(),
  unsubscribed_at timestamptz
);
create unique index if not exists subscribers_email_key on public.subscribers (lower(email));
alter table public.subscribers enable row level security;
drop policy if exists "studio owns the list" on public.subscribers;
create policy "studio owns the list" on public.subscribers
  for all to authenticated
  using ((auth.jwt() ->> 'email') = 'hello@studioduchas.com')
  with check ((auth.jwt() ->> 'email') = 'hello@studioduchas.com');
grant select, insert, update, delete on public.subscribers to authenticated;

create or replace function public.subscribe(p_email text, p_name text default null, p_source text default 'Website footer')
returns void language plpgsql security definer set search_path = public as $$
declare e text := lower(trim(p_email)); s text := left(coalesce(nullif(trim(p_source), ''), 'Website footer'), 60);
begin
  if e is null or char_length(e) > 200 or e !~ '^[^@\s]+@[^@\s]+\.[^@\s]+$' then raise exception 'Please check the email address'; end if;
  insert into subscribers (email, name, source, consent)
  values (e, left(nullif(trim(p_name), ''), 100), s, 'Asked for occasional news and new work (' || s || ') on ' || to_char(now(), 'DD Mon YYYY'))
  on conflict ((lower(email))) do update
    set unsubscribed_at = null, consent = excluded.consent, name = coalesce(subscribers.name, excluded.name);
end $$;

create or replace function public.unsubscribe(p_email text)
returns void language plpgsql security definer set search_path = public as $$
begin
  update subscribers set unsubscribed_at = now() where lower(email) = lower(trim(p_email)) and unsubscribed_at is null;
end $$;

revoke all on function public.subscribe(text, text, text) from public;
revoke all on function public.unsubscribe(text) from public;
grant execute on function public.subscribe(text, text, text) to anon, authenticated;
grant execute on function public.unsubscribe(text) to anon, authenticated;


-- ---------- 7. Cal.com bookings (fix 7, 20 Dec 2026) ----------
create table if not exists public.bookings (
  id            uuid primary key default gen_random_uuid(),
  created_at    timestamptz not null default now(),
  uid           text not null check (char_length(uid) <= 120),
  event         text not null check (char_length(event) <= 40),
  event_type    text check (char_length(event_type) <= 120),
  title         text check (char_length(title) <= 300),
  start_time    timestamptz,
  end_time      timestamptz,
  name          text check (char_length(name) <= 200),
  email         text check (char_length(email) <= 200),
  notes         text check (char_length(notes) <= 2000),
  location      text check (char_length(location) <= 500),
  price         numeric,
  currency      text check (char_length(currency) <= 10),
  paid          boolean not null default false,
  reschedule_of text check (char_length(reschedule_of) <= 120),
  status        text not null default 'new' check (status in ('new','tracked'))
);
create index if not exists bookings_status_idx on public.bookings (status, created_at);
alter table public.bookings enable row level security;
drop policy if exists "studio reads bookings" on public.bookings;
create policy "studio reads bookings" on public.bookings
  for select to authenticated using ((auth.jwt() ->> 'email') = 'hello@studioduchas.com');
drop policy if exists "studio marks bookings" on public.bookings;
create policy "studio marks bookings" on public.bookings
  for update to authenticated
  using ((auth.jwt() ->> 'email') = 'hello@studioduchas.com')
  with check ((auth.jwt() ->> 'email') = 'hello@studioduchas.com');
grant select, update on public.bookings to authenticated;
grant select, insert on public.bookings to service_role;
