# facts.py: the ONLY file you fill per client. Every value must come from a real source
# (Google profile, their site, Facebook). Unknown? Use None / [] and the section disappears.
# Sources go in ../notes.md (private), never here as on-page text.

NAME   = "Isle Of Palms Marine"
SHORT  = "Isle of Palms Marine"
REPO   = "isleofpalmsfastdemo2"
BASE   = f"https://rgwebd.github.io/{REPO}/"
TYPE   = "LocalBusiness"
TRADE  = "boat & outboard service"
KICKER = "Factory-trained marine service in Green Cove Springs since 2001"
H1     = "Back on the water|in no time."
LEDE   = "Factory-trained technicians with over 85 years of combined experience keeping Yamaha, Mercury, MerCruiser and Volvo Penta engines running right."
PHONE  = "(904) 215-0909"
EMAIL  = None
ADDRESS = dict(street="3265 US Highway 17", city="Green Cove Springs", region="FL", zip="32043")
CITY, REGION = "Green Cove Springs", "FL"
AREAS  = []
CID    = "14728007235972872979"
GEO    = (30.0231637, -81.7047477)
TZ     = "America/New_York"
HOURS  = [("Mo","08:00","17:00"),("Tu","08:00","17:00"),("We","08:00","17:00"),("Th","08:00","17:00"),("Fr","08:00","17:00")]
RATING, RCOUNT = 4.7, 126
SAMEAS = ["https://www.facebook.com/IsleOfPalmsOfOrangeParkInc"]
OWNER  = None

PALETTE = dict(bg="#071a2b", ink="#f1f6f9", paper="#f3f6f7", text="#0e2233", brand="#0b5f8a", accent="#ffb347", muted="#5f7487")
FONTS   = dict(display="Bebas Neue", body="Manrope")   # Google Fonts family names
LOGO_SVG = None   # inline SVG string of their (cleaned) logo; None -> typographic wordmark

# Photos: keys are files in img/ made by tools/photos.py (e.g. "p01"). Hero must be >=1600px wide.
HERO    = "p01"
ABOUT_PHOTO = "p02"
GALLERY = ["p01","p03","p02","p05","p06","p09","p07","p10","p04","p11","p08","p12"]      # list of keys; Gallery page appears when len >= 8

