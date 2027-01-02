#!/usr/bin/env python3
"""Builds the static brokendowninfrance.co.uk site into ../site/.

Edit the CONFIG block, then run:  python3 build.py
"""
import hashlib
import re
import json
from urllib.parse import quote
import os
import shutil
from datetime import date

import guides
import places  # noqa: F401  adds town, road and problem pages to guides.GUIDES
import services  # noqa: F401  adds the service pages
import more_faqs

more_faqs.add()

# ---------------------------------------------------------------- CONFIG
DOMAIN = "brokendowninfrance.co.uk"
BRAND = "Faster Recovery"
BRAND_LINE = "France to UK"
PHONE_DISPLAY = "+33 7 59 08 70 53"
PHONE_TEL = "+33759087053"
WHATSAPP = "33759087053"            # WhatsApp line (French mobile)
WHATSAPP_DISPLAY = "+33 7 59 08 70 53"
WA_TEXT = "Hi, I've broken down in France. Vehicle: ... Location: ... People with me: ... UK postcode: ..."
# Leave PRICES empty until real route costs are known, e.g.
# {"Calais / Dunkirk": 450, "Paris area": 650}
PRICES = {}
# -----------------------------------------------------------------------

BASE = f"https://www.{DOMAIN}"
HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "out")  # build output; copy its contents to the repo root
ASSETS = os.path.join(HERE, "assets")
TODAY = date.today()
GOV_TARIFFS = "https://www.service-public.gouv.fr/particuliers/vosdroits/F11056?lang=en"
# Motorway tow rates: new ones apply every 1 January. 2027 = order of 23 December 2026.
# Night, weekend and bank holiday = day rate + 50%.
TARIFF_YEAR = 2027
TOW_LIGHT = 155.61   # on-site repair, or tow up to 1.8 t gross weight
TOW_HEAVY = 192.41   # tow, over 1.8 t and under 3.5 t


def eur(x):
    return "€" + f"{x + 1e-9:.2f}".replace(".00", "")


N_LIGHT, N_HEAVY = eur(TOW_LIGHT * 1.5), eur(TOW_HEAVY * 1.5)
D_LIGHT, D_HEAVY = eur(TOW_LIGHT), eur(TOW_HEAVY)

NAV = [
    ("/", "Home"),
    ("/price-guide/", "Prices"),
    ("/how-it-works/", "How it works"),
    ("/no-european-breakdown-cover/", "No cover?"),
    ("/guides/", "Guides"),
    ("/faq/", "FAQ"),
]
WHERE = [
    ("/broken-down-calais-dunkirk/", "Calais & Dunkirk"),
    ("/broken-down-paris/", "Paris"),
    ("/broken-down-normandy-brittany/", "Normandy & Brittany"),
    ("/broken-down-bordeaux-dordogne/", "Bordeaux & Dordogne"),
    ("/broken-down-south-of-france/", "South of France"),
    ("/broken-down-french-alps/", "French Alps"),
    ("/broken-down-french-motorway/", "On a French motorway"),
    ("/motorhome-caravan-recovery-france/", "Motorhome or caravan"),
    ("/motorbike-broken-down-france/", "Motorbike"),
    ("/van-recovery-france-to-uk/", "Van"),
    ("/car-left-in-france/", "Already home, car in France"),
]

SERVICE = {
    "@type": "Service",
    "serviceType": "Vehicle recovery and repatriation from France to the UK",
    "provider": {"@type": "Organization", "name": f"{BRAND} – {BRAND_LINE}", "url": BASE + "/", "telephone": PHONE_DISPLAY},
    "areaServed": [{"@type": "Country", "name": "France"}, {"@type": "Country", "name": "United Kingdom"}],
    "availableChannel": {"@type": "ServiceChannel", "servicePhone": {"@type": "ContactPoint", "telephone": PHONE_DISPLAY, "contactType": "customer service", "availableLanguage": "English", "hoursAvailable": "Mo-Su 00:00-23:59"}},
}

PAGES = []  # (path) for sitemap
PROBLEMS = []


LASTMOD_FILE = os.path.join(HERE, "lastmod.json")
LASTMOD = json.load(open(LASTMOD_FILE)) if os.path.exists(LASTMOD_FILE) else {}


def page_date(path, content):
    """The day this page's content last really changed, so the sitemap stays honest."""
    digest = hashlib.sha256(content.encode()).hexdigest()[:16]
    if LASTMOD.get(path, {}).get("hash") != digest:
        LASTMOD[path] = {"hash": digest, "date": TODAY.isoformat()}
    return date.fromisoformat(LASTMOD[path]["date"])


def wa():
    return f"https://wa.me/{WHATSAPP}?text={quote(WA_TEXT)}"


def cta(big=True):
    cls = "cta hero-cta big" if big else "cta hero-cta"
    return f'''<div class="{cls}">
  <a class="btn wa" href="{wa()}">WhatsApp us</a>
  <a class="btn call" href="tel:{PHONE_TEL}"><span class="btn-l">Call us 24/7</span><span class="btn-n">{PHONE_DISPLAY}</span></a>
  <button class="btn loc" type="button" data-wa="{WHATSAPP}">Send my location on WhatsApp</button>
</div>'''


# changes whenever the styles or script do, so phones never mix an old look with a new page
ASSET_V = hashlib.md5(b"".join(open(os.path.join(HERE, "assets", f), "rb").read() for f in ("styles.css", "locate.js", "tools.js"))).hexdigest()[:8]


def motorway_panel():
    """Opens from the "On a motorway?" buttons on every page (locate.js). Without JavaScript they link to the guide."""
    return f'''<aside aria-label="Motorway help"><a class="mw-tab" href="/broken-down-french-motorway/" data-mw><span class="rd">A</span> On a motorway?</a></aside>
<dialog id="mw" class="mw" aria-labelledby="mw-h">
  <button class="mw-x" type="button" aria-label="Close">×</button>
  <p class="mw-h" id="mw-h">On a French motorway? Do this first</p>
  <ol class="steps">
    <li><strong>Get everyone behind the barrier.</strong> Hazards on, hi-vis on, out on the side away from the traffic.</li>
    <li><strong>Use the orange phone, or dial 112.</strong> Give the motorway number, your direction and the kilometre number on the small roadside sign.</li>
    <li><strong>Let the approved company tow you off.</strong> By law, nobody else can. Ask for the garage's name and phone number.</li>
    <li><strong>Then call us.</strong> We collect from that garage and bring the vehicle home.</li>
  </ol>
  <div class="cta"><a class="btn sos" href="tel:112">Dial 112</a><a class="btn wa" href="{wa()}">WhatsApp</a><a class="btn call" href="tel:{PHONE_TEL}">Call us</a></div>
  <p><a href="/broken-down-french-motorway/">What it costs and what happens next</a></p>
</dialog>'''


COVERAGE = [
    ("Calais and the north", ["/broken-down-calais-dunkirk/", "/broken-down-boulogne-le-touquet/", "/broken-down-lille/", "/broken-down-arras/"]),
    ("Paris and the east", ["/broken-down-paris/", "/broken-down-reims/", "/broken-down-troyes/", "/broken-down-dijon-beaune/"]),
    ("Normandy and Brittany", ["/broken-down-normandy-brittany/", "/broken-down-rouen/", "/broken-down-caen-bayeux/", "/broken-down-cherbourg/", "/broken-down-saint-malo/"]),
    ("The Loire and south-west", ["/broken-down-le-mans/", "/broken-down-tours/", "/broken-down-bordeaux-dordogne/"]),
    ("The Alps and the south", ["/broken-down-french-alps/", "/broken-down-lyon/", "/broken-down-south-of-france/", "/broken-down-nice-cannes/"]),
]
ROADS = [("A26", "Calais to Troyes", "/a26-breakdown/"), ("A16", "Dunkirk to Paris", "/a16-breakdown/"),
         ("A10", "Paris to Bordeaux", "/a10-breakdown/"), ("A6 A7", "Paris to Marseille", "/a6-a7-breakdown/")]


def coverage():
    names = {**dict(WHERE), **{g["path"]: g["crumb"] for g in guides.GUIDES}}
    listed = {u for _, us in COVERAGE for u in us} | {u for _, _, u in ROADS}
    missing = [g["path"] for g in guides.GUIDES if g["kind"] in ("road", "town") and g["path"] not in listed]
    if missing:
        PROBLEMS.append(f"homepage coverage is missing {missing}")
    cards = "".join(f'<div class="area"><h3>{t}</h3><ul>' + "".join(f'<li><a href="{u}">{names[u]}</a></li>' for u in us) + "</ul></div>"
                    for t, us in COVERAGE)
    roads = "".join('<a class="road" href="' + u + '">' + "".join(f'<span class="rd">{n}</span>' for n in num.split())
                    + f"<span>{t}</span></a>" for num, t, u in ROADS)
    return f'<div class="roads">{roads}</div><div class="areas">{cards}</div>'


