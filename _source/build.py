"""Build the Studio Dúchas static site into the output folder given as argv[1]."""
import sys, os, shutil

OUT = sys.argv[1]
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
SITE = "https://studioduchas.com"
EMAIL = "hello@studioduchas.com"
INSTAGRAM = "https://www.instagram.com/studio_duchas/"
# Cookie-free visitor counts. Set to the GoatCounter code once the account exists (e.g. "studioduchas"); blank = off.
GOATCOUNTER = os.environ.get("GOATCOUNTER", "studioduchas")
# Client reviews shown on the home page (only with the client's permission). Empty = the strip is hidden.
# Each: (quote, name shown, place or project)
REVIEWS = []
# Ordnance Survey map and licence, charged on every planning job (Brian, 20 Dec 2026)
OS_MAP = 60
# Measured survey (Brian, 20 Dec 2026) and fee for arranging a topographical survey on new homes
SURVEY = (125, 200)
# Remote drawings only, from the client's measurements and photos, no site visit (Brian, 20 Dec 2026)
REMOTE = (195, 295)
# Interior plans, for a home up to about 150 m² (Brian, 22 Dec 2026). Lighting and M&E plans show positions only, no engineering.
LAYOUT = (150, 250)  # was "Spatial layouts"; options, then the chosen one drawn up with dimensions
LIGHTING = (95, 145)
MEP = (145, 215)
LIGHT_MEP = (195, 295)
INTERIOR = (295, 445)  # layout, lighting and M&E together
TOPO_FEE = 95
# Site check before buying or applying; comes off the fee for outline planning (Brian, 22 Dec 2026)
SITE_CHECK = (150, 250)
# Booking link (Cal.com).
FORM_KEY = os.environ.get("FORM_KEY", "9590b66d-44b4-4c16-988c-ec7a45e43f5b")
# Supabase (publishable key is safe to publish; row level security protects the data)
SB_URL = os.environ.get("SB_URL", "https://deyspkczldgpvnomkhqa.supabase.co")
SB_KEY = os.environ.get("SB_KEY", "sb_publishable_4fKjT--a7NJph1o8OGBT_Q_Q2t_86lW")
ACUITY = os.environ.get("ACUITY_URL", "contact.html#book")
ACUITY_EXTERNAL = ACUITY.startswith("http")
CONSULT = "https://cal.com/studioduchas/design-consultation"
WHATSAPP = os.environ.get("WHATSAPP", "447843923018")
WA_URL = f"https://wa.me/{WHATSAPP}?text=" + "Hi%20Studio%20D%C3%BAchas%2C%20I%27d%20like%20to%20ask%20about%20my%20project." if WHATSAPP else ""
WA_ICON = '<svg class="wa-i" viewBox="0 0 24 24" width="18" height="18" aria-hidden="true"><path fill="currentColor" d="M12 2a10 10 0 0 0-8.6 15.1L2 22l5-1.3A10 10 0 1 0 12 2Zm0 18.2a8.2 8.2 0 0 1-4.2-1.2l-.3-.2-3 .8.8-2.9-.2-.3A8.2 8.2 0 1 1 12 20.2Zm4.5-6.1c-.2-.1-1.5-.7-1.7-.8s-.4-.1-.6.1-.7.8-.8 1-.3.2-.5.1a6.7 6.7 0 0 1-3.3-2.9c-.3-.4.3-.4.7-1.3.1-.2 0-.3 0-.4l-.8-1.8c-.2-.5-.4-.4-.6-.4h-.5a1 1 0 0 0-.7.3 3 3 0 0 0-.9 2.2 5.2 5.2 0 0 0 1.1 2.7 11.8 11.8 0 0 0 4.5 4c1.7.7 2.3.8 3.2.6a2.7 2.7 0 0 0 1.7-1.2 2.2 2.2 0 0 0 .2-1.2c-.1-.1-.3-.2-.5-.3Z"/></svg>'
WA_BTN = (f'<a class="wa-btn" href="{WA_URL}" target="_blank" rel="noopener">{WA_ICON}Message us on WhatsApp</a>') if WHATSAPP else ""
BOOK_ALL = "https://cal.com/studioduchas"
BOOK_ATTR = ' target="_blank" rel="noopener"' if ACUITY_EXTERNAL else ""

PLATES = {
"visuals": '''<svg viewBox="0 0 888 340" fill="none" stroke="currentColor" stroke-linecap="round" stroke-linejoin="round" role="img" aria-label="Line drawing: two-point perspective of a house">
<g stroke-width=".9" opacity=".5"><path d="M0 212.0 L888 212" stroke-dasharray="2 6"/><path d="M237.6 130.3 L887.2 212" stroke-dasharray="1 5"/><path d="M237.6 305.4 L887.2 212" stroke-dasharray="1 5"/><path d="M180.1 44.1 L887.2 212" stroke-dasharray="1 5"/><path d="M237.6 130.3 L0.8 212" stroke-dasharray="1 5"/><path d="M237.6 305.4 L0.8 212" stroke-dasharray="1 5"/><path d="M145.0 162.2 L0.8 212" stroke-dasharray="1 5"/></g>
<g stroke-width="1.8"><path d="M237.6 305.4 L516.5 265.3 L516.5 165.4 L237.6 130.3 L237.6 305.4"/><path d="M237.6 305.4 L145.0 268.9 L145.0 162.2 L237.6 130.3"/><path d="M237.6 130.3 L180.1 44.1 L145.0 162.2"/><path d="M237.6 130.3 L516.5 165.4 L436.6 105.0 L180.1 44.1"/></g>
<g stroke-width="1.1"><path d="M296.8 243.8 L346.1 241.2 L346.1 182.8 L296.8 180.2 L296.8 243.8"/><path d="M468.5 234.6 L494.0 233.2 L494.0 190.8 L468.5 189.4 L468.5 234.6"/><path d="M400.4 282.0 L429.1 277.9 L429.1 191.4 L400.4 190.1 L400.4 282.0"/><path d="M189.2 239.9 L171.8 237.3 L171.8 186.7 L189.2 184.1 L189.2 239.9"/><path d="M186.1 129.8 L174.4 134.9 L174.4 100.7 L186.1 93.2 L186.1 129.8"/></g>
<g fill="currentColor" stroke="none" opacity=".6"><circle cx="0.8" cy="212" r="3"/><circle cx="887.2" cy="212" r="3"/></g>
<g font-family="Karla, sans-serif" font-size="15" fill="currentColor" stroke="none" letter-spacing="3" opacity=".7"><text x="0" y="336">EXTERIOR VIEW · TWO-POINT PERSPECTIVE</text></g></svg>''',
"planning": '''<svg viewBox="0 0 888 340" fill="none" stroke="currentColor" stroke-linecap="round" stroke-linejoin="round" role="img" aria-label="Line drawing: site plan with a proposed extension">
<g stroke-width=".9" opacity=".5"><path d="M0 40 L888 22"/><path d="M0 312 L888 290"/><path d="M640 0 L660 340"/><rect x="40" y="80" width="120" height="70"/><rect x="60" y="200" width="100" height="80"/><rect x="700" y="70" width="130" height="80"/><rect x="710" y="200" width="110" height="70"/></g>
<path d="M230 62 L580 54 L596 296 L240 304 Z" stroke="#D9826A" stroke-width="2.2"/>
<rect x="320" y="118" width="170" height="120" stroke-width="1.8"/>
<rect x="490" y="148" width="60" height="90" stroke-width="1.3" stroke-dasharray="5 4"/>
<path d="M405 238 L405 300" stroke-width=".9" stroke-dasharray="2 5"/>
<path d="M320 92 L490 92 M320 86 L320 98 M490 86 L490 98" stroke-width="1"/>
<g stroke-width="1.2"><circle cx="845" cy="300" r="22"/><path d="M845 270 L845 330 M838 286 L845 270 L852 286"/></g>
<g font-family="Karla, sans-serif" font-size="15" fill="currentColor" stroke="none" letter-spacing="3"><text x="0" y="336" opacity=".7">SITE PLAN · 1:500</text><text x="512" y="140">PROPOSED</text><text x="380" y="84">9.6 m</text></g></svg>''',
"concept": '''<svg viewBox="0 0 888 340" fill="none" stroke="currentColor" stroke-linecap="round" stroke-linejoin="round" role="img" aria-label="Line drawing: massing study of a house with an annex">
<g stroke-width=".8" opacity=".45"><path d="M100 250 L444 80 L788 250 L444 420 Z"/><path d="M186 207 L530 377 M272 164 L616 334 M358 121 L702 291 M186 293 L530 123 M272 336 L616 166 M358 379 L702 209"/></g>
<g stroke-width="1.8"><path d="M300 230 L420 170 L540 230 L420 290 Z"/><path d="M300 230 L300 160 L420 100 L540 160 L540 230"/><path d="M420 290 L420 220 L300 160"/><path d="M420 220 L540 160"/><path d="M300 160 L360 70 L480 130 L420 220"/><path d="M360 70 L420 100"/><path d="M480 130 L540 160"/><path d="M540 200 L600 170 L660 200 L660 250 L600 280 L540 250"/><path d="M600 280 L600 230 L540 200 M600 230 L660 200"/></g>
<g font-family="Karla, sans-serif" font-size="15" fill="currentColor" stroke="none" letter-spacing="3" opacity=".7"><text x="0" y="336">MASSING STUDY · OPTION B</text></g></svg>''',
}

COTTAGE = '''<svg viewBox="0 0 900 780" fill="none" stroke="#2B2A27" stroke-linecap="round" stroke-linejoin="round" role="img" aria-label="Hand drawing: section through a vernacular Irish cottage, with the hearth at its centre">
<path d="M20 640 Q300 636 450 642 T880 638" stroke-width="2.2"/>
<path d="M40 660 l12 -10 M90 662 l12 -10 M140 661 l12-10 M760 662 l12-10 M810 661 l12-10" stroke-width="1.2" opacity=".6"/>
<path d="M150 640 L151 380 M196 640 L195 380 M150 380 L196 380" stroke-width="2.4"/>
<path d="M704 640 L705 380 M750 640 L749 380 M704 380 L750 380" stroke-width="2.4"/>
<g stroke-width="1" opacity=".5"><path d="M154 600 l38 -30 M154 540 l38 -30 M154 480 l38 -30 M154 420 l38 -30 M708 600 l38-30 M708 540 l38-30 M708 480 l38-30 M708 420 l38-30"/></g>
<path d="M110 395 Q300 230 452 120 Q610 230 792 395" stroke-width="2.6"/>
<path d="M140 392 Q310 250 452 150 Q600 250 762 392" stroke-width="1.6"/>
<g stroke-width="1" opacity=".55"><path d="M200 340 l30 18 M260 290 l30 18 M320 240 l30 18 M380 195 l30 18 M520 195 l-30 18 M580 240 l-30 18 M640 290 l-30 18 M700 340 l-30 18"/></g>
<path d="M420 640 L420 210 M484 640 L484 210 M410 210 L494 210 M412 150 L412 210 M492 150 L492 210 M405 150 L499 150" stroke-width="2.4"/>
<path d="M420 640 L420 520 Q452 488 484 520 L484 640" stroke-width="2"/>
<path d="M440 636 q6 -30 12 -10 q6 -34 14 0 q4 -20 8 10" stroke="#8A6E4B" stroke-width="2"/>
<path d="M452 140 q-14 -24 6 -44 q18 -20 0 -46" stroke="#4F6B6E" stroke-width="1.6" opacity=".8"/>
<path d="M150 470 L196 470 M150 530 L196 530 M704 470 L750 470 M704 530 L750 530" stroke-width="1.4"/>
<path d="M196 380 L420 380 M484 380 L704 380" stroke-width="1.4" stroke-dasharray="6 7"/>
<g stroke-width="1.6"><circle cx="330" cy="560" r="10"/><path d="M330 570 L330 610 L318 640 M330 610 L342 640 M318 585 L344 585"/><circle cx="572" cy="580" r="9"/><path d="M572 589 L578 618 L600 618 L600 640 M560 618 L592 618 M564 618 L564 640 M588 618 L588 640 M574 600 L556 606"/></g>
<g font-family="Karla, sans-serif" font-size="21" fill="#4F6B6E" stroke="none" letter-spacing="1">
<text x="214" y="420">THE HEARTH</text><text x="214" y="446">warmth, light,</text><text x="214" y="472">gathering</text>
<text x="40" y="720">THICK STONE WALLS</text><text x="40" y="746">thermal mass, shelter</text>
<text x="620" y="720">SMALL OPENINGS</text><text x="620" y="746">wind, rain, heat kept in</text>
<text x="600" y="110">THATCH</text><text x="600" y="136">local, renewable, insulating</text></g>
<path d="M330 478 L420 540 M120 700 L170 645 M680 700 L727 532 M595 118 L540 170" stroke="#4F6B6E" stroke-width="1"/></svg>'''


# ---------------- SEO (20 Dec 2026) ----------------
import json as _json
AREAS_NW = ["Derry", "Limavady", "Coleraine", "Dungiven", "Eglinton", "Claudy", "Portstewart", "Ballykelly"]
AREAS_DL = ["Inishowen", "Buncrana", "Carndonagh", "Moville", "Letterkenny", "Lifford", "Ballybofey", "Ramelton", "Milford", "Dunfanaghy"]
AREA_LINE = "Based in Derry, working across the North West and Donegal."
TITLES = {
 "index.html": "Studio Dúchas | Architectural Designer in Derry, the North West and Donegal",
 "house-extensions.html": "House Extension Plans and Planning Drawings in Derry and Donegal | Studio Dúchas",
 "new-homes.html": "New House Plans and Planning Drawings in Derry and Donegal | Studio Dúchas",
 "services.html": "Planning Drawings, Concept Design and Visuals in Derry and Donegal | Studio Dúchas",
 "pricing.html": "Planning Drawings Cost in Northern Ireland and Donegal: Fixed Fees | Studio Dúchas",
 "about.html": "About Studio Dúchas | Design Studio in Derry",
 "projects.html": "Projects | Studio Dúchas, Derry",
 "trade.html": "Planning Drawings and Visuals for Builders and Developers in Derry | Studio Dúchas",
 "contact.html": "Contact Studio Dúchas | Architectural Design in Derry and Donegal",
}
LD_BIZ = {"@context": "https://schema.org", "@type": "ProfessionalService", "@id": SITE + "/#studio",
  "name": "Studio Dúchas", "url": SITE + "/", "email": EMAIL, "logo": SITE + "/img/apple-touch-icon.png", "image": SITE + "/img/share.png",
  "description": "Architectural design studio in Derry offering concept design, planning drawings and architectural visuals across the North West and Donegal.",
  "address": {"@type": "PostalAddress", "addressLocality": "Derry", "addressRegion": "Northern Ireland", "addressCountry": "GB"},
  "areaServed": [{"@type": "City", "name": a} for a in AREAS_NW] + [{"@type": "AdministrativeArea", "name": "County Donegal"}] + [{"@type": "Place", "name": a} for a in AREAS_DL],
  "sameAs": [INSTAGRAM, "https://www.facebook.com/studioduchas"],
  "knowsAbout": ["Planning drawings", "Concept design", "Architectural visualisation", "House extensions", "One-off houses", "Certificate of Lawfulness", "Measured building surveys"],
  "makesOffer": [{"@type": "Offer", "itemOffered": {"@type": "Service", "name": n}} for n in ("Concept design", "Planning drawings", "Architectural visuals", "Measured surveys", "Layout, lighting and M&E plans")]}
