// Vercel Node.js Function (Fluid Compute) — NetEase CDN Image Fallback Proxy
// Static icons in public/cdn-img/** are served directly by Vercel's Edge CDN;
// this function handles any uncached future asset ID without filesystem writes.

const FALLBACK_SVG = `<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 96 96"><rect width="96" height="96" rx="16" fill="#18181b" stroke="#c89d54" stroke-width="2"/><circle cx="48" cy="48" r="22" fill="none" stroke="#c89d54" stroke-width="1.5" stroke-dasharray="4 3"/><polygon points="48,30 62,48 48,66 34,48" fill="none" stroke="#e4c88c" stroke-width="1.75"/></svg>`;

export async function GET(request) {
  try {
    const { searchParams } = new URL(request.url);
    const kind = (searchParams.get("kind") || "").trim();
    const file = (searchParams.get("file") || "").trim();
    const itemId = file.replace(/\.png$/i, "");

    if (!["shishen", "hero", "skill", "suit"].includes(kind) || !/^\d+$/.test(itemId)) {
      return new Response("Invalid asset parameter", { status: 400 });
    }

    let urls = [];
    if (kind === "shishen") {
      urls = [
        `https://yys.res.netease.com/pc/zt/20161108171335/data/shishen/${itemId}.png`,
        `https://cbg-yys.res.netease.com/game_res/hero/${itemId}/${itemId}.png`,
      ];
    } else if (kind === "hero") {
      urls = [
        `https://cbg-yys.res.netease.com/game_res/hero/${itemId}/${itemId}.png`,
        `https://yys.res.netease.com/pc/zt/20161108171335/data/shishen/${itemId}.png`,
      ];
    } else if (kind === "skill") {
      urls = [`https://yys.res.netease.com/pc/zt/20161108171335/data/skill/${itemId}.png`];
    } else {
      urls = [`https://cbg-yys.res.netease.com/game_res/suit/${itemId}.png`];
    }

    for (const u of urls) {
      try {
        const upstream = await fetch(u, {
          headers: { "User-Agent": "Mozilla/5.0" },
          signal: request.signal,
        });
        if (upstream.ok) {
          const buf = await upstream.arrayBuffer();
          if (buf.byteLength > 120) {
            return new Response(buf, {
              status: 200,
              headers: {
                "Content-Type": "image/png",
                "Cache-Control": "public, max-age=86400, s-maxage=604800, stale-while-revalidate=86400",
              },
            });
          }
        }
      } catch (err) {
        console.error(`[cdn-img] Upstream fetch failed for ${u}:`, err);
      }
    }

    return new Response(FALLBACK_SVG, {
      status: 200,
      headers: {
        "Content-Type": "image/svg+xml; charset=utf-8",
        "Cache-Control": "public, max-age=3600, s-maxage=3600",
      },
    });
  } catch (error) {
    console.error("[cdn-img] Unexpected handler error:", error);
    return new Response(FALLBACK_SVG, {
      status: 200,
      headers: { "Content-Type": "image/svg+xml; charset=utf-8" },
    });
  }
}
