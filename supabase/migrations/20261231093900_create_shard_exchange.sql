-- Supabase Migration: Guild Wish & Shard Exchange (shard_listings + user_shard_vaults)
-- Project: cam-nang-onmyoji (nsupwllvnvessxdvtcqj, ap-southeast-1)

create table if not exists public.shard_listings (
  id uuid primary key default gen_random_uuid(),
  user_id uuid not null references auth.users(id) on delete cascade,
  author_name text not null default '' check (char_length(author_name) <= 80),
  author_avatar text not null default '' check (char_length(author_avatar) <= 500),
  auth_provider text not null default 'google' check (auth_provider in ('google', 'facebook', 'oauth')),
  want_hero_id integer not null check (want_hero_id > 0),
  cur_count smallint not null default 0 check (cur_count >= 0 and cur_count <= 80),
  max_count smallint not null default 50 check (max_count >= 1 and max_count <= 80 and cur_count <= max_count),
  bowl_opened boolean not null default false,
  have_shards jsonb not null default '[]'::jsonb check (jsonb_typeof(have_shards) = 'array'),
  server text not null default 'global' check (server in ('global', 'asia', 'cn', 'jp', 'twhk')),
  guild_rule text not null default 'flexible' check (guild_rule in ('can_move', 'stay_here', 'flexible', 'friend_3')),
  ratio text not null default '1:1' check (ratio in ('1:1', '1:2', '2:1', 'flex')),
  ign text not null check (char_length(btrim(ign)) >= 1 and char_length(ign) <= 60),
  guild_name text not null default '' check (char_length(guild_name) <= 60),
  contact_url text not null default '' check (char_length(contact_url) <= 200),
  note text not null default '' check (char_length(note) <= 200),
  created_at timestamptz not null default now(),
  updated_at timestamptz not null default now()
);

create index if not exists shard_listings_user_id_idx on public.shard_listings (user_id);
create index if not exists shard_listings_updated_at_idx on public.shard_listings (updated_at desc);
create index if not exists shard_listings_want_hero_idx on public.shard_listings (want_hero_id, server);

alter table public.shard_listings enable row level security;

grant select on public.shard_listings to anon, authenticated;
grant insert, update, delete on public.shard_listings to authenticated;

create policy "shard_listings_public_read"
  on public.shard_listings
  for select
  to anon, authenticated
  using (true);

create policy "shard_listings_auth_insert"
  on public.shard_listings
  for insert
  to authenticated
  with check ((select auth.uid()) is not null and (select auth.uid()) = user_id);

create policy "shard_listings_owner_update"
  on public.shard_listings
  for update
  to authenticated
  using ((select auth.uid()) = user_id)
  with check ((select auth.uid()) = user_id);

create policy "shard_listings_owner_delete"
  on public.shard_listings
  for delete
  to authenticated
  using ((select auth.uid()) = user_id);

create table if not exists public.user_shard_vaults (
  user_id uuid primary key references auth.users(id) on delete cascade,
  ign text not null default '' check (char_length(ign) <= 60),
  guild_name text not null default '' check (char_length(guild_name) <= 60),
  server text not null default 'global' check (server in ('global', 'asia', 'cn', 'jp', 'twhk')),
  guild_rule text not null default 'flexible' check (guild_rule in ('can_move', 'stay_here', 'flexible', 'friend_3')),
  ratio text not null default '1:1' check (ratio in ('1:1', '1:2', '2:1', 'flex')),
  contact_url text not null default '' check (char_length(contact_url) <= 200),
  note text not null default '' check (char_length(note) <= 200),
  wishes jsonb not null default '[]'::jsonb check (jsonb_typeof(wishes) = 'array'),
  offers jsonb not null default '[]'::jsonb check (jsonb_typeof(offers) = 'array'),
  updated_at timestamptz not null default now()
);

alter table public.user_shard_vaults enable row level security;

grant select, insert, update, delete on public.user_shard_vaults to authenticated;

create policy "user_shard_vaults_owner_select"
  on public.user_shard_vaults
  for select
  to authenticated
  using ((select auth.uid()) = user_id);

create policy "user_shard_vaults_owner_insert"
  on public.user_shard_vaults
  for insert
  to authenticated
  with check ((select auth.uid()) = user_id);

create policy "user_shard_vaults_owner_update"
  on public.user_shard_vaults
  for update
  to authenticated
  using ((select auth.uid()) = user_id)
  with check ((select auth.uid()) = user_id);

create policy "user_shard_vaults_owner_delete"
  on public.user_shard_vaults
  for delete
  to authenticated
  using ((select auth.uid()) = user_id);

create or replace function public.handle_shard_timestamps_and_quota()
returns trigger
language plpgsql
security invoker
set search_path = ''
as $$
declare
  active_cnt integer;
begin
  new.updated_at := now();
  if tg_op = 'INSERT' and tg_table_name = 'shard_listings' then
    select count(*) into active_cnt
    from public.shard_listings
    where user_id = new.user_id;
    if active_cnt >= 6 then
      raise exception 'Maximum 6 active shard wish listings per account.';
    end if;
  end if;
  return new;
end;
$$;

create trigger trg_shard_listings_meta
  before insert or update on public.shard_listings
  for each row execute function public.handle_shard_timestamps_and_quota();

create trigger trg_user_shard_vaults_meta
  before insert or update on public.user_shard_vaults
  for each row execute function public.handle_shard_timestamps_and_quota();