FAQS = [
 ("What else might I need to pay for?", "Your written quote lists everything we charge, so there are no surprises. Depending on the project, there may be other costs paid directly to others, such as council fees, consultants or specialist reports. We'll tell you early on what your project is likely to need, so you can budget for it."),
 ("Do I need planning permission for my extension?", "Not always. In Northern Ireland many smaller extensions are permitted development. A Certificate of Lawfulness from the council confirms that in writing, which is useful when you sell. We'll tell you at the first call which route your project needs."),
 ("How long does planning take in Northern Ireland?", "The target for local applications is 15 weeks, but the average across Northern Ireland's councils was 19.6 weeks in 2025/26. It varies by council and by project, so plan for around five months."),
 ("How long does planning take in Donegal?", "Donegal County Council normally decides within 8 weeks of a valid application, unless it asks for further information. There is then a four-week appeal period before the final grant. You'll need a newspaper notice and a site notice before you apply, which we'll prepare with you."),
 ("Do you work in Donegal as well as Northern Ireland?", "Yes. We work across Derry, the North West and Donegal. The two planning systems are different, and we'll explain what yours needs."),
 ("Can you do drawings without visiting the site?", "Yes, for a single-storey extension or dormer. You send your measurements, photos and a rough sketch, and we draw the plans and elevations ready for you to submit. If anything is unclear we'll ask before drawing. If the house is complex, or you'd rather not measure it yourself, a site visit is the safer route."),
 ("Is an M&amp;E plan the same as an electrical or heating design?", "No. Our lighting and M&amp;E plans show where things go: lights, switches, sockets, radiators, extractor fans and so on. Your electrician or heating engineer uses the plan to price the job, then designs the circuits, sizes the heating, and installs and certifies their own work."),
 ("Do you do Building Regulations drawings?", "They're considered case by case. Tell us about your project and we can discuss whether Building Regulations drawings can be included, and we'll quote for them separately."),
]
LD_FAQ = {"@context": "https://schema.org", "@type": "FAQPage", "mainEntity": [{"@type": "Question", "name": q.replace("&amp;", "&"), "acceptedAnswer": {"@type": "Answer", "text": a.replace("&amp;", "&")}} for q, a in FAQS]}
def ld(obj):
    return '<script type="application/ld+json">' + _json.dumps(obj, ensure_ascii=False).replace("</", "<\\/") + '</script>'
WHERE = f'''<section><div class="wrap grid-2" style="align-items:start">
  <div class="stack"><span class="eyebrow">Where we work</span><h2>Derry, the North West and Donegal</h2></div>
  <div class="stack"><p class="lead">Based in Derry, we work on homes and extensions across the North West and Donegal.</p>
  <p class="muted">Planning works differently on each side of the border. We prepare applications for Northern Ireland councils and for Donegal County Council, and we'll explain what yours needs.</p></div>
</div></section>'''

NAV = [("index.html", "Home"), ("about.html", "About Us"), ("services.html", "Services"), ("projects.html", "Projects"), ("trade.html", "Trade"), ("contact.html", "Contact"), ("legal.html", "Legal")]
# Pages that open from the Services item in the menu, so the main menu stays short (Brian, 22 Dec 2026)
SUBNAV = {"services.html": [("", [("services.html", "All services")]),
  ("Your project", [("house-extensions.html", "Extensions"), ("new-homes.html", "New homes")]),
  ("What we do", [("services.html#concept", "Concept design"), ("services.html#planning", "Planning drawings"), ("services.html#visuals", "Visuals"), ("services.html#surveys", "Surveys"), ("services.html#interior", "Interior plans")])]}
SERVICE_PAGES = ("services.html", "house-extensions.html", "new-homes.html", "pricing.html", "fee-guide.html")
LEGAL_PAGES = ("legal.html", "terms.html", "privacy.html", "accessibility.html")


PH = '<div class="ph" role="img" aria-label="Image coming soon"><img src="img/logo-stacked-lime.svg" alt=""></div>'
SLOT_PREFIX = {"index.html": "HOME", "about.html": "ABOUT", "services.html": "SERV", "projects.html": "PROJ", "trade.html": "TRADE", "house-extensions.html": "EXT", "new-homes.html": "NEW"}
# HOME-01 (the old hero panel) was retired on 29 Dec 2026, so home codes start at 02 and stay the same.
SLOT_START = {"index.html": 2}

def slots(fname, body):
    """Give each picture placeholder its slot code (HOME-01...). If website-source/photos/<CODE>.jpg exists, show the photo instead."""
    pre = SLOT_PREFIX.get(fname)
    if not pre: return body
    alts = {}
    ap = os.path.join(HERE, "photos", "alt.txt")
    if os.path.exists(ap):
        for ln in open(ap, encoding="utf-8"):
            if ":" in ln: k, v = ln.split(":", 1); alts[k.strip().upper()] = v.strip()
    parts = body.split(PH); out = parts[0]
    for i, rest in enumerate(parts[1:], SLOT_START.get(fname, 1)):
        code = f"{pre}-{i:02d}"
        src = os.path.join(HERE, "photos", code + ".jpg")
        if os.path.exists(src):
            os.makedirs(os.path.join(OUT, "img", "photos"), exist_ok=True); shutil.copy(src, os.path.join(OUT, "img", "photos", code + ".jpg"))
            out += f'<div class="ph photo" data-slot="{code}"><img src="img/photos/{code}.jpg" alt="{html_esc(alts.get(code, ""))}" loading="lazy"></div>' + rest
        else:
            out += PH.replace('<div class="ph"', f'<div class="ph" data-slot="{code}"', 1) + rest
    return out
def html_esc(t): return t.replace("&", "&amp;").replace('"', "&quot;").replace("<", "&lt;")

def page(fname, title, desc, body):
    body = slots(fname, body)
    def current(h):
        on = h == fname or (h == "legal.html" and fname in LEGAL_PAGES) or (h == "services.html" and fname in SERVICE_PAGES)
        return ' aria-current="page"' if on else ""
    def sub_links(h, skip=""):
        out = ""
        for head, links in SUBNAV[h]:
            ls = "".join(f'<a href="{sh}"{" aria-current=\"page\"" if sh == fname else ""}>{st}</a>' for sh, st in links if sh != skip)
            if ls: out += (f'<span class="sub-h">{head}</span>' if head else "") + ls
        return out
    def nav_item(h, t):
        link = f'<a href="{h}"{current(h)}>{t}</a>'
        if h not in SUBNAV: return link
        return (f'<div class="has-sub">{link}<button type="button" class="sub-t" aria-expanded="false" aria-controls="sub-services" aria-label="More under {t}">'
                f'<svg viewBox="0 0 12 8" width="11" height="8" aria-hidden="true"><path d="M1 1.5l5 5 5-5" fill="none" stroke="currentColor" stroke-width="1.6"/></svg></button>'
                f'<div class="sub" id="sub-services">{sub_links(h)}</div></div>')
    navlinks = "".join(nav_item(h, t) for h, t in NAV)
    menulinks = "".join(f'<details class="msub"><summary>{t}</summary><div class="menu-sub">{sub_links(h)}</div></details>' if h in SUBNAV else f'<a href="{h}">{t}</a>' for h, t in NAV)
    full_title = TITLES.get(fname) or f"{title} | Studio Dúchas"
    lds = (ld(LD_BIZ) if fname in TITLES or fname in LEGAL_PAGES else "") + (ld(LD_FAQ) if fname == "pricing.html" else "")
    canon = SITE + "/" + ("" if fname == "index.html" else fname)
    return f'''<!doctype html>
<html lang="en-GB">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
<title>{full_title}</title>
<meta name="claude:search" content="Website for Studio Dúchas, a small architectural design studio. Visitors read about its services, its heritage-led approach, and send an enquiry or book a call. Warm lime-wash pages, slate-blue panels and hand-style line drawings of cottages and houses.">
<meta name="description" content="{desc}">{'<meta name="robots" content="noindex">' if fname in ("fee-guide.html", "feedback.html", "unsubscribe.html", "review.html") else ""}
<link rel="canonical" href="{canon}">
<meta property="og:title" content="{full_title}">
<meta property="og:description" content="{desc}">
<meta property="og:image" content="{SITE}/img/share.png">
<meta property="og:type" content="website">
<meta property="og:image:alt" content="Studio Dúchas logo: lime wordmark on slate">
<meta property="og:locale" content="en_GB">
<meta name="theme-color" content="#F2EEE6">
<link rel="icon" href="img/favicon.svg" type="image/svg+xml">
<link rel="apple-touch-icon" href="img/apple-touch-icon.png">
<link rel="preload" href="fonts/fraunces.woff2" as="font" type="font/woff2" crossorigin>
<link rel="stylesheet" href="style.css">
{lds}{f"""
<script data-goatcounter="https://{GOATCOUNTER}.goatcounter.com/count" async src="https://gc.zgo.at/count.js"></script>""" if GOATCOUNTER else ""}
</head>
<body>
<a class="skip" href="#main">Skip to content</a>
<header class="site-head"><div class="wrap">
  <a class="brand" href="index.html" aria-label="Studio Dúchas home"><img src="img/logo-stacked-lime-on-slate.svg" alt="Studio Dúchas" width="748" height="405"></a>
  <nav class="nav" aria-label="Main">{navlinks}<a class="btn" href="{BOOK_ALL}" target="_blank" rel="noopener">Book a call</a></nav>
  <details class="menu"><summary aria-label="Open menu">Menu</summary><div class="menu-panel">{menulinks}<a class="btn" href="{BOOK_ALL}" target="_blank" rel="noopener">Book a call</a></div></details>
</div></header>
<script>
(function(){{
  var box = document.querySelector(".has-sub"), btn = box.querySelector(".sub-t");
  function set(open){{ box.classList.toggle("open", open); btn.setAttribute("aria-expanded", open); }}
  btn.addEventListener("click", function(){{ set(!box.classList.contains("open")); }});
  box.addEventListener("focusout", function(e){{ if (!box.contains(e.relatedTarget)) set(false); }});
  document.addEventListener("click", function(e){{ if (!box.contains(e.target)) set(false); }});
  document.addEventListener("keydown", function(e){{ if (e.key === "Escape" && box.classList.contains("open")) {{ set(false); btn.focus(); }} }});
}})();
</script>
<main id="main">
{body}
</main>
<footer class="site-foot"><div class="wrap">
  <div class="foot-top">
    <div class="stack-sm">
      <img class="logo" src="img/logo-stacked-lime.svg" alt="Studio Dúchas" width="400" height="160">
      <p style="color:var(--stone);max-width:34ch;margin-top:10px">Architectural design, visuals and planning drawings. Rooted in heritage, designed for place.</p>
      <p style="color:var(--stone);font-size:14px">Dúchas (DOO-khas): Irish for heritage</p>
      <p style="color:var(--stone);font-size:14px">{AREA_LINE}</p>
    </div>
    <div><div class="foot-h">Get in touch</div><ul class="foot-list">
      <li><a href="mailto:{EMAIL}">{EMAIL}</a></li>
      {('<li><a href="' + WA_URL + '" target="_blank" rel="noopener">WhatsApp us</a></li>') if WHATSAPP else ''}
      <li><a href="{ACUITY}"{BOOK_ATTR}>Book a free intro call</a></li>
      <li><a href="{CONSULT}" target="_blank" rel="noopener">Book a design consultation</a></li>
      <li><a href="{INSTAGRAM}" target="_blank" rel="noopener">Instagram @studio_duchas</a></li></ul></div>
    <div><div class="foot-h">Studio</div><ul class="foot-list">
      <li><a href="about.html">About Us</a></li><li><a href="services.html">Services</a></li><li><a href="pricing.html">Pricing</a></li><li><a href="projects.html">Projects</a></li><li><a href="journal.html">Journal</a></li><li><a href="trade.html">Trade &amp; Partners</a></li><li><a href="contact.html">Contact</a></li><li><a href="legal.html">Legal</a></li></ul></div>
  </div>
  <form class="foot-news" id="newsF" novalidate>
    <div><div class="foot-h">Occasional news</div><p>New work, drawings and the odd idea for your home. A few emails a year, never shared.</p></div>
    <div class="nf"><label for="newsE" class="sr">Your email</label><input id="newsE" type="email" autocomplete="email" placeholder="Your email" required><button class="btn" type="submit">Join</button></div>
    <p class="nf-msg" id="newsM" role="status">Unsubscribe any time. See the <a href="privacy.html">Privacy Statement</a>.</p>
  </form>
  <script>
  document.getElementById("newsF").addEventListener("submit", function(e){{
    e.preventDefault(); var i = document.getElementById("newsE"), m = document.getElementById("newsM"), b = this.querySelector("button");
    if (!/^[^@\\s]+@[^@\\s]+\\.[^@\\s]+$/.test(i.value.trim())) {{ m.textContent = "Please check your email address."; i.focus(); return; }}
    b.disabled = true; b.textContent = "Joining…";
    fetch("{SB_URL}/rest/v1/rpc/subscribe", {{ method: "POST", headers: {{ "apikey": "{SB_KEY}", "Content-Type": "application/json" }},
      body: JSON.stringify({{ p_email: i.value.trim().slice(0, 200), p_source: "Website footer" }}) }})
    .then(function(r){{ if (!r.ok) throw 0; document.querySelector("#newsF .nf").style.display = "none"; m.textContent = "Thank you, you're on the list. Every email has an unsubscribe link."; }})
    .catch(function(){{ b.disabled = false; b.textContent = "Join"; m.textContent = "Sorry, that didn't work. Please try again, or email {EMAIL}."; }});
  }});
  </script>
  <div class="foot-bot"><span>© 2026 Studio Dúchas</span><span><a href="terms.html">Terms and Conditions</a> · <a href="privacy.html">Privacy Statement</a> · <a href="accessibility.html">Accessibility</a></span></div>
</div></footer>
</body>
</html>
'''


def plate(key):
    return PH


CTA = f'''<section class="band-slate"><div class="wrap grid-2">
  <div class="stack"><span class="eyebrow">Start here</span><h2>Have a project in mind?</h2>
  <p class="lead">Tell us about your site, your ideas and your timescale, and we'll come back to you with how we can help.</p></div>
  <div class="btn-row"><a class="btn light" href="contact.html">Send an enquiry</a><a class="btn ghost" style="color:var(--lime);border-color:var(--lime)" href="{ACUITY}"{BOOK_ATTR}>Book a free intro call</a></div>
</div></section>'''

# ---------------- pages ----------------
REVIEWS_STRIP = ('<section><div class="wrap"><div class="stack" style="max-width:640px"><span class="eyebrow">Kind words</span><h2>What clients say</h2></div><div class="reviews">'
    + "".join(f'<figure class="review"><blockquote>&ldquo;{q}&rdquo;</blockquote><figcaption>{n}{", " + w if w else ""}</figcaption></figure>' for q, n, w in REVIEWS[:3])
    + '</div></div></section>') if REVIEWS else ""

