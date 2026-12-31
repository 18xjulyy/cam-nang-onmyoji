-- Supabase Migration: Trigger-Driven 2-Way Trade Settlement via SECURITY INVOKER RPC
-- Project: cam-nang-onmyoji (nsupwllvnvessxdvtcqj)

create or replace function private.apply_trade_settlement_qty(
  p_owner_id uuid,
  p_listing_id uuid,
  p_requester_id uuid,
  p_want_hero_id integer,
  p_offer_hero_id integer,
  p_qty integer,
  p_mode text
)
returns integer
language plpgsql
security definer
set search_path = ''
as $$
declare
  v_sign integer;
  v_eff_qty integer := p_qty;
  v_wish_remain integer;
  v_listing public.shard_listings%rowtype;
  v_other public.shard_listings%rowtype;
  v_owner_vault public.user_shard_vaults%rowtype;
  v_has_owner_vault boolean := false;
  v_req_vault public.user_shard_vaults%rowtype;
  v_wishes jsonb;
  v_have jsonb;
  v_p0 jsonb;
  v_top_cur integer;
begin
  if p_mode = 'accept' then
    v_sign := -1;
  elsif p_mode = 'restore' then
    v_sign := 1;
  else
    raise exception 'Invalid settlement mode';
  end if;

  if p_mode = 'accept' and p_offer_hero_id > 0 and p_want_hero_id = p_offer_hero_id then
    raise exception 'SAME_SHIKIGAMI_SWAP';
  end if;

  select * into v_listing
  from public.shard_listings
  where id = p_listing_id and user_id = p_owner_id
  for update;

  if not found then
    raise exception 'Listing not found';
  end if;

  if p_mode = 'accept' then
    v_wish_remain := private.get_listing_wish_remaining(v_listing, p_want_hero_id);
    if v_wish_remain < 0 then
      raise exception 'INVALID_WANTED_SHARD';
    end if;
    if v_wish_remain <= 0 then
      raise exception 'WISH_ALREADY_FULL';
    end if;
    v_eff_qty := least(p_qty, v_wish_remain);
  end if;

  select * into v_req_vault
  from public.user_shard_vaults
  where user_id = p_requester_id
  for update;

  if not found then
    if p_mode = 'accept' then
      raise exception 'REQUESTER_INSUFFICIENT_SHARD:0';
    end if;
  else
    update public.user_shard_vaults
    set
      offers = private.adjust_vault_offers_jsonb(v_req_vault.offers, p_want_hero_id, v_sign * v_eff_qty, p_mode = 'accept'),
      wishes = private.adjust_wishes_jsonb(v_req_vault.wishes, p_offer_hero_id, (-v_sign) * v_eff_qty)
    where user_id = p_requester_id;
  end if;

  select * into v_owner_vault
  from public.user_shard_vaults
  where user_id = p_owner_id
  for update;

  v_has_owner_vault := found;

  if v_has_owner_vault then
    if p_mode = 'accept' and p_offer_hero_id > 0 then
      begin
        update public.user_shard_vaults
        set
          offers = private.adjust_vault_offers_jsonb(v_owner_vault.offers, p_offer_hero_id, v_sign * v_eff_qty, true),
          wishes = private.adjust_wishes_jsonb(v_owner_vault.wishes, p_want_hero_id, (-v_sign) * v_eff_qty)
        where user_id = p_owner_id;
      exception when others then
        if sqlerrm like '%REQUESTER_INSUFFICIENT_SHARD%' then
          raise exception 'INSUFFICIENT_SHARDS:0';
        else
          raise;
        end if;
      end;
    else
      update public.user_shard_vaults
      set
        offers = private.adjust_vault_offers_jsonb(v_owner_vault.offers, p_offer_hero_id, v_sign * v_eff_qty, false),
        wishes = private.adjust_wishes_jsonb(v_owner_vault.wishes, p_want_hero_id, (-v_sign) * v_eff_qty)
      where user_id = p_owner_id;
    end if;
  end if;

  v_have := private.adjust_listing_have_shards_jsonb(
    v_listing.have_shards,
    p_offer_hero_id,
    v_sign * v_eff_qty,
    (p_mode = 'accept' and not v_has_owner_vault)
  );
  if jsonb_typeof(v_listing.want_wishes) = 'array' and jsonb_array_length(v_listing.want_wishes) > 0 then
    v_wishes := private.adjust_wishes_jsonb(v_listing.want_wishes, p_want_hero_id, (-v_sign) * v_eff_qty);
    v_p0 := v_wishes->0;
    v_top_cur := coalesce((v_p0->>'curCount')::integer, v_listing.cur_count);
  else
    v_wishes := v_listing.want_wishes;
    if v_listing.want_hero_id = p_want_hero_id then
      v_top_cur := least(greatest(1, v_listing.max_count), greatest(0, v_listing.cur_count + (-v_sign) * v_eff_qty));
    else
      v_top_cur := v_listing.cur_count;
    end if;
  end if;

  update public.shard_listings
  set
    have_shards = v_have,
    want_wishes = v_wishes,
    cur_count = v_top_cur,
    bowl_opened = (v_top_cur > 0)
  where id = v_listing.id;

  for v_other in
    select * from public.shard_listings
    where user_id = p_owner_id and id <> p_listing_id
    for update
  loop
    v_have := private.adjust_listing_have_shards_jsonb(v_other.have_shards, p_offer_hero_id, v_sign * v_eff_qty, false);
    v_wishes := private.adjust_wishes_jsonb(v_other.want_wishes, p_want_hero_id, (-v_sign) * v_eff_qty);
    v_top_cur := v_other.cur_count;
    if jsonb_typeof(v_wishes) = 'array' and jsonb_array_length(v_wishes) > 0 then
      v_top_cur := coalesce(((v_wishes->0)->>'curCount')::integer, v_other.cur_count);
    elsif v_other.want_hero_id = p_want_hero_id then
      v_top_cur := least(greatest(1, v_other.max_count), greatest(0, v_other.cur_count + (-v_sign) * v_eff_qty));
    end if;
    update public.shard_listings
    set have_shards = v_have, want_wishes = v_wishes, cur_count = v_top_cur, bowl_opened = (v_top_cur > 0)
    where id = v_other.id;
  end loop;

  for v_other in
    select * from public.shard_listings
    where user_id = p_requester_id
    for update
  loop
    v_have := private.adjust_listing_have_shards_jsonb(v_other.have_shards, p_want_hero_id, v_sign * v_eff_qty, false);
    v_wishes := private.adjust_wishes_jsonb(v_other.want_wishes, p_offer_hero_id, (-v_sign) * v_eff_qty);
    v_top_cur := v_other.cur_count;
    if jsonb_typeof(v_wishes) = 'array' and jsonb_array_length(v_wishes) > 0 then
      v_top_cur := coalesce(((v_wishes->0)->>'curCount')::integer, v_other.cur_count);
    elsif v_other.want_hero_id = p_offer_hero_id then
      v_top_cur := least(greatest(1, v_other.max_count), greatest(0, v_other.cur_count + (-v_sign) * v_eff_qty));
    end if;
    update public.shard_listings
    set have_shards = v_have, want_wishes = v_wishes, cur_count = v_top_cur, bowl_opened = (v_top_cur > 0)
    where id = v_other.id;
  end loop;

  return v_eff_qty;
