// MongoDB Atlas API — Story CG Cinematics & Multi-Language Transcripts (`cg_stories` + `users.cgLibrary`)

import fs from "node:fs";
import path from "node:path";
import { getMongoDb, isMongoConfigured, verifySupabaseUser, jsonRes } from "../_lib/mongodb.js";

let _staticYtLinksCache = null;
function getStaticYtLinks() {
  if (_staticYtLinksCache) return _staticYtLinksCache;
  try {
    const fp = path.join(process.cwd(), "data", "cg_youtube_links.json");
    if (fs.existsSync(fp)) {
      _staticYtLinksCache = JSON.parse(fs.readFileSync(fp, "utf8")) || {};
      return _staticYtLinksCache;
    }
  } catch {}
  return {};
}

function mapCgDocToFrontend(doc) {
  const id = doc._id || doc.id;
  const media = doc.media || {};
  const fallbackYt = getStaticYtLinks()[id] || {};
  const ytId = media.youtube_id || doc.youtube_id || fallbackYt.youtube_id || "";
  const ytUrl = media.youtube_url || doc.youtube_url || fallbackYt.youtube_url || (ytId ? `https://www.youtube.com/watch?v=${ytId}` : "");
  const driveId = media.drive_id || doc.drive_id || "";
  const drivePreviewUrl =
    media.drive_preview_url || doc.drive_preview_url || (driveId ? `https://drive.google.com/file/d/${driveId}/preview` : "");
  const driveViewUrl =
    media.drive_view_url || doc.drive_view_url || (driveId ? `https://drive.google.com/file/d/${driveId}/view?usp=sharing` : "");
  return {
    id,
    order: Number(doc.order) || 0,
    category: doc.category || "shikigami",
    category_label: doc.category_label || { vi: "CG Thức Thần", en: "Shikigami CG", zh: "式神CG" },
    date: doc.date || "",
    title: doc.title || { vi: "", en: "", zh: "" },
    synopsis: doc.synopsis || { vi: "", en: "", zh: "" },
    dialogue: doc.dialogue || { vi: [], en: [], zh: [] },
    subtitles: Array.isArray(doc.subtitles) ? doc.subtitles : [],
    featured_heroes: Array.isArray(doc.featured_heroes) ? doc.featured_heroes : [],
    youtube_id: ytId,
    youtube_url: ytUrl,
    drive_id: driveId,
    drive_preview_url: drivePreviewUrl,
    drive_view_url: driveViewUrl,
    mp4_url: media.mp4_url || doc.mp4_url || "",
    cover_url: media.cover_url || doc.cover_url || "",
    remote_cover: media.remote_cover || doc.remote_cover || "",
    viewsCount: Number(doc.viewsCount) || 0,
    likesCount: Number(doc.likesCount) || 0,
    updatedAt: doc.updatedAt || "",
  };
}

export async function GET(request) {
  if (!isMongoConfigured()) {
    return jsonRes({ ok: false, configured: false, error: "MONGODB_URI_NOT_CONFIGURED" }, 503);
  }
  try {
    const url = new URL(request.url);
    const cgId = (url.searchParams.get("id") || "").trim();
    const category = (url.searchParams.get("category") || "").trim();
    const heroid = Number(url.searchParams.get("heroid") || 0);

    const db = await getMongoDb();
    const col = db.collection("cg_stories");

    if (cgId) {
      const doc = await col.findOne({ _id: cgId });
      if (!doc) return jsonRes({ ok: false, error: "NOT_FOUND" }, 404);
      return jsonRes({ ok: true, item: mapCgDocToFrontend(doc) }, 200, "public, s-maxage=120, stale-while-revalidate=3600");
    }

    const filter = {};
    if (category && category !== "all") filter.category = category;
    if (heroid > 0) filter["featured_heroes.heroid"] = heroid;

    const docs = await col.find(filter).sort({ order: 1 }).limit(100).toArray();
    return jsonRes(
      { ok: true, count: docs.length, items: docs.map(mapCgDocToFrontend) },
      200,
      "public, s-maxage=120, stale-while-revalidate=3600"
    );
  } catch (err) {
    return jsonRes({ ok: false, error: String(err?.message || err) }, 500);
  }
}

