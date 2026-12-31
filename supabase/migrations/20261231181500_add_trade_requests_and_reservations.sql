-- Supabase Migration: Real-Time Shard Trade Requests, Atomic Stock Reservation & Pending Counts
-- Project: cam-nang-onmyoji (nsupwllvnvessxdvtcqj)

alter table public.shard_listings
  add column if not exists pending_map jsonb not null default '{}'::jsonb;

create table if not exists public.shard_trade_requests (
  id uuid primary key default gen_random_uuid(),
  listing_id uuid not null references public.shard_listings(id) on delete cascade,
  owner_id uuid not null references auth.users(id) on delete cascade,
  requester_id uuid not null references auth.users(id) on delete cascade,
  want_hero_id integer not null check (want_hero_id > 0),
  offer_hero_id integer not null default 0 check (offer_hero_id >= 0),
  shard_qty smallint not null check (shard_qty >= 1 and shard_qty <= 80),
  requester_ign text not null check (char_length(btrim(requester_ign)) >= 1 and char_length(requester_ign) <= 60),
  requester_contact text not null default '' check (char_length(requester_contact) <= 200),
  message text not null default '' check (char_length(message) <= 200),
  status text not null default 'pending' check (status in ('pending', 'accepted', 'declined', 'cancelled')),
  owner_unread boolean not null default true,
  requester_unread boolean not null default false,
  created_at timestamptz not null default now(),
  updated_at timestamptz not null default now(),
  constraint shard_trade_no_self_trade check (owner_id <> requester_id)
);

create index if not exists shard_trade_requests_owner_idx
  on public.shard_trade_requests (owner_id, owner_unread, created_at desc);
create index if not exists shard_trade_requests_requester_idx
  on public.shard_trade_requests (requester_id, requester_unread, created_at desc);
create index if not exists shard_trade_requests_listing_idx
  on public.shard_trade_requests (listing_id, status);

alter table public.shard_trade_requests enable row level security;
grant select, insert, update, delete on public.shard_trade_requests to authenticated;

create policy "trade_requests_party_select"
  on public.shard_trade_requests for select to authenticated
  using ((select auth.uid()) = owner_id or (select auth.uid()) = requester_id);

create policy "trade_requests_requester_insert"
  on public.shard_trade_requests for insert to authenticated
  with check (
    (select auth.uid()) is not null
    and (select auth.uid()) = requester_id
    and requester_id <> owner_id
    and exists (
      select 1 from public.shard_listings sl
      where sl.id = listing_id and sl.user_id = owner_id
    )
  );

create policy "trade_requests_owner_update"
  on public.shard_trade_requests for update to authenticated
  using ((select auth.uid()) = owner_id)
  with check ((select auth.uid()) = owner_id);

create policy "trade_requests_requester_update"
  on public.shard_trade_requests for update to authenticated
  using ((select auth.uid()) = requester_id)
  with check ((select auth.uid()) = requester_id);

create policy "trade_requests_party_delete"
  on public.shard_trade_requests for delete to authenticated
  using ((select auth.uid()) = owner_id or (select auth.uid()) = requester_id);

create trigger trg_shard_trade_requests_meta
  before insert or update on public.shard_trade_requests
  for each row execute function public.handle_shard_timestamps_and_quota();

create or replace function public.owner_respond_trade_request(
  p_request_id uuid,
  p_decision text
)
returns jsonb
language plpgsql
security invoker
set search_path = ''
as $$
declare
  v_req public.shard_trade_requests%rowtype;
  v_listing public.shard_listings%rowtype;
  v_new_shards jsonb := '[]'::jsonb;
  v_elem jsonb;
  v_hid integer;
  v_cnt integer;
  v_res integer;
  v_found boolean := false;
