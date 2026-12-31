// MongoDB Atlas API — Personal Shard Vaults, Community Wish Listings & Atomic 2-Way Trade Settlement
// Collections: `shard_vaults`, `shard_listings`, `shard_trade_requests`, `users`

import crypto from "node:crypto";
import { getMongoClient, getMongoDb, isMongoConfigured, verifySupabaseUser, jsonRes } from "../_lib/mongodb.js";

function normalizeWishes(raw) {
  const out = [];
  if (!Array.isArray(raw)) return out;
  for (const w of raw) {
    const hid = Number(w?.heroid) || 0;
    if (hid <= 0 || out.some((x) => x.heroid === hid) || out.length >= 4) continue;
    const maxCount = Math.min(80, Math.max(1, Number(w?.maxCount) || 50));
    const curCount = Math.min(maxCount, Math.max(0, Number(w?.curCount) || 0));
    out.push({ heroid: hid, curCount, maxCount });
  }
  return out;
}

function normalizeOffers(raw, excludeWishIds = new Set()) {
  const out = [];
  if (!Array.isArray(raw)) return out;
  for (const o of raw) {
    const hid = Number(o?.heroid) || 0;
    const cnt = Math.min(999, Math.max(0, Number(o?.count) || 0));
    if (hid <= 0 || cnt <= 0 || excludeWishIds.has(hid) || out.some((x) => x.heroid === hid) || out.length >= 60) continue;
    out.push({ heroid: hid, count: cnt });
  }
  return out;
}

async function recomputeListingPendingMap(db, listingId, session = undefined) {
  const pendingReqs = await db
    .collection("shard_trade_requests")
    .find({ listingId, status: "pending", offerHeroId: { $gt: 0 } }, { session })
    .toArray();
  const pendingMap = {};
  for (const r of pendingReqs) {
    const k = String(r.offerHeroId);
    if (!pendingMap[k]) pendingMap[k] = { reqs: 0, qty: 0 };
    pendingMap[k].reqs += 1;
    pendingMap[k].qty += Number(r.shardQty) || 0;
  }
  await db.collection("shard_listings").updateOne({ _id: listingId }, { $set: { pendingMap } }, { session });
}

