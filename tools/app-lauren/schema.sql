-- Lauren's phone app: what it adds next to the CRM. Additive only.
create table if not exists public.app_state (
  id int primary key default 1 check (id = 1),
  vapid_public text,
  vapid_private text,
  last_sync_at timestamptz,
  last_morning_on date
);
insert into public.app_state (id) values (1) on conflict do nothing;

create table if not exists public.app_drafts (
  draft_id text primary key,
  message_id text not null,
  to_email text,
  to_name text,
  subject text,
  body text,
  attachments text[] not null default '{}',
  client_id uuid references public.clients(id) on delete set null,
  written_at timestamptz not null default now(),
  status text not null default 'open' check (status in ('open', 'sending', 'sent', 'gone')),
  snoozed_until timestamptz,
  alerted_at timestamptz,
  reminded_at timestamptz,
  send_requested_by text,
  send_claimed_at timestamptz,
  send_error text,
  closed_at timestamptz
);
create index if not exists app_drafts_live_idx on public.app_drafts (written_at desc) where status in ('open', 'sending');
create index if not exists app_drafts_client_idx on public.app_drafts (client_id);

create table if not exists public.app_events (
  event_id text primary key,
  client_id uuid references public.clients(id) on delete set null,
  title text not null,
  starts_at timestamptz not null,
  ends_at timestamptz,
  place text
);
create index if not exists app_events_start_idx on public.app_events (starts_at);
create index if not exists app_events_client_idx on public.app_events (client_id);

create table if not exists public.app_push_subs (
  id uuid primary key default gen_random_uuid(),
  user_id text not null,
  user_name text,
  endpoint text not null unique,
  p256dh text not null,
  auth text not null,
  device text,
  created_at timestamptz not null default now()
);

create table if not exists public.client_cards (
  client_id uuid primary key references public.clients(id) on delete cascade,
  headline text,
  next_step text,
  next_owner text check (next_owner in ('lauren', 'client', 'ryan', 'workshop')),
  due_on date,
  careful text,
  updated_at timestamptz not null default now(),
  updated_by text
);

alter table public.app_state enable row level security;
alter table public.app_drafts enable row level security;
alter table public.app_events enable row level security;
alter table public.app_push_subs enable row level security;
alter table public.client_cards enable row level security;
revoke all on public.app_state, public.app_drafts, public.app_events, public.app_push_subs, public.client_cards from anon, authenticated;
grant select, insert, update, delete on public.app_state, public.app_drafts, public.app_events, public.app_push_subs, public.client_cards to service_role;

-- The Google script proves itself with the secret it already has for the draft
-- queue. Only the site's server may ask; the secret itself is never returned.
create or replace function public.app_sync_ok(p_secret text)
returns boolean language sql stable security definer set search_path to '' as $$
  select coalesce(length(p_secret) > 20 and exists (
    select 1 from public.app_secrets where name = 'gmail_queue_secret' and value = p_secret), false);
$$;
revoke all on function public.app_sync_ok(text) from public, anon, authenticated;
grant execute on function public.app_sync_ok(text) to service_role;
