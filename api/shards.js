// Vercel Node.js Function (Fluid Compute) — Live Community Shard Exchange API
// Supports zero-config warm+tmp persistence with client-assisted own-post sync,
// and automatic permanent Redis upgrade when KV_REST_API_URL / UPSTASH_REDIS_REST_URL is set.

import crypto from "node:crypto";
import fs from "node:fs";

const TMP_FILE = "/tmp/onmyoji_shard_listings_v1.json";
const REDIS_KEY = "onmyoji:shard_listings:v1";
const MAX_LISTINGS = 200;

function sha256Hex(str) {
  return crypto.createHash("sha256").update(String(str || "")).digest("hex");
}

function getRedisConfig() {
  const url = process.env.KV_REST_API_URL || process.env.UPSTASH_REDIS_REST_URL || "";
  const token = process.env.KV_REST_API_TOKEN || process.env.UPSTASH_REDIS_REST_TOKEN || "";
  return url && token ? { url: url.replace(/\/+$/, ""), token } : null;
}

async function loadListings() {
  const redis = getRedisConfig();
  if (redis) {
    try {
      const r = await fetch(`${redis.url}/get/${encodeURIComponent(REDIS_KEY)}`, {
        headers: { Authorization: `Bearer ${redis.token}` },
      });
      if (r.ok) {
        const j = await r.json();
        if (j && typeof j.result === "string") {
          const parsed = JSON.parse(j.result);
          if (Array.isArray(parsed)) return parsed;
        }
      }
    } catch (err) {
      console.error("[shards] Redis GET fallback:", err);
    }
  }

  if (Array.isArray(globalThis.__ONMYOJI_SHARD_STORE)) {
    return globalThis.__ONMYOJI_SHARD_STORE;
  }

  try {
    if (fs.existsSync(TMP_FILE)) {
      const raw = JSON.parse(fs.readFileSync(TMP_FILE, "utf8"));
      if (Array.isArray(raw)) {
        globalThis.__ONMYOJI_SHARD_STORE = raw;
        return raw;
      }
    }
  } catch {}

  globalThis.__ONMYOJI_SHARD_STORE = [];
  return globalThis.__ONMYOJI_SHARD_STORE;
}

async function saveListings(list) {
  const trimmed = list
    .sort((a, b) => (Number(b.updatedAt) || 0) - (Number(a.updatedAt) || 0))
    .slice(0, MAX_LISTINGS);

  globalThis.__ONMYOJI_SHARD_STORE = trimmed;
  try {
    fs.writeFileSync(TMP_FILE, JSON.stringify(trimmed), "utf8");
  } catch {}

  const redis = getRedisConfig();
  if (redis) {
    try {
      await fetch(`${redis.url}/set/${encodeURIComponent(REDIS_KEY)}`, {
        method: "POST",
        headers: {
          Authorization: `Bearer ${redis.token}`,
          "Content-Type": "application/json",
        },
        body: JSON.stringify(trimmed),
      });
    } catch (err) {
      console.error("[shards] Redis SET error:", err);
    }
  }
  return trimmed;
}

function sanitizePublic(item) {
  const { editTokenHash, ...pub } = item;
  return pub;
}

function cleanStr(v, maxLen = 120) {
  return String(v ?? "").trim().slice(0, maxLen);
}

function sanitizeIncomingPost(raw, tokenHash, existingId = "") {
  const wantHeroId = Number(raw.wantHeroId) || 0;
  if (wantHeroId <= 0) return null;
  const maxCount = Math.min(80, Math.max(1, Number(raw.maxCount) || 50));
  const curCount = Math.min(maxCount, Math.max(0, Number(raw.curCount) || 0));
  const bowlOpened = Boolean(raw.bowlOpened);

  const rawOffers = Array.isArray(raw.haveShards) ? raw.haveShards : [];
  const haveShards = [];
  const seen = new Set();
  for (const o of rawOffers) {
    const hid = Number(o && o.heroid) || 0;
    const cnt = Math.min(999, Math.max(1, Number(o && o.count) || 1));
    if (hid > 0 && !seen.has(hid) && haveShards.length < 24) {
      seen.add(hid);
      haveShards.push({ heroid: hid, count: cnt });
    }
  }

  const allowedServers = ["global", "asia", "cn", "jp", "twhk"];
  const server = allowedServers.includes(raw.server) ? raw.server : "global";

  const allowedGuilds = ["can_move", "stay_here", "flexible", "friend_3"];
  const guildRule = allowedGuilds.includes(raw.guildRule) ? raw.guildRule : "flexible";

  const allowedRatios = ["1:1", "1:2", "2:1", "flex"];
  const ratio = allowedRatios.includes(raw.ratio) ? raw.ratio : "1:1";

  const ign = cleanStr(raw.ign, 60);
  if (!ign) return null;

  const now = Date.now();
  return {
    id: existingId || cleanStr(raw.id, 40) || `sh_${now.toString(36)}_${crypto.randomBytes(3).toString("hex")}`,
    wantHeroId,
    curCount,
    maxCount,
    bowlOpened,
    haveShards,
    server,
    guildRule,
    ratio,
    ign,
    guildName: cleanStr(raw.guildName, 60),
    contactUrl: cleanStr(raw.contactUrl, 180),
    note: cleanStr(raw.note, 180),
    createdAt: Number(raw.createdAt) > 1700000000000 ? Number(raw.createdAt) : now,
    updatedAt: now,
    editTokenHash: tokenHash,
  };
}