begin
  if p_decision not in ('accept', 'decline', 'restore') then
    raise exception 'Invalid decision';
  end if;

  select * into v_req
  from public.shard_trade_requests
  where id = p_request_id and owner_id = (select auth.uid())
  for update;

  if not found then
    raise exception 'Trade request not found or unauthorized';
  end if;

  select * into v_listing
  from public.shard_listings
  where id = v_req.listing_id and user_id = (select auth.uid())
  for update;

  if not found then
    raise exception 'Listing not found';
  end if;

  if p_decision = 'accept' then
    if v_req.status <> 'pending' then
      raise exception 'Request is no longer pending';
    end if;
    if v_req.offer_hero_id > 0 then
      for v_elem in select * from jsonb_array_elements(v_listing.have_shards)
      loop
        v_hid := coalesce((v_elem->>'heroid')::integer, 0);
        v_cnt := coalesce((v_elem->>'count')::integer, 0);
        v_res := coalesce((v_elem->>'reserved')::integer, 0);
        if v_hid = v_req.offer_hero_id then
          if v_cnt < v_req.shard_qty then
            raise exception 'INSUFFICIENT_SHARDS:%', v_cnt;
          end if;
          v_found := true;
          v_new_shards := v_new_shards || jsonb_build_array(
            jsonb_build_object('heroid', v_hid, 'count', v_cnt - v_req.shard_qty, 'reserved', v_res + v_req.shard_qty)
          );
        else
          v_new_shards := v_new_shards || jsonb_build_array(v_elem);
        end if;
      end loop;
      if not v_found then
        raise exception 'INSUFFICIENT_SHARDS:0';
      end if;
      update public.shard_listings set have_shards = v_new_shards where id = v_listing.id;
    end if;
    update public.shard_trade_requests set status = 'accepted', owner_unread = false, requester_unread = true where id = v_req.id;
  elsif p_decision = 'decline' then
    if v_req.status <> 'pending' then
      raise exception 'Request is no longer pending';
    end if;
    update public.shard_trade_requests set status = 'declined', owner_unread = false, requester_unread = true where id = v_req.id;
  elsif p_decision = 'restore' then
    if v_req.status <> 'accepted' then
      raise exception 'Only accepted trades can be restored';
    end if;
    if v_req.offer_hero_id > 0 then
      for v_elem in select * from jsonb_array_elements(v_listing.have_shards)
      loop
        v_hid := coalesce((v_elem->>'heroid')::integer, 0);
        v_cnt := coalesce((v_elem->>'count')::integer, 0);
        v_res := coalesce((v_elem->>'reserved')::integer, 0);
        if v_hid = v_req.offer_hero_id then
          v_new_shards := v_new_shards || jsonb_build_array(
            jsonb_build_object('heroid', v_hid, 'count', v_cnt + v_req.shard_qty, 'reserved', greatest(0, v_res - v_req.shard_qty))
          );
        else
          v_new_shards := v_new_shards || jsonb_build_array(v_elem);
        end if;
      end loop;
      update public.shard_listings set have_shards = v_new_shards where id = v_listing.id;
    end if;
    update public.shard_trade_requests set status = 'cancelled', owner_unread = false, requester_unread = true where id = v_req.id;
  end if;

  return jsonb_build_object('ok', true, 'decision', p_decision);
end;
$$;

grant execute on function public.owner_respond_trade_request(uuid, text) to authenticated;

create schema if not exists private;
revoke all on schema private from public, anon, authenticated;

create or replace function private.sync_listing_pending_counts()
returns trigger
language plpgsql
security definer
set search_path = ''
as $$
declare
  v_lid uuid;
  v_map jsonb;
begin
  v_lid := coalesce(new.listing_id, old.listing_id);
  if v_lid is null then
    return coalesce(new, old);
  end if;

  select coalesce(
    jsonb_object_agg(offer_hero_id::text, jsonb_build_object('reqs', req_cnt, 'qty', sum_qty)),
    '{}'::jsonb
  )
  into v_map
  from (
    select offer_hero_id, count(*)::integer as req_cnt, coalesce(sum(shard_qty), 0)::integer as sum_qty
    from public.shard_trade_requests
    where listing_id = v_lid and status = 'pending' and offer_hero_id > 0
    group by offer_hero_id
  ) sub;

  update public.shard_listings set pending_map = coalesce(v_map, '{}'::jsonb) where id = v_lid;
  return coalesce(new, old);
end;
$$;

revoke execute on function private.sync_listing_pending_counts() from public, anon, authenticated;

create trigger trg_sync_listing_pending
  after insert or update or delete on public.shard_trade_requests
  for each row execute function private.sync_listing_pending_counts();