home = f'''
<section class="hero band-slate hero-slate"><div class="wrap">
  <div class="stack">
    <span class="eyebrow">Architectural design · Derry</span>
    <h1>Rooted in heritage. Designed for place.</h1>
    <p class="lead">Architectural design, visuals and planning drawings for homes, extensions and the places people care about, across Derry, the North West and Donegal.</p>
    <div class="btn-row" style="margin-top:8px"><a class="btn light" href="contact.html">Start a conversation</a><a class="btn ghost" href="services.html">See services</a></div>
  </div>
</div></section>

<section class="band-paper"><div class="wrap">
  <div class="stack" style="max-width:640px"><span class="eyebrow">What we do</span><h2>For extensions, new homes and the house you have</h2><p class="lead">Planning <a href="house-extensions.html">an extension</a> or <a href="new-homes.html">a new home</a>? These are the services that get you there.</p></div>
  <div class="cards">
    <div class="card">{plate("concept")}<span class="num">01</span><h3>Concept Design</h3><p class="muted">Turn an idea into a clear direction, through site study, sketch options and a preferred layout.</p><a class="link" href="services.html#concept">Learn more</a></div>
    <div class="card">{plate("planning")}<span class="num">02</span><h3>Planning Drawings</h3><p class="muted">Clear, accurate drawings for your council in Northern Ireland or Donegal, with the application prepared and submitted for you.</p><a class="link" href="services.html#planning">Learn more</a></div>
    <div class="card">{plate("visuals")}<span class="num">03</span><h3>Architectural Visuals</h3><p class="muted">See your project before it's built, with concept and photoreal images for decisions, approval or marketing.</p><a class="link" href="services.html#visuals">Learn more</a></div>
  </div>
  <p style="margin-top:36px">We also do <a href="services.html#surveys">measured and site surveys</a>, and <a href="services.html#interior">layout, lighting and M&amp;E plans</a>.</p><p style="margin-top:16px"><a class="link" href="services.html">See all services</a></p>
</div></section>

<section><div class="wrap grid-2" style="align-items:start">
  <div class="stack"><span class="eyebrow">Approach</span><h2>Design that belongs to its place</h2></div>
  <div class="stack"><p class="lead">Every project begins with the site, its history and the people who will use it. We balance how a space looks with how it works day to day: light, warmth, materials and budget.</p>
  <p class="muted">Dúchas is the Irish word for heritage. It's a reminder to build forward from where you come from, and to make places that feel like they were always meant to be there.</p>
  <a class="link" href="about.html" style="justify-self:start">About the studio</a></div>
</div></section>

<section class="band-paper"><div class="wrap">
  <div class="grid-2" style="align-items:end"><div class="stack"><span class="eyebrow">Stay connected</span><h2>From the sketchbook</h2></div>
  <div class="stack"><p class="muted">Drawings, materials and the places that inspire the work. New posts every week on Instagram.</p><a class="btn ghost" style="justify-self:start" href="{INSTAGRAM}" target="_blank" rel="noopener">Follow on Instagram</a><a class="link" style="justify-self:start" href="journal.html">Read the journal</a></div></div>
</div></section>
{REVIEWS_STRIP}
{WHERE}
{CTA}'''


def service(id_, num, title, intro, includes, suited, flip=False, more=""):
    lis = "".join(f"<li>{i}</li>" for i in includes)
    return f'''<div class="service{' flip' if flip else ''}" id="{id_}">
  {plate(id_)}
  <div class="stack"><span class="num" style="font-family:var(--serif);color:var(--turf)">{num}</span><h2 style="font-size:clamp(30px,3.4vw,42px)">{title}</h2><p class="lead">{intro}</p>
  <dl class="spec"><dt>Includes</dt><dd><ul>{lis}</ul></dd><dt>Suited to</dt><dd>{suited}</dd></dl><div class="links"><a class="link" href="pricing.html#{id_}">See pricing</a>{more}</div></div>
</div>'''


def project(title, text, uses, href, cta):
    tags = "".join(f'<a href="#{i}">{t}</a>' for i, t in uses)
    return f'<div class="tcard proj"><h3>{title}</h3><p class="muted">{text}</p><div class="uses"><span>Usually uses</span>{tags}</div><a class="link" href="{href}">{cta}</a></div>'

services = f'''
<section class="hero" style="padding-bottom:24px"><div class="wrap stack">
  <span class="eyebrow">Services</span><h1 style="max-width:16ch">Design and drawings for your home</h1>
  <p class="lead">Extensions, new homes and changes to the house you have, across Derry, the North West and Donegal. Start with what you're planning, and we'll bring together the services it needs. <a href="pricing.html">See guide prices</a>.</p>
</div></section>
<section class="band-paper" id="projects" style="padding-block:clamp(48px,6vw,80px)"><div class="wrap">
  <div class="stack" style="max-width:640px"><span class="eyebrow">Your project</span><h2>What are you planning?</h2></div>
  <div class="tcards">
    {project("An extension or conversion", "More space at the back, above or in the loft or garage.", [("surveys", "Survey"), ("concept", "Concept design"), ("planning", "Planning drawings")], "house-extensions.html", "See extensions")}
    {project("A new home", "A one-off or replacement house, from checking the site to full planning.", [("concept", "Concept design"), ("planning", "Planning drawings"), ("visuals", "Visuals")], "new-homes.html", "See new homes")}
    {project("A better layout inside", "Rearranging the rooms you already have, with no extension.", [("surveys", "Survey"), ("interior", "Interior plans")], "pricing.html#interior", "See interior plan prices")}
    {project("Paperwork for past work", "Drawings and an application for work already built, often before a sale. Northern Ireland only.", [("surveys", "Survey"), ("planning", "Planning drawings")], "pricing.html#extensions", "See prices")}
  </div>
</div></section>
<section><div class="wrap">
  <div class="stack" style="max-width:640px;margin-bottom:24px"><span class="eyebrow">What we do</span><h2>The five services behind every project</h2><p class="lead">Most projects use two or three of these together. You can also ask for just one.</p></div>
{service("concept","01","Concept Design","Turn an idea into a clear direction. We study your site and how you want to use the space, then develop layout options through hand sketches.",["Site visit and brief","Hand-sketched layout options","A preferred layout, ready to develop","A short design summary"],"Extensions, renovations, new homes, and anyone not sure what's possible yet.")}
{service("planning","02","Planning Drawings","Everything your council needs to make a decision. We draw clear, accurate plans, elevations and sections, then prepare and submit the application for you.",["Measured survey of the existing building","Existing and proposed plans, elevations and sections","Site and location plans","A design statement where needed","A lower-cost remote option, drawn from your own measurements and photos","Drawings for work already built without paperwork, often needed before a sale","A site check before you buy a plot or apply"],"Extensions, dormers, loft and garage conversions, and new and replacement homes, in Northern Ireland and Donegal. Certificates of Lawfulness in Northern Ireland. Building Regulations drawings can be discussed case by case.",flip=True,more='<a class="link" href="house-extensions.html">Extensions</a><a class="link" href="new-homes.html">New homes</a>')}
{service("visuals","03","Architectural Visuals","See your project before it's built. Concept visuals and photoreal images that help you make decisions, win approval or market a property.",["Single images or sets of three","Interior or exterior views","Hand-drawn perspective sketches","One round of changes"],"Homeowners, self-builders, developers, estate agents, and planning or funding bids.")}
{service("surveys","04","Surveys","Accurate drawings of what's there now. We measure your house and draw it up, and for new homes we can arrange the site survey the council needs.",["Measured survey of an existing house","Existing floor plans and elevations as PDF","Topographical site surveys sourced through the studio, as an add-on to any service","Survey drawings checked and used as the base for your design"],"Homeowners planning work, builders and kitchen or interior companies who need existing drawings, sellers, and self-builders who need a site survey.",flip=True)}
{service("interior","05","Interior Plans","Settle the inside of your home on paper before work starts. We plan the rooms, then show where the lights, sockets, heating and ventilation go, so everyone on site works from the same drawing.",["Layout plans: two or three furnished options, then your chosen one drawn up with dimensions","Lighting plans: positions of lights, switches and dimmers, room by room","M&amp;E (mechanical and electrical) plans: positions of sockets, data points, radiators or underfloor heating, the boiler or heat pump, extractor fans and alarms","Any one on its own, all three as a full interior set, or added to an extension or new home"],"Renovations, rewires, new kitchens and bathrooms, extensions and new homes. The plans show positions only. Your electrician and heating engineer design, install and certify the systems.")}
</div></section>
<section class="band-paper" style="padding-block:56px"><div class="wrap grid-2">
  <p class="lead">Not sure which you need? Start with a free 30-minute intro call, or book a focused 1-hour design consultation.</p>
  <div class="btn-row"><a class="btn" href="{ACUITY}"{BOOK_ATTR}>Book a free intro call</a><a class="btn ghost" href="{CONSULT}" target="_blank" rel="noopener">Book a design consultation</a><a class="btn ghost" href="pricing.html">View pricing</a></div>
</div></section>'''

about = f'''
<section class="hero"><div class="wrap grid-2">
  <div class="stack"><span class="eyebrow">About</span><h1>Build forward from where you come from</h1>
  <p class="lead">Dúchas (DOO-khas) is the Irish word for heritage: what we inherit from the people and places before us, and what we choose to build on it. Studio Dúchas is founded on that idea.</p></div>
  <figure style="margin:0"><div class="ph" role="img" aria-label="Image coming soon"><img src="img/logo-stacked-lime.svg" alt=""></div></figure>
</div></section>

<section class="band-slate"><div class="wrap grid-2" style="align-items:start">
  <div class="stack"><span class="say">Dúchas · noun · DOO-khas</span><p class="meaning">Heritage, birthright, and a sense of belonging to a place.</p></div>
  <div class="stack"><p>Every project starts with listening. We want to understand the site, its history and materials, and the people who will live with the result. From there we develop ideas through hand sketches, careful drawings and clear visuals, so you can see and feel a design before a single decision is fixed.</p>
  <p>Based in Derry, we offer architectural visuals, concept design and planning drawings for homeowners and the trades and developers who work with them, across the North West and Donegal. We keep the work personal and considered, and we're honest about what each stage involves.</p>
  <p>Good design should feel like it belongs. Our aim is to create spaces that respect where they come from and are ready for what comes next.</p></div>
</div></section>

<section><div class="wrap">
  <div class="stack" style="max-width:640px"><span class="eyebrow">How we work</span><h2>Site first, then sketch, then decide together</h2></div>
  <div class="steps">
    <div><h3>Listen</h3><p class="muted">Your site, how you want to live there, and the practical needs: space, light, budget and planning rules.</p></div>
    <div><h3>Explore</h3><p class="muted">We research the site and its context, then test ideas through hand sketches and drawings.</p></div>
    <div><h3>Decide</h3><p class="muted">You're involved at each step, so you can see the design develop and make decisions with confidence.</p></div>
  </div>
</div></section>
{CTA}'''

contact = f'''
<section class="hero"><div class="wrap grid-2" style="align-items:start">
  <div class="stack">
    <span class="eyebrow">Contact</span><h1>Let's talk about your project</h1>
    <p class="lead">Tell us a little about your site and what you have in mind. We'll reply within two working days with how we can help and what the next steps would be.</p>
    <p class="muted">{AREA_LINE}</p>
    <div class="aside-card" id="book"><span class="eyebrow">Prefer to talk?</span><h3>Book a free 30-minute intro call</h3><p>A relaxed chat about your site and your ideas, what's possible, and which service fits best.</p>
      <a class="btn light" style="justify-self:start" href="{ACUITY if ACUITY_EXTERNAL else 'mailto:' + EMAIL + '?subject=Intro%20call'}"{BOOK_ATTR}>Book a call</a></div>
    <div class="aside-card" style="background:var(--oak)"><span class="eyebrow">Ready to start?</span><h3>Design consultation · 1 hour</h3><p>A focused hour on your project, by video or on site. We'll look at your site, brief and budget, sketch out options together and agree clear next steps.</p><p style="font-size:14px;opacity:.85">£95, taken off your first invoice if you go ahead.</p>
      <a class="btn light" style="justify-self:start" href="{CONSULT}" target="_blank" rel="noopener">Book a consultation</a></div>
    <div class="wa-row"><p class="muted">Quick question? Send a message on WhatsApp, or email <a href="mailto:{EMAIL}">{EMAIL}</a></p>{WA_BTN}</div>
  </div>
  <form class="form" action="https://api.web3forms.com/submit" method="POST">
    <input type="hidden" name="access_key" value="{FORM_KEY}">
    <input type="hidden" name="subject" value="New enquiry from studioduchas.com">
    <input type="hidden" name="from_name" value="studioduchas.com">
    <input type="hidden" name="redirect" value="{SITE}/thanks.html">
    <input type="checkbox" name="botcheck" class="hp" tabindex="-1" autocomplete="off" aria-hidden="true">
    <div class="two"><label for="first">First name<input id="first" type="text" name="First name" required autocomplete="given-name"></label>
    <label for="last">Last name<input id="last" type="text" name="Last name" required autocomplete="family-name"></label></div>
    <label for="email">Email<input id="email" type="email" name="email" required autocomplete="email"></label>
    <fieldset class="opts"><legend>What are you interested in? <span>(tick any)</span></legend><div class="opt-grid"><label class="check"><input type="checkbox" name="Interested in: Planning drawings: new home" value="Yes"><span>Planning drawings: new home</span></label><label class="check"><input type="checkbox" name="Interested in: Planning drawings: extension or alteration" value="Yes"><span>Planning drawings: extension or alteration</span></label><label class="check"><input type="checkbox" name="Interested in: Certificate of Lawfulness" value="Yes"><span>Certificate of Lawfulness</span></label><label class="check"><input type="checkbox" name="Interested in: Concept design" value="Yes"><span>Concept design</span></label><label class="check"><input type="checkbox" name="Interested in: Layout plan" value="Yes"><span>Layout plan</span></label><label class="check"><input type="checkbox" name="Interested in: Lighting plan" value="Yes"><span>Lighting plan</span></label><label class="check"><input type="checkbox" name="Interested in: M&amp;E plan" value="Yes"><span>M&amp;E plan</span></label><label class="check"><input type="checkbox" name="Interested in: Full interior set" value="Yes"><span>Full interior set</span></label><label class="check"><input type="checkbox" name="Interested in: Architectural visuals" value="Yes"><span>Architectural visuals</span></label><label class="check"><input type="checkbox" name="Interested in: Measured or site survey" value="Yes"><span>Measured or site survey</span></label><label class="check"><input type="checkbox" name="Interested in: Remote drawings (no site visit)" value="Yes"><span>Remote drawings (no site visit)</span></label><label class="check"><input type="checkbox" name="Interested in: Site check" value="Yes"><span>Site check</span></label><label class="check"><input type="checkbox" name="Interested in: Paperwork for work already built" value="Yes"><span>Paperwork for work already built</span></label><label class="check"><input type="checkbox" name="Interested in: Design consultation" value="Yes"><span>Design consultation</span></label><label class="check"><input type="checkbox" name="Interested in: Not sure yet" value="Yes"><span>Not sure yet</span></label></div></fieldset>
    <label for="message">Message<textarea id="message" name="Message" required placeholder="Where is the site, and what would you like to do?"></textarea></label>
    <label for="found"><span style="font-weight:600">How did you hear about us? <span class="muted" style="font-weight:400">(optional)</span></span><select id="found" name="How they found us" style="font:inherit;font-weight:400;color:var(--oak);background:var(--paper);border:1.5px solid var(--stone);border-radius:8px;padding:12px 14px;width:100%;margin-top:6px"><option value="">Choose one</option><option>Instagram</option><option>Facebook</option><option>Google search</option><option>Recommended by someone</option><option>A builder or trade partner</option><option>Saw our work or a sign</option><option>Other</option></select></label>
    <label class="check" for="news"><input id="news" type="checkbox" name="News and new work" value="Yes"><span>Send me occasional news and new work</span></label>
    <p class="muted" style="font-size:14px">By sending this form you agree to the <a href="privacy.html">Privacy Statement</a>.</p>
    <button class="btn" type="submit" style="justify-self:start">Send enquiry</button>
  </form>
</div></section>
<script>
document.querySelector("form.form").addEventListener("submit", function(e){{
  try {{
    var f = e.target, el = f.elements;
    if (el.botcheck && el.botcheck.checked) return;
    var ints = [].slice.call(f.querySelectorAll(".opts input:checked")).map(function(i){{ return i.name.replace("Interested in: ", ""); }});
    fetch("{SB_URL}/rest/v1/enquiries", {{ method: "POST", keepalive: true,
      headers: {{ "apikey": "{SB_KEY}", "Content-Type": "application/json", "Prefer": "return=minimal" }},
      body: JSON.stringify({{ first_name: el["First name"].value.slice(0,100), last_name: el["Last name"].value.slice(0,100), email: el.email.value.slice(0,200),
        interests: ints, message: (el.Message.value + (el["How they found us"].value ? "\\n\\nFound us via: " + el["How they found us"].value : "")).slice(0,5000), wants_news: el["News and new work"].checked }}) }}).catch(function(){{}});
    if (el["News and new work"].checked) fetch("{SB_URL}/rest/v1/rpc/subscribe", {{ method: "POST", keepalive: true,
      headers: {{ "apikey": "{SB_KEY}", "Content-Type": "application/json" }},
      body: JSON.stringify({{ p_email: el.email.value.trim().slice(0,200), p_name: (el["First name"].value + " " + el["Last name"].value).trim().slice(0,100), p_source: "Contact form" }}) }}).catch(function(){{}});
  }} catch(x) {{}}
}});
</script>'''

