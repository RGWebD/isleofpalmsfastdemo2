# build.py: renders the whole site into ./site from facts.py + kit.py. Run: python3 build.py
import os, re, glob, shutil, json
from kit import *

def doc(path, title, desc, body, schema=(), crumb=None):
    page_reset()
    sch = [biz_schema()] + list(schema) + ([crumbs([("Home", "")] + crumb)] if crumb else [])
    return head(title, desc, path, sch) + header(path) + f'<main id="main">{body}</main>' + footer()

def home():
    hero = f'''<section class="hero"><div class="hero-bg" data-par>{img(HERO, "100vw", eager=True, alt="")}</div><div class="hero-shade"></div>
<div class="streak" aria-hidden="true"></div>
<div class="wrap hero-in"><p class="kicker">{KICKER}</p><h1 class="split">{H1.replace("|","<br>")}</h1><p class="lede">{LEDE}</p>
<div class="row">{btn("Call "+PHONE, TEL, "phone", "btn mag")}{btn("Our services", "services.html", "arrow", "btn btn-ghost")}</div>
{f'<a class="chip" href="{MAPS}" target="_blank" rel="noopener">{ic("star")}<span class="lbl"><b>{RATING}</b> on Google &middot; {RCOUNT} reviews</span></a>' if RATING and RCOUNT else ""}</div></section>'''
    words = MARQUEE or [s["name"] for s in SERVICES]
    marq = f'<div class="marq" aria-hidden="true"><div class="marq-t">{"".join(f"<span>{E(w)}</span>" for w in words*4)}</div></div>'
    cards = "".join(f'''<a class="card tilt rv" href="{(s["slug"]+".html") if SERVICE_PAGES else "services.html#"+s["slug"]}">{img(s["photo"], "(max-width:800px) 94vw, 30vw", alt=s["name"])}
<div class="card-b"><h3>{E(s["name"])}</h3><p>{E(s["short"])}</p><span class="more">{ic("arrow")}</span></div></a>''' for s in SERVICES[:6])
    why = "".join(f'<li class="rv"><span class="n">{i+1:02d}</span><h3>{E(t)}</h3><p>{E(x)}</p></li>' for i, (t, x) in enumerate(WHY))
    stats = ("<section class='stats'><div class='wrap stats-in'>" + "".join(f'<div class="stat rv"><b class="count" data-to="{v}">{v}</b>{s}<span>{E(l)}</span></div>' for v, s, l in STATS) + "</div></section>") if STATS else ""
    revs = review_band() if REVIEWS else ""
    steps = "".join(f'<li class="rv"><span class="dot"></span><h3>{E(t)}</h3><p>{E(x)}</p></li>' for t, x in PROCESS)
    proc = f'<section class="sec"><div class="wrap two">{sec_h("How it works", "The process")}<ol class="tl" data-tl><span class="tl-fill" aria-hidden="true"></span>{steps}</ol></div></section>' if PROCESS else ""
    body = (hero + marq + f'<section class="sec"><div class="wrap">{sec_h("What we do", "Services")}<div class="cards">{cards}</div></div></section>'
            + (f'<section class="sec sec-dark"><div class="wrap two">{sec_h("Why us", "Why "+E(SHORT))}<ol class="why">{why}</ol></div></section>' if WHY else "")
            + stats + proc + SIGNATURE_HTML + revs + cta_band())
    intro = f'<div class="intro intro-{INTRO}" hidden aria-hidden="true"><div class="intro-a"></div><div class="intro-b"></div><div class="intro-mark">{logo()}</div><span class="intro-line"></span></div>' if INTRO else ""
    body = intro + body
    return doc("index.html", f"{SHORT} | {TRADE.title()} in {CITY}, {REGION}", LEDE[:155], body)

def review_band():
    slides = "".join(f'<figure class="rev"><blockquote>&ldquo;{E(t)}&rdquo;</blockquote><p class="who">{E(n)} &middot; Google review</p></figure>' for n, t in REVIEWS[:6])
    link = f'<a class="btn btn-ghost" href="{MAPS}" target="_blank" rel="noopener">{ic("google")}<span class="lbl">Read all reviews on Google</span></a>'
    return f'<section class="sec"><div class="wrap">{sec_h("Reviews", "What customers say")}<div class="car" data-car>{slides}</div><div class="row">{link}</div></div></section>'

