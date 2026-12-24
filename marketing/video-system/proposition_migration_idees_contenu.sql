-- NON APPLIQUÉE, à approuver par Rayane.
-- Proposition seulement : ce fichier n'a jamais été exécuté. Aucune de ces tables n'existe.
-- But : une banque d'idées et un journal de tests, reliés à la table existante social_reels
-- (une ligne par reel ; on ne la refait pas, on ne la modifie pas).
-- Vérifié en lecture le 20 déc. 2026 : social_reels.id est de type uuid.
-- Dépôt public : jamais de nom de client ni de prix dans ces tables.
-- Pas de suppression : une idée abandonnée reçoit une date dans archived_at
-- (Supabase bloque les DELETE pendant les tâches programmées).

create table if not exists public.content_ideas (
  id            uuid primary key default gen_random_uuid(),
  title         text not null,
  category      text not null,                  -- ex. pièce finie, fabrication, explicatif, face caméra, prix
  hook_fr       text,
  hook_en       text,
  structure     text,                           -- accroche, montée, appel à l'action (3 lignes)
  shots_needed  text[] not null default '{}',   -- codes de plans (banque vidéo) ou plans à tourner
  feasible_now  boolean not null default false, -- vrai si tous les plans sont déjà dans la banque
  status        text not null default 'idée'
                check (status in ('idée', 'à tourner', 'tourné', 'monté', 'publié')),
  reel_id       uuid references public.social_reels (id) on delete set null,
  priority      smallint not null default 3 check (priority between 1 and 5), -- 1 = en premier
  archived_at   timestamptz,
  created_at    timestamptz not null default now(),
  updated_at    timestamptz not null default now()
);

create table if not exists public.content_experiments (
  id            uuid primary key default gen_random_uuid(),
  idea_id       uuid references public.content_ideas (id) on delete set null,
  variable      text not null,                  -- la seule chose qui change entre A et B
  hypothesis    text not null,                  -- « si on change X, alors Y, parce que Z »
  reel_a_id     uuid references public.social_reels (id) on delete set null,
  reel_b_id     uuid references public.social_reels (id) on delete set null,
  result        text,                           -- chiffres lus à 72 h, pour A et pour B
  decision      text check (decision in ('garder A', 'garder B', 'refaire', 'abandonner')),
  created_at    timestamptz not null default now(),
  decided_at    timestamptz,
  check (reel_a_id is null or reel_a_id is distinct from reel_b_id)
);

create index if not exists content_ideas_status_priority_idx on public.content_ideas (status, priority);
create index if not exists content_ideas_reel_id_idx on public.content_ideas (reel_id);
create index if not exists content_experiments_idea_id_idx on public.content_experiments (idea_id);
create index if not exists content_experiments_reel_a_id_idx on public.content_experiments (reel_a_id);
create index if not exists content_experiments_reel_b_id_idx on public.content_experiments (reel_b_id);

-- Accès : la clé serveur seulement (docs/business-ops-brief.md §4, « Droits Supabase »).
-- RLS activée sans aucune règle : anon et authenticated ne lisent et n'écrivent rien.
alter table public.content_ideas enable row level security;
alter table public.content_experiments enable row level security;
revoke all on public.content_ideas, public.content_experiments from anon, authenticated;
grant select, insert, update, delete on public.content_ideas to service_role;
grant select, insert, update, delete on public.content_experiments to service_role;

-- Pour annuler (par Rayane, à la main, tant que les tables sont vides) :
--   drop table public.content_experiments; drop table public.content_ideas;
