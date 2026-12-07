"""Re-encode the app screenshots for the site (Pillow 11.3+, which writes AVIF and WebP).

Usage: python src/images.py <path to play-assets/screenshots> <path to app icon.png>
Output: assets/img/<name>-<width>.avif|webp, favicons and touch icon in the site root.
The site caches /assets/* for a year: build.mjs adds a content hash to every URL,
so run `node src/build.mjs` after this.
"""
import base64, io, os, sys
from PIL import Image

SHOTS, ICON = sys.argv[1], sys.argv[2]
ROOT = os.path.join(os.path.dirname(__file__), "..")
OUT = os.path.join(ROOT, "assets", "img")

# name: (source file, crop box, output widths). Portrait crops drop the status bar (9:19).
PORTRAIT = (0, 100, 1080, 2380)
TALL = (0, 72, 1080, 2352)  # the 1080x2424 music face captures, same 9:19 crop
APP = (0, 126, 1080, 2406)  # 1080x2424 app screens from the Pixel 9 emulator: the crop starts under its status bar
# 1.5.0 captures (Medium Phone emulator, 1080x2400, stand-in PC): new names, so no browser keeps an old copy.
APP15 = (0, 84, 1080, 2364)   # app screens: under the status bar, 9:19
FACE15 = (0, 60, 1080, 2340)  # full-screen faces, same 9:19
JOBS = {
    # earlier 1.5.0 capture (Medium Phone, 1080x2400) of a face that did not change
    "v15-face-vinyl": ("1.5.0/face-Vinyl.png", FACE15, (360, 720)),
    # 1.4.0 captures of faces that did not change in 1.5.0 (Pixel 9, 1080x2424)
    "face-poster": ("11-standby-poster.png", TALL, (360, 720)),
    "face-glossy": ("13-standby-glossy.png", TALL, (360, 720)),
    "landscape-light": ("08-overview-landscape-light.png", (0, 90, 2376, 1080), (720, 1440)),
    # Standby Wall (C) cards from play-assets/store-src/render-16.js web (owner, 7 Dec 2026: web and GitHub use C,
    # Play uses D). Text free, 3:4 (the hero 4:5); the page carries the captions. Paths are relative to SHOTS.
    **{f"c7-{k}": (f"../../../../../SysWatch-Release-Images/web-c/cards/{k}.png", (0, 0, 1080, 1440), (360, 720))
       for k in ("overview", "weather", "tools", "gallery", "agents", "convo", "alerts", "face-space", "face-orbit", "face-neon")},
    "c7-hero": ("../../../../../SysWatch-Release-Images/web-c/cards/hero.png", (0, 0, 1080, 1350), (480, 960)),
    # The face wall behind the hero and the guide heads: the C wall alone, dimmed and veiled on the page, so a lower
    # quality holds. Rendered by src/wall.mjs with the same tiles and tilt as render-16.js (.C .wall), 2000x1250.
    "c7-wall": ("../../../../../SysWatch-Release-Images/web-c/cards/wall.png", (0, 0, 2000, 1250), (1000, 2000), 42, 70),
}

os.makedirs(OUT, exist_ok=True)
for name, (src, box, widths, *q) in JOBS.items():
    aq, wq = q or (58, 80)
    im = Image.open(os.path.join(SHOTS, src)).convert("RGB").crop(box)
    for w in widths:
        h = round(im.height * w / im.width)
        r = im.resize((w, h), Image.LANCZOS)
        r.save(os.path.join(OUT, f"{name}-{w}.avif"), quality=aq, speed=2)
        r.save(os.path.join(OUT, f"{name}-{w}.webp"), quality=wq, method=6)
        print(name, w, h, *(os.path.getsize(os.path.join(OUT, f"{name}-{w}.{e}")) for e in ("avif", "webp")))

icon = Image.open(ICON).convert("RGBA")
icon.resize((32, 32), Image.LANCZOS).save(os.path.join(ROOT, "favicon-32.png"), optimize=True)
icon.resize((48, 48), Image.LANCZOS).save(os.path.join(ROOT, "favicon.ico"), sizes=[(16, 16), (32, 32), (48, 48)])
for size in (192, 512):
    icon.resize((size, size), Image.LANCZOS).save(os.path.join(ROOT, "assets", "img", f"icon-{size}.png"), optimize=True)
# The header and footer mark: 32 css px, so 64 and 96 for sharp screens.
for size in (64, 96):
    icon.resize((size, size), Image.LANCZOS).save(os.path.join(OUT, f"icon-{size}.webp"), quality=90, method=6)
# iOS paints transparent corners black, so the touch icon sits on the icon's own navy.
touch = Image.new("RGB", (180, 180), icon.convert("RGB").getpixel((256, 60)))
small = icon.resize((180, 180), Image.LANCZOS)
touch.paste(small, (0, 0), small)
touch.save(os.path.join(ROOT, "apple-touch-icon.png"), optimize=True)
# The app icon only exists as a bitmap, so the SVG favicon wraps a 96 px copy of it.
buf = io.BytesIO()
icon.resize((96, 96), Image.LANCZOS).save(buf, "PNG", optimize=True)
with open(os.path.join(ROOT, "favicon.svg"), "w", encoding="ascii") as f:
    f.write('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 96 96"><image width="96" height="96" href="data:image/png;base64,'
            + base64.b64encode(buf.getvalue()).decode() + '"/></svg>\n')
print("icons written")
