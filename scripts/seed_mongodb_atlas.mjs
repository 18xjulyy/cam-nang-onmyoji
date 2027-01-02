// Idempotent Seed & Migration Script for MongoDB Atlas (db: cam_nang_onmyoji)
// Populates: cg_stories (69 CG cinematics + 3-lang synopses/dialogues/subtitles),
//            users, shard_vaults, shard_listings, shard_trade_requests.

import fs from "node:fs";
import path from "node:path";
import { fileURLToPath } from "node:url";
import { MongoClient } from "mongodb";

const __dirname = path.dirname(fileURLToPath(import.meta.url));
const ROOT = path.resolve(__dirname, "..");

function loadDotEnvLocal() {
  const envPath = path.join(ROOT, ".env.local");
  if (!fs.existsSync(envPath)) return;
  for (const line of fs.readFileSync(envPath, "utf8").split(/\r?\n/)) {
    const trimmed = line.trim();
    if (!trimmed || trimmed.startsWith("#")) continue;
    const eq = trimmed.indexOf("=");
    if (eq > 0) {
      const k = trimmed.slice(0, eq).trim();
      const v = trimmed.slice(eq + 1).trim();
      if (!process.env[k]) process.env[k] = v;
    }
  }
}

loadDotEnvLocal();

const uri = process.env.MONGODB_URI;
const dbName = process.env.MONGODB_DB || "cam_nang_onmyoji";
if (!uri) {
  console.error("Missing MONGODB_URI in environment or .env.local");
  process.exit(1);
}

const client = new MongoClient(uri, {
  maxPoolSize: 5,
  minPoolSize: 0,
  maxIdleTimeMS: 20000,
  connectTimeoutMS: 10000,
  socketTimeoutMS: 30000,
});

