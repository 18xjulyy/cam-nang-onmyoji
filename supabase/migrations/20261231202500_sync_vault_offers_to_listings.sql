-- Supabase Migration: Manage Shard Inventory Exclusively in Personal Vault & Sync Background Trade Stock
-- Project: cam-nang-onmyoji (nsupwllvnvessxdvtcqj)

create or replace function private.sync_vault_offers_to_user_listings()
returns trigger
language plpgsql
security definer
set search_path = ''
as $$
declare
  v_row public.shard_listings%rowtype;
  v_wish_ids integer[];
  v_res_map jsonb;
  v_new_have jsonb;
  v_elem jsonb;
  v_hid integer;
  v_cnt integer;
  v_prev_res integer;
begin
  if pg_trigger_depth() > 1 then
    return new;
  end if;

  for v_row in
    select * from public.shard_listings
    where user_id = new.user_id
    for update
  loop
    v_wish_ids := array[]::integer[];
    if jsonb_typeof(v_row.want_wishes) = 'array' and jsonb_array_length(v_row.want_wishes) > 0 then
      select coalesce(array_agg(coalesce((w->>'heroid')::integer, 0)), array[]::integer[])
      into v_wish_ids
      from jsonb_array_elements(v_row.want_wishes) w;
    elsif v_row.want_hero_id > 0 then
      v_wish_ids := array[v_row.want_hero_id];
    end if;

    select coalesce(
      jsonb_object_agg((h->>'heroid'), coalesce((h->>'reserved')::integer, 0)),
      '{}'::jsonb
    )
    into v_res_map
    from jsonb_array_elements(coalesce(v_row.have_shards, '[]'::jsonb)) h
    where coalesce((h->>'heroid')::integer, 0) > 0;

    v_new_have := '[]'::jsonb;
    if jsonb_typeof(new.offers) = 'array' then
      for v_elem in select * from jsonb_array_elements(new.offers)
      loop
        v_hid := coalesce((v_elem->>'heroid')::integer, 0);
        v_cnt := greatest(0, coalesce((v_elem->>'count')::integer, 0));
        if v_hid > 0 and not (v_hid = any(v_wish_ids)) then
          v_prev_res := coalesce((v_res_map->>(v_hid::text))::integer, 0);
          if v_cnt > 0 or v_prev_res > 0 then
            v_new_have := v_new_have || jsonb_build_array(
              jsonb_build_object('heroid', v_hid, 'count', v_cnt, 'reserved', v_prev_res)
            );
          end if;
        end if;
      end loop;
    end if;

    update public.shard_listings
    set have_shards = v_new_have
    where id = v_row.id;
  end loop;

  return new;
end;
$$;

do $$
begin
  if not exists (
    select 1 from pg_trigger
    where tgrelid = 'public.user_shard_vaults'::regclass
      and tgname = 'trg_sync_vault_offers_to_listings'
  ) then
    create trigger trg_sync_vault_offers_to_listings
      after insert or update of offers on public.user_shard_vaults
      for each row execute function private.sync_vault_offers_to_user_listings();
  end if;
end;
$$;
