// MongoDB Atlas API — 12 Weekly Secret Zone Speedrun & Blitz Dungeons (`secret_zones`)

import fs from "node:fs";
import path from "node:path";
import { fileURLToPath } from "node:url";
import { getMongoDb, isMongoConfigured, jsonRes } from "../_lib/mongodb.js";

const __dirname = path.dirname(fileURLToPath(import.meta.url));
const STATIC_JSON_PATH = path.resolve(__dirname, "..", "..", "public", "data", "secret_zones_i18n.json");

function mapSecretZoneDoc(doc) {
  return {
    key: doc._id || doc.key,
    order: Number(doc.order) || 0,
    kind: doc.kind || "speedrun",
    boss_cn: doc.boss_cn || "",
    boss_heroid: Number(doc.boss_heroid) || 0,
    boss_avatar: doc.boss_avatar || "",
    est_time: doc.est_time || { vi: "", en: "", zh: "" },
    short_name: doc.short_name || { vi: "", en: "", zh: "" },
    title: doc.title || { vi: "", en: "", zh: "" },
    desc: doc.desc || { vi: "", en: "", zh: "" },
    gimmick_tag: doc.gimmick_tag || { vi: "", en: "", zh: "" },
    search_aliases: doc.search_aliases || "",
    rules: Array.isArray(doc.rules) ? doc.rules : [],
    modes: Array.isArray(doc.modes) ? doc.modes : [],
    updatedAt: doc.updatedAt || "",
  };
}

function readStaticFallback(key, kind) {
  if (!fs.existsSync(STATIC_JSON_PATH)) return null;
  const parsed = JSON.parse(fs.readFileSync(STATIC_JSON_PATH, "utf8"));
  const list = Array.isArray(parsed.zones) ? parsed.zones.map(mapSecretZoneDoc) : [];
  if (key) {
    return list.find((z) => z.key === key) || null;
  }
  if (kind && kind !== "all") {
    return list.filter((z) => z.kind === kind);
  }
  return list;
}

export async function GET(request) {
  const url = new URL(request.url);
  const key = (url.searchParams.get("key") || "").trim();
  const kind = (url.searchParams.get("kind") || "").trim();

  if (!isMongoConfigured()) {
    try {
      const fb = readStaticFallback(key, kind);
      if (key) {
        if (!fb) return jsonRes({ ok: false, error: "NOT_FOUND" }, 404);
        return jsonRes({ ok: true, source: "static_bundle", item: fb }, 200, "public, s-maxage=300, stale-while-revalidate=86400");
      }
      if (Array.isArray(fb)) {
        return jsonRes({ ok: true, source: "static_bundle", count: fb.length, items: fb }, 200, "public, s-maxage=300, stale-while-revalidate=86400");
      }
    } catch {}
    return jsonRes({ ok: false, configured: false, error: "MONGODB_URI_NOT_CONFIGURED" }, 503);
  }

  try {
    const db = await getMongoDb();
    const col = db.collection("secret_zones");

    if (key) {
      const doc = await col.findOne({ _id: key });
      if (!doc) return jsonRes({ ok: false, error: "NOT_FOUND" }, 404);
      return jsonRes({ ok: true, source: "mongodb_atlas", item: mapSecretZoneDoc(doc) }, 200, "public, s-maxage=300, stale-while-revalidate=86400");
    }

    const filter = {};
    if (kind && kind !== "all") filter.kind = kind;

    const docs = await col.find(filter).sort({ order: 1 }).limit(30).toArray();
    return jsonRes(
      { ok: true, source: "mongodb_atlas", count: docs.length, items: docs.map(mapSecretZoneDoc) },
      200,
      "public, s-maxage=300, stale-while-revalidate=86400"
    );
  } catch (err) {
    return jsonRes({ ok: false, error: String(err?.message || err) }, 500);
  }
}