def services():
    used = []
    secs = ""
    for i, s in enumerate(SERVICES):
        inc = "".join(f"<li>{ic('check')}<span>{E(x)}</span></li>" for x in s.get("includes", []))
        secs += f'''<section class="svc rv" id="{s["slug"]}"><div class="svc-ph">{img(s["photo"], alt=s["name"])}</div><div class="svc-tx">
<h2>{E(s["name"])}</h2>{"".join(f"<p>{E(p)}</p>" for p in s.get("body", []))}{f"<ul class=inc>{inc}</ul>" if inc else ""}
{btn("Learn more", s["slug"]+".html", "arrow", "btn btn-ghost") if SERVICE_PAGES else btn("Call "+PHONE, TEL, "phone", "btn")}</div></section>'''
    hero_k = next((k for k in [ABOUT_PHOTO] + GALLERY if k not in [s["photo"] for s in SERVICES]), ABOUT_PHOTO)
    body = phero("Services", "What we do", f"{E(SHORT)} services in {E(CITY)}, {REGION}.", hero_k) + f'<div class="wrap svcs">{secs}</div>' + cta_band()
    sch = [{"@context": "https://schema.org", "@type": "Service", "name": s["name"], "description": s["short"], "provider": {"@type": TYPE, "name": NAME}} for s in SERVICES]
    return doc("services.html", f"Services | {SHORT}", f"{TRADE.title()} services from {SHORT} in {CITY}, {REGION}.", body, sch, [("Services", "services.html")])

def svc_page(s):
    inc = "".join(f"<li>{ic('check')}<span>{E(x)}</span></li>" for x in s.get("includes", []))
    sib = "".join(f'<a href="{o["slug"]}.html">{E(o["name"])}</a>' for o in SERVICES if o is not s)
    body = (phero("Services", E(s["name"]), E(s["short"]), s["photo"]) +
            f'<section class="sec"><div class="wrap two"><div class="prose rv">{"".join(f"<p>{E(p)}</p>" for p in s.get("body", []))}</div>'
            f'<div class="rv">{f"<h2>What&rsquo;s included</h2><ul class=inc>{inc}</ul>" if inc else ""}<p class="sibs">{sib}</p></div></div></section>' + cta_band())
    sch = [{"@context": "https://schema.org", "@type": "Service", "name": s["name"], "description": s["short"], "provider": {"@type": TYPE, "name": NAME}, "areaServed": CITY}]
    return doc(s["slug"]+".html", f'{s["name"]} | {SHORT}', s["short"][:155], body, sch, [("Services", "services.html"), (s["name"], s["slug"]+".html")])

def about():
    hk = next(k for k in GALLERY + [HERO] if k != ABOUT_PHOTO)
    areas = f'<h2>Where we work</h2><ul class="areas">{"".join(f"<li>{E(a)}</li>" for a in AREAS)}</ul>' if AREAS else ""
    body = (phero("About", f"About {E(SHORT)}", E(KICKER), hk) +
            f'<section class="sec"><div class="wrap two"><div class="prose rv">{"".join(f"<p>{E(p)}</p>" for p in ABOUT)}{areas}</div>'
            f'<div class="frame rv">{img(ABOUT_PHOTO, alt="")}</div></div></section>' + (review_band() if REVIEWS else "") + cta_band())
    return doc("about.html", f"About | {SHORT}", (ABOUT[0] if ABOUT else LEDE)[:155], body, crumb=[("About", "about.html")])

def gallery():
    items = "".join(f'<button class="g-it rv" data-full="img/{k}-{DIMS.get(k,{}).get("widths",[1600])[-1]}.webp" aria-label="Open photo {i+1}">{img(k, "(max-width:800px) 46vw, 24vw")}</button>' for i, k in enumerate(GALLERY[1:]))
    body = phero("Gallery", "Our work", "Real photos of real jobs.", GALLERY[0]) + f'<section class="sec"><div class="wrap"><div class="gal">{items}</div></div></section>' + cta_band()
    return doc("gallery.html", f"Gallery | {SHORT}", f"Photos of {SHORT}'s work in {CITY}, {REGION}.", body, crumb=[("Gallery", "gallery.html")])

