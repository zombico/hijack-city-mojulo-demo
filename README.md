# Hijack City

**[▶ Play Hijack City](https://zombico.github.io/hijack-city-mojulo-demo/)** in your browser (a desktop browser with a GPU; the first level is a big download).

A standalone playable game exported from [mojulo](https://github.com/zombico/mojulo) — recipes, not renders: `recipe/` is the sovereign source, everything else is its deterministic derived render.

## Provenance

- game ref: `hijack-city-game`
- manifest sha256/16: `cd964dd6f580b9e8`
- levels: 7 minted level worlds (one `recipe/<ref>.json` each)

## How to play

Serve this folder with any static server and open `game.html`:

```bash
npx serve .        # or: python3 -m http.server
```

GitHub Pages works as-is (the folder has zero EXTERNAL dependencies — no CDN).
Level pages fetch the shared rigged-figure bank from `assets/figures/` within
this folder (hoisted out of each page so no file tops static hosts' size
limits, and the browser caches the suits across levels) — so the folder needs
an HTTP server; opening `game.html` via `file://` will not load levels.

World geometry is likewise hoisted into shared `assets/geometry/` files (levels
that play on the same map fetch its terrain once and the browser caches it).

## How to re-mint

On any host running mojulo, the recipes under `recipe/` reproduce this artifact:
each `recipe/<ref>.json` is a world manifest (`compose_world` + its `game:`
channel mints the level), and `recipe/game.json` is the game manifest
(`create_game` promotes the levels back into this shell). Same recipes → the
same game, byte-for-byte where it matters.

## Files

- `game.html` — 471 KB
- `recipe/` — 8 files, 576 KB
- `assets/` — 47 files, 97 MB
- `levels/` — 7 files, 41 MB
