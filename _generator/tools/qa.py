#!/usr/bin/env python3
"""One-pass QA: every page at 1440 and 390 plus a reduced-motion pass. Prints only failures + a summary,
saves a small screenshot set and ONE contact sheet (qa/<tag>_sheet.jpg) to review.
Usage: python3 tools/qa.py [tag] [base_url]   (default serves ./site locally at /<REPO>/)"""
import asyncio, sys, os, glob, json, threading, http.server, functools, socketserver
from PIL import Image, ImageOps, ImageDraw
sys.path.insert(0, os.getcwd()); import facts
from playwright.async_api import async_playwright
TAG = sys.argv[1] if len(sys.argv) > 1 else "r1"
os.makedirs("qa", exist_ok=True)
def serve():
    root = "/tmp/qa-root-" + facts.REPO; os.makedirs(root, exist_ok=True)
    link = f"{root}/{facts.REPO}"
    if not os.path.islink(link): os.symlink(os.path.abspath("site"), link)
    class Q(http.server.SimpleHTTPRequestHandler):
        def log_message(self, *a): pass
    h = functools.partial(Q, directory=root)
    s = socketserver.ThreadingTCPServer(("127.0.0.1", 0), h); threading.Thread(target=s.serve_forever, daemon=True).start()
    return f"http://127.0.0.1:{s.server_address[1]}/{facts.REPO}/"
BASE = sys.argv[2] if len(sys.argv) > 2 else serve()
PAGES = sorted(os.path.basename(f) for f in glob.glob("site/*.html"))
CHECK = r'''async()=>{
 document.querySelectorAll('img[loading=lazy]').forEach(i=>i.loading='eager');
 await Promise.all([...document.images].map(i=>i.complete?0:new Promise(r=>{i.onload=i.onerror=r;setTimeout(r,4000)})));
 const vis=e=>{const s=getComputedStyle(e),r=e.getBoundingClientRect();return s.display!=='none'&&s.visibility!=='hidden'&&r.width>0};
 const srcs=[...document.querySelectorAll('main img')].map(i=>(i.currentSrc||i.src).replace(/-\d+\.webp.*/,''));
 return {sw:document.documentElement.scrollWidth,cw:document.documentElement.clientWidth,
  broken:[...document.images].filter(i=>i.getAttribute('src')&&i.complete&&i.naturalWidth===0).map(i=>i.src.split('/').pop()),
  dupImg:srcs.filter((s,i)=>srcs.indexOf(s)!==i).map(s=>s.split('/').pop()),
  hidden:[...document.querySelectorAll('.rv,.split')].filter(e=>{const r=e.getBoundingClientRect();return r.top<innerHeight&&r.bottom>0&&parseFloat(getComputedStyle(e).opacity)<.5}).length,
  ld:[...document.querySelectorAll('script[type="application/ld+json"]')].filter(s=>{try{JSON.parse(s.textContent);return 0}catch(e){return 1}}).length,
  counts:[...document.querySelectorAll('.count')].filter(c=>c.textContent!==c.dataset.to).map(c=>c.textContent+'!='+c.dataset.to),
  navIcon:[...document.querySelectorAll('.nav .ic')].some(vis),
  caption:[...document.querySelectorAll('figcaption,.caption,[class*=caption]')].filter(vis).length,
  wide:[...document.querySelectorAll('body *')].filter(e=>{const r=e.getBoundingClientRect();return r.right>innerWidth+1&&r.width>0&&!e.closest('.marq,.car,.hero-bg,.phero-bg,.foot-big,.intro,.streak,.cta')}).slice(0,3).map(e=>e.tagName+'.'+e.className)}}'''
