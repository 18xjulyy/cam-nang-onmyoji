// Local Full-Stack Dev Server (Port 8765) — Serves Static Frontend + Live Vercel MongoDB Atlas API Routes
import http from "node:http";
import fs from "node:fs";
import path from "node:path";
import { fileURLToPath } from "node:url";

import * as cgStoriesApi from "../api/db/cg-stories.js";
import * as secretZonesApi from "../api/db/secret-zones.js";
import * as riftBossesApi from "../api/db/rift-bosses.js";
import * as guildKirinApi from "../api/db/guild-kirin.js";
import * as bossDefenseApi from "../api/db/boss-defense.js";
import * as usersApi from "../api/db/users.js";
import * as shardsDbApi from "../api/db/shards.js";
import * as cdnImgApi from "../api/cdn-img.js";

const __dirname = path.dirname(fileURLToPath(import.meta.url));
const ROOT = path.resolve(__dirname, "..");
const PUBLIC_DIR = path.join(ROOT, "public");
const PORT = Number(process.argv[2]) || 8765;

const MIME = {
  ".html": "text/html; charset=utf-8",
  ".css": "text/css; charset=utf-8",
  ".js": "application/javascript; charset=utf-8",
  ".json": "application/json; charset=utf-8",
  ".png": "image/png",
  ".jpg": "image/jpeg",
  ".jpeg": "image/jpeg",
  ".webp": "image/webp",
  ".svg": "image/svg+xml",
  ".ico": "image/x-icon",
};

function computeLiveClockStatus() {
  const now = new Date();
  const vnMs = now.getTime() + 7 * 3600 * 1000;
  const estMs = now.getTime() - 5 * 3600 * 1000;
  const vn = new Date(vnMs);
  const est = new Date(estMs);
  const pad = (n) => String(n).padStart(2, "0");
  const estMins = est.getUTCHours() * 60 + est.getUTCMinutes();
  const jsDay = est.getUTCDay(); // 0=Sun..6=Sat
  const estWday = jsDay === 0 ? 6 : jsDay - 1; // 0=Mon..6=Sun
  const dayKeys = ["songstress", "shinkirou", "oboroguruma", "odokuro", "namazu", "tsuchigumo", "aramitama"];
  return {
    vn_time: `${pad(vn.getUTCHours())}:${pad(vn.getUTCMinutes())}:${pad(vn.getUTCSeconds())}`,
    vn_date: `${pad(vn.getUTCDate())}/${pad(vn.getUTCMonth() + 1)}/${vn.getUTCFullYear()}`,
    est_time: `${pad(est.getUTCHours())}:${pad(est.getUTCMinutes())}:${pad(est.getUTCSeconds())}`,
    est_weekday_idx: estWday,
    today_boss_key: dayKeys[estWday],
    duel_open: estMins >= 7 * 60 && estMins <= 23 * 60 + 59,
    duel_grand_open: (estMins >= 12 * 60 && estMins <= 14 * 60) || (estMins >= 19 * 60 && estMins <= 21 * 60),
    draft_open: estWday <= 4 ? estMins >= 18 * 60 : estMins >= 9 * 60,
    encounter_open: estMins >= 17 * 60 || estMins <= 2 * 60,
    kirin_open: estWday <= 3 && estMins >= 19 * 60 && estMins <= 21 * 60,
    guild_raid_open: (estWday === 5 && estMins >= 10 * 60 && estMins <= 23 * 60) || (estWday >= 4 && estMins >= 19 * 60 && estMins <= 21 * 60),
    rift_open: estWday >= 4 && estMins >= 19 * 60 && estMins <= 21 * 60,
    demon_duel_open: true,
  };
}

async function runWebHandler(mod, req, res, fullUrl) {
  const fn = mod[req.method];
  if (typeof fn !== "function") {
    res.writeHead(405, { "Content-Type": "application/json" });
    res.end(JSON.stringify({ ok: false, error: "METHOD_NOT_ALLOWED" }));
    return;
  }
  const chunks = [];
  for await (const c of req) chunks.push(c);
  const rawBody = Buffer.concat(chunks);
  const headers = new Headers();
  for (const [k, v] of Object.entries(req.headers)) {
    if (Array.isArray(v)) headers.set(k, v.join(", "));
    else if (typeof v === "string") headers.set(k, v);
  }
  const webReq = new Request(fullUrl, {
    method: req.method,
    headers,
    body: ["GET", "HEAD"].includes(req.method) ? undefined : rawBody,
  });
  const webRes = await fn(webReq);
  const outHeaders = {};
  webRes.headers.forEach((val, key) => {
    outHeaders[key] = val;
  });
  const buf = Buffer.from(await webRes.arrayBuffer());
  res.writeHead(webRes.status, outHeaders);
  res.end(buf);
}