# Services
SERVICE_PAGES = True
SERVICES = [
  dict(name="Outboard Service & Repair", slug="outboard-service-repair", short="Routine maintenance, troubleshooting and running-issue repairs for Yamaha, Mercury, MerCruiser and Volvo Penta.", photo="p08",
       body=["When you're invested in keeping your boat in great working order for years to come, you need knowledge and skill you can count on. Our highly trained technicians maintain and service Yamaha, Mercury, MerCruiser and Volvo Penta engines so you get the most out of your purchase.",
             "We're boating enthusiasts too, and we know your priority is getting out on the water. We have the equipment and experience to get your boat in prime shape, whether your goal is fishing or cruising, and we'll get you in and out of the shop in an efficient and timely manner."],
       includes=["Routine maintenance", "Troubleshooting and diagnosis", "Running-issue repairs", "Yamaha, Mercury, MerCruiser and Volvo Penta"]),
  dict(name="Repowers & Outboard Motors", slug="repowers-outboards", short="New and pre-owned outboard motors, and full repowers done by factory-trained techs.", photo="p03",
       body=["Ready for more dependable power? We carry new and pre-owned outboard motors and handle repowers in our own shop.",
             "Our technicians are factory trained, and our team includes a Master Mercury Mechanic who is also a Master Yamaha Technician, so your new engine is rigged and set up the right way."],
       includes=["New outboard motors", "Pre-owned outboard motors", "Repowers", "Yamaha and Mercury expertise"]),
  dict(name="Fuel Injector Cleaning", slug="fuel-injector-cleaning", short="Fuel injector cleaning and flow testing in Green Cove Springs. Don't buy new injectors; let us get yours back into spec.", photo="p07",
       body=["Problems can start with even a slight buildup of deposits. Because the injector orifice is so small, it doesn't take much to restrict the flow of fuel or disrupt the spray pattern. For good combustion, injectors must produce a fine cone-shaped mist; wear or deposits create streamers of liquid fuel that burn poorly and cause hesitation, emissions and performance problems.",
             "Injectors are mounted by configuration, top supply or side supply, and tested for spray uniformity. We vary rotation speed and pulse width to simulate real running conditions and measure the minimum open pulse width to compare injectors from the same engine. Reverse flush can clean top-supply injectors and filters completely.",
             "Each injector is then individually leak tested to spec, and fuel flow is tested at constant injection, idle, intermediate and high speed, speed changes and pulse-width changes."],
       includes=["Spray uniformity testing", "Reverse flush cleaning", "Individual leak testing", "Flow testing across speed ranges"]),
  dict(name="Electronics & Power-Pole Installs", slug="electronics-installs", short="Garmin, Humminbird, Lowrance and Fusion electronics, trolling motors and Power-Pole installs.", photo="p11",
       body=["As a full-service boat shop, we install the gear that makes a day on the water better: fish finders and chartplotters, marine audio, trolling motors and shallow-water anchors.",
             "We install Garmin, Humminbird, Lowrance and Fusion electronics, trolling motors and Power-Poles, wired cleanly and set up so they're ready to use."],
       includes=["Garmin, Humminbird and Lowrance electronics", "Fusion marine audio", "Trolling motors", "Power-Pole installs"]),
  dict(name="The Proper Prop", slug="propellers", short="Help finding the perfect propeller for how you run your boat.", photo="p04",
       body=["It's hard to overstate the importance of running the right propeller, whether you're a top professional angler or a weekend recreation warrior. Your propeller is where it all comes together: where technology meets the water and power becomes performance.",
             "Understanding the basic science behind propeller design helps you choose the prop that best suits your needs and meets your expectations on the water, for a richer, more satisfying boating experience. We'll help you find it."],
       includes=["Prop selection help", "Performance and cruising setups", "Fishing setups"]),
  dict(name="Fiberglass, Gelcoat & Detailing", slug="fiberglass-detailing", short="Fiberglass and gelcoat repairs, plus detailing to bring your boat back to its best.", photo="p10",
       body=["Dings, cracks and worn finishes happen. We make fiberglass and gelcoat repairs and can have your boat detailed while it's in the shop.",
             "One stop for the engine, the electronics and the finish, so you can get back to the water activities you enjoy."],
       includes=["Fiberglass repairs", "Gelcoat repairs", "Boat detailing"]),
]
WHY   = [("Factory-trained technicians", "Over 85 years of combined experience on today's marine engines."),
         ("Mercury Marine CSI Award", "Recognized by Mercury Marine for customer satisfaction five consecutive years."),
         ("Master-level certifications", "A Master Mercury Mechanic who is also a Master Yamaha Technician."),
         ("The Three T's", "Talent, Technique and Tools, including Mercury's CDS diagnostic system with G3 software.")]
STATS = [(2001, "", "In operation since"), (85, "+", "Years combined experience"), (4, "", "Engine brands we service")]
ABOUT = ["Isle of Palms Marine has been in operation since 2001, and we're happy to have customers who still enjoy our service from our very first year.",
         "Our factory-trained technicians bring over 85 years of combined experience. We're the proud recipient of the Mercury Marine CSI Award five consecutive years, and our team includes a Master Mercury Mechanic who is also a Master Yamaha Technician.",
         "We call it The Three T's: Talent, Technique and Tools. Our commitment to Mercury means yearly investment in the specialized equipment their engines require, plus updates to their Computer Diagnostic System (CDS) and the newest G3 diagnostic software. Mercury's point-of-use visual tool indexing system now covers nearly half a wall in our shop, so the right tool is always within reach.",
         "You'll find us one mile south of Knights Marina in Green Cove Springs, across the street from Winn-Dixie."]