async function main() {
  await client.connect();
  const db = client.db(dbName);

  // 1. Seed all 69 CG Cinematics & Story Transcripts into `cg_stories`
  const hubPath = path.join(ROOT, "public", "data", "hub_i18n.json");
  const hub = JSON.parse(fs.readFileSync(hubPath, "utf8"));
  const cgVideos = Array.isArray(hub.cg_videos) ? hub.cg_videos : [];
  const nowIso = new Date().toISOString();

  if (cgVideos.length) {
    const cgOps = cgVideos.map((cg, idx) => {
      const doc = {
        _id: String(cg.id),
        id: String(cg.id),
        order: idx + 1,
        category: cg.category || "shikigami",
        category_label: cg.category_label || { vi: "CG Thức Thần", en: "Shikigami CG", zh: "式神CG" },
        date: cg.date || "",
        title: cg.title || { vi: "", en: "", zh: "" },
        synopsis: cg.synopsis || { vi: "", en: "", zh: "" },
        dialogue: cg.dialogue || { vi: [], en: [], zh: [] },
        subtitles: Array.isArray(cg.subtitles) ? cg.subtitles : [],
        subtitle_count: Array.isArray(cg.subtitles) ? cg.subtitles.length : 0,
        media: {
          youtube_id: cg.youtube_id || "",
          youtube_url: cg.youtube_url || "",
          drive_id: cg.drive_id || "",
          drive_preview_url: cg.drive_preview_url || "",
          drive_view_url: cg.drive_view_url || "",
          mp4_url: cg.mp4_url || "",
          cover_url: cg.cover_url || "",
          remote_cover: cg.remote_cover || "",
        },
        featured_heroes: Array.isArray(cg.featured_heroes) ? cg.featured_heroes : [],
        updatedAt: nowIso,
      };
      return {
        updateOne: {
          filter: { _id: doc._id },
          update: {
            $set: doc,
            $setOnInsert: { viewsCount: 0, likesCount: 0, createdAt: nowIso },
          },
          upsert: true,
        },
      };
    });
    const cgRes = await db.collection("cg_stories").bulkWrite(cgOps);
    console.log(`[cg_stories] synced ${cgVideos.length} CG documents (upserted: ${cgRes.upsertedCount}, modified: ${cgRes.modifiedCount})`);
  }

  // 1B. Seed all 12 Weekly Secret Zone Speedrun & Blitz Dungeons into `secret_zones`
  const szPath = path.join(ROOT, "public", "data", "secret_zones_i18n.json");
  if (fs.existsSync(szPath)) {
    const szPayload = JSON.parse(fs.readFileSync(szPath, "utf8"));
    const zones = Array.isArray(szPayload.zones) ? szPayload.zones : [];
    if (zones.length) {
      await db.collection("secret_zones").createIndex({ kind: 1, order: 1 });
      await db.collection("secret_zones").createIndex({ boss_heroid: 1 });
      const szOps = zones.map((z, idx) => {
        const doc = {
          _id: String(z.key),
          key: String(z.key),
          order: Number(z.order) || idx + 1,
          kind: z.kind || "speedrun",
          boss_cn: z.boss_cn || "",
          boss_heroid: Number(z.boss_heroid) || 0,
          boss_avatar: z.boss_avatar || "",
          est_time: z.est_time || { vi: "", en: "", zh: "" },
          short_name: z.short_name || { vi: "", en: "", zh: "" },
          title: z.title || { vi: "", en: "", zh: "" },
          desc: z.desc || { vi: "", en: "", zh: "" },
          gimmick_tag: z.gimmick_tag || { vi: "", en: "", zh: "" },
          search_aliases: z.search_aliases || "",
          rules: Array.isArray(z.rules) ? z.rules : [],
          modes: Array.isArray(z.modes) ? z.modes : [],
          stage_count: (z.modes || []).reduce((acc, m) => acc + ((m.stages && m.stages.length) || 0), 0),
          updatedAt: nowIso,
        };
        return {
          updateOne: {
            filter: { _id: doc._id },
            update: {
              $set: doc,
              $setOnInsert: { createdAt: nowIso },
            },
            upsert: true,
          },
        };
      });
      const szRes = await db.collection("secret_zones").bulkWrite(szOps);
      console.log(`[secret_zones] synced ${zones.length} Secret Zone dungeons (upserted: ${szRes.upsertedCount}, modified: ${szRes.modifiedCount})`);
    }
  }

  // 1C. Seed all 5 Global Rift Boss / Rift Shadows Realms into `rift_bosses`
  const rbPath = path.join(ROOT, "public", "data", "rift_bosses_i18n.json");
  if (fs.existsSync(rbPath)) {
    const rbPayload = JSON.parse(fs.readFileSync(rbPath, "utf8"));
    const regions = Array.isArray(rbPayload.regions) ? rbPayload.regions : [];
    if (regions.length) {
      await db.collection("rift_bosses").createIndex({ kind: 1, order: 1 });
      await db.collection("rift_bosses").createIndex({ boss_heroid: 1 });
      const rbOps = regions.map((r, idx) => {
        const doc = {
          _id: String(r.key),
          key: String(r.key),
          order: Number(r.order) || idx + 1,
          kind: r.kind || "realm",
          totem_owner: r.totem_owner || { vi: "", en: "", zh: "" },
          boss_cn: r.boss_cn || "",
          boss_heroid: Number(r.boss_heroid) || 0,
          boss_avatar: r.boss_avatar || "",
          est_time: r.est_time || { vi: "", en: "", zh: "" },
          short_name: r.short_name || { vi: "", en: "", zh: "" },
          title: r.title || { vi: "", en: "", zh: "" },
          desc: r.desc || { vi: "", en: "", zh: "" },
          gimmick_tag: r.gimmick_tag || { vi: "", en: "", zh: "" },
          search_aliases: r.search_aliases || "",
          rules: Array.isArray(r.rules) ? r.rules : [],
          modes: Array.isArray(r.modes) ? r.modes : [],
          stage_count: (r.modes || []).reduce((acc, m) => acc + ((m.stages && m.stages.length) || 0), 0),
          updatedAt: nowIso,
        };
        return {
          updateOne: {
            filter: { _id: doc._id },
            update: {
              $set: doc,
              $setOnInsert: { createdAt: nowIso },
            },
            upsert: true,
          },
        };
      });
      const rbRes = await db.collection("rift_bosses").bulkWrite(rbOps);
      console.log(`[rift_bosses] synced ${regions.length} Rift Boss realms (upserted: ${rbRes.upsertedCount}, modified: ${rbRes.modifiedCount})`);
    }
  }

  // 1D. Seed all 5 Global Guild Kirin / Hunt Guides into `guild_kirin`
  const gkPath = path.join(ROOT, "public", "data", "guild_kirin_i18n.json");
  if (fs.existsSync(gkPath)) {
    const gkPayload = JSON.parse(fs.readFileSync(gkPath, "utf8"));
    const kirinRegions = Array.isArray(gkPayload.regions) ? gkPayload.regions : [];
    if (kirinRegions.length) {
      await db.collection("guild_kirin").createIndex({ kind: 1, order: 1 });
      await db.collection("guild_kirin").createIndex({ day_index: 1 });
      const gkOps = kirinRegions.map((r, idx) => {
        const doc = {
          _id: String(r.key),
          key: String(r.key),
          order: Number(r.order) || idx + 1,
          kind: r.kind || "elemental",
          day_index: typeof r.day_index === "number" ? r.day_index : -1,
          boss_cn: r.boss_cn || "",
          boss_heroid: Number(r.boss_heroid) || 0,
          boss_avatar: r.boss_avatar || "",
          est_time: r.est_time || { vi: "", en: "", zh: "" },
          short_name: r.short_name || { vi: "", en: "", zh: "" },
          title: r.title || { vi: "", en: "", zh: "" },
          desc: r.desc || { vi: "", en: "", zh: "" },
          gimmick_tag: r.gimmick_tag || { vi: "", en: "", zh: "" },
          search_aliases: r.search_aliases || "",
          rules: Array.isArray(r.rules) ? r.rules : [],
          modes: Array.isArray(r.modes) ? r.modes : [],
          stage_count: (r.modes || []).reduce((acc, m) => acc + ((m.stages && m.stages.length) || 0), 0),
          updatedAt: nowIso,
        };
        return {
          updateOne: {
            filter: { _id: doc._id },
            update: {
              $set: doc,
              $setOnInsert: { createdAt: nowIso },
            },
            upsert: true,
          },
        };
      });
      const validKirinIds = kirinRegions.map((r) => String(r.key));
      await db.collection("guild_kirin").deleteMany({ _id: { $nin: validKirinIds } });
      const gkRes = await db.collection("guild_kirin").bulkWrite(gkOps);
      console.log(`[guild_kirin] synced ${kirinRegions.length} Guild Kirin guides (upserted: ${gkRes.upsertedCount}, modified: ${gkRes.modifiedCount})`);
    }
  }

  // 1E. Seed all 4 Global Saturday Boss Defense Guides into `boss_defense`
  const bdPath = path.join(ROOT, "public", "data", "boss_defense_i18n.json");
  if (fs.existsSync(bdPath)) {
    const bdPayload = JSON.parse(fs.readFileSync(bdPath, "utf8"));
    const bdRegions = Array.isArray(bdPayload.regions) ? bdPayload.regions : [];
    if (bdRegions.length) {
      await db.collection("boss_defense").createIndex({ kind: 1, order: 1 });
      const bdOps = bdRegions.map((r, idx) => {
        const doc = {
          _id: String(r.key),
          key: String(r.key),
          order: Number(r.order) || idx + 1,
          kind: r.kind || "boss",
          boss_cn: r.boss_cn || "",
          boss_heroid: Number(r.boss_heroid) || 0,
          boss_avatar: r.boss_avatar || "",
          est_time: r.est_time || { vi: "", en: "", zh: "" },
          short_name: r.short_name || { vi: "", en: "", zh: "" },
          title: r.title || { vi: "", en: "", zh: "" },
          desc: r.desc || { vi: "", en: "", zh: "" },
          gimmick_tag: r.gimmick_tag || { vi: "", en: "", zh: "" },
          search_aliases: r.search_aliases || "",
          rules: Array.isArray(r.rules) ? r.rules : [],
          modes: Array.isArray(r.modes) ? r.modes : [],
          stage_count: (r.modes || []).reduce((acc, m) => acc + ((m.stages && m.stages.length) || 0), 0),
          updatedAt: nowIso,
        };
        return {
          updateOne: {
            filter: { _id: doc._id },
            update: {
              $set: doc,
              $setOnInsert: { createdAt: nowIso },
            },
            upsert: true,
          },
        };
      });
      const bdRes = await db.collection("boss_defense").bulkWrite(bdOps);
      console.log(`[boss_defense] synced ${bdRegions.length} Boss Defense guides (upserted: ${bdRes.upsertedCount}, modified: ${bdRes.modifiedCount})`);
    }
  }

  // Drop obsolete non-Global `guild_raids` collection if present
  try {
    await db.collection("guild_raids").drop();
    console.log("[guild_raids] dropped obsolete non-Global collection");
  } catch {}

  // 2. Migrate initial Users, Shard Vaults, Listings, and Trade Requests if provided via seed snapshot
  const seedSnapPath = path.join(ROOT, "scripts", ".initial_migration_snapshot.json");
  if (fs.existsSync(seedSnapPath)) {
    const snap = JSON.parse(fs.readFileSync(seedSnapPath, "utf8"));

    if (Array.isArray(snap.users) && snap.users.length) {
      const uOps = snap.users.map((u) => ({
        updateOne: {
          filter: { _id: u._id },
          update: { $set: u },
          upsert: true,
        },
      }));
      await db.collection("users").bulkWrite(uOps);
      console.log(`[users] synced ${snap.users.length} user profiles`);
    }

    if (Array.isArray(snap.vaults) && snap.vaults.length) {
      const vOps = snap.vaults.map((v) => ({
        updateOne: {
          filter: { _id: v._id },
          update: { $set: v },
          upsert: true,
        },
      }));
      await db.collection("shard_vaults").bulkWrite(vOps);
      console.log(`[shard_vaults] synced ${snap.vaults.length} personal vaults`);
    }

    if (Array.isArray(snap.listings) && snap.listings.length) {
      const lOps = snap.listings.map((l) => ({
        updateOne: {
          filter: { _id: l._id },
          update: { $set: l },
          upsert: true,
        },
      }));
      await db.collection("shard_listings").bulkWrite(lOps);
      console.log(`[shard_listings] synced ${snap.listings.length} wish listings`);
    }

    if (Array.isArray(snap.requests) && snap.requests.length) {
      const rOps = snap.requests.map((r) => ({
        updateOne: {
          filter: { _id: r._id },
          update: { $set: r },
          upsert: true,
        },
      }));
      await db.collection("shard_trade_requests").bulkWrite(rOps);
      console.log(`[shard_trade_requests] synced ${snap.requests.length} trade requests`);
    }
  }

  const counts = {
    users: await db.collection("users").countDocuments(),
    cg_stories: await db.collection("cg_stories").countDocuments(),
    secret_zones: await db.collection("secret_zones").countDocuments(),
    rift_bosses: await db.collection("rift_bosses").countDocuments(),
    guild_kirin: await db.collection("guild_kirin").countDocuments(),
    boss_defense: await db.collection("boss_defense").countDocuments(),
    shard_vaults: await db.collection("shard_vaults").countDocuments(),
    shard_listings: await db.collection("shard_listings").countDocuments(),
    shard_trade_requests: await db.collection("shard_trade_requests").countDocuments(),
  };
  console.log("MongoDB Atlas final collection counts:", JSON.stringify(counts));
}

main()
  .catch((err) => {
    console.error("Seed error:", err);
    process.exit(1);
  })
  .finally(() => client.close());
