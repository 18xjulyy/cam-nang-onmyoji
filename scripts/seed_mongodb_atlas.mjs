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