export async function GET(request) {
  if (!isMongoConfigured()) {
    return jsonRes({ ok: false, configured: false, error: "MONGODB_URI_NOT_CONFIGURED" }, 503);
  }
  try {
    const url = new URL(request.url);
    const resource = url.searchParams.get("resource") || "listings";
    const db = await getMongoDb();

    if (resource === "listings") {
      const docs = await db.collection("shard_listings").find({}).sort({ updatedAt: -1 }).limit(200).toArray();
      return jsonRes({ ok: true, listings: docs });
    }

    const authUser = await verifySupabaseUser(request);
    if (!authUser) return jsonRes({ ok: false, error: "UNAUTHORIZED" }, 401);

    if (resource === "vault") {
      const doc = await db.collection("shard_vaults").findOne({ _id: authUser.id });
      return jsonRes({ ok: true, vault: doc || null });
    }

    if (resource === "trades") {
      const docs = await db
        .collection("shard_trade_requests")
        .find({ $or: [{ ownerId: authUser.id }, { requesterId: authUser.id }] })
        .sort({ updatedAt: -1 })
        .limit(100)
        .toArray();
      return jsonRes({ ok: true, requests: docs });
    }

    return jsonRes({ ok: false, error: "UNKNOWN_RESOURCE" }, 400);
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
    const action = String(body?.action || "");
    const db = await getMongoDb();
    const nowIso = new Date().toISOString();

    // 1. Upsert Personal Shard Vault + mirror available stock to user's active listings & user gameProfile
    if (action === "save_vault") {
      const v = body.vault || {};
      const wishes = normalizeWishes(v.wishes);
      const wishIds = new Set(wishes.map((w) => w.heroid));
      const offers = normalizeOffers(v.offers, wishIds);
      const vaultDoc = {
        _id: authUser.id,
        userId: authUser.id,
        ign: String(v.ign || "").trim().slice(0, 60),
        guildName: String(v.guildName || "").trim().slice(0, 60),
        server: ["global", "asia", "cn", "jp", "twhk"].includes(v.server) ? v.server : "global",
        guildRule: ["can_move", "stay_here", "flexible", "friend_3"].includes(v.guildRule) ? v.guildRule : "flexible",
        ratio: ["1:1", "1:2", "2:1", "flex"].includes(v.ratio) ? v.ratio : "1:1",
        contactUrl: String(v.contactUrl || "").trim().slice(0, 200),
        note: String(v.note || "").trim().slice(0, 200),
        wishes,
        offers,
        updatedAt: nowIso,
      };

      await db.collection("shard_vaults").updateOne({ _id: authUser.id }, { $set: vaultDoc }, { upsert: true });
      await db.collection("users").updateOne(
        { _id: authUser.id },
        {
          $set: {
            userId: authUser.id,
            displayName: authUser.displayName,
            authProvider: authUser.authProvider,
            gameProfile: {
              ign: vaultDoc.ign,
              guildName: vaultDoc.guildName,
              server: vaultDoc.server,
              guildRule: vaultDoc.guildRule,
              ratio: vaultDoc.ratio,
              contactUrl: vaultDoc.contactUrl,
            },
            updatedAt: nowIso,
          },
          $setOnInsert: { email: authUser.email, role: "user", createdAt: nowIso },
        },
        { upsert: true }
      );

      // Sync non-wished offers to any active listings owned by this user
      const myListings = await db.collection("shard_listings").find({ userId: authUser.id }).toArray();
      for (const lst of myListings) {
        const lWishIds = new Set((lst.wantWishes || []).map((w) => Number(w.heroid)));
        const resMap = new Map((lst.haveShards || []).map((h) => [Number(h.heroid), Number(h.reserved) || 0]));
        const nextHave = offers
          .filter((o) => !lWishIds.has(o.heroid))
          .map((o) => ({ heroid: o.heroid, count: o.count, reserved: resMap.get(o.heroid) || 0 }));
        await db.collection("shard_listings").updateOne({ _id: lst._id }, { $set: { haveShards: nextHave, updatedAt: nowIso } });
      }

      return jsonRes({ ok: true, vault: vaultDoc });
    }

    // 2. Publish or update a Wish Listing on the Community Board (max 6 per account)
    if (action === "save_listing") {
      const l = body.listing || {};
      const wantWishes = normalizeWishes(l.wantWishes);
      if (!wantWishes.length) return jsonRes({ ok: false, error: "MISSING_WISHES" }, 400);
      const listingId = String(l.id || "").trim() || crypto.randomUUID();
      const existing = await db.collection("shard_listings").findOne({ _id: listingId });
      if (existing && existing.userId !== authUser.id) {
        return jsonRes({ ok: false, error: "FORBIDDEN" }, 403);
      }
      if (!existing) {
        const activeCnt = await db.collection("shard_listings").countDocuments({ userId: authUser.id });
        if (activeCnt >= 6) return jsonRes({ ok: false, error: "MAX_6_LISTINGS" }, 400);
      }

      const myVault = await db.collection("shard_vaults").findOne({ _id: authUser.id });
      const wishIds = new Set(wantWishes.map((w) => w.heroid));
      const resMap = new Map((existing?.haveShards || []).map((h) => [Number(h.heroid), Number(h.reserved) || 0]));
      const haveShards = (myVault?.offers || [])
        .filter((o) => Number(o.heroid) > 0 && Number(o.count) > 0 && !wishIds.has(Number(o.heroid)))
        .map((o) => ({ heroid: Number(o.heroid), count: Number(o.count), reserved: resMap.get(Number(o.heroid)) || 0 }));

      const p0 = wantWishes[0];
      const doc = {
        _id: listingId,
        id: listingId,
        userId: authUser.id,
        authorName: authUser.displayName,
        authProvider: authUser.authProvider,
        ign: String(l.ign || "").trim().slice(0, 60),
        guildName: String(l.guildName || "").trim().slice(0, 60),
        server: ["global", "asia", "cn", "jp", "twhk"].includes(l.server) ? l.server : "global",
        guildRule: ["can_move", "stay_here", "flexible", "friend_3"].includes(l.guildRule) ? l.guildRule : "flexible",
        ratio: ["1:1", "1:2", "2:1", "flex"].includes(l.ratio) ? l.ratio : "1:1",
        contactUrl: String(l.contactUrl || "").trim().slice(0, 200),
        note: String(l.note || "").trim().slice(0, 200),
        wantHeroId: p0.heroid,
        curCount: p0.curCount,
        maxCount: p0.maxCount,
        wantWishes,
        haveShards,
        pendingMap: existing?.pendingMap || {},
        createdAt: existing?.createdAt || nowIso,
        updatedAt: nowIso,
      };
      await db.collection("shard_listings").updateOne({ _id: listingId }, { $set: doc }, { upsert: true });
      return jsonRes({ ok: true, listing: doc });
    }

    if (action === "delete_listing") {
      const listingId = String(body.id || "").trim();
      await db.collection("shard_listings").deleteOne({ _id: listingId, userId: authUser.id });
      await db.collection("shard_trade_requests").deleteMany({ listingId });
      return jsonRes({ ok: true });
    }

    // 3. Create Trade Request (validates requester's MongoDB shard_vaults stock!)
    if (action === "create_trade") {
      const listingId = String(body.listingId || "").trim();
      const wantHeroId = Number(body.wantHeroId) || 0;
      const offerHeroId = Number(body.offerHeroId) || 0;
      let shardQty = Math.min(80, Math.max(1, Number(body.shardQty) || 1));

      const listing = await db.collection("shard_listings").findOne({ _id: listingId });
      if (!listing) return jsonRes({ ok: false, error: "LISTING_NOT_FOUND" }, 404);
      if (listing.userId === authUser.id) return jsonRes({ ok: false, error: "SELF_TRADE" }, 400);
      if (offerHeroId > 0 && wantHeroId === offerHeroId) return jsonRes({ ok: false, error: "SAME_SHIKIGAMI_SWAP" }, 400);

      const targetWish = (listing.wantWishes || []).find((w) => Number(w.heroid) === wantHeroId);
      if (!targetWish) return jsonRes({ ok: false, error: "INVALID_WANTED_SHARD" }, 400);
      const wishRemain = Math.max(0, (Number(targetWish.maxCount) || 50) - (Number(targetWish.curCount) || 0));
      if (wishRemain <= 0) return jsonRes({ ok: false, error: "WISH_ALREADY_FULL" }, 400);
      shardQty = Math.min(shardQty, wishRemain);

      const reqVault = await db.collection("shard_vaults").findOne({ _id: authUser.id });
      const reqOwned = Number((reqVault?.offers || []).find((o) => Number(o.heroid) === wantHeroId)?.count) || 0;
      if (reqOwned < shardQty) {
        return jsonRes({ ok: false, error: `REQUESTER_INSUFFICIENT_SHARD:${reqOwned}` }, 400);
      }

      if (offerHeroId > 0) {
        const ownerVault = await db.collection("shard_vaults").findOne({ _id: listing.userId });
        const ownerAvail = Number((ownerVault?.offers || listing.haveShards || []).find((o) => Number(o.heroid) === offerHeroId)?.count) || 0;
        if (ownerAvail < shardQty) {
          return jsonRes({ ok: false, error: `INSUFFICIENT_SHARDS:${ownerAvail}` }, 400);
        }
      }

      const reqId = String(body.id || "").trim() || crypto.randomUUID();
      const reqDoc = {
        _id: reqId,
        id: reqId,
        listingId,
        ownerId: listing.userId,
        requesterId: authUser.id,
        wantHeroId,
        offerHeroId,
        shardQty,
        requesterIgn: String(body.requesterIgn || authUser.displayName).trim().slice(0, 60),
        requesterContact: String(body.requesterContact || "").trim().slice(0, 200),
        message: String(body.message || "").trim().slice(0, 200),
        status: "pending",
        ownerUnread: true,
        requesterUnread: false,
        requesterVaultSnapshot: (reqVault?.offers || []).slice(0, 24),
        createdAt: nowIso,
        updatedAt: nowIso,
      };
      await db.collection("shard_trade_requests").updateOne({ _id: reqId }, { $set: reqDoc }, { upsert: true });
      await recomputeListingPendingMap(db, listingId);
      return jsonRes({ ok: true, request: reqDoc });
    }

    // 4. Atomic Multi-Document Transaction for Accept / Decline / Restore on MongoDB Atlas Replica Set
    if (action === "respond_trade") {
      const requestId = String(body.requestId || "").trim();
      const decision = String(body.decision || "").trim();
      if (!["accept", "decline", "restore"].includes(decision)) {
        return jsonRes({ ok: false, error: "INVALID_DECISION" }, 400);
      }

      const client = await getMongoClient();
      const session = client.startSession();
      let settledQty = 0;

      try {
        await session.withTransaction(async () => {
          const tr = await db.collection("shard_trade_requests").findOne({ _id: requestId, ownerId: authUser.id }, { session });
          if (!tr) throw new Error("UNAUTHORIZED");

          if (decision === "decline") {
            if (tr.status !== "pending") throw new Error("NOT_PENDING");
            await db.collection("shard_trade_requests").updateOne(
              { _id: requestId },
              { $set: { status: "declined", ownerUnread: false, requesterUnread: true, updatedAt: nowIso } },
              { session }
            );
            await recomputeListingPendingMap(db, tr.listingId, session);
            return;
          }

          const listing = await db.collection("shard_listings").findOne({ _id: tr.listingId, userId: authUser.id }, { session });
          if (!listing) throw new Error("LISTING_NOT_FOUND");

          const reqVault = await db.collection("shard_vaults").findOne({ _id: tr.requesterId }, { session });
          const ownerVault = await db.collection("shard_vaults").findOne({ _id: tr.ownerId }, { session });

          if (decision === "accept") {
            if (tr.status !== "pending") throw new Error("NOT_PENDING");
            const wishEntry = (listing.wantWishes || []).find((w) => Number(w.heroid) === Number(tr.wantHeroId));
            if (!wishEntry) throw new Error("INVALID_WANTED_SHARD");
            const remain = Math.max(0, (Number(wishEntry.maxCount) || 50) - (Number(wishEntry.curCount) || 0));
            if (remain <= 0) throw new Error("WISH_ALREADY_FULL");

            settledQty = Math.min(Number(tr.shardQty) || 1, remain);

            const reqOffer = (reqVault?.offers || []).find((o) => Number(o.heroid) === Number(tr.wantHeroId));
            if (!reqOffer || Number(reqOffer.count) < settledQty) throw new Error("REQUESTER_INSUFFICIENT_SHARD");

            if (tr.offerHeroId > 0) {
              const ownOffer = (ownerVault?.offers || []).find((o) => Number(o.heroid) === Number(tr.offerHeroId));
              if (!ownOffer || Number(ownOffer.count) < settledQty) throw new Error("INSUFFICIENT_SHARDS");
            }

            // Deduct both vaults & advance both wishes
            const nextReqOffers = (reqVault.offers || [])
              .map((o) => (Number(o.heroid) === Number(tr.wantHeroId) ? { ...o, count: Number(o.count) - settledQty } : o))
              .filter((o) => o.count > 0);
            const nextReqWishes = (reqVault.wishes || []).map((w) =>
              Number(w.heroid) === Number(tr.offerHeroId)
                ? { ...w, curCount: Math.min(w.maxCount || 50, (Number(w.curCount) || 0) + settledQty) }
                : w
            );
            await db.collection("shard_vaults").updateOne(
              { _id: tr.requesterId },
              { $set: { offers: nextReqOffers, wishes: nextReqWishes, updatedAt: nowIso } },
              { session }
            );

            if (ownerVault) {
              const nextOwnOffers = (ownerVault.offers || [])
                .map((o) => (Number(o.heroid) === Number(tr.offerHeroId) ? { ...o, count: Number(o.count) - settledQty } : o))
                .filter((o) => o.count > 0);
              const nextOwnWishes = (ownerVault.wishes || []).map((w) =>
                Number(w.heroid) === Number(tr.wantHeroId)
                  ? { ...w, curCount: Math.min(w.maxCount || 50, (Number(w.curCount) || 0) + settledQty) }
                  : w
              );
              await db.collection("shard_vaults").updateOne(
                { _id: tr.ownerId },
                { $set: { offers: nextOwnOffers, wishes: nextOwnWishes, updatedAt: nowIso } },
                { session }
              );
            }

            const nextListingWishes = (listing.wantWishes || []).map((w) =>
              Number(w.heroid) === Number(tr.wantHeroId)
                ? { ...w, curCount: Math.min(w.maxCount || 50, (Number(w.curCount) || 0) + settledQty) }
                : w
            );
            const nextListingHave = (listing.haveShards || []).map((h) =>
              Number(h.heroid) === Number(tr.offerHeroId)
                ? { ...h, count: Math.max(0, Number(h.count) - settledQty), reserved: (Number(h.reserved) || 0) + settledQty }
                : h
            );
            await db.collection("shard_listings").updateOne(
              { _id: listing._id },
              {
                $set: {
                  wantWishes: nextListingWishes,
                  curCount: nextListingWishes[0]?.curCount ?? listing.curCount,
                  haveShards: nextListingHave,
                  updatedAt: nowIso,
                },
              },
              { session }
            );

            await db.collection("shard_trade_requests").updateOne(
              { _id: requestId },
              { $set: { status: "accepted", shardQty: settledQty, ownerUnread: false, requesterUnread: true, updatedAt: nowIso } },
              { session }
            );
            await recomputeListingPendingMap(db, tr.listingId, session);
          } else if (decision === "restore") {
            if (tr.status !== "accepted") throw new Error("NOT_ACCEPTED");
            settledQty = Number(tr.shardQty) || 0;

            const addBackOffer = (arr, hid, delta) => {
              if (!hid || delta <= 0) return arr || [];
              const copy = (arr || []).map((o) => ({ ...o }));
              const found = copy.find((o) => Number(o.heroid) === Number(hid));
              if (found) found.count += delta;
              else copy.push({ heroid: Number(hid), count: delta });
              return copy;
            };

            if (reqVault) {
              const nextReqOffers = addBackOffer(reqVault.offers, tr.wantHeroId, settledQty);
              const nextReqWishes = (reqVault.wishes || []).map((w) =>
                Number(w.heroid) === Number(tr.offerHeroId)
                  ? { ...w, curCount: Math.max(0, (Number(w.curCount) || 0) - settledQty) }
                  : w
              );
              await db.collection("shard_vaults").updateOne(
                { _id: tr.requesterId },
                { $set: { offers: nextReqOffers, wishes: nextReqWishes, updatedAt: nowIso } },
                { session }
              );
            }

            if (ownerVault) {
              const nextOwnOffers = addBackOffer(ownerVault.offers, tr.offerHeroId, settledQty);
              const nextOwnWishes = (ownerVault.wishes || []).map((w) =>
                Number(w.heroid) === Number(tr.wantHeroId)
                  ? { ...w, curCount: Math.max(0, (Number(w.curCount) || 0) - settledQty) }
                  : w
              );
              await db.collection("shard_vaults").updateOne(
                { _id: tr.ownerId },
                { $set: { offers: nextOwnOffers, wishes: nextOwnWishes, updatedAt: nowIso } },
                { session }
              );
            }

            const nextListingWishes = (listing.wantWishes || []).map((w) =>
              Number(w.heroid) === Number(tr.wantHeroId)
                ? { ...w, curCount: Math.max(0, (Number(w.curCount) || 0) - settledQty) }
                : w
            );
            const nextListingHave = (listing.haveShards || []).map((h) =>
              Number(h.heroid) === Number(tr.offerHeroId)
                ? { ...h, count: (Number(h.count) || 0) + settledQty, reserved: Math.max(0, (Number(h.reserved) || 0) - settledQty) }
                : h
            );
            await db.collection("shard_listings").updateOne(
              { _id: listing._id },
              {
                $set: {
                  wantWishes: nextListingWishes,
                  curCount: nextListingWishes[0]?.curCount ?? listing.curCount,
                  haveShards: nextListingHave,
                  updatedAt: nowIso,
                },
              },
              { session }
            );

            await db.collection("shard_trade_requests").updateOne(
              { _id: requestId },
              { $set: { status: "cancelled", ownerUnread: false, requesterUnread: true, updatedAt: nowIso } },
              { session }
            );
            await recomputeListingPendingMap(db, tr.listingId, session);
          }
        });
      } finally {
        await session.endSession();
      }

      return jsonRes({ ok: true, decision, settledQty });
    }

    return jsonRes({ ok: false, error: "UNKNOWN_ACTION" }, 400);
  } catch (err) {
    return jsonRes({ ok: false, error: String(err?.message || err) }, 400);
  }
}