export async function POST(request) {
  if (!isMongoConfigured()) {
    return jsonRes({ ok: false, configured: false, error: "MONGODB_URI_NOT_CONFIGURED" }, 503);
  }
  try {
    const body = await request.json();
    const action = String(body?.action || "");
    const cgId = String(body?.cgId || "").trim().slice(0, 32);
    if (!cgId) return jsonRes({ ok: false, error: "MISSING_CG_ID" }, 400);

    const db = await getMongoDb();
    const cgCol = db.collection("cg_stories");

    // Public lightweight view counter
    if (action === "view") {
      const updated = await cgCol.findOneAndUpdate(
        { _id: cgId },
        { $inc: { viewsCount: 1 } },
        { returnDocument: "after", projection: { viewsCount: 1, likesCount: 1 } }
      );
      return jsonRes({
        ok: true,
        viewsCount: Number(updated?.viewsCount) || 0,
        likesCount: Number(updated?.likesCount) || 0,
      });
    }

    // Authenticated user actions: toggle favorite CG or save watch timestamp
    const authUser = await verifySupabaseUser(request);
    if (!authUser) return jsonRes({ ok: false, error: "UNAUTHORIZED" }, 401);

    const usersCol = db.collection("users");
    const nowIso = new Date().toISOString();

    if (action === "toggle_favorite") {
      const existing = await usersCol.findOne({ _id: authUser.id }, { projection: { "cgLibrary.favoriteCgIds": 1 } });
      const curFavs = Array.isArray(existing?.cgLibrary?.favoriteCgIds) ? existing.cgLibrary.favoriteCgIds : [];
      const isFav = curFavs.includes(cgId);
      const nextFavs = isFav ? curFavs.filter((id) => id !== cgId) : [...curFavs.filter((id) => id !== cgId), cgId].slice(-69);

      await usersCol.updateOne(
        { _id: authUser.id },
        {
          $set: {
            userId: authUser.id,
            displayName: authUser.displayName,
            authProvider: authUser.authProvider,
            "cgLibrary.favoriteCgIds": nextFavs,
            updatedAt: nowIso,
          },
          $setOnInsert: {
            email: authUser.email,
            role: "user",
            createdAt: nowIso,
          },
        },
        { upsert: true }
      );

      const cgAfter = await cgCol.findOneAndUpdate(
        { _id: cgId },
        { $inc: { likesCount: isFav ? -1 : 1 } },
        { returnDocument: "after", projection: { likesCount: 1, viewsCount: 1 } }
      );
      const safeLikes = Math.max(0, Number(cgAfter?.likesCount) || 0);
      if ((Number(cgAfter?.likesCount) || 0) < 0) {
        await cgCol.updateOne({ _id: cgId }, { $set: { likesCount: 0 } });
      }

      return jsonRes({
        ok: true,
        favorited: !isFav,
        favoriteCgIds: nextFavs,
        likesCount: safeLikes,
      });
    }

    if (action === "save_progress") {
      const sec = Math.max(0, Math.round(Number(body?.lastTimeSec) || 0));
      const existing = await usersCol.findOne({ _id: authUser.id }, { projection: { "cgLibrary.watchHistory": 1 } });
      const prevHist = Array.isArray(existing?.cgLibrary?.watchHistory) ? existing.cgLibrary.watchHistory : [];
      const filtered = prevHist.filter((h) => h && h.cgId !== cgId);
      filtered.unshift({ cgId, lastTimeSec: sec, watchedAt: nowIso });
      const boundedHist = filtered.slice(0, 69);

      await usersCol.updateOne(
        { _id: authUser.id },
        {
          $set: {
            userId: authUser.id,
            "cgLibrary.watchHistory": boundedHist,
            updatedAt: nowIso,
          },
          $setOnInsert: {
            displayName: authUser.displayName,
            email: authUser.email,
            authProvider: authUser.authProvider,
            role: "user",
            createdAt: nowIso,
          },
        },
        { upsert: true }
      );
      return jsonRes({ ok: true, watchHistory: boundedHist });
    }

    if (action === "admin_update") {
      const me = await usersCol.findOne({ _id: authUser.id }, { projection: { role: 1 } });
      if (!me || me.role !== "admin") {
        return jsonRes({ ok: false, error: "FORBIDDEN_ADMIN_ONLY" }, 403);
      }
      const patch = { updatedAt: nowIso };
      if (body.title && typeof body.title === "object") patch.title = body.title;
      if (body.synopsis && typeof body.synopsis === "object") patch.synopsis = body.synopsis;
      if (body.dialogue && typeof body.dialogue === "object") patch.dialogue = body.dialogue;
      if (Array.isArray(body.subtitles)) {
        patch.subtitles = body.subtitles;
        patch.subtitle_count = body.subtitles.length;
      }
      if (typeof body.youtube_id === "string") {
        patch["media.youtube_id"] = body.youtube_id.trim();
        patch["media.youtube_url"] = body.youtube_id.trim()
          ? `https://www.youtube.com/watch?v=${body.youtube_id.trim()}`
          : "";
      }
      await cgCol.updateOne({ _id: cgId }, { $set: patch });
      const after = await cgCol.findOne({ _id: cgId });
      return jsonRes({ ok: true, item: after ? mapCgDocToFrontend(after) : null });
    }

    return jsonRes({ ok: false, error: "UNKNOWN_ACTION" }, 400);
  } catch (err) {
    return jsonRes({ ok: false, error: String(err?.message || err) }, 500);
  }
}