def quote_form():
    """Fills in a WhatsApp message on the visitor's phone. Nothing is stored or sent to the site."""
    return f'''<h2 id="quote">Get your price on WhatsApp</h2>
<form class="quote" action="https://wa.me/{WHATSAPP}" method="get" data-wa="{WHATSAPP}">
  <label>Vehicle <input name="Vehicle" required placeholder="Make, model and year" autocomplete="off"></label>
  <label>Where is it in France? <input name="Where" required placeholder="Town, garage or road" autocomplete="off"></label>
  <label>UK postcode it's going to <input name="Going to" required placeholder="For example BN1 1AA" autocomplete="postal-code"></label>
  <label>What state is it in? <select name="Condition"><option>Won't drive, but rolls and steers</option><option>Won't roll or steer</option><option>Accident damage</option><option>It still drives</option><option>Not sure</option></select></label>
  <label>How many people need to get home? <select name="People to bring home"><option>None, just the vehicle</option><option>1</option><option>2</option><option>3</option><option>4</option><option>5 or more</option></select></label>
  <label>How soon? <select name="How soon"><option>As soon as possible</option><option>I can wait if it costs less</option></select></label>
  <button class="btn wa" type="submit">Open WhatsApp with these details</button>
  <p class="small">This writes the message for you. You can read it and add photos before you send it.</p>
</form>'''


# Real finished jobs only, newest first. The homepage section stays hidden until there are some.
# ("Audi A4", "Lyon", "Leeds", "March 2027")
JOBS = []


def jobs_html():
    if not JOBS:
        return ""
    return "<section><h2>Recently brought home</h2><ul>" + "".join(
        f"<li><strong>{v}</strong>: collected in {a}, delivered to {z}, {when}</li>" for v, a, z, when in JOBS) + "</ul></section>"


def page(path, title, description, h1, body, crumb=None, extra_schema=None, index=True, lead=""):
    # SEO guardrails: Google shows ~60 chars of title, ~155 of description.
    if len(title) > 60:
        PROBLEMS.append(f"{path}: title {len(title)} chars")
    if not 110 <= len(description) <= 158:
        PROBLEMS.append(f"{path}: description {len(description)} chars")

    # long pages get a one-line menu that opens on tap
    if path != "/":
        heads = []

        def head(m):
            text = re.sub("<[^>]+>", "", m[2])
            found = re.search(r'id="([^"]+)"', m[1])
            hid = found[1] if found else re.sub(r"[^a-z0-9]+", "-", text.lower()).strip("-")[:50]
            heads.append((hid, text))
            return f'<h2 id="{hid}">{m[2]}</h2>' if not found else m[0]
        # headings inside boxes keep their place but stay out of the menu
        body = re.sub(r"<h2([^>]*)>(.*?)</h2>", head, body)
        if len({h for h, _ in heads}) != len(heads):
            PROBLEMS.append(f"{path}: two headings share an id")
        if len(heads) >= 7 and path != "/guides/":
            menu = "".join(f'<li><a href="#{h}">{t}</a></li>' for h, t in heads)
            first = body.index(f'<h2 id="{heads[0][0]}"')
            body = body[:first] + f'<details class="toc"><summary>What\'s on this page</summary><ul>{menu}</ul></details>\n' + body[first:]

    url = BASE + path
    updated = page_date(path, title + description + h1 + lead + body)
    nav = "".join(f'<a href="{u}"{" aria-current=\"page\"" if u == path else ""}>{t}</a>' for u, t in NAV)
    where = "".join(f'<li><a href="{u}">{t}</a></li>' for u, t in WHERE if u != path)

    schema = [{"@context": "https://schema.org", **SERVICE, "url": url}]
    if crumb:
        schema.append({
            "@context": "https://schema.org", "@type": "BreadcrumbList",
            "itemListElement": [
                {"@type": "ListItem", "position": 1, "name": "Home", "item": BASE + "/"},
                {"@type": "ListItem", "position": 2, "name": crumb, "item": url},
            ],
        })
    else:
        schema.append({"@context": "https://schema.org", "@type": "WebSite", "name": f"{BRAND} – {BRAND_LINE}", "url": BASE + "/"})
    schema += extra_schema or []
    ld = "".join(f'<script type="application/ld+json">{json.dumps(s, ensure_ascii=False)}</script>\n' for s in schema)

    crumbs_html = f'<p class="crumbs"><a href="/">Home</a> › {crumb}</p>' if crumb else ""
    robots = "index,follow" if index else "noindex,follow"
    canonical = f'<link rel="canonical" href="{url}">\n<link rel="alternate" hreflang="en-GB" href="{url}">\n<link rel="alternate" hreflang="x-default" href="{url}">' if index else ""

    # Google Search Console ownership tag: homepage only. Keep it, or verification lapses.
    verify = '\n<meta name="google-site-verification" content="kZA1sCAzx2rw5yAc0ZQglTAfWlb6B_92KoUG-O8Y1KE" />' if url == BASE + "/" else ""

    html = f'''<!DOCTYPE html>
<html lang="en-GB">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">{verify}
<title>{title}</title>
<meta name="description" content="{description}">
<meta name="robots" content="{robots}">
{canonical}
<meta property="og:type" content="website">
<meta property="og:site_name" content="{BRAND} – {BRAND_LINE}">
<meta property="og:title" content="{title}">
<meta property="og:description" content="{description}">
<meta property="og:url" content="{url}">
<meta property="og:image" content="{BASE}/og.png">
<meta property="og:locale" content="en_GB">
<meta name="twitter:card" content="summary_large_image">
<meta name="theme-color" content="#0e1626">
<link rel="icon" href="/favicon.svg" type="image/svg+xml">
<link rel="apple-touch-icon" href="/apple-touch-icon.png">
<link rel="preload" href="/barlow-condensed-700.woff2" as="font" type="font/woff2" crossorigin>
<link rel="preload" href="/barlow-400.woff2" as="font" type="font/woff2" crossorigin>
<link rel="stylesheet" href="/styles.css?v={ASSET_V}">
<script async src="https://www.googletagmanager.com/gtag/js?id=AW-18517785509"></script>
<script>window.dataLayer=window.dataLayer||[];function gtag(){{dataLayer.push(arguments);}}gtag('js',new Date());gtag('config','AW-18517785509');</script>
<script src="/locate.js?v={ASSET_V}" defer></script>
{ld}</head>
<body>
<a class="skip" href="#main">Skip to content</a>
<header class="top">
  <div class="wrap top-in">
    <a class="logo" href="/" aria-label="{BRAND} home">
      <svg class="mark" viewBox="0 0 40 44" aria-hidden="true"><path d="M4 4h32v22c0 8-7 13-16 16C11 39 4 34 4 26z" fill="#1d4f9c" stroke="#fff" stroke-width="2.5"/><path d="M12 25h16M20 15v16" stroke="#fff" stroke-width="3" stroke-linecap="round"/></svg>
      <span class="logo-txt"><strong>{BRAND}</strong><span>France to UK recovery</span></span>
    </a>
    <a class="toptel" href="tel:{PHONE_TEL}"><span class="toptel-l">Call 24/7</span> <span class="toptel-n">{PHONE_DISPLAY}</span></a>
  </div>
  <nav class="nav" aria-label="Main"><div class="wrap">{nav}</div></nav>
</header>
<main id="main">
<section class="sign{' sign-home' if path == '/' else ''}">
  <div class="wrap"><div class="sign-panel">
    {crumbs_html}
    <h1>{h1}</h1>
    {lead}
  </div></div>
</section>
<div class="wrap content">
{body}
<p class="updated">Last updated {updated.strftime("%B %Y")}</p>
</div>
</main>
<footer>
  <div class="wrap foot">
    <div>
      <p class="foot-h">Broken down somewhere in France?</p>
      <ul class="where">{where}</ul>
    </div>
    <div>
      <p class="foot-h">Call us, day or night</p>
      <p><a class="foot-tel" href="tel:{PHONE_TEL}">{PHONE_DISPLAY}</a></p>
      <p>English-speaking team, 24 hours a day, 7 days a week.</p>
    </div>
  </div>
  <p class="wrap small">© {TODAY.year} {BRAND}. Roadside recovery in France is carried out by vetted local partners; we arrange the transport home to the UK.</p>
</footer>
<aside class="sticky" aria-label="Contact us">
  <a class="btn wa" href="{wa()}">WhatsApp</a>
  <a class="btn call" href="tel:{PHONE_TEL}">Call 24/7</a>
<a class="btn sos" href="/broken-down-french-motorway/" data-mw>Motorway?</a></aside>
{motorway_panel()}
</body>
</html>
'''
    target = os.path.join(OUT, "index.html") if path == "/" else (
        os.path.join(OUT, "404.html") if path == "/404" else os.path.join(OUT, path.strip("/"), "index.html"))
    os.makedirs(os.path.dirname(target), exist_ok=True)
    with open(target, "w", encoding="utf-8") as f:
        f.write(html)
    if index:
        PAGES.append(path)