thanks = f'''
<section class="hero"><div class="wrap stack" style="max-width:720px">
  <span class="eyebrow">Message sent</span><h1>Thank you, your enquiry has been sent.</h1>
  <p class="lead">We'll read it properly and come back to you within two working days. In the meantime, you can see drawings and ideas on Instagram.</p>
  <div class="btn-row"><a class="btn" href="{INSTAGRAM}" target="_blank" rel="noopener">Follow @studio_duchas</a><a class="btn ghost" href="index.html">Back to home</a></div>
</div></section>'''


def legal(eyebrow, title, intro, items, reviewed=None):
    rows = "".join(f'<div class="item"><span class="n">{i+1:02d}</span><h2>{h}</h2>{b}</div>' for i, (h, b) in enumerate(items))
    rv = f'<p class="muted" style="margin-top:28px;font-size:14px">{reviewed}</p>' if reviewed else ""
    return f'''<section class="hero"><div class="wrap legal stack">
<span class="eyebrow">{eyebrow}</span><h1 style="font-size:clamp(40px,5vw,60px)">{title}</h1><p class="lead">{intro}</p>
<div style="margin-top:20px">{rows}</div>{rv}</div></section>'''


terms = legal("Legal", "Terms and Conditions", "These terms cover your use of this website. Design work is always agreed separately, in writing, before it starts.", [
 ("About these terms", f"<p>This website is run by Studio Dúchas, a design studio based in Northern Ireland. By using the site you agree to these terms. Questions: <a href=\"mailto:{EMAIL}\">{EMAIL}</a>.</p>"),
 ("Information on this site", "<p>Content on this site is general information about the services offered. It is not professional advice for your project. Services, availability and prices can change, and any work is agreed in writing before it starts.</p>"),
 ("Bookings and enquiries", "<p>Sending an enquiry or booking a consultation does not create a contract for design work. A free intro call carries no obligation. Design consultations cost £95, paid by card when you book. They can be cancelled or moved free of charge up to 24 hours before, with a full refund. Later than that, the fee may be kept.</p>"),
 ("Drawings, images and copyright", "<p>All drawings, visuals, photographs and text on this site belong to Studio Dúchas unless stated otherwise. Please don't copy or reuse them without permission. Sharing a link to a page is always welcome.</p>"),
 ("Liability and law", "<p>We take care to keep this site accurate, but we can't guarantee it is always complete or available. Nothing on it limits your rights as a consumer. These terms are governed by the law of Northern Ireland.</p>"),
], "Last updated: December 2026")

privacy = legal("Legal", "Privacy Statement", "How Studio Dúchas collects, uses and looks after your personal data.", [
 ("Who we are", f"<p>Studio Dúchas is a design studio based in Northern Ireland, and is responsible for the personal data collected through this website. Contact: <a href=\"mailto:{EMAIL}\">{EMAIL}</a>.</p>"),
 ("What we collect", "<ul><li>Your name, email, message and the options you choose when you use the contact form</li><li>Your company, type of business and phone (if given) as well, when you use the trade form</li><li>Your rating, comments and the name you give, if you leave feedback or a review</li><li>Your name, email, phone (if given) and appointment details when you book a call</li><li>Your email (and name, if given), if you join the mailing list in the website footer or tick the box for news and new work</li>" + ("<li>Your phone number, WhatsApp name and messages if you message the studio on WhatsApp</li>" if WHATSAPP else "") + "<li>Business names, contact names, emails and phone numbers that local firms publish on their own websites or in public directories</li></ul>"),
 ("Why we use it", "<p>To reply to your enquiry, arrange and hold consultations, and prepare a quote if you ask for one. That's because you asked us to, or because it's needed to provide a service. News emails are sent only if you opt in, a few times a year, and every one has an unsubscribe link. You can also unsubscribe at <a href=\"unsubscribe.html\">studioduchas.com/unsubscribe.html</a> or by replying to any email.</p><p>We also contact local businesses, such as builders, engineers and estate agents, about working together. We do this because we have a legitimate interest in finding good trades to work with. Every first email says where we found the address and how to stop hearing from us.</p>"),
 ("Sharing your data", "<p>We use trusted providers for website hosting, secure data storage, email, bookings, payments and messaging. They handle your data only to provide those services to us. Some may store data outside the UK, protected by safeguards approved under UK law. Email us if you'd like to know more. We never sell your data or share it for marketing.</p>"),
 ("How long we keep it", "<p>Enquiries that don't become projects are deleted after 12 months. Project records are kept for 6 years, for tax and insurance reasons. Mailing list details are kept until you unsubscribe. Business contacts we find ourselves are deleted 12 months after we were last in touch. If you ask us not to contact you, we keep only enough to make sure we don't.</p>"),
 ("Your rights", "<p>You can ask to see, correct or delete your data, or object to how it's used. Email us and we'll reply within one month. If you're unhappy with how we've handled your data, you can complain to the Information Commissioner's Office at <a href=\"https://ico.org.uk\" target=\"_blank\" rel=\"noopener\">ico.org.uk</a>.</p>"),
 ("Cookies and visitor counts" if GOATCOUNTER else "Cookies", ("<p>This website doesn't use cookies or advertising trackers, and its fonts are hosted on the site itself. To see how many people visit, we use a privacy-friendly counter that sets no cookies and doesn't identify you. It records only which pages are viewed, the site you came from, your browser and screen size, and your country.</p><p>" if GOATCOUNTER else "<p>This website doesn't use cookies, analytics or tracking, and its fonts are hosted on the site itself. ") + "Our booking and payment pages are run by other providers and may set their own essential cookies.</p>"),
], "Last updated: December 2026")

access = legal("Legal", "Accessibility Statement", "We want everyone to be able to use this website.", [
 ("Our commitment", "<p>This site is built to work for people who use screen readers, keyboard navigation, magnification or other assistive technology.</p>"),
 ("What we've done", "<ul><li>Text and background colours chosen for clear contrast</li><li>Descriptions (alt text) on images and drawings</li><li>Clear headings and plain language throughout</li><li>Forms that can be completed using a keyboard, and a skip link to the main content</li><li>A layout that works on phones, tablets and desktops, and respects reduced-motion settings</li></ul>"),
 ("Known limits", "<p>Some drawings and visuals may not fully describe their detail in text. If you need a description of any project image, or a drawing in another format, just ask.</p>"),
 ("Other formats", "<p>We're happy to provide information by email, phone, large print or another format that suits you, and to meet in an accessible location or by video.</p>"),
 ("Feedback", f"<p>If anything on the site is hard to use, please tell us at <a href=\"mailto:{EMAIL}\">{EMAIL}</a>. We aim to reply within five working days and fix problems where we can.</p>"),
], "Last reviewed: December 2026")

legalhub = f'''<section class="hero"><div class="wrap legal stack">
<span class="eyebrow">Legal</span><h1 style="font-size:clamp(40px,5vw,60px)">Policies and terms</h1>
<p class="lead">How this website works, how your data is looked after, and how the site is made accessible to everyone.</p>
<div style="margin-top:20px">
<div class="item"><span class="n">01</span><h2><a href="terms.html">Terms and Conditions</a></h2><p>Using this website, enquiries, bookings, consultation fees and copyright.</p></div>
<div class="item"><span class="n">02</span><h2><a href="privacy.html">Privacy Statement</a></h2><p>What personal data is collected, why, who handles it, and your rights.</p></div>
<div class="item"><span class="n">03</span><h2><a href="accessibility.html">Accessibility Statement</a></h2><p>How the site supports everyone, and how to ask for another format.</p></div>
</div><p class="muted" style="margin-top:28px;font-size:14px">Questions about any of these? Email <a href="mailto:{EMAIL}">{EMAIL}</a>.</p></div></section>'''

INLINE_STAGES = os.environ.get("INLINE_STAGES", "1") == "1"
STAGE_MAP = {"Outline planning": "outline", "Full planning: one new or replacement house": "newhome", "Reserved matters": "rm",
             "Single-storey extension or dormer": "ext1", "Two-storey extension": "ext2", "Certificate of Lawfulness": "clopud"}

STAGE_NAMES = ["Brief and site visit", "Concept", "Planning drawings", "Submission and support"]
STAGE_COVER = {"Concept pack": (1, 2), "Outline planning": (1, 3, 4), "Full planning: one new or replacement house": (1, 2, 3, 4),
               "Reserved matters": (2, 3, 4), "Single-storey extension or dormer": (1, 2, 3, 4), "Two-storey extension": (1, 2, 3, 4),
               "Certificate of Lawfulness": (1, 3, 4)}
def stage_line(name):
    cov = STAGE_COVER.get(name)
    if not cov: return ""
    items = "".join(f'<li class="{"on" if i in cov else "off"}{"" if (i in cov and (i + 1 in cov or i == 4)) else " gap"}"><span class="dot"></span><span class="lbl">{n}</span></li>' for i, n in enumerate(STAGE_NAMES, 1))
    covered = ", ".join(STAGE_NAMES[i - 1] for i in cov)
    return f'<ol class="sline" aria-label="Stages included: {covered}">{items}<li class="end"><span class="dot"></span><span class="lbl">Council decision</span></li></ol>'

def stage_rows(stages):
    return "".join(f'<div class="stg"><span class="sn">Stage {i}</span><div><h4>{n}</h4><ul>{"".join(f"<li>{x}</li>" for x in inc)}</ul></div><div class="pp"><span class="now">£{a:,}</span><span class="was">standard £{b:,}</span></div></div>' for i, (n, a, b, inc) in enumerate(stages, 1))

def fold(pid, title, hint, price, body):
    """One tap-to-open row on the pricing page; its name and lowest price stay visible while closed."""
    return f'<details class="pfold" id="{pid}"><summary><h3>{title}</h3><span class="pfh">{hint}</span><span class="pr">{price}</span></summary><div class="pbody">{body}</div></details>'

def stage_details(name):
    import feeguide
    pid = STAGE_MAP.get(name)
    if not (INLINE_STAGES and pid): return ""
    stages = next(p[3] for p in feeguide.PACKAGES if p[0] == pid)
    rows = stage_rows(stages)
    return f'<details class="stages"><summary>See the stage breakdown</summary>{rows}</details>'

def prow(name, note, founding, standard):
    return f'<div class="prow"><div><h3>{name}</h3><p class="muted">{note}</p>{stage_line(name)}</div><div class="pp"><span class="from">from</span><span class="now">£{founding}</span><span class="was">standard from £{standard}</span></div></div>' + stage_details(name)

# Summary table near the top of the pricing page. Prices come from feeguide.PACKAGES, so they always match the breakdowns below it.
GLANCE = [("ext1", "Single-storey extension or dormer", "Survey, existing and proposed plans, elevations and sections, site and location plans."),
          ("ext2", "Two-storey extension", "Survey, existing and proposed plans, elevations and sections, site and location plans, for a two-storey addition."),
          ("newhome", "New or replacement house", "Survey of any existing building, full plans, elevations, sections, site layout and a design statement, for homes up to about 200 m².")]
def glance_table():
    import feeguide, sketches
    pk = {p[0]: p[3] for p in feeguide.PACKAGES}
    notes = ["We visit, listen and look at what the site allows. Extensions include a measured survey",
             "Hand-sketched options, a meeting to choose one, and a round of changes",
             "Plans, elevations and sections, with site and location plans",
             "We fill in the forms, submit, and deal with the council until a decision"]
    r = lambda k: f'role="{k}"'
    head = "".join(f'<th scope="col" {r("columnheader")}><span class="gsk">{sketches.SKETCHES[i]()}</span><span class="gn">{n}</span></th>' for i, n, _ in GLANCE)
    total = "".join(f'<td {r("cell")}><span class="from">from</span><span class="now">£{sum(s[1] for s in pk[i]):,}</span><span class="was">standard from £{sum(s[2] for s in pk[i]):,}</span></td>' for i, _, _ in GLANCE)
    rows = "".join(f'<tr {r("row")}><th scope="row" {r("rowheader")}>{n}<span>{notes[k]}</span></th>' + "".join(f'<td {r("cell")}>£{pk[i][k][1]:,}</td>' for i, _, _ in GLANCE) + "</tr>" for k, n in enumerate(STAGE_NAMES))
    extra = f'<tr {r("row")}><th scope="row" {r("rowheader")}>One concept visual<span>A picture of your design, part of the 2027 launch offer</span></th>' + f'<td {r("cell")}>Free</td>' * 3 + "</tr>"
    inc = "".join(fold("inc-" + i, n, "", "", f'<p class="muted">{d}</p>' + stage_rows(pk[i])) for i, n, d in GLANCE)
    return f'''<section class="glance" id="at-a-glance"><div class="wrap" id="extensions"><span id="planning"></span>
  <div class="stack-sm"><span class="eyebrow">At a glance</span><h2>Our main jobs, side by side</h2></div>
  <table class="gt" {r("table")}><thead {r("rowgroup")}><tr {r("row")}><td {r("cell")}></td>{head}</tr></thead>
  <tbody {r("rowgroup")}><tr class="gtot" {r("row")}><th scope="row" {r("rowheader")}>The whole job<span>From first visit to council decision</span></th>{total}</tr>{rows}{extra}</tbody></table>
  <p class="muted gnote">Sketches are illustrative. All prices are starting points, and new house prices are for homes up to about 200 m². Each planning application also needs a £60 official map, and the council charges its own planning fee. <a href="#costs">See what else to budget for</a>.</p>
  <h3 class="ginc">What each job includes</h3>
  <div class="pfolds small">{inc}</div>
</div></section>'''

