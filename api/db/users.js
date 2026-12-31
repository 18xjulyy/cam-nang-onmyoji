// MongoDB Atlas API — User Profiles, Preferences & Personal CG Library (`users` collection)

import { getMongoDb, isMongoConfigured, verifySupabaseUser, jsonRes } from "../_lib/mongodb.js";

function sanitizePublicProfile(doc) {
  if (!doc) return null;
  return {
    userId: doc._id,
    displayName: doc.displayName || "Onmyoji",
    authProvider: doc.authProvider || "oauth",
    role: doc.role || "user",
    gameProfile: doc.gameProfile || {
      ign: "",
      guildName: "",
      server: "global",
      guildRule: "flexible",
      ratio: "1:1",
      contactUrl: "",
    },
    preferences: doc.preferences || { lang: "vi", theme: "dark", pushEnabled: false },
    cgLibrary: {
      favoriteCgIds: Array.isArray(doc.cgLibrary?.favoriteCgIds) ? doc.cgLibrary.favoriteCgIds : [],
      watchHistory: Array.isArray(doc.cgLibrary?.watchHistory) ? doc.cgLibrary.watchHistory : [],
    },
    createdAt: doc.createdAt || "",
    lastLoginAt: doc.lastLoginAt || "",
    updatedAt: doc.updatedAt || "",
  };
}

export async function GET(request) {
  if (!isMongoConfigured()) {
    return jsonRes({ ok: false, configured: false, error: "MONGODB_URI_NOT_CONFIGURED" }, 503);
  }
  const authUser = await verifySupabaseUser(request);
  if (!authUser) return jsonRes({ ok: false, error: "UNAUTHORIZED" }, 401);

  try {
    const db = await getMongoDb();
    const usersCol = db.collection("users");
    const nowIso = new Date().toISOString();

    const doc = await usersCol.findOneAndUpdate(
      { _id: authUser.id },
      {
        $set: {
          userId: authUser.id,
          displayName: authUser.displayName,
          authProvider: authUser.authProvider,
          lastLoginAt: nowIso,
        },
        $setOnInsert: {
          email: authUser.email,
          role: "user",
          gameProfile: {
            ign: "",
            guildName: "",
            server: "global",
            guildRule: "flexible",
            ratio: "1:1",
            contactUrl: "",
          },
          preferences: { lang: "vi", theme: "dark", pushEnabled: false },
          cgLibrary: { favoriteCgIds: [], watchHistory: [] },
          createdAt: nowIso,
          updatedAt: nowIso,
        },
      },
      { upsert: true, returnDocument: "after" }
    );

    return jsonRes({ ok: true, user: sanitizePublicProfile(doc) });
  } catch (err) {
    return jsonRes({ ok: false, error: String(err?.message || err) }, 500);
  }
}

export async function POST(request) {
  if (!isMongoConfigured()) {
    return jsonRes({ ok: false, configured: false, error: "MONGODB_URI_NOT_CONFIGURED" }, 503);
  }
  const authUser = await verifySupabaseUser(request);
  if (!authUser) return jsonRes({ ok: false, error: "UNAUTHORIZED" }, 401);

  try {
    const body = await request.json();
    const db = await getMongoDb();
    const usersCol = db.collection("users");
    const nowIso = new Date().toISOString();

    const setFields = {
      userId: authUser.id,
      displayName: authUser.displayName,
      authProvider: authUser.authProvider,
      lastLoginAt: nowIso,
      updatedAt: nowIso,
    };

    if (body.gameProfile && typeof body.gameProfile === "object") {
      const gp = body.gameProfile;
      setFields.gameProfile = {
        ign: String(gp.ign || "").trim().slice(0, 60),
        guildName: String(gp.guildName || "").trim().slice(0, 60),
        server: ["global", "asia", "cn", "jp", "twhk"].includes(gp.server) ? gp.server : "global",
        guildRule: ["can_move", "stay_here", "flexible", "friend_3"].includes(gp.guildRule) ? gp.guildRule : "flexible",
        ratio: ["1:1", "1:2", "2:1", "flex"].includes(gp.ratio) ? gp.ratio : "1:1",
        contactUrl: String(gp.contactUrl || "").trim().slice(0, 200),
      };
    }

    if (body.preferences && typeof body.preferences === "object") {
      const pf = body.preferences;
      if (["vi", "en", "zh"].includes(pf.lang)) setFields["preferences.lang"] = pf.lang;
      if (["dark", "light"].includes(pf.theme)) setFields["preferences.theme"] = pf.theme;
      if (typeof pf.pushEnabled === "boolean") setFields["preferences.pushEnabled"] = pf.pushEnabled;
    }

    const doc = await usersCol.findOneAndUpdate(
      { _id: authUser.id },
      {
        $set: setFields,
        $setOnInsert: {
          email: authUser.email,
          role: "user",
          cgLibrary: { favoriteCgIds: [], watchHistory: [] },
          createdAt: nowIso,
        },
      },
      { upsert: true, returnDocument: "after" }
    );

    return jsonRes({ ok: true, user: sanitizePublicProfile(doc) });
  } catch (err) {
    return jsonRes({ ok: false, error: String(err?.message || err) }, 500);
  }
}
