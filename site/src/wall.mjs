#!/usr/bin/env node
// Renders the face wall behind the hero, the guide heads and the set-up section: the Standby Wall (C)
// plate alone, no veil and no phone, with the same tiles, order, size, tilt and dimming as
// play-assets/store-src/render-16.js (.C .wall and WALL). 2000x1250 PNG; src/images.py then encodes it
// as assets/img/c7-wall-<width>.avif|webp.
// Usage: node src/wall.mjs <playwright's index.mjs> <dir with the 1.5.0 face-*.png captures> <out.png>
// (in the app repo: play-assets/node_modules/playwright/index.mjs and play-assets/screenshots/1.5.0)
import { pathToFileURL } from "node:url";
import { readFileSync } from "node:fs";
import { join, resolve } from "node:path";

const [pw, faces, out] = process.argv.slice(2);
if (!out) throw new Error("usage: node src/wall.mjs <playwright index.mjs> <faces dir> <out.png>");
const { chromium } = await import(pathToFileURL(resolve(pw)).href);
const RAW = { orbit: "ArtOrbit", space: "Space", retro: "RetroFlip", vinyl: "Vinyl", circuit: "Circuit", spectrum: "Spectrum", sky: "Sky", neon: "NeonRing", weatherMix: "WeatherMix", workstation: "Workstation", usage: "Usage", ink: "Ink" };
const WALL = ["orbit", "space", "retro", "vinyl", "circuit", "spectrum", "sky", "neon", "weatherMix", "workstation", "usage", "ink"];
const uri = (k) => `data:image/png;base64,${readFileSync(join(faces, `face-${RAW[k]}.png`)).toString("base64")}`;
const W = 2000, H = 1250, cols = 10, rows = 5;
const tiles = Array.from({ length: cols * rows }, (_, i) => `<img src="${uri(WALL[(i * 5) % WALL.length])}">`).join("");
const html = `<!doctype html><style>*{margin:0}body{width:${W}px;height:${H}px;background:#07080A;position:relative;overflow:hidden}
.wall{position:absolute;left:-260px;top:-160px;width:${cols * 266}px;display:grid;grid-template-columns:repeat(${cols},240px);gap:26px;transform:perspective(2200px) rotateX(16deg) rotateZ(-9deg);filter:brightness(.66) saturate(1)}
.wall img{width:240px;border-radius:26px;display:block}</style><div class="wall">${tiles}</div>`;
const browser = await chromium.launch();
const page = await browser.newPage({ viewport: { width: W, height: H } });
await page.setContent(html);
await page.evaluate(() => Promise.all([...document.images].map((i) => i.decode())));
await page.screenshot({ path: out });
await browser.close();
console.log(`wrote ${out}`);
