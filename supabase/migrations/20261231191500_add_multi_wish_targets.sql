-- Support up to 4 wanted Shikigami shard targets per listing card on public.shard_listings
alter table public.shard_listings
  add column if not exists want_wishes jsonb not null default '[]'::jsonb;

update public.shard_listings sl
set want_wishes = coalesce(
  (
    select uv.wishes
    from public.user_shard_vaults uv
    where uv.user_id = sl.user_id
      and jsonb_typeof(uv.wishes) = 'array'
      and jsonb_array_length(uv.wishes) > 0
  ),
  jsonb_build_array(
    jsonb_build_object(
      'heroid', sl.want_hero_id,
      'curCount', sl.cur_count,
      'maxCount', sl.max_count
    )
  )
)
where jsonb_array_length(sl.want_wishes) = 0;