end;
$$;

create or replace function private.on_trade_request_status_change()
returns trigger
language plpgsql
security definer
set search_path = ''
as $$
declare
  v_caller uuid;
begin
  v_caller := (select auth.uid());

  if new.status is distinct from old.status then
    if v_caller is not null and v_caller <> new.owner_id then
      raise exception 'UNAUTHORIZED_STATUS_CHANGE';
    end if;

    if old.status = 'pending' and new.status = 'accepted' then
      new.shard_qty := private.apply_trade_settlement_qty(
        new.owner_id,
        new.listing_id,
        new.requester_id,
        new.want_hero_id,
        new.offer_hero_id,
        new.shard_qty,
        'accept'
      );
    elsif old.status = 'accepted' and new.status = 'cancelled' then
      perform private.apply_trade_settlement_qty(
        new.owner_id,
        new.listing_id,
        new.requester_id,
        new.want_hero_id,
        new.offer_hero_id,
        old.shard_qty,
        'restore'
      );
    elsif old.status = 'pending' and new.status = 'declined' then
      null;
    else
      raise exception 'INVALID_STATUS_TRANSITION:%->%', old.status, new.status;
    end if;
  end if;

  return new;
end;
$$;

do $$
begin
  if not exists (
    select 1 from pg_trigger
    where tgrelid = 'public.shard_trade_requests'::regclass
      and tgname = 'trg_on_trade_request_status_change'
  ) then
    create trigger trg_on_trade_request_status_change
      before update on public.shard_trade_requests
      for each row execute function private.on_trade_request_status_change();
  end if;
end;
$$;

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
  v_caller uuid;
  v_req public.shard_trade_requests%rowtype;
  v_updated public.shard_trade_requests%rowtype;
begin
  v_caller := (select auth.uid());
  if v_caller is null then
    raise exception 'UNAUTHORIZED';
  end if;

  if p_decision not in ('accept', 'decline', 'restore') then
    raise exception 'Invalid decision';
  end if;

  select * into v_req
  from public.shard_trade_requests
  where id = p_request_id and owner_id = v_caller
  for update;

  if not found then
    raise exception 'Trade request not found or unauthorized';
  end if;

  if p_decision = 'accept' then
    if v_req.status <> 'pending' then
      raise exception 'Request is no longer pending';
    end if;
    update public.shard_trade_requests
    set status = 'accepted', owner_unread = false, requester_unread = true
    where id = v_req.id
    returning * into v_updated;
  elsif p_decision = 'decline' then
    if v_req.status <> 'pending' then
      raise exception 'Request is no longer pending';
    end if;
    update public.shard_trade_requests
    set status = 'declined', owner_unread = false, requester_unread = true
    where id = v_req.id
    returning * into v_updated;
  elsif p_decision = 'restore' then
    if v_req.status <> 'accepted' then
      raise exception 'Only accepted trades can be restored';
    end if;
    update public.shard_trade_requests
    set status = 'cancelled', owner_unread = false, requester_unread = true
    where id = v_req.id
    returning * into v_updated;
  end if;

  return jsonb_build_object('ok', true, 'decision', p_decision, 'settled_qty', v_updated.shard_qty);
end;
$$;