REVIEWS = [("Clyde Beaugrand AAI, AIS", "Want to give a shout out to Jack and his team at Isle of Palms. I had some issues with my Power Pole that they took care of in short order and at a fair price. I live in Jax and have been using one of the large marina/shops on the intracoastal and I'll only use I of P from here on out. I'll gladly make the drive to OP from here on out for their great service, communication, and fair prices for all my boat/engine repair needs."),
           ("Amber Wood", "After a treacherous year of getting nowhere with another company, we finally brought our boat here\u2014and we couldn\u2019t be more grateful that we did. From the beginning, they were kind, courteous, professional, and genuinely helpful. Most importantly, they were able to solve the problem. They discovered that the previous company had improperly repaired the motors, which had caused numerous additional issues. Not only did they correct the problems and finally get our boat running properly, but they also documented and saved evidence of the previous improper repairs so we could take it back to that company and try to recover the money we had spent. After a full year of wasted time, money, and frustration, we finally have our boat back. We truly can\u2019t thank them enough for their professionalism, honesty, and willingness to go above and beyond for us."),
           ("Breanne Blair", "If you\u2019re looking for reliable, high-quality marine services backed by exceptional customer service, this is the place to go. They initially estimated a two-week wait to get our boat in, but pleasantly surprised us by calling after just one week to schedule the drop-off. We dropped our boat off on Monday and had it back by Wednesday. The turnaround time was impressive, and the quality of the work exceeded our expectations. The entire team was professional, communicative, and easy to work with throughout the process. I highly recommend them and will definitely be returning for any future marine service needs.")]
FAQ   = [("What engines do you service?", "Our technicians maintain and service Yamaha, Mercury, MerCruiser and Volvo Penta engines."),
         ("Where are you located?", "3265 US Highway 17 in Green Cove Springs, one mile south of Knights Marina and across the street from Winn-Dixie."),
         ("What are your hours?", "Monday through Friday, 8:00 am to 5:00 pm. We're closed Saturday and Sunday."),
         ("Can you clean my fuel injectors instead of replacing them?", "Yes. We clean and flow test fuel injectors, including spray uniformity, leak and flow testing, to get yours back into spec."),
         ("Do you install electronics?", "Yes. We install Garmin, Humminbird, Lowrance and Fusion electronics, trolling motors and Power-Poles."),
         ("How do I schedule service?", "Call us at (904) 215-0909 and we'll be happy to help you make an appointment.")]
MARQUEE = ["Yamaha", "Mercury", "MerCruiser", "Volvo Penta", "Repowers", "Fuel injector cleaning", "Power-Pole", "Garmin", "Humminbird", "Lowrance", "Props", "Gelcoat"]
SIGNATURE_HTML = ""
FORM_MODE = "preview" # "preview" sends nothing (demo default); "mailto" only when the client approves
INTRO  = "shutter"   # opening animation on Home (once per session, click/Esc skips): "curtain" | "shutter" | "lights" | None
PROCESS = [("Call or stop by", "Reach us at (904) 215-0909, Monday to Friday, 8 to 5, and we\u2019ll set up your appointment."), ("Drop off at the shop", "3265 US Highway 17, one mile south of Knights Marina, across from Winn-Dixie."), ("Factory-trained diagnosis", "The right tools and Mercury CDS G3 diagnostics pinpoint the problem."), ("Back on the water", "Efficient, timely service so you can get back to fishing or cruising.")]         # [("Step title","What happens")] from their real process -> scroll-drawn timeline on Home
OLD_SITES = ["isleofpalmsmarine.com"]       # their current domain(s): build fails if the demo links to them

# ---- Signature: helm console gauges (ported from the garyscarcraft gauge cluster, re-skinned as a boat helm) ----
import math as _m
def _gauge(v, mx, lbl, dec=0, suffix="", unit=""):
    t = ""
    for k in range(25):
        a = _m.radians(-120 + 240 * k / 24 - 90); r1 = 88; r2 = 78 if k % 4 == 0 else 82
        t += f'<line class="tick{" mj" if k%4==0 else ""}" x1="{110+r1*_m.cos(a):.1f}" y1="{110+r1*_m.sin(a):.1f}" x2="{110+r2*_m.cos(a):.1f}" y2="{110+r2*_m.sin(a):.1f}"/>'
    def pt(d, r=96): a = _m.radians(d - 90); return f"{110+r*_m.cos(a):.1f} {110+r*_m.sin(a):.1f}"
    arc = f"M{pt(-120)} A96 96 0 1 1 {pt(120)}"
    return (f'<div class="hg-g" data-v="{v}" data-max="{mx}" data-dec="{dec}"><svg viewBox="0 0 220 175" aria-hidden="true">'
            f'<path class="arc" d="{arc}"/><path class="val" d="{arc}" pathLength="1" stroke-dasharray="1" stroke-dashoffset="1"/>{t}'
            f'<g class="needle"><path d="M106 112 L110 30 L114 112 Z"/></g><circle class="hub" cx="110" cy="110" r="11"/>'
            f'<text class="unit" x="110" y="150" text-anchor="middle">{unit}</text></svg>'
            f'<div class="read"><span class="num">{v:.{dec}f}</span>{suffix}</div><div class="lbl">{lbl}</div></div>')
