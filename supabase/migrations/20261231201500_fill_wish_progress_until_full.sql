-- Supabase Migration: Auto-Fill Wish Progress on Accepted Trades Until Full (maxCount)
-- Project: cam-nang-onmyoji (nsupwllvnvessxdvtcqj)

create or replace function private.get_listing_wish_remaining(
  p_listing public.shard_listings,
  p_hero_id integer
)
returns integer
language plpgsql
immutable
set search_path = ''
as $$
declare
  v_elem jsonb;
begin
  if jsonb_typeof(p_listing.want_wishes) = 'array' and jsonb_array_length(p_listing.want_wishes) > 0 then
    for v_elem in select * from jsonb_array_elements(p_listing.want_wishes)
    loop
      if coalesce((v_elem->>'heroid')::integer, 0) = p_hero_id then
        return greatest(0, coalesce((v_elem->>'maxCount')::integer, 50) - coalesce((v_elem->>'curCount')::integer, 0));
      end if;
    end loop;
    return -1;
  else
    if p_listing.want_hero_id = p_hero_id then
      return greatest(0, coalesce(p_listing.max_count, 50) - coalesce(p_listing.cur_count, 0));
    end if;
    return -1;
  end if;
end;
$$;

create or replace function private.validate_trade_request_stock()
returns trigger
language plpgsql
security definer
set search_path = ''
as $$
declare
  v_listing public.shard_listings%rowtype;
  v_vault_offers jsonb := '[]'::jsonb;
  v_elem jsonb;
  v_wish_remain integer := -1;
  v_offer_avail integer := 0;
  v_offer_found boolean := false;
  v_req_owned integer := 0;
  v_clean_snap jsonb := '[]'::jsonb;
  v_snap_cnt integer := 0;
begin
  select * into v_listing
  from public.shard_listings
  where id = new.listing_id;

  if not found then
    raise exception 'LISTING_NOT_FOUND';
  end if;

  if new.offer_hero_id > 0 and new.want_hero_id = new.offer_hero_id then
    raise exception 'SAME_SHIKIGAMI_SWAP';
  end if;

  v_wish_remain := private.get_listing_wish_remaining(v_listing, new.want_hero_id);
  if v_wish_remain < 0 then
    raise exception 'INVALID_WANTED_SHARD';
  end if;
  if v_wish_remain = 0 then
    raise exception 'WISH_ALREADY_FULL';
  end if;

  if new.shard_qty > v_wish_remain then
    new.shard_qty := v_wish_remain;
  end if;

  if new.offer_hero_id > 0 then
    for v_elem in select * from jsonb_array_elements(coalesce(v_listing.have_shards, '[]'::jsonb))
    loop
      if coalesce((v_elem->>'heroid')::integer, 0) = new.offer_hero_id then
        v_offer_found := true;
        v_offer_avail := coalesce((v_elem->>'count')::integer, 0);
      end if;
    end loop;
    if not v_offer_found or v_offer_avail < new.shard_qty then
      raise exception 'INSUFFICIENT_SHARDS:%', v_offer_avail;
    end if;
  end if;

  select coalesce(offers, '[]'::jsonb) into v_vault_offers
  from public.user_shard_vaults
  where user_id = new.requester_id;

  if jsonb_typeof(v_vault_offers) = 'array' then
    for v_elem in select * from jsonb_array_elements(v_vault_offers)
    loop
      if coalesce((v_elem->>'count')::integer, 0) > 0 and coalesce((v_elem->>'heroid')::integer, 0) > 0 then
        if coalesce((v_elem->>'heroid')::integer, 0) = new.want_hero_id then
          v_req_owned := coalesce((v_elem->>'count')::integer, 0);
        end if;
        if v_snap_cnt < 24 then
          v_clean_snap := v_clean_snap || jsonb_build_array(
            jsonb_build_object(
              'heroid', coalesce((v_elem->>'heroid')::integer, 0),
              'count', coalesce((v_elem->>'count')::integer, 0)
            )
          );
          v_snap_cnt := v_snap_cnt + 1;
        end if;
      end if;
    end loop;
  end if;

  if v_req_owned < new.shard_qty then
    raise exception 'REQUESTER_INSUFFICIENT_SHARD:%', v_req_owned;
  end if;

  new.requester_vault_snapshot := v_clean_snap;
  return new;
end;
$$;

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

  v_have := private.adjust_listing_have_shards_jsonb(v_listing.have_shards, p_offer_hero_id, v_sign * v_eff_qty, p_mode = 'accept');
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

  select * into v_owner_vault
  from public.user_shard_vaults
  where user_id = p_owner_id
  for update;

  if found then
    update public.user_shard_vaults
    set
      offers = private.adjust_vault_offers_jsonb(v_owner_vault.offers, p_offer_hero_id, v_sign * v_eff_qty, false),
      wishes = private.adjust_wishes_jsonb(v_owner_vault.wishes, p_want_hero_id, (-v_sign) * v_eff_qty)
    where user_id = p_owner_id;
  end if;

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
  v_settled_qty integer := 0;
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

  if p_decision = 'accept' then
    if v_req.status <> 'pending' then
      raise exception 'Request is no longer pending';
    end if;
    v_settled_qty := private.apply_trade_settlement_qty(
      v_req.owner_id,
      v_req.listing_id,
      v_req.requester_id,
      v_req.want_hero_id,
      v_req.offer_hero_id,
      v_req.shard_qty,
      'accept'
    );
    update public.shard_trade_requests
    set
      status = 'accepted',
      shard_qty = v_settled_qty,
      owner_unread = false,
      requester_unread = true
    where id = v_req.id;
  elsif p_decision = 'decline' then
    if v_req.status <> 'pending' then
      raise exception 'Request is no longer pending';
    end if;
    update public.shard_trade_requests
    set status = 'declined', owner_unread = false, requester_unread = true
    where id = v_req.id;
  elsif p_decision = 'restore' then
    if v_req.status <> 'accepted' then
      raise exception 'Only accepted trades can be restored';
    end if;
    v_settled_qty := private.apply_trade_settlement_qty(
      v_req.owner_id,
      v_req.listing_id,
      v_req.requester_id,
      v_req.want_hero_id,
      v_req.offer_hero_id,
      v_req.shard_qty,
      'restore'
    );
    update public.shard_trade_requests
    set status = 'cancelled', owner_unread = false, requester_unread = true
    where id = v_req.id;
  end if;

  return jsonb_build_object('ok', true, 'decision', p_decision, 'settled_qty', v_settled_qty);
end;
$$;