FEE_LINK = ("" if os.environ.get("INLINE_STAGES", "1") == "1" else '<p><a class="link" href="fee-guide.html">See what\'s included at each stage</a></p>') if os.environ.get("FEE_GUIDE", "1") == "1" else ""
pricing = f'''
<section class="hero" style="padding-bottom:24px"><div class="wrap stack">
  <span class="eyebrow"><a href="services.html" style="color:inherit">Services</a> · Pricing</span><h1 style="max-width:16ch">Clear, fixed fees. No surprises.</h1>
  <p class="lead">Every project gets a written, fixed-fee quote before any work starts. Prices below are starting points, so you know what to expect before we talk. Larger or more complex projects are quoted individually.</p>{FEE_LINK}
</div></section>
<section style="padding-top:8px;padding-bottom:8px"><div class="wrap">
  <div class="founding"><span class="eyebrow">2027 launch offer</span><p><strong>The studio is new, so every project booked before the end of 2027 gets launch prices,</strong> shown below. Extensions, dormers, full planning and reserved matters also include one free concept visual of your design.</p></div>
</div></section>
{glance_table()}
<section class="pmore"><div class="wrap">
  <div class="stack-sm"><span class="eyebrow">Everything else</span><h2>Other services</h2><p class="muted">Tap a service to see its prices.</p></div>
  <div class="pfolds">
  <details class="pfold" id="consult"><summary><h3>Consultations</h3><span class="pfh">Intro call, design consultation, site check</span><span class="pr">first call free</span></summary><div class="pbody">
    <div class="prow"><div><h3>Intro call · 30 minutes</h3><p class="muted">A relaxed chat about your site and ideas, and which service fits.</p></div><div class="pp"><span class="now">Free</span></div></div>
    <div class="prow"><div><h3>Design consultation · 1 hour</h3><p class="muted">A focused hour by video or on site: options sketched together and clear next steps. Already have plans? Bring them for a second opinion. The fee comes off your first invoice if you go ahead with a project.</p></div><div class="pp"><span class="now">£95</span></div></div>
    {prow("Site check", "For a plot you own or are thinking of buying. A site visit, a look at the planning history and policy, and a short written note on what's likely to be acceptable. The fee comes off your outline planning fee if you go ahead.", SITE_CHECK[0], SITE_CHECK[1]).replace('<span class="from">from</span>', "").replace("standard from", "standard")}
  </div></details>
  <details class="pfold" id="concept"><summary><h3>Concept design</h3><span class="pfh">Hand-sketched options and a preferred layout</span><span class="pr">from £325</span></summary><div class="pbody">
    {prow("Concept pack", "Site visit, brief, hand-sketched options and a preferred layout with a short design summary.", "325", "450")}
  </div></details>
  <details class="pfold" id="outline"><summary><h3>Outline planning and reserved matters</h3><span class="pfh">For a new house, one step at a time</span><span class="pr">from £395</span></summary><div class="pbody">
    {prow("Outline planning", "Site location and layout plans with an indicative design, to establish the principle of a house on the site.", "395", "650")}
    {prow("Reserved matters", "Detailed design drawings after outline permission is granted.", "1,295", "1,950")}
  </div></details>
  <details class="pfold" id="smaller-jobs"><summary><h3>Smaller jobs and certificates</h3><span class="pfh">Certificate of Lawfulness, loft or garage, work already built, remote drawings</span><span class="pr">from £{REMOTE[0]}</span></summary><div class="pbody">
    {prow("Certificate of Lawfulness", "Drawings and an application asking the council to confirm in writing that your project doesn't need planning permission. For homes in Northern Ireland.", "395", "550")}
    {prow("Loft or garage conversion", "Survey, existing and proposed plans and elevations, and in Northern Ireland a Certificate of Lawfulness application if planning permission isn't needed. If your loft needs a dormer, see the dormer price in the table above.", "395", "550")}
    {prow("Work already built without paperwork", "For homes in Northern Ireland, often before a sale. We draw what was built and prepare the application to put it right, either a Certificate of Lawfulness or retrospective planning permission. The council makes the decision, so approval can't be guaranteed. Building Control approval is separate.", "395", "550")}
    {prow("Remote drawings · no site visit", "For a single-storey extension or dormer. You send your measurements, photos and a rough sketch, and we draw existing and proposed plans and elevations, plus site and location plans, ready for you to submit. Submission and support can be added.", REMOTE[0], REMOTE[1])}
  </div></details>
  <details class="pfold" id="visuals"><summary><h3>Architectural visuals</h3><span class="pfh">Concept visual, photoreal stills</span><span class="pr">from £125</span></summary><div class="pbody">
    {prow("Concept visual", "A single clear image to test an idea or explain a design.", "125", "175")}
    {prow("Photoreal still", "One high-quality interior or exterior image.", "245", "325")}
    {prow("Set of three photoreal stills", "Three views of the same project, ideal for marketing or approval.", "595", "800")}
  </div></details>
  <details class="pfold" id="surveys"><summary><h3>Surveys</h3><span class="pfh">Measured survey, topographical survey</span><span class="pr">from £{SURVEY[0]}</span></summary><div class="pbody">
    {prow("Measured survey of a house", "A site visit to measure your house, drawn up as existing floor plans and elevations, sent as PDF. For a typical house up to about 150 m². Already included in every extension and Certificate of Lawfulness job, except remote drawings.", SURVEY[0], SURVEY[1])}
    <div class="prow"><div><h3>Topographical survey · add-on</h3><p class="muted">Can be added to any service above. We arrange a site survey with a local surveyor and check it before we design from it. The price depends on the site and project.</p></div><div class="pp"><span class="now" style="font-size:22px">Priced at quote</span></div></div>
  </div></details>
  <details class="pfold" id="interior"><summary><h3>Interior plans</h3><span class="pfh">Layout, lighting and M&amp;E plans</span><span class="pr">from £{LIGHTING[0]}</span></summary><div class="pbody">
    <p class="muted" style="margin:0 0 20px">For a home up to about 150 m². Order one on its own or add it to any project. We need a floor plan to draw on: send us yours, or add a measured survey.</p>
    {prow("Layout plan", "Two or three furnished floor plan options for rearranging the inside of your home, such as an open-plan kitchen, a new bathroom or a reworked upstairs. Your chosen option is then drawn up with dimensions. No planning application needed.", LAYOUT[0], LAYOUT[1])}
    {prow("Lighting plan", "Your floor plan with the position of every light, switch and dimmer, and a key to the type of fitting.", LIGHTING[0], LIGHTING[1])}
    {prow("M&amp;E plan", "Mechanical and electrical: the positions of sockets, data points, radiators or underfloor heating, the boiler or heat pump, extractor fans and smoke alarms.", MEP[0], MEP[1])}
    {prow("Lighting and M&amp;E plans together", "Both plans for the same home, checked against each other.", LIGHT_MEP[0], LIGHT_MEP[1])}
    {prow("Full interior set", "Layout, lighting and M&amp;E plans together, for less than buying them separately.", INTERIOR[0], INTERIOR[1])}
    <p class="muted" style="font-size:14px;margin-top:16px">Lighting and M&amp;E plans show positions only. They don't include circuit design, heat-loss or load calculations, or certificates, which come from your electrician or heating engineer.</p>
  </div></details>
  </div>
</div></section>
<script>
(function(){{
  function show(){{ var d = location.hash && document.getElementById(location.hash.slice(1)); if (d && d.matches("details.pfold")) {{ d.open = true; d.scrollIntoView(); }} }}
  addEventListener("hashchange", show); show();
  document.addEventListener("click", function(e){{ var a = e.target.closest('a[href*="#"]'); if (a && a.hash && a.hash === location.hash) setTimeout(show, 0); }});
  var shut = [];
  addEventListener("beforeprint", function(){{ shut = [].slice.call(document.querySelectorAll("details.pfold:not([open]),details.cfold:not([open])")); shut.forEach(function(d){{ d.open = true; }}); }});
  addEventListener("afterprint", function(){{ shut.forEach(function(d){{ d.open = false; }}); }});
}})();
</script>
<section class="band-paper" id="costs"><div class="wrap">
  <div class="stack" style="max-width:640px"><span class="eyebrow">Good to know</span><h2>What your fee covers, and what else to budget for</h2></div>
  <div class="costs">
    <details class="cfold" open><summary><h3>Included in the fee</h3></summary>
      <ul class="ticks"><li>A fixed quote in writing before work starts</li><li>One round of changes on each stage</li><li>Drawings sent as PDF, ready to submit or print</li><li>Travel within 15 miles of Derry</li><li>One free concept visual of your design with an extension, dormer, full planning or reserved matters job (not remote drawings)</li></ul></details>
    <details class="cfold" open><summary><h3>Added to your quote if needed</h3></summary>
      <ul class="ticks"><li>Official map and licence for the site location plan (Ordnance Survey, or Tailte Éireann in Donegal): £{OS_MAP} on every planning application</li><li>Topographical survey, sourced through the studio: priced in your quote, as it depends on the site and project</li><li>Travel beyond 15 miles of Derry: 45p a mile</li><li>Extra work beyond the quote: £40 an hour, always agreed with you first</li><li>Building Regulations drawings, if you want them: discussed and quoted case by case</li></ul></details>
    <details class="cfold" open><summary><h3>Paid separately, to others</h3></summary>
      <ul class="ticks no"><li>The council's planning fee, paid to the council: £347 for a householder application in Northern Ireland and about £174 for a Certificate of Lawfulness for a planned extension. For a new home it depends on the application and site</li><li>A structural engineer, if the design needs one</li><li>Your electrician and heating engineer, who design, install and certify their own work</li><li>Surveys and reports the site may need, such as a tree, bat or drainage survey</li><li>Building control fees, if your project needs Building Regulations approval</li></ul></details>
  </div>
  <script>if (matchMedia("(max-width:900px)").matches) document.querySelectorAll(".cfold").forEach(function(d){{ d.open = false; }});</script>
  <p class="muted" style="font-size:14px;margin-top:28px">Everything we charge is listed on your written quote, and the quote is fixed. We'll tell you early on which of the "paid separately" costs your project is likely to need. Payment: 50% to start, 50% on completion. No VAT is charged on Northern Ireland projects. For Donegal, your written quote will confirm whether VAT applies.</p>
</div></section>
<section id="faq"><div class="wrap" style="max-width:820px">
  <div class="stack"><span class="eyebrow">Questions</span><h2>Common questions</h2></div>
  <div class="faq">{"".join(f'<details><summary>{q}</summary><p>{a}</p></details>' for q, a in FAQS)}</div>
</div></section>
{CTA}'''


def projcard(n, kind, title, text):
    return f'<div class="card">{plate(kind)}<span class="num">{n:02d} · {kind}</span><h3>{title}</h3><p class="muted">{text}</p><span class="soon">Coming soon</span></div>'

projects = f'''
<section class="hero" style="padding-bottom:24px"><div class="wrap stack">
  <span class="eyebrow">Projects</span><h1 style="max-width:18ch">Work in progress, and more on the way</h1>
  <p class="lead">This page will show a selection of studio work: concept designs, planning drawings and visuals, each with the story of the site and the ideas behind it. New projects are being added soon.</p>
</div></section>
<section class="band-paper"><div class="wrap">
  <div class="cards">
    {projcard(1, "Concept Design", "Project coming soon", "Drawings, photos and the story behind the design will be added here.")}
    {projcard(2, "Planning Drawings", "Project coming soon", "Drawings, photos and the story behind the design will be added here.")}
    {projcard(3, "Architectural Visuals", "Project coming soon", "Drawings, photos and the story behind the design will be added here.")}
    {projcard(4, "Concept Design", "Project coming soon", "Drawings, photos and the story behind the design will be added here.")}
    {projcard(5, "Planning Drawings", "Project coming soon", "Drawings, photos and the story behind the design will be added here.")}
    {projcard(6, "Architectural Visuals", "Project coming soon", "Drawings, photos and the story behind the design will be added here.")}
  </div>
  <div class="btn-row" style="margin-top:48px"><a class="btn" href="{INSTAGRAM}" target="_blank" rel="noopener">Follow the studio on Instagram</a></div>
</div></section>
{CTA}'''

review = f'''<section class="hero"><div class="wrap stack" style="max-width:640px">
<span class="eyebrow">Your review</span>
<h1>How did we do?</h1>
<p class="lead">Thank you for choosing Studio Dúchas. A few honest lines about working together would mean a great deal to a small studio, and help other people decide.</p>
<form id="rv" class="stack" style="margin-top:8px">
  <fieldset style="border:0;padding:0;margin:0"><legend style="font-weight:600;margin-bottom:6px">Your rating</legend>
  <div class="stars" id="rvStars">{"".join(f'<label title="{i} out of 5"><input type="radio" name="s" value="{i}" required><span aria-hidden="true">★</span><span class="sr">{i} out of 5</span></label>' for i in range(1, 6))}</div></fieldset>
  <label for="rvt" style="font-weight:600">Your review</label>
  <textarea id="rvt" maxlength="800" required placeholder="What was it like working together? What difference did it make to your project?" style="min-height:140px"></textarea>
  <label for="rvn" style="font-weight:600">Name to show <span class="muted" style="font-weight:400">(for example, Aoife, Derry)</span></label>
  <input id="rvn" type="text" maxlength="60" required autocomplete="given-name">
  <label style="display:flex;gap:10px;align-items:flex-start"><input type="checkbox" id="rvok" style="width:20px;height:20px;margin-top:2px;accent-color:var(--slate)"> <span>I'm happy for Studio Dúchas to show this review, with the name above, on its website and social media.</span></label>
  <p class="muted" style="font-size:14px">Your review comes straight to us. See the <a href="privacy.html">Privacy Statement</a>.</p>
  <div class="btn-row"><button class="btn" type="submit" id="rvSend">Send review</button></div>
  <p id="rvErr" style="color:#a4462f;display:none">Sorry, that didn't send. Please try again, or just reply to our email instead.</p>
</form>
<div id="rvDone" class="stack" style="display:none"><h2>Thank you so much</h2><p class="lead">We really appreciate you taking the time. Good luck with the next stage of your project.</p><div class="btn-row"><a class="btn ghost" href="index.html">Visit the website</a></div></div>
</div></section>
<script>
(function(){{
  var t = (new URLSearchParams(location.search).get("t") || "").replace(/[^a-z0-9]/gi, "").slice(0, 40);
  var labs = document.querySelectorAll("#rvStars label");
  document.getElementById("rvStars").addEventListener("change", function(e){{ var v = +e.target.value; labs.forEach(function(l, i){{ l.classList.toggle("on", i < v); }}); }});
  document.getElementById("rv").addEventListener("submit", function(e){{
    e.preventDefault();
    var r = document.querySelector("input[name=s]:checked"), txt = document.getElementById("rvt").value.trim(), nm = document.getElementById("rvn").value.trim();
    if (!r || !txt || !nm) return;
    var ok = document.getElementById("rvok").checked;
    var btn = document.getElementById("rvSend"); btn.disabled = true; btn.textContent = "Sending…";
    fetch("{SB_URL}/rest/v1/feedback", {{ method: "POST",
      headers: {{ "apikey": "{SB_KEY}", "Content-Type": "application/json", "Prefer": "return=minimal" }},
      body: JSON.stringify({{ token: t || null, reason: "Review: " + r.value + "/5" + (ok ? " · OK to publish" : " · private"), comment: (txt.slice(0, 900) + "\\n\\n— " + nm.slice(0, 60)) }})
    }}).then(function(res){{ if (!res.ok) throw 0;
      document.getElementById("rv").style.display = "none"; document.getElementById("rvDone").style.display = ""; window.scrollTo(0, 0);
    }}).catch(function(){{ btn.disabled = false; btn.textContent = "Send review"; document.getElementById("rvErr").style.display = ""; }});
  }});
}})();
</script>'''