def _odo(year, lbl):
    cols = "".join(f'<span class="d"><span class="col" data-d="{c}">' + "".join(f"<b>{n}</b>" for n in range(10)) + "</span></span>" for c in str(year))
    return f'<div class="hg-g hg-odo"><div class="odo" aria-hidden="true">{cols}</div><span class="sr">{year}</span><div class="lbl">{lbl}</div></div>'
SIGNATURE_HTML = f'''<section class="helm" id="helm" aria-label="Isle of Palms Marine by the numbers">
<div class="helm-wake" aria-hidden="true"><svg viewBox="0 0 1440 120" preserveAspectRatio="none"><path class="w1" d="M0 60 Q180 20 360 60 T720 60 T1080 60 T1440 60 V120 H0Z"/><path class="w2" d="M0 75 Q180 40 360 75 T720 75 T1080 75 T1440 75 V120 H0Z"/></svg></div>
<div class="wrap"><div class="sec-h rv"><p class="kicker">At the helm</p><h2 class="split">Read the gauges.</h2><p class="sub">Real numbers from our customers, our shop floor and Mercury Marine.</p></div>
<div class="helm-dash">
{_gauge(4.7, 5, "Google rating", 1, "<small>/5</small>", "RATING")}
{_gauge(126, 150, "Google reviews", 0, "", "REVIEWS")}
{_gauge(85, 100, "Years combined experience", 0, "<small>+</small>", "YEARS")}
{_odo(2001, "Keeping boats running since")}
</div>
<div class="helm-badges rv"><span>Mercury Marine CSI Award &middot; five consecutive years</span><span>Master Mercury Mechanic &amp; Master Yamaha Technician</span><span>Mercury CDS G3 diagnostics</span></div></div>
<style>
.helm{{position:relative;background:radial-gradient(120% 90% at 50% 0%,#11324d 0%,var(--bg) 60%);color:var(--ink);padding:110px 0 120px;overflow:hidden}}
.helm-wake{{position:absolute;left:0;right:0;bottom:0;height:120px;pointer-events:none}}.helm-wake svg{{width:200%;height:100%;display:block;animation:wake 18s linear infinite}}
.helm-wake .w1{{fill:rgba(41,196,216,.10)}}.helm-wake .w2{{fill:rgba(41,196,216,.07);animation:wake2 11s ease-in-out infinite alternate}}
@keyframes wake{{to{{transform:translateX(-50%)}}}}@keyframes wake2{{to{{transform:translateY(10px)}}}}
.helm .sec-h{{text-align:center;margin-inline:auto}}.helm .sec-h .sub{{margin-inline:auto}}
.helm-dash{{display:grid;grid-template-columns:repeat(4,1fr);gap:22px;margin-top:38px;padding:28px;border-radius:28px;background:linear-gradient(180deg,#0d2236,#081625);border:1px solid rgba(255,255,255,.08);box-shadow:inset 0 2px 0 rgba(255,255,255,.05),0 30px 80px rgba(0,0,0,.45)}}
.hg-g{{min-width:0;padding:22px 16px;border-radius:50% 50% 22px 22px/38% 38% 22px 22px;background:radial-gradient(circle at 50% 38%,#16304a,#07111c 72%);border:2px solid #2a4a66;box-shadow:inset 0 0 0 6px #0b1a29,inset 0 0 0 8px rgba(190,215,235,.25);text-align:center}}
.hg-g svg{{width:100%;max-width:210px;margin:0 auto;display:block;overflow:visible}}
.hg-g .tick{{stroke:#46637c;stroke-width:2}}.hg-g .tick.mj{{stroke:#d8e6f0;stroke-width:3}}
.hg-g .arc{{fill:none;stroke:rgba(255,255,255,.08);stroke-width:10}}
.hg-g .val{{fill:none;stroke:#29c4d8;stroke-width:10;stroke-linecap:round;filter:drop-shadow(0 0 7px rgba(41,196,216,.85));transition:stroke-dashoffset 2.2s cubic-bezier(.3,1,.4,1)}}
.hg-g .needle{{transform-origin:110px 110px;transform:rotate(-120deg);transition:transform 2.2s cubic-bezier(.3,1.4,.4,1)}}.hg-g .needle path{{fill:var(--accent)}}
.hg-g .hub{{fill:#d6e2ea;stroke:#06101a;stroke-width:3}}.hg-g .unit{{font:700 10px var(--fb);letter-spacing:.2em;fill:#6f8ba3}}
.hg-g .read{{font:400 clamp(34px,3.4vw,48px)/1 var(--fd);margin-top:-14px;color:#fff}}.hg-g .read small{{font-size:.5em;color:#8fb0c8}}
.hg-g .lbl{{font:700 11.5px/1.4 var(--fb);letter-spacing:.14em;text-transform:uppercase;color:#8fb0c8;margin-top:8px}}
.hg-odo{{display:flex;flex-direction:column;justify-content:center;align-items:center}}
.odo{{display:inline-flex;gap:5px;font:700 clamp(30px,3vw,42px)/1 ui-monospace,Menlo,monospace;margin:10px 0 6px}}
.odo .d{{width:.8em;height:1.25em;overflow:hidden;background:linear-gradient(#03080d,#132a3f 50%,#03080d);border-radius:6px;border:1px solid #2a4a66}}
.odo .col{{display:flex;flex-direction:column;transition:transform 2.4s cubic-bezier(.2,.8,.2,1)}}.odo .col b{{height:1.25em;display:grid;place-items:center;color:#eef6fb}}.odo .d:last-child b{{color:#29c4d8}}
.sr{{position:absolute;width:1px;height:1px;overflow:hidden;clip:rect(0 0 0 0)}}
.helm-badges{{display:flex;flex-wrap:wrap;justify-content:center;gap:10px;margin-top:28px}}.helm-badges span{{padding:.55em 1.1em;border-radius:999px;border:1px solid rgba(41,196,216,.35);background:rgba(41,196,216,.08);font-size:.9rem}}
@media (max-width:900px){{.helm-dash{{grid-template-columns:1fr 1fr;padding:16px;gap:12px}}.hg-g{{padding:14px 8px}}.hg-g .read{{font-size:30px}}.helm{{padding:80px 0 100px}}}}
@media (prefers-reduced-motion:reduce){{.helm-wake svg,.helm-wake .w2{{animation:none}}.hg-g .needle,.hg-g .val,.odo .col{{transition:none}}}}
</style>
<script>(()=>{{const RM=matchMedia('(prefers-reduced-motion: reduce)').matches;
const run=g=>{{if(g.classList.contains('hg-odo')){{g.querySelectorAll('.col').forEach(c=>c.style.transform=`translateY(-${{+c.dataset.d*1.25}}em)`);return}}
const v=+g.dataset.v,mx=+g.dataset.max,dec=+g.dataset.dec,f=Math.min(1,v/mx),n=g.querySelector('.needle'),val=g.querySelector('.val'),out=g.querySelector('.num');
n.style.transform=`rotate(${{-120+240*f}}deg)`;val.style.strokeDashoffset=String(1-f);if(RM){{out.textContent=v.toFixed(dec);return}}
const t0=performance.now();const st=t=>{{const p=Math.min(1,(t-t0)/2000),e=1-Math.pow(1-p,3);out.textContent=(v*e).toFixed(dec);if(p<1)requestAnimationFrame(st);else out.textContent=v.toFixed(dec)}};requestAnimationFrame(st)}};
const gs=document.querySelectorAll('.hg-g');if(!('IntersectionObserver' in window)||RM){{gs.forEach(run);return}}
const io=new IntersectionObserver(es=>es.forEach(e=>{{if(e.isIntersecting){{run(e.target);io.unobserve(e.target)}}}}),{{threshold:.35}});gs.forEach(g=>io.observe(g))}})();</script>
</section>'''