def reviews():
    cards = "".join(f'<figure class="rev-card rv"><blockquote>&ldquo;{E(t)}&rdquo;</blockquote><p class="who">{E(n)} &middot; Google review</p></figure>' for n, t in REVIEWS)
    top = f'<p class="score"><b>{RATING}</b> on Google from {RCOUNT} reviews</p>' if RATING and RCOUNT else ""
    hk = GALLERY[-1] if GALLERY else ABOUT_PHOTO
    body = (phero("Reviews", "What customers say", top or "Straight from Google.", hk) + f'<section class="sec"><div class="wrap"><div class="revs">{cards}</div>'
            f'<div class="row">{btn("Read all reviews on Google", MAPS, "google", "btn", True)}</div></div></section>' + cta_band())
    return doc("reviews.html", f"Reviews | {SHORT}", f"Customer reviews of {SHORT}.", body, crumb=[("Reviews", "reviews.html")])

def faq():
    qs = "".join(f'<details class="rv"><summary>{E(q)}</summary><p>{E(a)}</p></details>' for q, a in FAQ)
    hk = GALLERY[-2] if len(GALLERY) > 1 else HERO
    sch = [{"@context": "https://schema.org", "@type": "FAQPage", "mainEntity": [{"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in FAQ]}]
    body = phero("FAQ", "Questions, answered", "", hk) + f'<section class="sec"><div class="wrap faq">{qs}</div></section>' + cta_band()
    return doc("faq.html", f"FAQ | {SHORT}", f"Answers to common questions about {SHORT}.", body, sch, [("FAQ", "faq.html")])

def contact():
    note = ("This is a design preview, so this form doesn't send anything yet. Please call us." if FORM_MODE == "preview" else "")
    form = f'''<form class="form rv" data-mode="{FORM_MODE}" data-to="{EMAIL or ""}" novalidate><h2>Send a message</h2>
<label>Name<input name="name" autocomplete="name" required></label><label>Phone<input name="phone" type="tel" autocomplete="tel"></label>
<label>How can we help?<textarea name="msg" rows="4" required></textarea></label><button class="btn" type="submit"><span class="lbl">Send</span></button>
<p class="form-note" role="status" hidden>{note}</p></form>'''
    info = f'''<div class="rv"><h2>Get in touch</h2><p class="big"><a href="{TEL}">{E(PHONE)}</a></p>{f'<p><a href="mailto:{EMAIL}">{wbr_email(EMAIL)}</a></p>' if EMAIL else ""}
{f"<ul class=hours>{hours_rows()}</ul>" if HOURS else ""}<p>{btn("Find us on Google", MAPS, "google", "btn btn-ghost", True)}</p></div>'''
    q = f"{ADDRESS['street']}, {ADDRESS['city']}, {ADDRESS['region']}" if ADDRESS else f"{CITY}, {REGION}"
    mp = f'<iframe class="map" title="Map" loading="lazy" src="https://maps.google.com/maps?cid={CID}&output=embed" referrerpolicy="no-referrer-when-downgrade"></iframe>' if CID else ""
    hk = GALLERY[1] if len(GALLERY) > 2 else HERO
    body = phero("Contact", f"Talk to {E(SHORT)}", "", hk) + f'<section class="sec"><div class="wrap two">{info}{form}</div></section><div class="wrap">{mp}</div>'
    return doc("contact.html", f"Contact | {SHORT}", f"Call {SHORT} at {PHONE}.", body, crumb=[("Contact", "contact.html")])

def notfound():
    body = f'<section class="phero nf"><div class="wrap phero-in"><p class="kicker">404</p><h1>Page not found</h1><div class="row">{btn("Back home", "index.html", "arrow", "btn")}</div></div></section>'
    return doc("404.html", f"Page not found | {SHORT}", "Page not found.", body)

pages = {"index.html": home(), "services.html": services(), "about.html": about(), "contact.html": contact(), "404.html": notfound()}
if len(GALLERY) >= 8: pages["gallery.html"] = gallery()
if REVIEWS: pages["reviews.html"] = reviews()
if FAQ: pages["faq.html"] = faq()
if SERVICE_PAGES:
    for s in SERVICES: pages[s["slug"] + ".html"] = svc_page(s)

OUT = "site"
os.makedirs(OUT + "/assets", exist_ok=True)
if os.path.isdir("img"): shutil.copytree("img", OUT + "/img", dirs_exist_ok=True)
for f in ["site.css", "site.js"]: shutil.copy("src/" + f, OUT + "/assets/" + f)
fav = LOGO_SVG or f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 64 64"><rect width="64" height="64" rx="14" fill="{PALETTE["brand"]}"/><text x="32" y="44" font-family="Arial Black,sans-serif" font-size="34" text-anchor="middle" fill="{PALETTE["ink"]}">{E(SHORT[0])}</text></svg>'
open(OUT + "/assets/favicon.svg", "w").write(fav)
for f, h in pages.items():
    if f == "404.html":  # absolute paths so it works at any depth
        h = re.sub(r'(href|src)="(?!https?:|mailto:|tel:|#|data:)([^"]+)"', lambda m: f'{m.group(1)}="/{REPO}/{m.group(2)}"', h)
        h = re.sub(r'srcset="([^"]+)"', lambda m: 'srcset="' + ", ".join(f"/{REPO}/" + x.strip() for x in m.group(1).split(",")) + '"', h)
    open(f"{OUT}/{f}", "w").write(h)
urls = [p for p in pages if p != "404.html"]
open(OUT + "/sitemap.xml", "w").write('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">' + "".join(f'<url><loc>{BASE}{"" if u=="index.html" else u}</loc></url>' for u in urls) + "</urlset>\n")
open(OUT + "/robots.txt", "w").write(f"User-agent: *\nAllow: /\nSitemap: {BASE}sitemap.xml\n")
hrs = "Open 24/7" if HOURS == "24/7" else ("; ".join(f"{d} {a}-{b}" for d, a, b in HOURS) if HOURS else "Not listed")
open(OUT + "/llms.txt", "w").write(f"# {NAME}\n> {LEDE}\n\n- Phone: {PHONE}\n" + (f"- Email: {EMAIL}\n" if EMAIL else "") +
    f"- Location: {(ADDRESS['street']+', '+ADDRESS['city']) if ADDRESS else CITY}, {REGION}\n- Hours: {hrs}\n- Google profile: {MAPS}\n" +
    (f"- Google rating: {RATING} from {RCOUNT} reviews\n" if RATING and RCOUNT else "") + (f"- Service area: {', '.join(AREAS)}\n" if AREAS else "") +
    "\n## Services\n" + "".join(f"- {s['name']}: {s['short']}\n" for s in SERVICES) + "\n## Pages\n" + "".join(f"- {BASE}{'' if u=='index.html' else u}\n" for u in urls))
open(OUT + "/.nojekyll", "w").close()

# ---- guards: build fails on the known repeat mistakes ----
bad = []
old = [re.sub(r"^https?://(www\.)?", "", s).split("/")[0] for s in globals().get("OLD_SITES", [])]
for f in glob.glob(OUT + "/*.html"):
    t = open(f).read(); vis = re.sub(r"<script.*?</script>|<style.*?</style>", "", t, flags=re.S)
    for pat in [r"per their", r"from their (site|website)", r"their website", r"according to", r"please confirm", r"call to confirm", r"unconfirmed", r"lorem", r"\bTODO\b", r"Business Name", r"<figcaption", r'class="[^"]*caption']:
        if re.search(pat, vis, re.I): bad.append((f, pat))
    for d in old:
        if d and d in t: bad.append((f, "links old site " + d))
    if 'name="robots" content="noindex' not in t: bad.append((f, "missing noindex"))
    if f"cid={CID}" not in t: bad.append((f, "missing Google cid link"))
    ids = re.findall(r'\sid="([^"]+)"', t); dup = {i for i in ids if ids.count(i) > 1}
    if dup: bad.append((f, f"duplicate ids {dup}"))
    for k in re.findall(r'src="(?:/[^/]+/)?img/([^"]+?)-\d+\.webp"', t):
        if not os.path.exists(f"img/{k}-800.webp"): bad.append((f, "missing image " + k)); break
names = " ".join(open(f).read() for f in glob.glob(OUT + "/*.html"))
for s in SERVICES:
    if E(s["name"]) not in names: bad.append(("site", "service not shown: " + s["name"]))
print(f"built {len(pages)} pages ->", OUT)
if bad:
    for b in bad: print("GUARD FAIL", *b)
    raise SystemExit(1)