async def main():
    fails, shots = [], []
    async with async_playwright() as p:
        b = await p.chromium.launch(executable_path="/usr/bin/google-chrome")
        for w, h, mob, rm in [(1440, 900, False, False), (390, 844, True, False), (390, 844, True, True)]:
            ctx = await b.new_context(viewport={"width": w, "height": h}, is_mobile=mob, has_touch=mob, reduced_motion="reduce" if rm else "no-preference")
            await ctx.add_init_script("try{sessionStorage.setItem('rgIntro','1')}catch(e){}")
            for pg_ in (PAGES if not rm else ["index.html", "services.html"]):
                pg = await ctx.new_page(); errs = []
                pg.on("console", lambda m: errs.append(m.text) if m.type == "error" and "favicon" not in m.text else None); pg.on("pageerror", lambda e: errs.append(str(e)))
                await pg.goto(BASE + pg_, wait_until="load", timeout=45000)
                hgt = await pg.evaluate("document.body.scrollHeight")
                for y in range(0, hgt, 600): await pg.evaluate(f"scrollTo(0,{y})"); await pg.wait_for_timeout(60)
                await pg.wait_for_timeout(1300); r = await pg.evaluate(CHECK)
                tag = f"{w}{'rm' if rm else ''} {pg_}"
                if r["sw"] > r["cw"]: fails.append(f"{tag}: horizontal overflow {r['sw']}>{r['cw']} {r['wide']}")
                for k, msg in [("broken", "broken images"), ("dupImg", "same photo twice"), ("counts", "counter off"), ("ld", "bad JSON-LD")]:
                    if r[k]: fails.append(f"{tag}: {msg} {r[k]}")
                if r["caption"]: fails.append(f"{tag}: visible photo caption")
                if not r["navIcon"]: fails.append(f"{tag}: header icons hidden")
                if errs: fails.append(f"{tag}: console {errs[:2]}")
                await pg.evaluate("scrollTo(0,0)"); await pg.wait_for_timeout(500)
                if rm:
                    hid = await pg.evaluate("[...document.querySelectorAll('.rv,.split')].filter(e=>parseFloat(getComputedStyle(e).opacity)<.5).length")
                    if hid: fails.append(f"{tag}: {hid} elements hidden under reduced motion")
                else:
                    nm = f"qa/{TAG}_{pg_[:-5]}_{w}.png"; await pg.screenshot(path=nm); shots.append(nm)
                    if pg_ == "index.html":
                        await pg.screenshot(path=f"qa/{TAG}_home_{w}_full.png", full_page=True)
                        if mob:
                            await pg.click(".burger"); await pg.wait_for_timeout(250)
                            if await pg.evaluate("document.getElementById('mnav').hidden"): fails.append("390: mobile menu does not open")
                await pg.close()
            await ctx.close()
        # opening animation runs and clears
        ctx = await b.new_context(viewport={"width": 1440, "height": 900}); pg = await ctx.new_page()
        await pg.goto(BASE + "index.html"); await pg.wait_for_timeout(300)
        if facts.INTRO:
            await pg.screenshot(path=f"qa/{TAG}_intro.png"); await pg.wait_for_timeout(3200)
            if await pg.evaluate("!!document.querySelector('.intro')"): fails.append("intro did not clear within 3.5s")
        await b.close()
    T = 360; ims = [ImageOps.contain(Image.open(s), (T, T)) for s in shots]
    cols = 6; sh = Image.new("RGB", (cols * T, ((len(ims) + cols - 1) // cols) * (T + 18)), "white"); d = ImageDraw.Draw(sh)
    for i, (im, s) in enumerate(zip(ims, shots)):
        x, y = (i % cols) * T, (i // cols) * (T + 18); sh.paste(im, (x, y)); d.text((x + 4, y + T + 3), os.path.basename(s), fill="black")
    sh.save(f"qa/{TAG}_sheet.jpg", quality=80)
    print("\n".join("FAIL " + f for f in fails) or "ALL CHECKS PASSED")
    print(f"{len(PAGES)} pages x 2 widths + reduced motion. Review: qa/{TAG}_sheet.jpg, qa/{TAG}_home_1440_full.png, qa/{TAG}_home_390_full.png")
asyncio.run(main())