FB_REASONS = ["The price", "I went with another designer", "The project is on hold or cancelled", "The timing didn't suit", "I wasn't sure it was the right fit", "Something else"]
feedback = f'''<section class="hero"><div class="wrap stack" style="max-width:640px">
<span class="eyebrow">Quick feedback</span>
<h1>Thank you for considering Studio Dúchas</h1>
<p class="lead">If you have a moment, what made you decide not to go ahead? Tap whichever fits best. Your answer comes straight to us and nowhere else, and there are no wrong answers.</p>
<form id="fb" class="stack" style="margin-top:8px">
  <div class="fbopts" style="display:grid;gap:10px">{"".join(f'<label class="fbopt" style="display:flex;gap:12px;align-items:center;background:var(--paper,#fff);border:1.5px solid var(--stone);border-radius:10px;padding:14px 16px;cursor:pointer;font-weight:500"><input type="radio" name="r" value="{r}" required style="accent-color:var(--slate);width:20px;height:20px"> {r}</label>' for r in FB_REASONS)}</div>
  <label for="fbc" style="font-weight:600">Anything you'd like to add? (optional)</label>
  <textarea id="fbc" maxlength="1000" placeholder="Even one line really helps." style="min-height:110px"></textarea>
  <div class="btn-row"><button class="btn" type="submit" id="fbSend">Send feedback</button></div>
  <p id="fbErr" style="color:#a4462f;display:none">Sorry, that didn't send. Please try again, or just reply to our email instead.</p>
</form>
<div id="fbDone" class="stack" style="display:none"><h2>Thank you, that really helps</h2><p class="lead">We appreciate you taking the time. If anything changes in the future, we'd be delighted to help with your project.</p><div class="btn-row"><a class="btn ghost" href="index.html">Visit the website</a></div></div>
</div></section>
<style>.fbopt:has(input:checked){{border-color:var(--slate);box-shadow:0 0 0 3px rgba(79,107,110,.18)}}</style>
<script>
(function(){{
  var t = (new URLSearchParams(location.search).get("t") || "").replace(/[^a-z0-9]/gi, "").slice(0, 40);
  document.getElementById("fb").addEventListener("submit", function(e){{
    e.preventDefault();
    var r = document.querySelector("input[name=r]:checked"); if (!r) return;
    var btn = document.getElementById("fbSend"); btn.disabled = true; btn.textContent = "Sending…";
    fetch("{SB_URL}/rest/v1/feedback", {{ method: "POST",
      headers: {{ "apikey": "{SB_KEY}", "Content-Type": "application/json", "Prefer": "return=minimal" }},
      body: JSON.stringify({{ token: t || null, reason: r.value, comment: document.getElementById("fbc").value.trim().slice(0, 1000) || null }})
    }}).then(function(res){{ if (!res.ok) throw 0;
      document.getElementById("fb").style.display = "none"; document.getElementById("fbDone").style.display = ""; window.scrollTo(0, 0);
    }}).catch(function(){{ btn.disabled = false; btn.textContent = "Send feedback"; document.getElementById("fbErr").style.display = ""; }});
  }});
}})();
</script>'''

unsubscribe = f'''<section class="hero"><div class="wrap stack" style="max-width:640px">
<span class="eyebrow">Mailing list</span>
<h1>Unsubscribe</h1>
<p class="lead">Sorry to see you go. Enter your email and you won't get any more news emails from Studio Dúchas.</p>
<form id="un" class="stack" style="margin-top:8px" novalidate>
  <label for="unE" style="font-weight:600">Your email<input id="unE" type="email" autocomplete="email" required></label>
  <div class="btn-row"><button class="btn" type="submit" id="unB">Unsubscribe</button></div>
  <p id="unErr" style="color:#a4462f;display:none">Sorry, that didn't work. Please try again, or reply "unsubscribe" to any email.</p>
</form>
<div id="unDone" class="stack" style="display:none"><h2>You're unsubscribed</h2><p class="lead">You won't get any more news emails. If you're working with us on a project, emails about your project will still come as normal.</p><div class="btn-row"><a class="btn ghost" href="index.html">Visit the website</a></div></div>
</div></section>
<script>
(function(){{
  var q = new URLSearchParams(location.search).get("e"); if (q) document.getElementById("unE").value = q.slice(0, 200);
  document.getElementById("un").addEventListener("submit", function(e){{
    e.preventDefault(); var v = document.getElementById("unE").value.trim();
    if (!/^[^@\\s]+@[^@\\s]+\\.[^@\\s]+$/.test(v)) {{ document.getElementById("unE").focus(); return; }}
    var b = document.getElementById("unB"); b.disabled = true; b.textContent = "Unsubscribing…";
    fetch("{SB_URL}/rest/v1/rpc/unsubscribe", {{ method: "POST", headers: {{ "apikey": "{SB_KEY}", "Content-Type": "application/json" }}, body: JSON.stringify({{ p_email: v.slice(0, 200) }}) }})
    .then(function(r){{ if (!r.ok) throw 0; document.getElementById("un").style.display = "none"; document.getElementById("unDone").style.display = ""; window.scrollTo(0, 0); }})
    .catch(function(){{ b.disabled = false; b.textContent = "Unsubscribe"; document.getElementById("unErr").style.display = ""; }});
  }});
}})();
</script>'''

TRADE_TYPES = ["Developer or self-build company", "Builder or contractor", "Interior designer", "Kitchen, bathroom or interiors showroom", "Estate agent", "Landlord", "Other trade or professional"]
trade = f'''
<section class="hero"><div class="wrap grid-2">
  <div class="stack">
    <span class="eyebrow">Trade &amp; Partners</span><h1>Let's work together</h1>
    <p class="lead">Design support for developers, builders, interior designers, showrooms and agents. Planning drawings, concept design and visuals, priced to suit your work, with terms that suit a business.</p>
    <div class="btn-row" style="margin-top:8px"><a class="btn" href="#trade-form">Open a trade account</a><a class="btn ghost" href="#trade-pricing">How pricing works</a></div>
  </div>
  <figure style="margin:0"><div class="ph" role="img" aria-label="Image coming soon"><img src="img/logo-stacked-lime.svg" alt=""></div></figure>
</div></section>

<section class="band-paper"><div class="wrap">
  <div class="stack" style="max-width:640px"><span class="eyebrow">Who it's for</span><h2>Built around how you work</h2></div>
  <div class="tcards">
    <div class="tcard"><span class="num">01</span><h3>Developers and self-build companies</h3><p class="muted">Outline, full planning and reserved matters drawings for single plots and small sites, with house types designed once and adapted for each plot.</p></div>
    <div class="tcard"><span class="num">02</span><h3>Builders and contractors</h3><p class="muted">Planning drawings and Certificates of Lawfulness for your customers' extensions and alterations, plus lighting and M&amp;E position plans for your electrician and plumber to price from.</p></div>
    <div class="tcard"><span class="num">03</span><h3>Interior designers and showrooms</h3><p class="muted">Concept and photoreal visuals of kitchens, bathrooms and interiors that help your clients say yes, with layout, lighting and M&amp;E plans to match.</p></div>
    <div class="tcard"><span class="num">04</span><h3>Estate agents</h3><p class="muted">A pack for homes with room to grow: a measured floor plan and one sketch of what the property could be, so buyers can picture it. The sketch is an idea, not a planning permission.</p></div>
  </div>
  <p class="muted" style="margin-top:28px"><strong>Landlords:</strong> planning drawings and measured floor plans for shared houses (HMOs) are available too, priced on enquiry.</p>
</div></section>

<section id="trade-pricing"><div class="wrap grid-2" style="align-items:start">
  <div class="stack"><span class="eyebrow">Trade pricing</span><h2>Priced on enquiry</h2>
    <p class="lead">Every business works differently, so trade work is quoted to suit the job, the volume and how often we work together. Tell us what you have coming up and we'll send a clear, fixed quote.</p>
    <div class="btn-row"><a class="btn" href="#trade-form">Ask for a trade quote</a></div></div>
  <div class="stack">
    <div class="bundle"><div><h3>More than one plot or house type</h3><p class="muted">Once a house type is designed, we can adapt it for other plots on the same site, so each extra plot costs less. Interior plans for several homes also cost less each when ordered together.</p></div></div>
    <div class="bundle"><div><h3>Visual packs</h3><p class="muted">Several concept or photoreal images of one project, priced together for less than buying them one at a time.</p></div></div>
    <div class="bundle"><div><h3>Repeat work</h3><p class="muted">Regular work through the year gets better rates.</p></div></div>
    <div class="bundle"><div><h3>Small developments</h3><p class="muted">Site layout, house types, plot drawings and the planning application priced as parts, instead of a full fee per house. Larger schemes are quoted individually.</p></div></div>
    <p class="muted" style="font-size:14px">Trade quotes never cost more than the homeowner prices on the <a href="pricing.html">pricing page</a>. Once agreed, the quote is fixed. Council fees, Ordnance Survey maps, surveys, engineers and specialist reports are extra, and Building Regulations drawings can be discussed case by case. A trade price sheet comes with your trade account.</p>
  </div>
</div></section>

<section class="band-slate"><div class="wrap grid-2" style="align-items:start">
  <div class="stack"><span class="eyebrow">Trade account</span><h2>Terms that suit a business</h2></div>
  <div class="stack"><ul class="ticks light">
    <li>Invoices to your company, with your purchase order numbers</li>
    <li>30-day payment terms once your first job is complete</li>
    <li>Priority booking for surveys and deadlines</li>
    <li>One point of contact from first sketch to planning decision</li>
    <li>Drawings as PDF, and CAD files on request</li>
    <li>Building Regulations drawings discussed and quoted case by case</li>
    <li>Business terms of appointment written for companies</li></ul></div>
</div></section>

<section><div class="wrap grid-2" style="align-items:start">
  <div class="stack"><span class="eyebrow">Working together</span><h2>Good work goes both ways</h2></div>
  <div class="stack"><p class="lead">When a client needs a builder, an engineer or an interior designer, we recommend trusted partners in our handover pack. Work with us and you'll be on that list, with your permission.</p>
  <p class="muted">There are no referral fees either way. Clients get honest recommendations, and good trades get good work.</p></div>
</div></section>

<section class="band-paper" id="trade-form"><div class="wrap grid-2" style="align-items:start">
  <div class="stack"><span class="eyebrow">Get started</span><h2>Open a trade account</h2>
    <p class="lead">Tell us about your business and the kind of work you have coming up. We'll reply within two working days to arrange a short call.</p>
    <p class="muted">Or email <a href="mailto:{EMAIL}">{EMAIL}</a>, or send a quick message on WhatsApp.</p>{WA_BTN}</div>
  <form class="form" id="tradeF" action="https://api.web3forms.com/submit" method="POST">
    <input type="hidden" name="access_key" value="{FORM_KEY}">
    <input type="hidden" name="subject" value="New TRADE enquiry from studioduchas.com">
    <input type="hidden" name="from_name" value="studioduchas.com">
    <input type="hidden" name="redirect" value="{SITE}/thanks.html">
    <input type="checkbox" name="botcheck" class="hp" tabindex="-1" autocomplete="off" aria-hidden="true">
    <label for="tco">Company<input id="tco" type="text" name="Company" required autocomplete="organization"></label>
    <div class="two"><label for="tfirst">First name<input id="tfirst" type="text" name="First name" required autocomplete="given-name"></label>
    <label for="tlast">Last name<input id="tlast" type="text" name="Last name" required autocomplete="family-name"></label></div>
    <div class="two"><label for="temail">Email<input id="temail" type="email" name="email" required autocomplete="email"></label>
    <label for="tphone"><span style="font-weight:600">Phone <span class="muted" style="font-weight:400">(optional)</span></span><input id="tphone" type="tel" name="Phone" autocomplete="tel"></label></div>
    <label for="ttype">Your business<select id="ttype" name="Trade type" required class="sel"><option value="">Choose one</option>{"".join(f"<option>{t}</option>" for t in TRADE_TYPES)}</select></label>
    <label for="tmsg">What do you have coming up?<textarea id="tmsg" name="Message" required placeholder="e.g. Two plots in Eglinton needing full planning, or kitchen visuals for three clients a month"></textarea></label>
    <p class="muted" style="font-size:14px">By sending this form you agree to the <a href="privacy.html">Privacy Statement</a>.</p>
    <button class="btn" type="submit" style="justify-self:start">Send trade enquiry</button>
  </form>
</div></section>
<script>
document.getElementById("tradeF").addEventListener("submit", function(e){{
  try {{
    var el = e.target.elements; if (el.botcheck && el.botcheck.checked) return;
    fetch("{SB_URL}/rest/v1/enquiries", {{ method: "POST", keepalive: true,
      headers: {{ "apikey": "{SB_KEY}", "Content-Type": "application/json", "Prefer": "return=minimal" }},
      body: JSON.stringify({{ first_name: el["First name"].value.slice(0,100), last_name: el["Last name"].value.slice(0,100), email: el.email.value.slice(0,200),
        interests: ["Trade: " + el["Trade type"].value], wants_news: false,
        message: ("Company: " + el.Company.value + (el.Phone.value ? "\\nPhone: " + el.Phone.value : "") + "\\n\\n" + el.Message.value).slice(0,5000) }}) }}).catch(function(){{}});
  }} catch(x) {{}}
}});
</script>'''

def qa(items): return '<div class="faq">' + "".join(f'<details><summary>{q}</summary><p>{a}</p></details>' for q, a in items) + '</div>'
def mini(title, text, price): return f'<div class="tcard"><h3>{title}</h3><p class="muted">{text}</p><p class="mp">{price}</p></div>'
HOLD = '<figure style="margin:0"><div class="ph" role="img" aria-label="Image coming soon"><img src="img/logo-stacked-lime.svg" alt=""></div></figure>'

