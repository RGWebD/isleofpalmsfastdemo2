#!/usr/bin/env python3
"""Photo pipeline (one pass, one look).
  fetch  urls.txt              -> raw/NN.ext (parallel, full size; give =s2000 Google URLs / fbcdn originals)
  sheet                        -> sheets/cands.jpg: numbered thumbs with size + sharpness; drops tiny, blurry, near-duplicate
  export picks.txt             -> img/<key>-800.webp, -1600.webp (+ -2400 for heroes) and img/dims.json
picks.txt lines:  key  raw/file.jpg  alt text   (e.g. 'p01 raw/07.jpg Crew edging a lawn in Satsuma')
"""
import sys, os, glob, json, concurrent.futures as cf, urllib.request
from PIL import Image, ImageDraw, ImageOps, ImageFilter, ImageStat
import imagehash
MIN_SIDE, SHARP_MIN = 900, 60.0
def sharp(im):  # variance of edges on a 1000px copy; low = blurry
    g = ImageOps.grayscale(im); g.thumbnail((1000, 1000)); return ImageStat.Stat(g.filter(ImageFilter.FIND_EDGES)).var[0]
def fetch(listfile):
    os.makedirs("raw", exist_ok=True); urls = [u.strip() for u in open(listfile) if u.strip() and not u.startswith("#")]
    def get(a):
        i, u = a; p = f"raw/{i:02d}.jpg"
        try:
            req = urllib.request.Request(u, headers={"User-Agent": "Mozilla/5.0"}); open(p, "wb").write(urllib.request.urlopen(req, timeout=40).read()); return p
        except Exception as e: return f"FAIL {u[:80]} {e}"
    with cf.ThreadPoolExecutor(12) as ex:
        for r in ex.map(get, enumerate(urls, 1)): print(r)
def sheet():
    os.makedirs("sheets", exist_ok=True); keep, hashes, log = [], [], []
    for f in sorted(glob.glob("raw/*")):
        try: im = ImageOps.exif_transpose(Image.open(f)).convert("RGB")
        except Exception: log.append(f"{f} unreadable"); continue
        w, h = im.size; s = sharp(im); hs = imagehash.phash(im)
        if max(w, h) < MIN_SIDE: log.append(f"{f} DROP tiny {w}x{h}"); continue
        if s < SHARP_MIN: log.append(f"{f} DROP blurry sharp={s:.0f}"); continue
        if any(hs - x < 7 for x in hashes): log.append(f"{f} DROP near-duplicate"); continue
        hashes.append(hs); keep.append((f, im, w, h, s))
    T, cols = 300, 6; rows = (len(keep) + cols - 1) // cols
    sh = Image.new("RGB", (cols * T, max(1, rows) * (T + 34)), "white"); d = ImageDraw.Draw(sh)
    for i, (f, im, w, h, s) in enumerate(keep):
        t = ImageOps.fit(im, (T - 6, T - 6)); x, y = (i % cols) * T, (i // cols) * (T + 34); sh.paste(t, (x + 3, y + 3))
        d.text((x + 6, y + T + 4), f"{os.path.basename(f)} {w}x{h} s{s:.0f}{' HERO-OK' if w >= 1600 and w > h else ''}", fill="black")
    sh.save("sheets/cands.jpg", quality=82); print("\n".join(log)); print(f"kept {len(keep)} -> sheets/cands.jpg (look once, then write picks.txt)")
def export(picks):
    os.makedirs("img", exist_ok=True); dims = {}
    for line in open(picks):
        if not line.strip() or line.startswith("#"): continue
        key, f, *alt = line.split(None, 2); alt = alt[0].strip() if alt else ""
        im = ImageOps.exif_transpose(Image.open(f)).convert("RGB"); W, H = im.size; widths = []
        for w in (800, 1600, 2400):
            if w > W and widths:
                if W - widths[-1] > 200: w = W   # keep full native resolution (never serve a soft 800px copy of a 1536px photo)
                else: break
            c = im.copy(); c.thumbnail((w, w * 4), Image.LANCZOS); c.save(f"img/{key}-{w}.webp", quality=82, method=5); widths.append(w)
            if w == W: break
        dims[key] = dict(w=min(W, widths[-1]), h=round(H * min(W, widths[-1]) / W), widths=widths, alt=alt, src=f)
        if W < 1600: print(f"note: {key} is {W}px wide: use in cards/frames, never full-bleed")
    json.dump(dims, open("img/dims.json", "w"), indent=1); print(f"exported {len(dims)} photos")
if __name__ == "__main__":
    cmd = sys.argv[1]; {"fetch": lambda: fetch(sys.argv[2]), "sheet": sheet, "export": lambda: export(sys.argv[2])}[cmd]()