function jsonResponse(payload, status = 200) {
  return new Response(JSON.stringify(payload), {
    status,
    headers: {
      "Content-Type": "application/json; charset=utf-8",
      "Cache-Control": "no-store",
    },
  });
}

export async function GET() {
  const list = await loadListings();
  return jsonResponse({ ok: true, listings: list.map(sanitizePublic) });
}

export async function POST(request) {
  try {
    const body = await request.json();
    const action = String(body?.action || "create");
    let list = await loadListings();

    if (action === "create") {
      const editToken = cleanStr(body.editToken, 80);
      if (editToken.length < 8) {
        return jsonResponse({ ok: false, error: "Invalid token" }, 400);
      }
      const tokenHash = sha256Hex(editToken);
      const item = sanitizeIncomingPost(body.post || {}, tokenHash);
      if (!item) {
        return jsonResponse({ ok: false, error: "Invalid listing payload" }, 400);
      }
      const idx = list.findIndex((x) => x.id === item.id);
      if (idx >= 0) {
        if (list[idx].editTokenHash !== tokenHash) {
          item.id = `sh_${Date.now().toString(36)}_${crypto.randomBytes(3).toString("hex")}`;
          list.unshift(item);
        } else {
          item.createdAt = list[idx].createdAt;
          list[idx] = item;
        }
      } else {
        list.unshift(item);
      }
      list = await saveListings(list);
      return jsonResponse({ ok: true, item: sanitizePublic(item), listings: list.map(sanitizePublic) });
    }

    if (action === "progress") {
      const id = cleanStr(body.id, 40);
      const tokenHash = sha256Hex(cleanStr(body.editToken, 80));
      const idx = list.findIndex((x) => x.id === id);
      if (idx < 0 || list[idx].editTokenHash !== tokenHash) {
        return jsonResponse({ ok: false, error: "Not authorized or not found" }, 403);
      }
      const delta = Number(body.delta) || 0;
      list[idx].curCount = Math.min(list[idx].maxCount, Math.max(0, (Number(list[idx].curCount) || 0) + delta));
      if (list[idx].curCount > 0) list[idx].bowlOpened = true;
      list[idx].updatedAt = Date.now();
      list = await saveListings(list);
      return jsonResponse({ ok: true, item: sanitizePublic(list[idx]), listings: list.map(sanitizePublic) });
    }

    if (action === "delete") {
      const id = cleanStr(body.id, 40);
      const tokenHash = sha256Hex(cleanStr(body.editToken, 80));
      const idx = list.findIndex((x) => x.id === id);
      if (idx < 0 || list[idx].editTokenHash !== tokenHash) {
        return jsonResponse({ ok: false, error: "Not authorized or not found" }, 403);
      }
      list.splice(idx, 1);
      list = await saveListings(list);
      return jsonResponse({ ok: true, listings: list.map(sanitizePublic) });
    }

    if (action === "sync_own") {
      const items = Array.isArray(body.items) ? body.items.slice(0, 10) : [];
      let changed = false;
      for (const rawEntry of items) {
        const tok = cleanStr(rawEntry?.editToken, 80);
        if (tok.length < 8) continue;
        const th = sha256Hex(tok);
        const existingIdx = list.findIndex((x) => x.id === rawEntry.id);
        if (existingIdx < 0) {
          const restored = sanitizeIncomingPost(rawEntry, th, cleanStr(rawEntry.id, 40));
          if (restored) {
            list.push(restored);
            changed = true;
          }
        }
      }
      if (changed) {
        list = await saveListings(list);
      }
      return jsonResponse({ ok: true, listings: list.map(sanitizePublic) });
    }

    return jsonResponse({ ok: false, error: "Unknown action" }, 400);
  } catch (err) {
    return jsonResponse({ ok: false, error: String(err) }, 500);
  }
}