EXT_QS = [
 ("Do I need planning permission for my extension?", 'Not always. In Northern Ireland, many single-storey rear extensions are permitted development if they stay within set limits. <a href="journal-extension-planning-permission-northern-ireland.html">Read the guide to those limits</a>, or ask us on a free intro call.'),
 ("Can you help if an extension was built without permission?", "Yes, for homes in Northern Ireland. We draw what was built and prepare either a Certificate of Lawfulness or a retrospective planning application. The council makes the decision, so we'll tell you what we think your chances are before you commit."),
 ("Can you draw it without visiting?", "Yes, for a single-storey extension or dormer. You send measurements, photos and a rough sketch, and we draw from those. It costs less, and a site visit is still the safer route for a complicated house."),
 ("What about Building Regulations?", "Most extensions and loft conversions need Building Control approval as well as any planning permission. Building Regulations drawings are considered case by case, and quoted separately."),
]
extensions = f'''
<section class="hero"><div class="wrap grid-2">
  <div class="stack"><span class="eyebrow"><a href="services.html" style="color:inherit">Services</a> · Extensions</span><h1>House extensions, drawn and ready for planning</h1>
  <p class="lead">Planning drawings for extensions, dormers, loft and garage conversions across Derry, the North West and Donegal. You get a fixed fee before any work starts.</p>
  <div class="btn-row" style="margin-top:8px"><a class="btn" href="contact.html">Tell us about your extension</a><a class="btn ghost" href="pricing.html#extensions">See full pricing</a></div></div>
  {HOLD}
</div></section>
<section class="band-paper"><div class="wrap">
  <div class="stack" style="max-width:640px"><span class="eyebrow">What we draw</span><h2>From a back kitchen to a bigger house</h2></div>
  <div class="tcards">
    {mini("Single-storey or dormer", "A bigger kitchen, a sunroom, or a loft room with a dormer.", "from £595")}
    {mini("Two-storey", "Extra bedrooms above a bigger ground floor.", "from £795")}
    {mini("Loft or garage conversion", "A new room in space you already have, with no dormer or extension.", "from £395")}
    {mini("Work already built", "Drawings and an application for work done without paperwork, often before a sale. Northern Ireland only.", "from £395")}
  </div>
  <p class="muted" style="font-size:14px;margin-top:24px">These are 2027 launch prices. The council's own fee, a structural engineer and the Ordnance Survey map are separate. <a href="pricing.html#costs">See what else to budget for</a>.</p>
</div></section>
<section><div class="wrap grid-2" style="align-items:start">
  <div class="stack"><span class="eyebrow">What you get</span><h2>Everything the council needs to see</h2></div>
  <div class="stack"><ul class="ticks"><li>A site visit and measured survey of your house</li><li>Layout options as hand sketches for single and two-storey extensions, so you can choose before anything is fixed</li><li>Existing and proposed plans and elevations, with sections where needed</li><li>Site and location plans</li><li>The application prepared and submitted, with the council's questions answered</li><li>One free concept visual of your design, with an extension or dormer</li></ul>
  <p class="muted">This brings together our <a href="services.html#surveys">survey</a>, <a href="services.html#concept">concept design</a> and <a href="services.html#planning">planning drawings</a> services.</p>
  <p class="muted">You can add <a href="services.html#interior">layout, lighting and M&amp;E plans</a> to show where the furniture, lights, sockets and heating go.</p></div>
</div></section>
<section class="band-slate"><div class="wrap grid-2" style="align-items:start">
  <div class="stack"><span class="eyebrow">Planning permission</span><h2>You might not need it</h2></div>
  <div class="stack"><p class="lead">In Northern Ireland, a smaller extension can often go ahead without planning permission. A Certificate of Lawfulness puts that in writing, which helps when you sell.</p><p>Donegal has its own rules and its own process, and we'll explain what applies to your house.</p>
  <a class="btn light" style="justify-self:start" href="journal-extension-planning-permission-northern-ireland.html">Read the Northern Ireland guide</a></div>
</div></section>
<section><div class="wrap" style="max-width:820px"><div class="stack"><span class="eyebrow">Questions</span><h2>Common questions</h2></div>{qa(EXT_QS)}</div></section>
{CTA}'''

NEW_QS = [
 ("Should I apply for outline or full planning first?", "Outline is useful when you need to know whether a house is acceptable in principle, for example before you buy or sell a site. If you already own the site and know what you want, going straight to full planning can save a step."),
 ("Can you look at a site before I buy it?", f"Yes. A site check costs £{SITE_CHECK[0]} at launch prices. We visit, look at the planning history and policy, and send a short written note on what's likely to be acceptable. It isn't a guarantee of permission, and the fee comes off your outline planning fee if you go ahead."),
 ("Is it harder to get permission in the countryside?", "It can be. Rural sites have extra policy tests in Northern Ireland, and in rural Donegal the council may ask you to show a housing need in the area. It's worth checking this before you spend money on a design."),
 ("What does the council charge?", "In Northern Ireland, the planning fee for one new house is £515 for outline or reserved matters and £1,035 for full planning. You pay that to the council, separately from our fee. Donegal has its own fees."),
 ("Will I need other surveys?", "Often a topographical survey, which we can source for you. Some sites also need a drainage, tree or wildlife report. We'll tell you early on which ones are likely."),
]
newhomes = f'''
<section class="hero"><div class="wrap grid-2">
  <div class="stack"><span class="eyebrow"><a href="services.html" style="color:inherit">Services</a> · New homes</span><h1>A new home that suits its site</h1>
  <p class="lead">Design and planning drawings for one-off and replacement houses across Derry, the North West and Donegal, starting with the land and how you want to live on it.</p>
  <div class="btn-row" style="margin-top:8px"><a class="btn" href="contact.html">Tell us about your site</a><a class="btn ghost" href="pricing.html#planning">See full pricing</a></div></div>
  {HOLD}
</div></section>
<section class="band-paper"><div class="wrap">
  <div class="stack" style="max-width:640px"><span class="eyebrow">Where are you now?</span><h2>Start at the stage you're at</h2></div>
  <div class="tcards">
    {mini("Thinking of buying a site", "A site check: a visit, a planning search and a short note on what's likely to be acceptable.", f"£{SITE_CHECK[0]}")}
    {mini("Need a yes in principle", "Outline planning, to find out if a house is acceptable on the site before the design is fixed.", "from £395")}
    {mini("Outline already granted", "Reserved matters: the detailed design that follows an outline permission.", "from £1,295")}
    {mini("Ready to design", "Full planning for one new or replacement house, up to about 200 m².", "from £1,595")}
  </div>
  <p class="muted" style="font-size:14px;margin-top:24px">These are 2027 launch prices. Council fees, the Ordnance Survey map and any specialist surveys are separate. <a href="pricing.html#costs">See what else to budget for</a>.</p>
</div></section>
<section><div class="wrap grid-2" style="align-items:start">
  <div class="stack"><span class="eyebrow">What you get</span><h2>With full planning</h2></div>
  <div class="stack"><ul class="ticks"><li>A site visit, photos and a planning policy check</li><li>Two or three design options as sketches, showing the layout and where the house sits</li><li>Floor plans, elevations and sections</li><li>Site layout, location plan and a landscaping outline</li><li>A design statement</li><li>The application submitted, with the council's questions answered until a decision</li><li>One free concept visual of your design</li></ul>
  <p class="muted">This brings together our <a href="services.html#concept">concept design</a>, <a href="services.html#planning">planning drawings</a> and <a href="services.html#visuals">visuals</a> services.</p>
  <p class="muted">You can add <a href="services.html#interior">layout, lighting and M&amp;E plans</a> to show where the furniture, lights, sockets and heating go.</p></div>
</div></section>
<section class="band-slate"><div class="wrap grid-2" style="align-items:start">
  <div class="stack"><span class="eyebrow">Approach</span><h2>The site comes first</h2></div>
  <div class="stack"><p class="lead">Before drawing a house, we look at the sun, the wind, the views, the road and the buildings around it.</p><p>Older homes in this part of the country were placed with care: tucked into the land, sheltered and turned to the light. Those lessons still make a warmer and more comfortable house.</p></div>
</div></section>
<section><div class="wrap" style="max-width:820px"><div class="stack"><span class="eyebrow">Questions</span><h2>Common questions</h2></div>{qa(NEW_QS)}</div></section>
{CTA}'''

PAGES = {
 "index.html": ("Home", "Architectural design studio in Derry. Concept design, planning drawings and visuals for homes and extensions across the North West and Donegal. Fixed fees, free intro call.", home),
 "services.html": ("Services", "Planning drawings, concept design and architectural visuals in Derry, the North West and Donegal. Extensions, new homes and Certificates of Lawfulness, with fixed fees.", services),
 "house-extensions.html": ("Extensions", "Planning drawings for house extensions, dormers, loft and garage conversions in Derry, the North West and Donegal. Fixed fees from £395.", extensions),
 "new-homes.html": ("New homes", "Design and planning drawings for new and replacement houses in Derry, the North West and Donegal. Site checks, outline, full planning and reserved matters.", newhomes),
 "about.html": ("About Us", "Studio Dúchas is a heritage-led design studio based in Derry, working across the North West and Donegal: site first, then sketch, then decide together.", about),
**({"fee-guide.html": ("Fee guide", "Stage-by-stage fee guide for Studio Dúchas planning packages.", __import__("feeguide").build(CTA))} if os.environ.get("FEE_GUIDE", "1") == "1" else {}),
 "pricing.html": ("Pricing", "Fixed-fee prices for planning drawings, concept design and visuals in Northern Ireland and Donegal. Extensions, new homes, Certificates of Lawfulness and common questions answered.", pricing),
 "projects.html": ("Projects", "Projects from Studio Dúchas are on the way: concept design, planning drawings and architectural visuals.", projects),
 "trade.html": ("Trade & Partners", "Planning drawings, concept design and visuals for developers, builders, interior designers, showrooms and estate agents, with trade pricing on enquiry and business terms.", trade),
 "contact.html": ("Contact", "Contact Studio Dúchas in Derry about your extension, new home or visuals, or book a free 30-minute intro call. Working across the North West and Donegal.", contact),
 "thanks.html": ("Thank you", "Your enquiry has been sent.", thanks),
 "feedback.html": ("Feedback", "Quick feedback for Studio Dúchas.", feedback),
 "review.html": ("Leave a review", "Leave a review for Studio Dúchas.", review),
 "unsubscribe.html": ("Unsubscribe", "Unsubscribe from Studio Dúchas news emails.", unsubscribe),
 "legal.html": ("Legal", "Terms and Conditions, Privacy Statement and Accessibility Statement for studioduchas.com.", legalhub),
 "terms.html": ("Terms and Conditions", "Website terms for studioduchas.com.", terms),
 "privacy.html": ("Privacy Statement", "How Studio Dúchas handles your personal data.", privacy),
 "accessibility.html": ("Accessibility", "Accessibility statement for studioduchas.com.", access),
}

os.makedirs(OUT, exist_ok=True)
for f, (t, d, b) in PAGES.items():
    open(os.path.join(OUT, f), "w", encoding="utf-8").write(page(f, t, d, b))
shutil.copy(os.path.join(HERE, "style.css"), os.path.join(OUT, "style.css"))
open(os.path.join(OUT, "CNAME"), "w").write("studioduchas.com\n")
open(os.path.join(OUT, "404.html"), "w", encoding="utf-8").write(page("404.html", "Page not found", "Page not found.",
    '<section class="hero"><div class="wrap stack" style="max-width:640px"><span class="eyebrow">404</span><h1>This page has wandered off</h1><p class="lead">Try the home page, or get in touch.</p><div class="btn-row"><a class="btn" href="index.html">Home</a><a class="btn ghost" href="contact.html">Contact</a></div></div></section>'))
open(os.path.join(OUT, "robots.txt"), "w").write(f"User-agent: *\nAllow: /\nDisallow: /_source/\nSitemap: {SITE}/sitemap.xml\n")
import journal
JOURNAL_FILES = journal.build(OUT, HERE, page, CTA)
urls = "".join(f"<url><loc>{SITE}/{'' if f=='index.html' else f}</loc></url>" for f in list(PAGES) + JOURNAL_FILES if f not in ("thanks.html", "fee-guide.html", "feedback.html", "unsubscribe.html", "review.html"))
open(os.path.join(OUT, "sitemap.xml"), "w").write(f'<?xml version="1.0" encoding="UTF-8"?><urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">{urls}</urlset>\n')
print("built", len(PAGES) + 1, "pages")