const server = http.createServer(async (req, res) => {
  try {
    const fullUrl = `http://127.0.0.1:${PORT}${req.url || "/"}`;
    const u = new URL(fullUrl);
    const pathname = decodeURIComponent(u.pathname);

    if (pathname === "/api/db/cg-stories") return await runWebHandler(cgStoriesApi, req, res, fullUrl);
    if (pathname === "/api/db/secret-zones") return await runWebHandler(secretZonesApi, req, res, fullUrl);
    if (pathname === "/api/db/rift-bosses") return await runWebHandler(riftBossesApi, req, res, fullUrl);
    if (pathname === "/api/db/guild-kirin") return await runWebHandler(guildKirinApi, req, res, fullUrl);
    if (pathname === "/api/db/boss-defense") return await runWebHandler(bossDefenseApi, req, res, fullUrl);
    if (pathname === "/api/db/users") return await runWebHandler(usersApi, req, res, fullUrl);
    if (pathname === "/api/db/shards") return await runWebHandler(shardsDbApi, req, res, fullUrl);

    if (pathname.startsWith("/cdn-img/")) {
      const parts = pathname.split("/").filter(Boolean); // ['cdn-img', kind, file]
      if (parts.length >= 3) {
        const localCache = path.join(ROOT, "data", "img_cache", parts[1], parts[2]);
        const pubCache = path.join(PUBLIC_DIR, "cdn-img", parts[1], parts[2]);
        const hit = fs.existsSync(pubCache) ? pubCache : fs.existsSync(localCache) ? localCache : "";
        if (hit) {
          const ext = path.extname(hit).toLowerCase();
          res.writeHead(200, { "Content-Type": MIME[ext] || "image/png", "Cache-Control": "public, max-age=86400" });
          fs.createReadStream(hit).pipe(res);
          return;
        }
        const proxyUrl = `http://127.0.0.1:${PORT}/api/cdn-img?kind=${encodeURIComponent(parts[1])}&file=${encodeURIComponent(parts[2])}`;
        return await runWebHandler(cdnImgApi, req, res, proxyUrl);
      }
    }

    if (pathname === "/api/hub") {
      const hubPath = path.join(PUBLIC_DIR, "data", "hub_i18n.json");
      const hub = JSON.parse(fs.readFileSync(hubPath, "utf8"));
      hub.live_status = computeLiveClockStatus();
      const payload = Buffer.from(JSON.stringify(hub));
      res.writeHead(200, { "Content-Type": "application/json; charset=utf-8", "Cache-Control": "no-store" });
      res.end(payload);
      return;
    }

    if (pathname === "/api/clock") {
      res.writeHead(200, { "Content-Type": "application/json; charset=utf-8", "Cache-Control": "no-store" });
      res.end(JSON.stringify(computeLiveClockStatus()));
      return;
    }

    let relPath = pathname === "/" ? "/index.html" : pathname;
    let filePath = path.join(PUBLIC_DIR, relPath);
    if (!filePath.startsWith(PUBLIC_DIR)) {
      res.writeHead(403);
      res.end("Forbidden");
      return;
    }
    if (!fs.existsSync(filePath) || fs.statSync(filePath).isDirectory()) {
      filePath = path.join(PUBLIC_DIR, "index.html");
    }
    const ext = path.extname(filePath).toLowerCase();
    res.writeHead(200, {
      "Content-Type": MIME[ext] || "application/octet-stream",
      "Cache-Control": "no-cache",
    });
    fs.createReadStream(filePath).pipe(res);
  } catch (err) {
    res.writeHead(500, { "Content-Type": "application/json" });
    res.end(JSON.stringify({ ok: false, error: String(err?.message || err) }));
  }
});

server.listen(PORT, "127.0.0.1", () => {
  console.log(`Onmyoji Meta Hub + MongoDB Atlas Server listening on http://127.0.0.1:${PORT}`);
});