def faq_block(faqs):
    html = "".join(f'<details class="q"><summary><h3>{q}</h3></summary><p>{a}</p></details>' for q, a in faqs)
    schema = {"@context": "https://schema.org", "@type": "FAQPage",
              "mainEntity": [{"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in faqs]}
    return html, schema


INCLUDED = '''<ul class="ticks">
  <li>Collection from where your vehicle is in France</li>
  <li>The Channel crossing, by ferry or tunnel</li>
  <li>French motorway tolls</li>
  <li>The crossing paperwork</li>
  <li>Delivery to your home or garage in the UK</li>
  <li>Insurance while we transport it</li>
</ul>'''

STEPS = '''<ol class="steps">
  <li><strong>Call or WhatsApp us.</strong> A team member takes your location, your vehicle details and how many people are with you.</li>
  <li><strong>Get one fixed price.</strong> We quote for the whole job before anything happens. Nothing moves until you say yes.</li>
  <li><strong>A local truck collects in France.</strong> We send a recovery partner near you and give you the driver's details.</li>
  <li><strong>Your vehicle comes home.</strong> We bring it across the Channel and deliver it to your door, with updates by phone or WhatsApp.</li>
</ol>'''

MOTORWAY_RULE = (f'On French motorways (autoroutes) and expressways, only an approved breakdown company may tow you, '
                 f'at a price set by the French government. In {TARIFF_YEAR} a tow costs {D_LIGHT} if your vehicle\'s maximum loaded weight is 1.8 tonnes or less, '
                 f'and {D_HEAVY} from there up to 3.5 tonnes. It\'s 50% more from 6pm to 8am, at weekends and on bank holidays '
                 f'(<a href="{GOV_TARIFFS}" rel="nofollow">French government rules</a>).')
RATE_LINE = f"{D_LIGHT} or {D_HEAVY} for a tow on a weekday in {TARIFF_YEAR}, depending on weight, and 50% more at night, at weekends and on bank holidays"
RATE_NIGHT = f"{N_LIGHT} instead of {D_LIGHT} for a lighter car, and {N_HEAVY} instead of {D_HEAVY} for a heavier one"


TOOLS = f'<script src="/tools.js?v={ASSET_V}" defer></script>'


def num(name, label, star=""):
    req = ' required' if star else ''
    return f'  <label>{label}{star} <input name="{name}" type="number" min="0" step="any" inputmode="decimal"{req}></label>\n'


CALC = ('<h2 id="calculator">Work it out with your own numbers</h2>\n<form class="quote tool calc" novalidate>\n'
        '  <p class="small">All in euros. Turn any UK prices into euros first.</p>\n'
        '  <h3>If you repair it in France</h3>\n'
        + num("repair", "Repair quote", " *") + num("days", "Days you'd wait there") + num("hotel", "Hotel per night")
        + num("hire", "Hire car per day") + num("storage", "Garage storage per day") + num("travel", "New tickets, or the trip back for the car")
        + '  <h3>If you bring it home</h3>\n'
        + num("transport", "Price to transport it", " *") + num("ukrepair", "Repair at a UK garage", " *")
        + num("worth", "What the car is worth when it works")
        + '  <output aria-live="polite">Fill in the three boxes marked * to see the result.</output>\n'
        '  <p class="small">This is a rough guide. Nothing you type leaves your phone. No transport price yet? <a href="/#quote">Ask us for one</a>.</p>\n</form>\n' + TOOLS)

GARAGE_LINES = [
    ("Don't do any repairs", "Merci de ne faire aucune réparation sans mon accord écrit.", "Please don't do any repairs without my written agreement.", True),
    ("Tell me what's wrong", "Pouvez-vous m'expliquer la panne par écrit ?", "Can you explain the fault in writing?", False),
    ("Send me a quote and a date", "Pouvez-vous m'envoyer un devis et me dire quand la voiture serait prête ?", "Can you send me a quote and tell me when the car would be ready?", False),
    ("Tell me what I owe and the storage price", "Pouvez-vous m'indiquer le montant à payer à ce jour et le tarif journalier de gardiennage ?", "Can you tell me how much I owe so far and the daily storage price?", True),
    ("Tell me your opening hours and holidays", "Quels sont vos horaires d'ouverture et vos dates de congés ?", "What are your opening hours and holiday closing dates?", False),
    ("The car is being collected", "Le véhicule sera enlevé par un transporteur et ramené au Royaume-Uni. Merci de garder la clé avec la voiture.", "The vehicle will be collected by a transporter and taken back to the UK. Please keep the key with the car.", False),
]
GARAGE = ('<h2 id="garage-message">Write to the garage in French</h2>\n<p>Tick what you want to say. We\'ll write it in French, with the English underneath so you know what you\'re sending.</p>\n'
          '<form class="quote tool garage">\n  <label>Number plate <input name="plate" autocomplete="off"></label>\n  <label>Your name <input name="name" autocomplete="name"></label>\n'
          + "".join(f'  <label class="tick"><input type="checkbox" data-fr="{f}" data-en="{e}"{" checked" if on else ""}> {t}</label>\n' for t, f, e, on in GARAGE_LINES)
          + '  <div class="g-out"><p class="g-fr" lang="fr"></p><p class="g-en"></p></div>\n'
          '  <button type="button" class="btn g-copy">Copy the French</button>\n  <a class="btn g-mail" href="mailto:">Open it in an email</a>\n'
          '  <p class="small g-say" role="status"></p>\n</form>\n' + TOOLS)


def fill(text):
    for k, v in {"[[CTA]]": cta(), "[[QUOTE]]": quote_form(), "[[CALC]]": CALC, "[[GARAGE]]": GARAGE, "[[TOOLS]]": TOOLS, "[[INCLUDED]]": INCLUDED, "[[RATE_LINE]]": RATE_LINE, "[[D_LIGHT]]": D_LIGHT, "[[D_HEAVY]]": D_HEAVY, "[[RATE_NIGHT]]": RATE_NIGHT,
                 "[[INSURER_WARNING]]": guides.INSURER_WARNING}.items():
        text = text.replace(k, v)
    assert "[[" not in text, text[text.index("[["):][:60]
    return text


def related(path):
    """Links to other pages, so no page is a dead end."""
    me = next(g for g in guides.GUIDES if g["path"] == path)

    def pick(kind, n):
        every = [g for g in guides.GUIDES if g["kind"] == kind]
        others = [g for g in every if g["path"] != path]
        i = every.index(me) if me in every else sum(map(ord, path)) % len(others)
        return (others[i:] + others[:i])[:n]

    if me["kind"] in ("town", "road"):
        nearby = [next(g for g in guides.GUIDES if g["path"] == p) for p in NEARBY[path]]
        picks = nearby + pick("guide", 1)
    else:
        picks = pick("guide", 3)
    lead = ""
    if me["kind"] in ("town", "road") and path != "/car-recovery-france-to-uk/":
        # contextual link to the money page: Google had not read it (2 links on the whole site, 2 Jan 2027)
        name = re.sub(r"\s*\(.*", "", me["crumb"]).split(":")[0]
        name = ("the " + name) if re.match(r"(A\d|French|South)", name) else name
        text = "What we need from you, what the price covers and how long it takes." if sum(map(ord, path)) % 2 else "Running or not, from the roadside, a garage or a hotel car park to your door."
        lead = f'<li><a href="/car-recovery-france-to-uk/">Car recovery from {name} to the UK</a>: {text}</li>'
    return "<h2>Read next</h2><ul>" + lead + "".join(f'<li><a href="{g["path"]}">{g["crumb"]}</a>: {g["blurb"]}</li>' for g in picks) + "</ul>"


# Real neighbours, so the links help someone on that road.
NEARBY = {
    "/broken-down-boulogne-le-touquet/": ["/a16-breakdown/", "/broken-down-lille/"],
    "/broken-down-lille/": ["/broken-down-arras/", "/a26-breakdown/"],
    "/broken-down-arras/": ["/a26-breakdown/", "/broken-down-lille/"],
    "/broken-down-reims/": ["/a26-breakdown/", "/broken-down-troyes/"],
    "/broken-down-troyes/": ["/broken-down-reims/", "/broken-down-dijon-beaune/"],
    "/broken-down-rouen/": ["/broken-down-normandy-brittany/", "/broken-down-le-mans/"],
    "/broken-down-caen-bayeux/": ["/broken-down-cherbourg/", "/broken-down-normandy-brittany/"],
    "/broken-down-cherbourg/": ["/broken-down-caen-bayeux/", "/broken-down-normandy-brittany/"],
    "/broken-down-saint-malo/": ["/broken-down-normandy-brittany/", "/broken-down-caen-bayeux/"],
    "/broken-down-le-mans/": ["/broken-down-tours/", "/broken-down-rouen/"],
    "/broken-down-tours/": ["/a10-breakdown/", "/broken-down-le-mans/"],
    "/broken-down-dijon-beaune/": ["/a6-a7-breakdown/", "/broken-down-lyon/"],
    "/broken-down-lyon/": ["/a6-a7-breakdown/", "/broken-down-french-alps/"],
    "/broken-down-nice-cannes/": ["/broken-down-south-of-france/", "/a6-a7-breakdown/"],
    "/a26-breakdown/": ["/broken-down-reims/", "/broken-down-arras/"],
    "/a16-breakdown/": ["/broken-down-boulogne-le-touquet/", "/broken-down-rouen/"],
    "/a10-breakdown/": ["/broken-down-tours/", "/broken-down-bordeaux-dordogne/"],
    "/a6-a7-breakdown/": ["/broken-down-lyon/", "/broken-down-south-of-france/"],
}


def build():
    if os.path.isdir(OUT):
        shutil.rmtree(OUT)
    os.makedirs(OUT)
    for f in os.listdir(ASSETS):
        shutil.copy(os.path.join(ASSETS, f), OUT)

    # ================================================================ Home
    price_line = f'<p class="price">Fixed prices from <strong>£{min(PRICES.values())}</strong>, all-in.</p>' if PRICES else ""
    hero_cta = f'''<div class="cta hero-cta">
  <a class="btn wa" href="{wa()}">WhatsApp us</a>
  <a class="btn call" href="tel:{PHONE_TEL}"><span class="btn-l">Call us 24/7</span><span class="btn-n">{PHONE_DISPLAY}</span></a>
  <button class="btn loc" type="button" data-wa="{WHATSAPP}">Send my location on WhatsApp</button>
</div>
<ul class="reassure">
  <li>We answer in English, day and night</li>
  <li>You get one fixed price for the whole trip home</li>
  <li>Nothing is booked until you say yes</li>
</ul>'''
    home_faq_html, home_faq_schema = faq_block([
        ("How quickly can you collect my vehicle?", "We arrange a local recovery truck as soon as you book. Vehicles collected near the Channel are usually home within a day or two; from further south it takes longer. We confirm the timing when you book."),
        ("How much will it cost?", "One fixed price for the whole job: collection in France, the Channel crossing, tolls, paperwork and delivery to your UK address. You get it on the phone before anything is booked."),
        ("I have European breakdown cover. Can I still use you?", "Yes, but ring your insurer first. Most only pay for help they arranged or approved, so get their agreement in writing if you want to claim. We'll give you an itemised invoice."),
        ("Can you bring us home as well?", "Yes. Tell us how many people are with you and we'll plan the trip home for everyone."),
    ])
    page(
        "/",
        "Broken Down in France? Recovery Home to the UK, 24/7",
        "Broken down in France? We send a local truck and bring you and your car home. Ferry, tolls and paperwork included. One fixed price. Call 24/7.",
        "Broken down in France? We'll get you and your car home.",
        f'''<ul class="trust">
  <li><strong>24/7</strong><span>English-speaking team, day and night</span></li>
  <li><strong>Fixed price</strong><span>Agreed before anything moves</span></li>
  <li><strong>All-in</strong><span>Ferry, tolls and paperwork included</span></li>
  <li><strong>To your door</strong><span>Delivered to your home or garage</span></li>
</ul>
<section>
<h2>Which one is you?</h2>
<div class="situ">
  <a href="/breakdown-in-france/"><strong>I'm stuck in France now</strong><span>Who to call first, and what to do in the next ten minutes</span></a>
  <a href="/car-left-in-france/"><strong>I'm home, the car isn't</strong><span>We collect it without you. Here's what we need</span></a>
  <a href="/insurer-wont-bring-car-home-from-france/"><strong>My insurer said no</strong><span>Why it happens, what to ask, and how to get it home anyway</span></a>
</div>
</section>
{jobs_html()}
<section class="band pale">
{quote_form()}
</section>
<section>
<h2>How France to UK recovery works</h2>
{STEPS}
<p>More detail: <a href="/how-it-works/">how our France to UK recovery works</a>.</p>
</section>
<section>
<h2>Call us, or wait for your insurer?</h2>
<p>If you have European breakdown cover, your insurer may bring the car home. Here's how that compares, and <a href="/breakdown-cover-france/">what breakdown cover for France really pays for</a>.</p>
<table class="compare">
<thead><tr><th><span class="vh">Topic</span></th><th>Insurer repatriation</th><th>Faster Recovery</th></tr></thead>
<tbody>
<tr><td>When it moves</td><td>Once the claim is approved; it can take weeks</td><td>As soon as you book</td></tr>
<tr><td>European cover needed?</td><td>Yes</td><td>No</td></tr>
<tr><td>Repair in France first?</td><td>They may repair it locally instead</td><td>No, it comes straight home</td></tr>
<tr><td>Where it goes</td><td>Set by your policy</td><td>Your home or a garage you choose</td></tr>
<tr><td>Price</td><td>Covered up to your policy limits</td><td>One fixed price, agreed upfront</td></tr>
</tbody>
</table>
<p>Got cover and still in a hurry? Ask your insurer before you book us, because most only pay for help they approved. <a href="/insurer-wont-bring-car-home-from-france/">What to do if your insurer says no</a>, or <a href="/no-european-breakdown-cover/">what to do with no cover</a>.</p>
</section>
<section class="band dark">
<h2>What we do, and what we don't</h2>
<div class="dodont">
<div>
<h3>One fixed price covers</h3>
{INCLUDED}
</div>
<div>
<h3>What we can't help with</h3>
<ul class="crosses">
  <li>Towing you off a motorway. By law, only the approved company can</li>
  <li>Repairs. We bring the vehicle home to a garage you trust</li>
  <li>Breakdown cover. We're not an insurer, so you pay us directly</li>
</ul>
</div>
</div>
<p>See <a href="/price-guide/">what affects the price</a>.</p>
</section>
<section class="band blue">
<h2>Broken down on a French motorway?</h2>
<p>{MOTORWAY_RULE} Once you're towed off, call us and we bring the vehicle home from wherever it was taken.</p>
<p><a class="btn sos" href="/broken-down-french-motorway/" data-mw>Show me what to do now</a></p>
</section>
<section>
<h2>Where we collect, and what</h2>
<p>We collect anywhere in mainland France: the roadside, a French garage, a recovery yard after a motorway tow, a campsite, a hotel or a holiday home. It can be a non-runner or have accident damage. Send us photos and we'll send the right truck.</p>
<ul class="regions">
  <li><a href="/car-recovery-france-to-uk/">Cars</a></li>
  <li><a href="/van-recovery-france-to-uk/">Vans</a></li>
  <li><a href="/motorhome-caravan-recovery-france/">Motorhomes and caravans</a></li>
  <li><a href="/motorbike-broken-down-france/">Motorbikes</a></li>
  <li><a href="/electric-car-broken-down-france/">Electric cars</a></li>
  <li><a href="/classic-sports-car-recovery-france/">Classic and sports cars</a></li>
</ul>
</section>
<section>
<h2>More help for where you are now</h2>
<div class="situ small">
  <a href="/car-stuck-in-french-garage/"><strong>Car in a French garage</strong><span>Storage fees, quotes and getting it released</span></a>
  <a href="/accident-in-france-uk-car/"><strong>Had an accident</strong><span>The French form, and when not to sign it</span></a>
  <a href="/repair-in-france-or-bring-car-home/"><strong>Repair it or bring it home?</strong><span>A simple way to compare the costs</span></a>
  <a href="/car-impounded-in-france/"><strong>Car towed or impounded</strong><span>How to get it back</span></a>
  <a href="/lost-car-keys-in-france/"><strong>Lost the keys</strong><span>Who can make a new one, and what to check first</span></a>
  <a href="/french-breakdown-phrases/"><strong>Don't speak French</strong><span>Phrases to show the driver or garage</span></a>
</div>
<p><a href="/guides/">All our guides</a></p>
</section>
<section class="band dark">
<h2>Where in France are you?</h2>
<p>We collect anywhere in mainland France. Pick your town or motorway for local advice.</p>
{coverage()}
</section>
<section>
<h2>Questions people ask before they call</h2>
{home_faq_html}
<p>More answers in the <a href="/faq/">full FAQ</a>.</p>
</section>
<section class="endcall">
<p class="endcall-h">Stuck right now?</p>
<p>Call or WhatsApp us. We answer day and night, in English.</p>
{cta()}
</section>''',
        extra_schema=[home_faq_schema],
        lead=f'''<p class="kick">France to UK recovery, day and night</p>
<p class="safety">On a motorway? Get everyone behind the barrier first, then call.</p>
<ul class="dest">
  <li><span class="shield">FR</span>Anywhere in mainland France</li>
  <li><span class="shield">A26</span>Calais, or the best port</li>
  <li><span class="shield sq">⛴</span>Ferry or tunnel, included</li>
  <li><span class="shield">UK</span>Your front door</li>
</ul>
<p class="sign-sub">A local truck comes to you in France. We bring you and your vehicle home across the Channel for one fixed price.</p>
{price_line}
{hero_cta}''',
    )

    # ================================================================ Price guide
    if PRICES:
        rows = "".join(f"<tr><td>{r}</td><td>from £{p}</td></tr>" for r, p in PRICES.items())
        table = f'''<table><thead><tr><th>Where you are</th><th>Home to the UK</th></tr></thead><tbody>{rows}</tbody></table>
<p class="small">Car on a standard recovery truck, delivered to a UK address. Vans, motorhomes and accident-damaged vehicles are quoted separately.</p>'''
    else:
        table = '<p>Every job is quoted on the phone as one fixed price, usually within a few minutes. Call or WhatsApp with your location and vehicle and you\'ll have the full price before anything is booked.</p>'
    faq_html, faq_schema = faq_block([
        ("Is the price fixed?", "Yes. You get one price for the whole job before we book anything, and it doesn't change."),
        ("Is it cheaper to wait for my insurer?", "If your insurer agrees to bring the car home, that's nearly always the cheapest choice, though it can take weeks. If you'd rather use us and claim it back, get their agreement in writing first."),
        ("Do I pay the French motorway tow separately?", "Yes. If you broke down on a French motorway, the first tow off is done by an approved local company at the government-set rate and paid to them. Our price covers everything after that."),
    ])
    page(
        "/price-guide/",
        "France to UK Car Recovery Cost: Fixed-Price Guide",
        "What does it cost to bring a broken-down car home from France? One fixed price covering recovery, ferry, tolls, paperwork and UK delivery. No hidden extras.",
        "How much does recovery from France to the UK cost?",
        f'''<p>You pay one fixed price for the whole journey home. It's agreed before we start, and it doesn't change.</p>
{table}
{cta()}
<h2>What's included in the price</h2>
{INCLUDED}
<h2>What changes the price</h2>
<ul>
  <li><strong>Distance:</strong> how far you are from the Channel ports. Calais is a short job; the south of France is a long one.</li>
  <li><strong>Vehicle:</strong> a small car costs less to move than a van, a <a href="/motorhome-caravan-recovery-france/">motorhome or a caravan</a>.</li>
  <li><strong>Condition:</strong> a car that won't roll after an accident needs different equipment.</li>
  <li><strong>Passengers:</strong> we can bring you home with the vehicle, or the vehicle on its own.</li>
  <li><strong>Speed:</strong> a dedicated truck is fastest; sharing a load home can cost less.</li>
</ul>
{quote_form()}
<h2>What do other people pay?</h2>
<p>As a guide, the RAC put the average cost of bringing a vehicle back to the UK from Europe at {guides.src("rac_data", "£1,507 in 2025")}, and describes France as one of the cheaper countries. That's an average, not our price. A small car from Calais and a large motorhome from Nice are very different jobs.</p>
<h2>Looking for breakdown cover instead?</h2>
<p>This page is about paying once to bring a car home. Breakdown cover is insurance you buy before the trip, and we don't sell it. If you haven't left yet, read <a href="/breakdown-cover-france/">what car breakdown cover for France pays for</a> first. If you're already stuck without it, see <a href="/no-european-breakdown-cover/">what to do with no cover</a>.</p>
<h2>What isn't in our price</h2>
<ul>
  <li><strong>The first tow off a motorway.</strong> You pay the approved French company: {RATE_LINE}.</li>
  <li><strong>The French garage's bill.</strong> Inspection, repairs and storage are between you and the garage, and it can keep the car until they're paid. <a href="/car-stuck-in-french-garage/">How garage charges work</a>.</li>
  <li><strong>Repairs in the UK</strong> once the car is home.</li>
</ul>
<h2>How to compare quotes</h2>
<p>Ask every company the same questions, and get the answers in writing:</p>
<ol class="steps">
  <li>Is that the total, with the crossing, tolls, tax and customs paperwork?</li>
  <li>Is it delivered to my address, or only to a port or depot?</li>
  <li>What happens to the price if the car won't roll or steer?</li>
  <li>Is the car insured while you have it, and for how much?</li>
  <li>When do I pay, and how?</li>
</ol>
<p>A low price that leaves out the crossing, or ends at Dover, isn't low. Be careful with anyone who wants the whole amount by bank transfer before they've told you who is collecting the car.</p>
<h2>Four ways to keep the cost down</h2>
<ul>
  <li>Get the car to a free, safe place early, so garage storage doesn't build up.</li>
  <li>Be flexible on the day, if you can. Ask about sharing a load.</li>
  <li>Tell us everything about the vehicle at the start, so the right truck comes first time.</li>
  <li>Check whether repairing it there is cheaper. <a href="/repair-in-france-or-bring-car-home/">Here's how to work it out</a>.</li>
</ul>
<h2>Price questions</h2>
{faq_html}''',
        crumb="Price guide", extra_schema=[faq_schema],
    )

    # ================================================================ No European cover
    faq_html, faq_schema = faq_block([
        ("What happens if I break down in France without breakdown cover?", "You pay for the tow, the garage and getting the car home yourself. On a motorway the first tow has a price set by the government. Everywhere else, agree the price first."),
        ("Will the AA or RAC help me if I'm not covered in Europe?", "Generally not. European cover has to be bought before you travel. Ring and ask anyway, in case your policy includes more than you think."),
        ("Can the British Embassy help?", "Not with the car or the cost. They help people in serious trouble, such as after an assault, an arrest or a serious injury, or with a lost passport."),
        ("Can I leave my car in France while I find the money?", "Yes, somewhere safe and legal. A friend's drive or a campsite may be free, while a garage will probably charge by the day. Keep the car taxed and insured."),
    ])
    page(
        "/no-european-breakdown-cover/",
        "Broken Down in France, No Cover? How to Get Home",
        "Broken down in France with no cover? We bring you and your car home for one fixed price. No membership, no claim to wait on. English-speaking, 24/7.",
        "Broken down in France, no cover? Here's what to do",
        places.short("check your car insurance and bank account for hidden cover first. If you really have none, get the car somewhere safe, agree every price before work starts, and compare a local repair with bringing it home.") + f'''<p>You can still get home. Having no cover means you choose who helps and you pay for it yourself, so the main thing is to keep control of the costs.</p>
{cta()}
<h2>First, make sure you really have no cover</h2>
<p>It takes ten minutes, and it could save you the whole bill. Check these before you pay for anything beyond the first tow:</p>
<ul>
  <li><strong>Your car insurance.</strong> Look for "European assistance" or "breakdown" in the policy, or ring and ask.</li>
  <li><strong>Your bank account.</strong> Some paid-for current accounts include European breakdown cover.</li>
  <li><strong>The car's maker.</strong> Newer cars often come with roadside assistance that works in Europe, sometimes renewed by a main dealer service.</li>
  <li><strong>Your UK breakdown policy.</strong> Basic cover usually stops at the Channel, but yours may have a European add-on.</li>
  <li><strong>Your travel insurance.</strong> It's less likely to cover the car, but it may pay for hotels or changed tickets.</li>
</ul>
<p>It's too late to buy a policy now. The AA, for example, says its European cover <a href="https://www.theaa.com/european-breakdown-cover" rel="nofollow">can only be bought before you leave the UK</a>. For next time, here's <a href="/breakdown-cover-france/">what breakdown cover for France does and doesn't do</a>.</p>
<h2>What to do right now</h2>
<ol class="steps">
  <li><strong>Get safe.</strong> Vests on, out on the right-hand side, everyone behind the barrier or well away from the road.</li>
  <li><strong>On a motorway, use the orange phone or dial 112.</strong> You can't choose the tow company there.</li>
  <li><strong>Off the motorway, agree a price before the truck comes.</strong> Ask for the total with tax, and where the car will be taken.</li>
  <li><strong>Ask for a diagnosis, not a repair.</strong> Don't sign an "ordre de réparation" until you've seen a price.</li>
  <li><strong>Send us the details.</strong> We'll give you one fixed price for bringing it home, so you have something to compare.</li>
</ol>
<h2>What you'll have to pay for</h2>
<table>
<thead><tr><th>Cost</th><th>How much</th></tr></thead>
<tbody>
<tr><td>Motorway tow, weekday</td><td>{D_LIGHT} or {D_HEAVY}, set by the government</td></tr>
<tr><td>Motorway tow, night, weekend or bank holiday</td><td>{N_LIGHT} or {N_HEAVY}</td></tr>
<tr><td>Tow on other roads</td><td>No set price, so ask first</td></tr>
<tr><td>Garage diagnosis</td><td>Set by the garage. They must tell you before charging for a quote</td></tr>
<tr><td>Garage storage</td><td>A daily price set by the garage, which must be on display</td></tr>
<tr><td>Bringing the car to the UK</td><td>One fixed price from us. The average from Europe was {guides.src("rac_data", "£1,507 in 2025")}, according to the RAC</td></tr>
</tbody>
</table>
<h2>Repair it, bring it home, or leave it?</h2>
<p>With no insurer, the choice is yours, and that's a good thing. Nobody can write your car off because it isn't worth enough. But nobody else is paying, so compare before you commit. Our guide to <a href="/repair-in-france-or-bring-car-home/">repairing in France or bringing the car home</a> has a simple sum to do, plus how scrapping works if the car isn't worth saving.</p>
<h2>Already towed to a French garage?</h2>
<p>Tell us the garage's name and town, and we'll collect the car from there. Ask about storage charges today, as they can add up fast. <a href="/car-stuck-in-french-garage/">What a French garage can and can't charge you</a>. No French? <a href="/broken-down-french-motorway/#note">Show them our note</a> asking them to keep the car for us.</p>
<h2>How do you get home?</h2>
<p>You don't have to wait with the car. You can take the train or fly, and have the car follow. If you'd like to travel back with it, tell us how many of you there are when you call.</p>
<h2>What our price includes</h2>
{INCLUDED}
<p><a href="/price-guide/">What changes the price, and how to compare quotes</a>.</p>
<h2>Common questions</h2>
{faq_html}''',
        extra_schema=[faq_schema],
        crumb="No European cover",
    )

    # ================================================================ How it works
    page(
        "/how-it-works/",
        "How France to UK Vehicle Recovery Works, Step by Step",
        "How we bring your car home from France: call our team, get one fixed price, a local truck collects in France, and we deliver to your door in the UK.",
        "How France to UK recovery works",
        f'''<p>You deal with one English-speaking team from the first call until the car is back in the UK.</p>
{STEPS}
{cta()}
<h2>What we need from you</h2>
<ul>
  <li>Where you are (a WhatsApp location pin is easiest)</li>
  <li>Make, model and size of the vehicle</li>
  <li>Whether it drives, rolls or is accident-damaged</li>
  <li>How many people need to come home</li>
  <li>The UK postcode it's going to</li>
  <li>Photos, if it's damaged</li>
</ul>
<h2>Documents to have ready</h2>
<ul>
  <li><strong>V5C logbook</strong>, or a photo of it: proves the vehicle is yours for the crossing.</li>
  <li><strong>Insurance certificate</strong>: it helps show the car was yours in the UK before the trip.</li>
  <li><strong>Keys</strong>, all sets: the driver needs them to load and unload.</li>
  <li><strong>Any French garage or tow paperwork</strong>: the invoice and the garage's address.</li>
</ul>
<p>Leave personal belongings and valuables out of the vehicle where you can.</p>
<h2>Claiming the cost back</h2>
<p>Ring your insurer before you book us. Most only pay for help they arranged or approved. If they agree in writing, we'll give you an itemised invoice to send them. <a href="/insurer-wont-bring-car-home-from-france/">What to do if they say no</a>.</p>
<h2>What slows a collection down</h2>
<p>Most delays have nothing to do with the driving. These are the usual causes, and how to avoid them:</p>
<ul>
  <li><strong>An unpaid garage bill.</strong> The garage can keep the car until it's settled, so pay before the truck arrives.</li>
  <li><strong>A missing key.</strong> Without it the steering may stay locked. Tell the garage where it is.</li>
  <li><strong>Garage closing times.</strong> Lunch, Sundays, Mondays and August all catch people out.</li>
  <li><strong>The wrong details.</strong> A van with a roof rack or a car with a bent wheel may need a different truck. Photos prevent this.</li>
  <li><strong>Weather and strikes.</strong> Both can hold up Channel crossings. We'll tell you if that happens.</li>
</ul>
<h2>Crossing the border</h2>
<p>A UK vehicle coming back from France goes through customs. For your own car that normally means no tax, as long as it comes back within three years and hasn't been upgraded. <a href="/vehicle-repatriation-france-to-uk/">How repatriation and customs work</a>.</p>
<h2>When the car arrives</h2>
<p>Have someone there to check it and take the key. Compare it with the photos you took before it was collected. If it has no MOT or won't start, a garage is a better place to deliver it than your street, so book the garage first.</p>
<h2>Who does the work</h2>
<p>One English-speaking team handles your job from the first call to delivery. In France, a local recovery partner near you does the roadside collection. We then arrange the Channel crossing and the delivery to your UK address.</p>
<h2>How long it takes</h2>
<p>Vehicles collected near the Channel are usually home within a day or two; from further south it takes longer. We confirm the timeline when you book. Check <a href="/price-guide/">what it costs</a> or read the <a href="/faq/">common questions</a>.</p>''',
        crumb="How it works",
    )

    # ================================================================ Calais & Dunkirk
    calais_faq, calais_schema = faq_block([
        ("How quickly can my car be home from Calais?", "Calais is the shortest route home, just across the Channel from Dover and Folkestone. Cars collected around Calais are often back in the UK the same or the next day; we confirm the timing when you book."),
        ("Can you collect from the port or the tunnel terminal?", "We collect from the roads and car parks around the ports and from local garages and yards. Inside the port or terminal itself, follow the staff's instructions first and tell us where the car has been moved to."),
        ("Do I have to travel home with the car?", "No. You can go home on your own, and we deliver the car to your UK address separately. Check with the ferry company first, because not every sailing takes foot passengers, and Eurotunnel doesn't take them at all."),
    ])
    page(
        "/broken-down-calais-dunkirk/",
        "Broken Down in Calais or Dunkirk? Recovery to the UK",
        "Broken down near Calais, Dunkirk or on the A16 or A26? We send a local truck and bring your car home across the Channel. One fixed price, English team 24/7.",
        "Broken down near Calais or Dunkirk?",
        f'''<p>You're close to home. We send a local truck to you around Calais, Dunkirk or Boulogne and bring your vehicle back across the Channel to your door.</p>
{cta()}
<h2>Where we collect</h2>
<ul>
  <li>Calais, the ferry port and the Eurotunnel terminal approach roads</li>
  <li>Dunkirk and the port area</li>
  <li>Boulogne-sur-Mer and the Côte d'Opale</li>
  <li>The A16 coast motorway and the A26 towards Saint-Omer, Arras and Reims</li>
</ul>
<h2>Broken down on the A16 or A26?</h2>
<p>Get everyone behind the barrier and use the orange emergency phone. {MOTORWAY_RULE} Once you're safe, call us and we arrange the rest: collection from the yard, the crossing and delivery home. <a href="/broken-down-french-motorway/">What to do on a French motorway</a>.</p>
<h2>Broken down just before your crossing?</h2>
<p>If your car won't make the ferry or the tunnel, call us before you miss the slot. We can collect the car and bring it home.</p>
<p>Then sort out your own trip:</p>
<ul>
  <li><strong>Tell the operator now.</strong> Changing a ticket before departure is much easier than after.</li>
  <li><strong>Ferry:</strong> ask if they take foot passengers on your sailing. Many Channel sailings don't.</li>
  <li><strong>Eurotunnel (LeShuttle):</strong> you can only travel in a vehicle, so you'll need another way home.</li>
  <li><strong>Train:</strong> trains run from Calais to Lille, where you can catch the Eurostar to London.</li>
</ul>
<h2>Will the car make it if you drive gently?</h2>
<p>It's tempting this close to home. Don't try it with a red warning light, an overheating engine, soft brakes or heavy smoke. If it stops in the queue or on the ramp, you'll hold up the whole boat, and the port may have it towed at your cost. If you're not sure, send us a video of the noise or a photo of the dashboard.</p>
<h2>Staying safe near the ports</h2>
<p>The UK government advises drivers near Calais to {guides.src("fcdo", "keep doors locked and not leave the vehicle unattended")}, because people sometimes try to get into vehicles heading for the UK. If you have to leave the car, lock it, take your valuables, and check the boot, roof box and any awning before it's loaded. If you feel unsafe, call 112.</p>
<h2>Somewhere to wait</h2>
<p>The Cité Europe shopping centre at Coquelles, next to the tunnel, has food, toilets and plenty of parking. In Calais itself, cafés and hotels near the town hall and station are easier to reach than the port. Wherever you wait, send us a location pin.</p>
<h2>What's included</h2>
{INCLUDED}
<p>See the <a href="/price-guide/">price guide</a>.</p>
<h2>Calais and Dunkirk questions</h2>
{calais_faq}''',
        crumb="Calais & Dunkirk", extra_schema=[calais_schema],
    )

    # ================================================================ Paris
    paris_faq, paris_schema = faq_block([
        ("How far is Paris from the Channel?", "Paris is roughly 300 km from Calais, about three hours by road on the A1 and A26, so we plan the collection and the crossing as one trip."),
        ("My car is in a Paris garage. Can you collect it?", "Yes. Send us the garage name and address. We arrange collection from there and bring the car home to your UK address."),
        ("We're on holiday in Paris without the car. Can it come home on its own?", "Yes. You don't need to travel with it. We collect it and deliver it to your door in the UK."),
    ])
    page(
        "/broken-down-paris/",
        "Broken Down in Paris? Recovery Back to the UK, 24/7",
        "Broken down in Paris or Île-de-France? We send a local Paris recovery truck and bring your car home to the UK. One fixed price, English team 24/7.",
        "Broken down in Paris?",
        f'''<p>We work with recovery partners in and around Paris. We send a truck to you, then bring your vehicle home to the UK for one fixed price.</p>
{cta()}
<h2>Where we collect</h2>
<ul>
  <li>Central Paris and the Boulevard Périphérique</li>
  <li>The A1 north towards Lille and Calais</li>
  <li>Charles de Gaulle and Orly airport areas</li>
  <li>Disneyland Paris and the east of Île-de-France</li>
  <li>The rest of Île-de-France</li>
</ul>
<h2>Stuck on the Périphérique?</h2>
<p>The ring road has no hard shoulder for most of the way round, and traffic from the slip roads has priority. If the car still moves, take the next exit ("porte"). If it doesn't, put your hazards on, get out only if you can do it safely, get behind the barrier and call 112. Tell them which ring you're on, "intérieur" (clockwise) or "extérieur", and the last exit you passed. You can't choose the tow company there, and the car may be taken to a nearby pound or garage. Ask where before the truck leaves.</p>
<h2>In an underground car park?</h2>
<p>Many Paris car parks have a height limit of about 1.9 metres, which is too low for a normal recovery truck. The car may have to be pushed or winched up to the street first. Send us a photo of the height sign, the level and the bay number. Ask the attendant what happens with the parking charge while you wait.</p>
<h2>Broken down at Disneyland Paris?</h2>
<p>Tell the car park staff first and ask what help they have on site. If the car needs to go home, give us the car park row, or your hotel's name if you're staying there. Enjoy the rest of your day, as you don't need to stand next to the car.</p>
<h2>Don't let it get towed away</h2>
<p>Paris is strict about parking. A broken-down car in a bus lane or delivery bay can be fined and taken to a pound, and you'll pay to get it back. Move it to a legal space if it rolls, pay for the parking, and put a note on the dashboard: <span lang="fr"><strong>"En panne, dépanneuse prévue"</strong></span> ("Broken down, tow truck coming"). The note is polite, but it won't cancel a fine.</p>
<h2>Getting home from Paris without the car</h2>
<p>This is the easiest place in France to be without a car. The Eurostar runs from Gare du Nord to London, and both main airports have plenty of UK flights. Go home, and we'll bring the car.</p>
<h2>On a motorway around Paris?</h2>
<p>{MOTORWAY_RULE} We collect from wherever the vehicle is taken. <a href="/broken-down-french-motorway/">What to do on a French motorway</a>.</p>
<h2>What's included</h2>
{INCLUDED}
<p>See the <a href="/price-guide/">price guide</a>.</p>
<h2>Paris questions</h2>
{paris_faq}''',
        crumb="Paris", extra_schema=[paris_schema],
    )

    # ================================================================ French motorway (new)
    faq_html, faq_schema = faq_block([
        ("Can I call my own recovery company on a French motorway?", "No. On French motorways and expressways only the approved company for that stretch may tow you off. After that, you can choose who brings the vehicle home."),
        (f"How much is a tow on a French motorway in {TARIFF_YEAR}?", f"{D_LIGHT} for a vehicle with a maximum loaded weight up to 1.8 tonnes, or {D_HEAVY} from there up to 3.5 tonnes. From 6pm to 8am, at weekends and on bank holidays it's {N_LIGHT} or {N_HEAVY}. Parts are extra."),
        ("How long does the tow truck take to come?", "The rules say the company must reach you within 30 minutes of your call from an emergency phone. Bad weather or a busy holiday Saturday can make it longer."),
        ("Where will my car be taken?", "To the approved company's garage, or to a place you choose within 5 km of the motorway exit."),
        ("How do I get my car home to the UK from there?", "Call us with the garage name and town. We collect it and deliver it to your UK address for one fixed price."),
    ])
    page(
        "/broken-down-french-motorway/",
        "Broken Down on a French Motorway? What to Do in 2027",
        "Broken down on a French autoroute? Who tows you, the 2027 government-set prices, where your car goes, and how to get it home to the UK. English team 24/7.",
        "Broken down on a French motorway: what to do",
        places.short(f"use the orange phone or dial 112. You can't choose who tows you. In {TARIFF_YEAR} it costs {D_LIGHT} or {D_HEAVY} on a weekday, or {N_LIGHT} or {N_HEAVY} at night, at weekends and on bank holidays.") + f'''<p>On French motorways the rules are different from the UK. Here's what happens, what it costs in {TARIFF_YEAR}, and how to get your vehicle home.</p>
{cta()}
<h2>1. Get safe first</h2>
<ul>
  <li>Pull onto the hard shoulder as far right as you can and switch on your hazard lights.</li>
  <li>Put on your hi-vis vest before you get out. French law requires one for the driver in the car.</li>
  <li><strong>Get out on the right-hand side, away from the traffic.</strong> In a UK car that's the driver's side. Your front passenger is next to the traffic, so they should climb across and follow you out.</li>
  <li>Get everyone behind the barrier, and stand a few metres back from the car, towards the oncoming traffic, so you're not hit if it's pushed forward.</li>
  <li>Don't put out a warning triangle on a motorway if it means walking along the hard shoulder.</li>
  <li>Leave pets in the car unless it's hot or smoking. If you take them out, keep them on a short lead.</li>
</ul>
<h2>2. Call from the orange phone or dial 112</h2>
<p>Orange emergency phones stand about every 2 km. Walk behind the barrier to reach one, never along the road. They connect you to the motorway operator, who sends the approved breakdown company and knows exactly where you are. Without a phone nearby, dial 112.</p>
<h2>3. Who tows you, and what it costs</h2>
<p>Only the approved company for that stretch may tow you, and it must charge the government's price. You can't bring in your own recovery company, and neither can your insurer.</p>
<table>
<thead><tr><th>{TARIFF_YEAR} rate, tax included</th><th>Weekday, 8am to 6pm</th><th>Night, weekend, bank holiday</th></tr></thead>
<tbody>
<tr><td>Repaired at the roadside (up to 30 min), under 3.5 t</td><td>{D_LIGHT}</td><td>{N_LIGHT}</td></tr>
<tr><td>Towed, 1.8 t or less</td><td>{D_LIGHT}</td><td>{N_LIGHT}</td></tr>
<tr><td>Towed, over 1.8 t and under 3.5 t</td><td>{D_HEAVY}</td><td>{N_HEAVY}</td></tr>
</tbody>
</table>
<p class="small">Rates from 1 January {TARIFF_YEAR}, set by the French government order of 23 December 2026. The night and weekend rate is the day rate plus 50%. Rules: <a href="{GOV_TARIFFS}" rel="nofollow">Service-Public, the French government's information site</a>, which may still show last year's figures. Parts are extra.</p>
<h3>Which weight is yours?</h3>
<p>It's the most the vehicle is allowed to weigh fully loaded, not what it weighs empty. Look at box F.1 on your V5C. Many family cars and most SUVs are over 1,800 kg, so don't be surprised to pay the higher rate.</p>
<h3>Over 3.5 tonnes?</h3>
<p>The government's price doesn't cover heavier vehicles, such as big motorhomes. Ask for the price before they load it.</p>
<h3>Check the bill</h3>
<p>The prices must be on display in the truck, and you must get an invoice listing what was done. Keep it: your insurer may refund it if you have cover (<a href="/breakdown-cover-france/">what French breakdown cover includes</a>). If you think you've been overcharged, you can report it to the French consumer service through its SignalConso website.</p>
<h2>4. Where your vehicle goes</h2>
<p>If the car can't be fixed at the roadside, the approved company takes it to its own garage or to a place you choose within 5 km of the motorway exit. Ask for the garage name, the town and a phone number before the truck leaves.</p>
<h2 id="note">Show this to the French tow driver or garage</h2>
<p>Most French recovery drivers don't speak English. Show them this on your phone:</p>
<div class="fr" lang="fr">
<p><strong>Bonjour. Ce véhicule sera rapatrié au Royaume-Uni par notre société.</strong></p>
<p>Merci de le garder dans votre garage et de ne faire aucune réparation sans notre accord. Pour l'enlèvement, appelez-nous au <a href="tel:{PHONE_TEL}">{PHONE_DISPLAY}</a> ou écrivez-nous sur WhatsApp au <a href="{wa()}">{WHATSAPP_DISPLAY}</a>. Merci de nous indiquer le nom et l'adresse du garage.</p>
</div>
<p class="small">In English: "Hello. This vehicle will be taken back to the UK by our company. Please keep it at your garage and don't do any repairs without our agreement. For collection, call us on {PHONE_DISPLAY} or WhatsApp us on {WHATSAPP_DISPLAY}. Please give us the garage name and address."</p>
<h2>5. Getting it home to the UK</h2>
<p>That's where we come in. Call or WhatsApp us with the garage details. We collect the vehicle and bring it home across the Channel for one fixed price, with or without <a href="/no-european-breakdown-cover/">European breakdown cover</a>.</p>
{cta(False)}
<h2>Common questions</h2>
{faq_html}''',
        crumb="French motorway breakdown", extra_schema=[faq_schema],
    )

    # ================================================================ Motorhome & caravan (new)
    page(
        "/motorhome-caravan-recovery-france/",
        "Motorhome or Caravan Broken Down in France? Get It Home",
        "Motorhome, campervan or caravan broken down in France? We arrange the right truck and bring it home to the UK, with or without your tow car. Fixed price.",
        "Motorhome or caravan broken down in France?",
        f'''<p>Bigger vehicles need the right truck. Tell us what you're driving and we send recovery that can carry it, then bring it home to the UK for one fixed price.</p>
{cta()}
<h2>What we bring home</h2>
<ul>
  <li>Motorhomes and campervans, including vehicles over 3.5 tonnes</li>
  <li>Caravans, with or without the tow car</li>
  <li>Trailers and horseboxes</li>
  <li>Vans with conversions or roof boxes</li>
</ul>
<h2>What we need to know</h2>
<ul>
  <li>Make, model, length and weight (it's on the plate by the door or in the V5C)</li>
  <li>Whether it drives, rolls or is damaged</li>
  <li>Whether the caravan is roadworthy enough to be towed home, or needs carrying</li>
  <li>How many people and pets need to come home</li>
</ul>
<h2>Getting it ready for collection</h2>
<ul>
  <li>Turn off the gas bottles at the valve and switch off the fridge's gas supply.</li>
  <li>Close and latch every window, roof vent, locker and the fridge door.</li>
  <li>Empty the waste-water tanks if you can safely do it.</li>
  <li>Stow or take out loose items so nothing moves on the truck.</li>
  <li>Take valuables, documents, medicines and your pets' travel papers with you.</li>
</ul>
<h2>Coming home with your pets</h2>
<p>If your pets need to travel home with you rather than in the vehicle, tell us when you call so we can plan the trip home for everyone.</p>
<p>Dog owners, watch the clock. Your dog's tapeworm treatment must be given by a vet {guides.src("pets", "between 24 hours and 5 days before you reach Great Britain")}. If the breakdown delays you past that, you'll need another treatment from a French vet before you cross. Keep the pet passport or health certificate with you, not in the motorhome.</p>
<h2>Broken down at a campsite or aire?</h2>
<p>Send us the campsite name or a location pin. We arrange collection from there. If it's on a motorway, the first tow is done by the approved local company (<a href="/broken-down-french-motorway/">how motorway breakdowns work</a>). Over 3.5 tonnes, the government's set prices don't apply, so ask for a price first.</p>
<h2>Know your numbers before you call</h2>
<p>With a motorhome, the wrong truck means a wasted trip. These four numbers decide which one we send:</p>
<table>
<thead><tr><th>Number</th><th>Where to find it</th><th>Why it matters</th></tr></thead>
<tbody>
<tr><td>Maximum weight</td><td>V5C box F.1, or the plate by the door or under the bonnet</td><td>Over 3.5 tonnes needs a bigger truck</td></tr>
<tr><td>Height, with the air con and satellite dish</td><td>Often on a sticker in the cab</td><td>Bridges, tunnels and the ferry deck</td></tr>
<tr><td>Length, with the bike rack or towbar</td><td>Handbook, or measure it</td><td>Space on the truck and the crossing price</td></tr>
<tr><td>Rear overhang</td><td>Back wheel to the end of the body</td><td>Long overhangs can scrape on the loading ramp</td></tr>
</tbody>
</table>
<h2>Base vehicle or living area?</h2>
<p>If the engine, gearbox or brakes have failed, a French Fiat, Citroën, Peugeot, Renault or Ford van garage can often look at it, whatever name is on the side of your motorhome. Ask for a garage that takes "véhicules utilitaires", and say how high yours is, as many workshops have a low door. If the fault is in the living area, such as the gas, water or electrics, you need a motorhome dealer, and it can usually wait until you're home.</p>
<h2>The tow car has broken down, but the caravan is fine</h2>
<p>You have three choices: bring both home together, have someone with a suitable car and licence come out to tow the caravan back, or leave the caravan in storage at a campsite and collect it later. Many French campsites rent out winter storage. Nobody is allowed to ride in a moving caravan in France. If you'd like a price for both, tell us the weight of each.</p>
<h2>What's included</h2>
{INCLUDED}
<p>Prices depend on size and distance. See the <a href="/price-guide/">price guide</a>.</p>''',
        crumb="Motorhome & caravan",
    )

    # ================================================================ Guides and areas (text in guides.py)
    for g in guides.GUIDES:
        faq_html, faq_schema = faq_block(g["faqs"])
        page(g["path"], g["title"], g["desc"], g["h1"],
             fill(g["body"]) + f"\n<h2>Common questions</h2>\n{faq_html}\n" + related(g["path"]),
             crumb=g["crumb"], extra_schema=[faq_schema])

    def listing(kind):
        return "<ul>" + "".join(f'<li><a href="{g["path"]}"><strong>{g["crumb"]}</strong></a><br>{g["blurb"]}</li>' for g in guides.GUIDES if g["kind"] == kind) + "</ul>"
    page(
        "/guides/",
        "Breakdown in France Guides for UK Drivers",
        "Plain-English guides for UK drivers who have broken down in France: who to call, garage fees, accidents, insurers, customs rules and help by area.",
        "Guides for UK drivers stuck in France",
        f'''<p>Short, practical guides for when something has gone wrong. Where a French or UK rule matters, we link to the source so you can check it yourself.</p>
<h2>If you're stuck now</h2>
<p>Start with <a href="/breakdown-in-france/">what to do and who to call</a>. On a motorway, read <a href="/broken-down-french-motorway/">the motorway rules and {TARIFF_YEAR} prices</a>.</p>
{cta()}
<h2>Our recovery services</h2>
{listing("service")}
<h2>Guides by problem</h2>
{listing("guide")}
<ul><li><a href="/no-european-breakdown-cover/"><strong>No European cover</strong></a><br>What to check first, and what you'll have to pay for.</li>
<li><a href="/motorhome-caravan-recovery-france/"><strong>Motorhomes and caravans</strong></a><br>The sizes we need, pets, and what to do with the caravan.</li></ul>
<h2>Help by motorway</h2>
{listing("road")}
<h2>Help by town</h2>
{listing("town")}
<h2>Help by area</h2>
{listing("area")}
<ul><li><a href="/broken-down-calais-dunkirk/"><strong>Calais and Dunkirk</strong></a><br>When you nearly made it to the boat.</li>
<li><a href="/broken-down-paris/"><strong>Paris</strong></a><br>The Périphérique, underground car parks and Disneyland.</li></ul>''',
        crumb="Guides",
    )

    # ================================================================ FAQ
    faq_groups = [
    ('Getting your car home', [
        ("How long does it take to get my car back to the UK?", "Vehicles collected near the Channel are usually home within a day or two; from further south it takes longer. We confirm the timeline when you book."),
        ("How much does it cost?", "One fixed price covering collection in France, the Channel crossing, tolls, paperwork and delivery to your UK address. You get it before anything is booked."),
        ("Which vehicles can you bring home?", "Cars, vans, motorbikes, motorhomes and caravans, including accident-damaged vehicles and cars that won't start."),
        ("My car is already in a French garage. Can you collect it?", "Yes. Tell us the garage name and town, and we collect it from there."),
        ("Can you collect my car if I've already gone home?", "Yes. We need a photo of the V5C, the key left with the car, and the garage or campsite's details. Any garage bill has to be paid first."),
        ("What if my car has no MOT or tax?", "We can still bring it, because it travels on a truck. If it's untaxed you must declare it off the road (SORN) straight away. If it has no MOT, have it delivered to a garage or private land."),
        ("Can I leave my things in the car?", "Take out valuables, documents, medicines and anything you'd hate to lose. Tell us if there's a lot of luggage left, because of the weight and the customs check."),
        ("Is my car insured on the way home?", "Yes, insurance while we transport it is part of the price. Take photos before it's collected."),
        ("Do you cover Corsica?", "We cover mainland France. Call us if the car is on an island, and we'll tell you honestly whether we can help."),
        ('My car has died but the caravan is fine. What happens to it?', 'We can bring both. Tell us the size and weight of each, as they may need different trucks. <a href="/motorhome-caravan-recovery-france/">More about motorhomes and caravans</a>.'),
    ]),
    ('Getting yourself home', [
        ("Can you bring us home too?", "Yes, we can arrange for the driver and passengers to come home with the vehicle. Tell us how many people when you call."),
        ('Can our dog come home with us?', 'Tell us when you call, so we can plan for it. Every dog needs a microchip, a rabies jab and the right paperwork, and a vet must give a tapeworm treatment between 24 hours and 5 days before you reach Great Britain. <a href="https://www.gov.uk/bring-pet-to-great-britain" rel="nofollow">Check the GOV.UK rules</a> before you book a crossing.'),
        ('Can I drive a French hire car back to the UK?', "Often not, and when it's allowed there's usually a high fee for leaving it there. It can be easier to hire a car as far as the port, cross as a foot passenger, and hire another one on the other side. Check that your ferry takes foot passengers first."),
        ("We're going to miss our ferry or train. What should we do?", 'Contact the company before the departure time, not after. Most are more flexible if you ring early. Ask what it costs to move the booking, and whether you can travel as foot passengers.'),
    ]),
    ('French garages', [
        ('Will anything be open in August?', "Some will, but a lot of garages close for two or three weeks in August, and the others get booked up. Ask when they could actually start work, not just when they could look at it. That's often when bringing the car home is quicker."),
        ('Are French garages open on Sundays?', 'Hardly any, and many are shut on Mondays too. Most close for lunch as well. The approved motorway tow companies work every day, but the garage they take you to may not start on your car until it reopens.'),
        ('The garage says a part will take weeks. Do I have to wait?', 'No. Pay for the work done so far, ask for an invoice, and the car can leave. Ask them to put any removed parts back in the car, or at least inside it. <a href="/repair-in-france-or-bring-car-home/">How to compare the costs</a>.'),
        ('My insurer says the car is a write-off. Can I still bring it home?', 'Often, yes. "Write-off" usually means they won\'t pay to repair it, not that it must be scrapped. Ask if you can keep the car, and how much they\'d take off the payout. Don\'t hand over the V5C or sign anything until you\'ve decided.'),
    ]),
    ('Insurance, motorways and rules', [
        ("Do I need European breakdown cover?", "No. We work directly for you. If you do have cover, ring your insurer before you book us, because most only pay for help they arranged or approved."),
        ("I broke down on a French motorway. Who tows me first?", "Only the approved company for that stretch of motorway may tow you off, at a government-set price. Once you're safe, call us and we arrange everything after that."),
        ("Will I have to pay customs duty or VAT on my own car?", "Normally not. A UK car that comes back within three years, without upgrades, can usually claim Returned Goods Relief from HMRC. Have your V5C ready."),
        ("Do you answer at night and at weekends?", "Yes. Our English-speaking team answers 24 hours a day, 7 days a week."),
    ]),
    ]
    faq_html = "".join(f"<h2>{t}</h2>{faq_block(qs)[0]}" for t, qs in faq_groups)
    faq_schema = faq_block([q for _, qs in faq_groups for q in qs])[1]
    page(
        "/faq/",
        "France to UK Car Recovery: Questions Answered",
        "Answers about bringing a broken-down car home from France: cost, timing, insurance, passengers, motorhomes and French motorway breakdowns.",
        "France to UK recovery: questions answered",
        faq_html + '<p>More help: <a href="/broken-down-french-motorway/">what to do on a French motorway</a>, <a href="/no-european-breakdown-cover/">no European cover</a>, <a href="/motorhome-caravan-recovery-france/">motorhomes and caravans</a>, the <a href="/price-guide/">price guide</a> and <a href="/guides/">all our guides</a>.</p>' + cta(),
        crumb="FAQ", extra_schema=[faq_schema],
    )

    # ================================================================ 404
    page(
        "/404",
        "Page Not Found | Faster Recovery France to UK",
        "This page doesn't exist. If you've broken down in France, call or WhatsApp our team 24/7 and we'll get you and your vehicle home to the UK.",
        "Sorry, that page doesn't exist",
        f'<p>If you\'ve broken down in France, we can still help right now.</p>{cta()}<p><a href="/">Go to the home page</a></p>',
        index=False,
    )

    # ================================================================ sitemap + robots
    urls = "".join(f"<url><loc>{BASE}{p}</loc><lastmod>{LASTMOD[p]["date"]}</lastmod></url>" for p in PAGES)
    with open(os.path.join(OUT, "sitemap.xml"), "w") as f:
        f.write(f'<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">{urls}</urlset>\n')
    with open(LASTMOD_FILE, "w") as f:
        json.dump(LASTMOD, f, indent=1, sort_keys=True)
    with open(os.path.join(OUT, "robots.txt"), "w") as f:
        f.write(f"User-agent: *\nAllow: /\nSitemap: {BASE}/sitemap.xml\n")

    print(f"Built {len(PAGES)} indexable pages + 404 into {os.path.abspath(OUT)}")
    if "0000" in PHONE_TEL:
        print("WARNING: placeholder phone number still in CONFIG")
    for p in PROBLEMS:
        print("SEO WARNING:", p)


if __name__ == "__main__":
    build()
