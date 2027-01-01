-- "Ask Claude" in Lauren's app: one row per question, answered by the scheduled
-- task "Claude dans l'app de Lauren". Additive only.
alter table public.app_state add column if not exists ai_url text;
alter table public.app_state add column if not exists ai_token text;

create table if not exists public.app_requests (
  id uuid primary key default gen_random_uuid(),
  client_id uuid references public.clients(id) on delete cascade,
  question text not null check (length(question) between 2 and 1500),
  asked_by text not null,
  asked_user_id text not null,
  status text not null default 'waiting' check (status in ('waiting', 'done', 'failed')),
  answer text,
  created_at timestamptz not null default now(),
  done_at timestamptz,
  notified_at timestamptz
);
create index if not exists app_requests_client_idx on public.app_requests (client_id, created_at desc);
create index if not exists app_requests_open_idx on public.app_requests (created_at) where notified_at is null;

alter table public.app_requests enable row level security;
revoke all on public.app_requests from anon, authenticated;
grant select, insert, update, delete on public.app_requests to service_role;
