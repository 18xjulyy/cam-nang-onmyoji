-- Attach requester's verified personal shard vault snapshot to every trade request (Level 1 Vault-First Trading)
alter table public.shard_trade_requests
  add column if not exists requester_vault_snapshot jsonb not null default '[]'::jsonb;