# Private quote builder (not linked, noindex, not in sitemap). Built by default; QUOTE_BUILDER=0 hides it.
if os.environ.get("QUOTE_BUILDER", "1") == "1":
    import json, feeguide
    PK = {p[0]: p for p in feeguide.PACKAGES}
    def pkg(pid, name):
        return {"id": pid, "name": name, "stages": [{"name": n, "f": a, "s": b, "inc": inc} for n, a, b, inc in PK[pid][3]]}
    qdata = {"rate": 40, "osMap": OS_MAP,
     "tierNote": {"f": "2027 launch prices apply.", "v": "One free concept visual of your design is included.", "s": ""},
     "notIncluded": ["Council planning fees, paid directly to the council (about £347 for a householder application, about £174 for a Certificate of Lawfulness for a planned extension or £347 if it is already built; for a new home it depends on the application and site)",
                     "Structural engineering and calculations", "Electrical, heating and ventilation design, calculations and certificates", "Topographical, drainage, tree, bat or other specialist surveys",
                     "Building Regulations drawings (can be discussed and quoted separately, case by case) and building control fees", "Travel beyond 15 miles of Derry, unless listed above"],
     "feesRoi": "Council planning fees, paid directly to the council (usually €34 for a house extension and €65 for a new house)",
     "groups": [
      {"name": "Consultation and concept", "items": [
        {"id": "consult", "name": "Design consultation (1 hour)", "f": 95, "s": 95, "inc": "Video or on-site session with options sketched together"},
        {"id": "sitecheck", "name": "Site check", "f": SITE_CHECK[0], "s": SITE_CHECK[1], "inc": "Site visit, planning history and policy check, and a short written note on what's likely to be acceptable. Taken off the outline planning fee if the project goes ahead"},
        {"id": "concept", "name": "Concept pack", "f": 325, "s": 450, "inc": "Site visit, brief, hand-sketched options and a preferred layout with a short design summary"}]},
      {"name": "Planning drawings: new homes", "items": [pkg("outline", "Outline planning"), pkg("newhome", "Full planning: one new or replacement house"), pkg("rm", "Reserved matters")]},
      {"name": "Planning drawings: extensions", "items": [pkg("ext1", "Single-storey extension or dormer"), pkg("ext2", "Two-storey extension"), pkg("clopud", "Certificate of Lawfulness"),
        {"id": "conv", "name": "Loft or garage conversion", "f": 395, "s": 550, "os": 1, "plan": 1, "inc": "Survey, existing and proposed plans and elevations, and in Northern Ireland a Certificate of Lawfulness application if planning permission isn't needed"},
        {"id": "built", "name": "Drawings for work already built", "f": 395, "s": 550, "os": 1, "plan": 1, "inc": "Survey, drawings of what was built, and the application to put it right: a Certificate of Lawfulness or retrospective planning permission. The council makes the decision, and Building Control approval is separate"},
        {"id": "remote", "name": "Remote drawings only (no site visit)", "f": REMOTE[0], "s": REMOTE[1], "inc": "Existing and proposed plans and elevations, site and location plans, drawn from the client's measurements and photos, ready for them to submit"}]},
      {"name": "Architectural visuals (enter how many)", "items": [
        {"id": "vconcept", "name": "Concept visual", "f": 125, "s": 175, "qty": 1, "inc": "A single clear image to test an idea or explain a design"},
        {"id": "vphoto", "name": "Photoreal still", "f": 245, "s": 325, "qty": 1, "inc": "One high-quality interior or exterior image"},
        {"id": "vset", "name": "Set of three photoreal stills", "f": 595, "s": 800, "qty": 1, "inc": "Three views of the same project"}]},
      {"name": "Surveys", "items": [
        {"id": "msurvey", "name": "Measured survey of a house", "f": SURVEY[0], "s": SURVEY[1], "inc": "Site visit and measured survey, drawn up as existing floor plans and elevations (PDF)"},
        {"id": "topo", "name": "Topographical survey (sourcing and checking)", "f": TOPO_FEE, "s": TOPO_FEE, "inc": "Topographical survey sourced through the studio, briefed and checked before use"}]},
      {"name": "Interior plans (up to about 150 m²)", "items": [
        {"id": "layout", "name": "Layout plan", "f": LAYOUT[0], "s": LAYOUT[1], "inc": "Two or three furnished floor plan options, then the chosen one drawn up with dimensions"},
        {"id": "lighting", "name": "Lighting plan", "f": LIGHTING[0], "s": LIGHTING[1], "inc": "Positions of lights, switches and dimmers on the floor plan, with a key. Positions only: the electrician designs the circuits"},
        {"id": "mep", "name": "M&E plan", "f": MEP[0], "s": MEP[1], "inc": "Positions of sockets, data points, heating, extractor fans and alarms on the floor plan. Positions only: no calculations or system design"},
        {"id": "lightmep", "name": "Lighting and M&E plans together", "f": LIGHT_MEP[0], "s": LIGHT_MEP[1], "inc": "Both plans for the same home, checked against each other. Positions only: no calculations or system design"},
        {"id": "interior", "name": "Full interior set", "f": INTERIOR[0], "s": INTERIOR[1], "inc": "Layout, lighting and M&E plans together. Lighting and M&E show positions only: no calculations or system design"}]},
      # Trade prices: keep in step with the trade price sheet (trade/source/sheet.html)
      {"name": "Trade: extra plots or house types, same site (20% off, enter how many)", "trade": 1, "items": [
        {"id": "xoutline", "name": "Extra plot, outline planning", "f": 316, "s": 520, "qty": 1, "trade": 1, "plan": 1, "inc": "Same site and same instruction as the first plot"},
        {"id": "xnewhome", "name": "Extra plot or house type, full planning", "f": 1276, "s": 1960, "qty": 1, "trade": 1, "plan": 1, "inc": "Same site and same instruction as the first house"},
        {"id": "xrm", "name": "Extra plot or house type, reserved matters", "f": 1036, "s": 1560, "qty": 1, "trade": 1, "plan": 1, "inc": "Same site and same instruction as the first house"}]},
      {"name": "Trade: development package, up to 10 homes (enter how many)", "trade": 1, "items": [
        {"id": "dlayout", "name": "Site layout", "f": 65, "s": 65, "qty": 1, "min": 595, "unit": "plot", "trade": 1, "inc": "Layout and location plans showing every plot, access and parking"},
        {"id": "dnew", "name": "New house type", "f": 625, "s": 625, "qty": 1, "trade": 1, "inc": "Designed for the site and adapted for other plots"},
        {"id": "dexist", "name": "Your existing house type", "f": 295, "s": 295, "qty": 1, "trade": 1, "inc": "Your own standard type drawn up for planning"},
        {"id": "dplot", "name": "Plot drawings", "f": 75, "s": 75, "qty": 1, "unit": "plot", "trade": 1, "inc": "Handing, levels and boundaries for each plot"},
        {"id": "dapp", "name": "Application pack", "f": 425, "s": 425, "qty": 1, "os": 1, "trade": 1, "inc": "Forms, design statement, submission and liaison until a decision"}]},
      {"name": "Trade: interior plans, each extra home (20% off, enter how many)", "trade": 1, "items": [
        {"id": "xlayout", "name": "Extra home, layout plan", "f": 120, "s": 200, "qty": 1, "trade": 1, "inc": "Ordered together with the first home"},
        {"id": "xlighting", "name": "Extra home, lighting plan", "f": 76, "s": 116, "qty": 1, "trade": 1, "inc": "Ordered together with the first home. Positions only: no calculations or system design"},
        {"id": "xmep", "name": "Extra home, M&E plan", "f": 116, "s": 172, "qty": 1, "trade": 1, "inc": "Ordered together with the first home. Positions only: no calculations or system design"},
        {"id": "xlightmep", "name": "Extra home, lighting and M&E plans", "f": 156, "s": 236, "qty": 1, "trade": 1, "inc": "Ordered together with the first home. Positions only: no calculations or system design"},
        {"id": "xinterior", "name": "Extra home, full interior set", "f": 236, "s": 356, "qty": 1, "trade": 1, "inc": "Ordered together with the first home. Lighting and M&E show positions only: no calculations or system design"}]},
      {"name": "Trade: visual packs (enter how many)", "trade": 1, "items": [
        {"id": "vc5", "name": "Pack of 5 concept visuals", "f": 500, "s": 700, "qty": 1, "trade": 1, "inc": "Images of one project, delivered together, with one round of changes per image"},
        {"id": "vc10", "name": "Pack of 10 concept visuals", "f": 875, "s": 1225, "qty": 1, "trade": 1, "inc": "Images of one project, delivered together, with one round of changes per image"},
        {"id": "vp5", "name": "Pack of 5 photoreal stills", "f": 980, "s": 1300, "qty": 1, "trade": 1, "inc": "Images of one project, delivered together, with one round of changes per image"},
        {"id": "vp10", "name": "Pack of 10 photoreal stills", "f": 1715, "s": 2275, "qty": 1, "trade": 1, "inc": "Images of one project, delivered together, with one round of changes per image"}]},
      {"name": "Trade: priced on enquiry (enter your price)", "trade": 1, "items": [
        {"id": "tagent", "name": "Estate agent's pack", "ask": 1, "trade": 1, "inc": "A measured floor plan and one sketch of what the property could be. The sketch is an idea, not a planning permission"},
        {"id": "thmo", "name": "Shared house (HMO): planning drawings", "ask": 1, "os": 1, "trade": 1, "inc": "Planning drawings for a shared house"},
        {"id": "thmof", "name": "Shared house (HMO): measured floor plans", "ask": 1, "trade": 1, "inc": "Measured floor plans of the existing house"},
        {"id": "tbreg", "name": "Building Regulations drawings", "ask": 1, "trade": 1, "inc": "Agreed for this project, case by case"}]}]}
    q = open(os.path.join(HERE, "quote.html"), encoding="utf-8").read().replace("/*DATA*/", json.dumps(qdata, ensure_ascii=False))
    open(os.path.join(OUT, "quote-builder.html"), "w", encoding="utf-8").write(q)
    print("built quote-builder.html")
    import re as _re
    _style = _re.search(r"<style>(.*?)</style>", open(os.path.join(HERE, "quote.html"), encoding="utf-8").read(), _re.S).group(1)
    _jp = open(os.path.join(HERE, "jobpick.js"), encoding="utf-8").read()
    _stage = open(os.path.join(HERE, "stage.js"), encoding="utf-8").read()
    _files = open(os.path.join(HERE, "files.js"), encoding="utf-8").read()
    inv = open(os.path.join(HERE, "invoice.html"), encoding="utf-8").read().replace("/*STYLE*/", _style).replace("/*STAGE*/", _stage).replace("/*JOBPICK*/", _jp)
    open(os.path.join(OUT, "invoice-builder.html"), "w", encoding="utf-8").write(inv)
    print("built invoice-builder.html")
    _recs = open(os.path.join(HERE, "recs.js"), encoding="utf-8").read()
    _recs_css = _re.search(r"RECS_CSS = `(.*?)`;", _recs, _re.S).group(1)
    apt = open(os.path.join(HERE, "appointment.html"), encoding="utf-8").read().replace("/*STYLE*/", _style).replace("/*RECS*/", _recs).replace("/*RECSCSS*/", _recs_css).replace("/*JOBPICK*/", _jp)
    open(os.path.join(OUT, "appointment-builder.html"), "w", encoding="utf-8").write(apt)
    print("built appointment-builder.html")
    trk = open(os.path.join(HERE, "tracker.html"), encoding="utf-8").read().replace("/*STYLE*/", _style).replace("/*HOURS*/", open(os.path.join(HERE, "hours.js"), encoding="utf-8").read()).replace("/*MAPPICK*/", open(os.path.join(HERE, "mappick.js"), encoding="utf-8").read())
    for _l in ("leaflet.js", "leaflet.css", "leaflet-LICENSE.txt"): shutil.copy(os.path.join(HERE, _l), os.path.join(OUT, _l))
    open(os.path.join(OUT, "projects-tracker.html"), "w", encoding="utf-8").write(trk)
    print("built projects-tracker.html")
    sv = open(os.path.join(HERE, "sitevisit.html"), encoding="utf-8").read().replace("/*STYLE*/", _style).replace("/*STAGE*/", _stage).replace("/*FILES*/", _files)
    open(os.path.join(OUT, "site-visit.html"), "w", encoding="utf-8").write(sv)
    import shutil as _sh; _sh.copy(os.path.join(HERE, "sw.js"), os.path.join(OUT, "sw.js"))
    print("built site-visit.html")
    pl = open(os.path.join(HERE, "planning.html"), encoding="utf-8").read().replace("/*STYLE*/", _style).replace("/*STAGE*/", _stage)
    open(os.path.join(OUT, "planning-checklist.html"), "w", encoding="utf-8").write(pl)
    print("built planning-checklist.html")
    _recs = open(os.path.join(HERE, "recs.js"), encoding="utf-8").read()
    _recs_css = _re.search(r"RECS_CSS = `(.*?)`;", _recs, _re.S).group(1)
    ho = open(os.path.join(HERE, "handover.html"), encoding="utf-8").read().replace("/*STYLE*/", _style).replace("/*STAGE*/", _stage).replace("/*RECS*/", _recs).replace("/*RECSCSS*/", _recs_css)
    open(os.path.join(OUT, "handover-pack.html"), "w", encoding="utf-8").write(ho)
    print("built handover-pack.html")
    ex = open(os.path.join(HERE, "expenses.html"), encoding="utf-8").read().replace("/*STYLE*/", _style).replace("/*FILES*/", _files)
    open(os.path.join(OUT, "expenses-log.html"), "w", encoding="utf-8").write(ex)
    print("built expenses-log.html")
    cb = open(os.path.join(HERE, "contacts.html"), encoding="utf-8").read().replace("/*STYLE*/", _style).replace("/*TRADEMAIL*/", open(os.path.join(HERE, "trademail.js"), encoding="utf-8").read())
    open(os.path.join(OUT, "contacts-book.html"), "w", encoding="utf-8").write(cb)
    print("built contacts-book.html")
    ml = open(os.path.join(HERE, "mailing.html"), encoding="utf-8").read().replace("/*STYLE*/", _style)
    open(os.path.join(OUT, "mailing-list.html"), "w", encoding="utf-8").write(ml)
    print("built mailing-list.html")
    cr = open(os.path.join(HERE, "clear.html"), encoding="utf-8").read().replace("/*STYLE*/", _style)
    open(os.path.join(OUT, "clear-records.html"), "w", encoding="utf-8").write(cr)
    print("built clear-records.html")
    bk = open(os.path.join(HERE, "buildcost.html"), encoding="utf-8").read().replace("/*STYLE*/", _style)
    open(os.path.join(OUT, "build-costs.html"), "w", encoding="utf-8").write(bk)
    print("built build-costs.html")
    # One shared menu on every private tool (Dec 2026)
    _APP = ('\n<link rel="manifest" href="studio-app.webmanifest">\n<link rel="apple-touch-icon" href="img/app-icon-180.png">'
            '\n<meta name="apple-mobile-web-app-capable" content="yes">\n<meta name="mobile-web-app-capable" content="yes">'
            '\n<meta name="apple-mobile-web-app-title" content="Dúchas">\n<meta name="apple-mobile-web-app-status-bar-style" content="default">'
            '\n<meta name="theme-color" content="#4F6B6E">'
            '\n<script>if("serviceWorker" in navigator)navigator.serviceWorker.register("sw.js").catch(function(){});</script>')
    _sh.copy(os.path.join(HERE, "nav.js"), os.path.join(OUT, "nav.js"))
    for _f in ["quote-builder.html","invoice-builder.html","appointment-builder.html","projects-tracker.html","site-visit.html","planning-checklist.html","handover-pack.html","expenses-log.html","build-costs.html","contacts-book.html","mailing-list.html","clear-records.html"]:
        _pth = os.path.join(OUT, _f); _h = open(_pth, encoding="utf-8").read()
        _t = '<meta name="robots" content="noindex, nofollow">'
        assert _t in _h, _f
        _h = _h.replace("/*MAIL*/", open(os.path.join(HERE, "mail.js"), encoding="utf-8").read())
        open(_pth, "w", encoding="utf-8").write(_h.replace(_t, _t + '\n<script src="nav.js"></script>' + _APP, 1))
    print("added the studio menu to the private tools")
    # Home-screen app for the dashboard (iPhone "Add to Home Screen"), 20 Dec 2026
    for _i in ("app-icon-180.png", "app-icon-192.png", "app-icon-512.png"):
        _sh.copy(os.path.join(HERE, _i), os.path.join(OUT, "img", _i))
    open(os.path.join(OUT, "studio-app.webmanifest"), "w", encoding="utf-8").write(json.dumps({
        "name": "Studio Dúchas Dashboard", "short_name": "Dúchas", "id": "/projects-tracker.html", "start_url": "/projects-tracker.html", "scope": "/",
        "display": "standalone", "background_color": "#4F6B6E", "theme_color": "#4F6B6E",
        "icons": [{"src": "/img/app-icon-192.png", "sizes": "192x192", "type": "image/png"}, {"src": "/img/app-icon-512.png", "sizes": "512x512", "type": "image/png", "purpose": "any maskable"}]}, ensure_ascii=False))
    print("added the dashboard home-screen app")
    if SB_URL and SB_KEY:
        _cl = open(os.path.join(HERE, "cloud.js"), encoding="utf-8").read().replace("__SB_URL__", SB_URL).replace("__SB_KEY__", SB_KEY)
        open(os.path.join(OUT, "cloud.js"), "w", encoding="utf-8").write(_cl)
        _sh.copy(os.path.join(HERE, "supabase.js"), os.path.join(OUT, "supabase.js"))
        _tag = '<meta name="robots" content="noindex, nofollow">'
        for _f in ["quote-builder.html","invoice-builder.html","appointment-builder.html","projects-tracker.html","site-visit.html","planning-checklist.html","handover-pack.html","expenses-log.html","build-costs.html","contacts-book.html","mailing-list.html","clear-records.html"]:
            _pth = os.path.join(OUT, _f); _h = open(_pth, encoding="utf-8").read()
            assert _tag in _h, _f
            _h = _h.replace(_tag, _tag + '\n<script src="supabase.js"></script>\n<script src="cloud.js"></script>', 1)
            open(_pth, "w", encoding="utf-8").write(_h)
        print("added sign-in and cloud saving to the private tools")
