// Serverless-Optimized MongoDB Atlas Client & OAuth Token Verifier
// Target Database: cam_nang_onmyoji (Cluster: cam-nang-onmyoji, Region: AP_SOUTHEAST_1)

import fs from "node:fs";
import path from "node:path";
import { fileURLToPath } from "node:url";
import { MongoClient } from "mongodb";
import { attachDatabasePool } from "@vercel/functions";

const __dirname = path.dirname(fileURLToPath(import.meta.url));
const PROJECT_ROOT = path.resolve(__dirname, "..", "..");

function loadLocalEnvIfNeeded() {
  if (process.env.MONGODB_URI) return;
  try {
    const candidates = [
      path.join(PROJECT_ROOT, ".env.local"),
      path.resolve(process.cwd(), ".env.local"),
    ];
    const envPath = candidates.find((p) => fs.existsSync(p));
    if (!envPath) return;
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
  } catch {}
}

loadLocalEnvIfNeeded();

const MONGODB_DB = process.env.MONGODB_DB || "cam_nang_onmyoji";
const SUPABASE_URL = process.env.SUPABASE_URL || "https://nsupwllvnvessxdvtcqj.supabase.co";
const SUPABASE_KEY =
  process.env.SUPABASE_PUBLISHABLE_KEY || "sb_publishable_rkPKu-NwBR13tDd6TL81vQ_0fUw4GTp";

// Initialize MongoClient outside handler scope so warm Vercel Fluid Compute invocations reuse one pool
let cachedClient = globalThis.__ONMYOJI_MONGO_CLIENT || null;

export function isMongoConfigured() {
  loadLocalEnvIfNeeded();
  return Boolean(process.env.MONGODB_URI);
}

export async function getMongoClient() {
  loadLocalEnvIfNeeded();
  const uri = process.env.MONGODB_URI;
  if (!uri) {
    throw new Error("MONGODB_URI_NOT_CONFIGURED");
  }
  if (!cachedClient) {
    cachedClient = new MongoClient(uri, {
      // Serverless pool sizing: 5 max connections per instance prevents Atlas M0 connection exhaustion
      maxPoolSize: 5,
      // Do not hold idle pre-warmed sockets when function instances scale to zero
      minPoolSize: 0,
      // Release idle sockets after 20s between traffic bursts
      maxIdleTimeMS: 20000,
      // Fail fast if cross-region handshake stalls
      connectTimeoutMS: 8000,
      // Bound OLTP query socket duration
      socketTimeoutMS: 25000,
      serverSelectionTimeoutMS: 6000,
    });
    try {
      attachDatabasePool(cachedClient);
    } catch {}
    globalThis.__ONMYOJI_MONGO_CLIENT = cachedClient;
  }
  await cachedClient.connect();
  return cachedClient;
}

export async function getMongoDb() {
  const client = await getMongoClient();
  return client.db(MONGODB_DB);
}

export async function verifySupabaseUser(request) {
  const authHeader = request.headers.get("authorization") || request.headers.get("Authorization") || "";
  const token = authHeader.startsWith("Bearer ") ? authHeader.slice(7).trim() : "";
  if (!token) return null;

  try {
    const res = await fetch(`${SUPABASE_URL}/auth/v1/user`, {
      headers: {
        apikey: SUPABASE_KEY,
        Authorization: `Bearer ${token}`,
      },
    });
    if (!res.ok) return null;
    const u = await res.json();
    if (!u || !u.id) return null;
    const meta = u.user_metadata || {};
    const appMeta = u.app_metadata || {};
    return {
      id: String(u.id),
      email: String(u.email || ""),
      displayName: String(meta.full_name || meta.name || meta.nickname || (u.email || "").split("@")[0] || "Onmyoji"),
      authProvider: String(appMeta.provider || "oauth"),
    };
  } catch {
    return null;
  }
}

export function jsonRes(payload, status = 200, cacheControl = "no-store") {
  return new Response(JSON.stringify(payload), {
    status,
    headers: {
      "Content-Type": "application/json; charset=utf-8",
      "Cache-Control": cacheControl,
    },
  });
}
