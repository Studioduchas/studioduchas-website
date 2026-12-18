"""Build the Studio Dúchas static site into the output folder given as argv[1]."""
import sys, os, shutil

OUT = sys.argv[1]
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
SITE = "https://studioduchas.com"
EMAIL = "hello@studioduchas.com"
INSTAGRAM = "https://www.instagram.com/studio_duchas/"
# Booking link (Cal.com).
FORM_KEY = os.environ.get("FORM_KEY", "9590b66d-44b4-4c16-988c-ec7a45e43f5b")
# Supabase (publishable key is safe to publish; row level security protects the data)
SB_URL = os.environ.get("SB_URL", "https://deyspkczldgpvnomkhqa.supabase.co")
SB_KEY = os.environ.get("SB_KEY", "sb_publishable_4fKjT--a7NJph1o8OGBT_Q_Q2t_86lW")
ACUITY = os.environ.get("ACUITY_URL", "contact.html#book")
ACUITY_EXTERNAL = ACUITY.startswith("http")
CONSULT = "https://cal.com/studioduchas/design-consultation"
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

NAV = [("index.html", "Home"), ("about.html", "About Us"), ("services.html", "Services"), ("projects.html", "Projects"), ("contact.html", "Contact"), ("legal.html", "Legal")]
LEGAL_PAGES = ("legal.html", "terms.html", "privacy.html", "accessibility.html")


def page(fname, title, desc, body):
    navlinks = "".join(
        f'<a href="{h}"{" aria-current=\"page\"" if (h == fname or (h == "legal.html" and fname in LEGAL_PAGES) or (h == "services.html" and fname in ("pricing.html", "fee-guide.html"))) else ""}>{t}</a>' for h, t in NAV)
    menulinks = "".join(f'<a href="{h}">{t}</a>' for h, t in NAV)
    full_title = "Studio Dúchas | Architectural Design, Visuals & Planning Drawings" if fname == "index.html" else f"{title} | Studio Dúchas"
    canon = SITE + "/" + ("" if fname == "index.html" else fname)
    return f'''<!doctype html>
<html lang="en-GB">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
<title>{full_title}</title>
<meta name="claude:search" content="Website for Studio Dúchas, a small architectural design studio. Visitors read about its services, its heritage-led approach, and send an enquiry or book a call. Warm lime-wash pages, slate-blue panels and hand-style line drawings of cottages and houses.">
<meta name="description" content="{desc}">{'<meta name="robots" content="noindex">' if fname in ("fee-guide.html", "feedback.html") else ""}
<link rel="canonical" href="{canon}">
<meta property="og:title" content="{full_title}">
<meta property="og:description" content="{desc}">
<meta property="og:image" content="{SITE}/img/share.png">
<meta property="og:type" content="website">
<meta name="theme-color" content="#F2EEE6">
<link rel="icon" href="img/favicon.svg" type="image/svg+xml">
<link rel="apple-touch-icon" href="img/apple-touch-icon.png">
<link rel="preload" href="fonts/fraunces.woff2" as="font" type="font/woff2" crossorigin>
<link rel="stylesheet" href="style.css">
</head>
<body>
<a class="skip" href="#main">Skip to content</a>
<header class="site-head"><div class="wrap">
  <a class="brand" href="index.html" aria-label="Studio Dúchas home"><img src="img/logo-stacked-lime-on-slate.svg" alt="Studio Dúchas" width="748" height="405"></a>
  <nav class="nav" aria-label="Main">{navlinks}<a class="btn" href="{BOOK_ALL}" target="_blank" rel="noopener">Book a call</a></nav>
  <details class="menu"><summary aria-label="Open menu">Menu</summary><div class="menu-panel">{menulinks}<a class="btn" href="{BOOK_ALL}" target="_blank" rel="noopener">Book a call</a></div></details>
</div></header>
<main id="main">
{body}
</main>
<footer class="site-foot"><div class="wrap">
  <div class="foot-top">
    <div class="stack-sm">
      <img class="logo" src="img/logo-stacked-lime.svg" alt="Studio Dúchas" width="400" height="160">
      <p style="color:var(--stone);max-width:34ch;margin-top:10px">Architectural design, visuals and planning drawings. Rooted in heritage, designed for place.</p>
      <p style="color:var(--stone);font-size:14px">Dúchas (DOO-khas): Irish for heritage</p>
    </div>
    <div><div class="foot-h">Get in touch</div><ul class="foot-list">
      <li><a href="mailto:{EMAIL}">{EMAIL}</a></li>
      <li><a href="{ACUITY}"{BOOK_ATTR}>Book a free intro call</a></li>
      <li><a href="{CONSULT}" target="_blank" rel="noopener">Book a consultation (£95)</a></li>
      <li><a href="{INSTAGRAM}" target="_blank" rel="noopener">Instagram @studio_duchas</a></li></ul></div>
    <div><div class="foot-h">Studio</div><ul class="foot-list">
      <li><a href="about.html">About Us</a></li><li><a href="services.html">Services</a></li><li><a href="projects.html">Projects</a></li><li><a href="contact.html">Contact</a></li><li><a href="legal.html">Legal</a></li></ul></div>
  </div>
  <div class="foot-bot"><span>© 2026 Studio Dúchas</span><span><a href="terms.html">Terms and Conditions</a> · <a href="privacy.html">Privacy Statement</a> · <a href="accessibility.html">Accessibility</a></span></div>
</div></footer>
</body>
</html>
'''


def plate(key):
    return '<div class="ph" role="img" aria-label="Image coming soon"><img src="img/logo-stacked-lime.svg" alt=""></div>'


CTA = f'''<section class="band-slate"><div class="wrap grid-2">
  <div class="stack"><span class="eyebrow">Start here</span><h2>Have a project in mind?</h2>
  <p class="lead">Tell me about your site, your ideas and your timescale, and I'll come back to you with how I can help.</p></div>
  <div class="btn-row"><a class="btn light" href="contact.html">Send an enquiry</a><a class="btn ghost" style="color:var(--lime);border-color:var(--lime)" href="{ACUITY}"{BOOK_ATTR}>Book a free intro call</a></div>
</div></section>'''

# ---------------- pages ----------------
home = f'''
<section class="hero"><div class="wrap grid-2">
  <div class="stack">
    <span class="eyebrow">Studio Dúchas · Architectural design</span>
    <h1>Rooted in heritage. Designed for place.</h1>
    <p class="lead">Architectural design, visuals and planning drawings for homes, extensions and the places people care about.</p>
    <div class="btn-row" style="margin-top:8px"><a class="btn" href="contact.html">Start a conversation</a><a class="btn ghost" href="services.html">See services</a></div>
  </div>
  <figure style="margin:0"><div class="ph" role="img" aria-label="Image coming soon"><img src="img/logo-stacked-lime.svg" alt=""></div></figure>
</div></section>

<section class="band-paper"><div class="wrap">
  <div class="stack" style="max-width:640px"><span class="eyebrow">What I do</span><h2>Three ways to move your project forward</h2></div>
  <div class="cards">
    <div class="card">{plate("concept")}<span class="num">01</span><h3>Concept Design</h3><p class="muted">Turn an idea into a clear direction, through site study, sketch options and a preferred layout.</p><a class="link" href="services.html#concept">Learn more</a></div>
    <div class="card">{plate("planning")}<span class="num">02</span><h3>Planning Drawings</h3><p class="muted">Clear, accurate drawings ready to submit to your council, with guidance on what the application needs.</p><a class="link" href="services.html#planning">Learn more</a></div>
    <div class="card">{plate("visuals")}<span class="num">03</span><h3>Architectural Visuals</h3><p class="muted">See your project before it's built, with concept and photoreal images for decisions, approval or marketing.</p><a class="link" href="services.html#visuals">Learn more</a></div>
  </div>
</div></section>

<section><div class="wrap grid-2" style="align-items:start">
  <div class="stack"><span class="eyebrow">Approach</span><h2>Design that belongs to its place</h2></div>
  <div class="stack"><p class="lead">Every project begins with the site, its history and the people who will use it. I balance how a space looks with how it works day to day: light, warmth, materials and budget.</p>
  <p class="muted">Dúchas is the Irish word for heritage. It's a reminder to build forward from where you come from, and to make places that feel like they were always meant to be there.</p>
  <a class="link" href="about.html" style="justify-self:start">About the studio</a></div>
</div></section>

<section class="band-paper"><div class="wrap">
  <div class="grid-2" style="align-items:end"><div class="stack"><span class="eyebrow">Stay connected</span><h2>From the sketchbook</h2></div>
  <div class="stack"><p class="muted">Drawings, materials and the places that inspire the work. New posts most weeks on Instagram.</p><a class="btn ghost" style="justify-self:start" href="{INSTAGRAM}" target="_blank" rel="noopener">Follow on Instagram</a></div></div>
</div></section>
{CTA}'''


def service(id_, num, title, intro, includes, suited, flip=False):
    lis = "".join(f"<li>{i}</li>" for i in includes)
    return f'''<div class="service{' flip' if flip else ''}" id="{id_}">
  {plate(id_)}
  <div class="stack"><span class="num" style="font-family:var(--serif);color:var(--turf)">{num}</span><h2 style="font-size:clamp(30px,3.4vw,42px)">{title}</h2><p class="lead">{intro}</p>
  <dl class="spec"><dt>Includes</dt><dd><ul>{lis}</ul></dd><dt>Suited to</dt><dd>{suited}</dd></dl><a class="link" style="justify-self:start" href="pricing.html#{id_}">See pricing</a></div>
</div>'''


services = f'''
<section class="hero" style="padding-bottom:24px"><div class="wrap stack">
  <span class="eyebrow">Services</span><h1 style="max-width:16ch">Each one can stand alone, or work together</h1>
  <p class="lead">Every project is different. All of them start with a conversation about your site, your ideas and your budget. <a href="pricing.html">See guide prices</a>.</p>
</div></section>
<section style="padding-top:24px"><div class="wrap">
{service("concept","01","Concept Design","Turn an idea into a clear direction. I study your site and how you want to use the space, then develop layout options through hand sketches.",["Site visit and brief","Hand-sketched layout options","A preferred layout, ready to develop","A short design summary"],"Extensions, renovations, new homes, and anyone not sure what's possible yet.")}
{service("planning","02","Planning Drawings","Drawings ready to submit to your council. I prepare clear, accurate plans, elevations and sections, and guide you through what the application needs.",["Measured survey of the existing building","Existing and proposed plans, elevations and sections","Site and location plans","A design statement where needed"],"Single-storey and two-storey extensions, dormers, replacement homes and Certificates of Lawfulness.",flip=True)}
{service("visuals","03","Architectural Visuals","See your project before it's built. Concept visuals and photoreal images that help you make decisions, win approval or market a property.",["Single images or sets of three","Interior or exterior views","Hand-drawn perspective sketches","One round of changes"],"Homeowners, self-builders, developers, estate agents, and planning or funding bids.")}
</div></section>
<section class="band-paper" style="padding-block:56px"><div class="wrap grid-2">
  <p class="lead">Not sure which you need? Start with a free 30-minute intro call, or book a focused 1-hour design consultation for £95.</p>
  <div class="btn-row"><a class="btn" href="{ACUITY}"{BOOK_ATTR}>Book a free intro call</a><a class="btn ghost" href="{CONSULT}" target="_blank" rel="noopener">Book a 1-hour consultation, £95</a><a class="btn ghost" href="pricing.html">View pricing</a></div>
</div></section>'''

about = f'''
<section class="hero"><div class="wrap grid-2">
  <div class="stack"><span class="eyebrow">About</span><h1>Build forward from where you come from</h1>
  <p class="lead">Dúchas (DOO-khas) is the Irish word for heritage: what we inherit from the people and places before us, and what we choose to build on it. Studio Dúchas is founded on that idea.</p></div>
  <figure style="margin:0"><div class="ph" role="img" aria-label="Image coming soon"><img src="img/logo-stacked-lime.svg" alt=""></div></figure>
</div></section>

<section class="band-slate"><div class="wrap grid-2" style="align-items:start">
  <div class="stack"><span class="say">Dúchas · noun · DOO-khas</span><p class="meaning">Heritage, birthright, and a sense of belonging to a place.</p></div>
  <div class="stack"><p>Every project starts with listening. I want to understand the site, its history and materials, and the people who will live with the result. From there I develop ideas through hand sketches, careful drawings and clear visuals, so you can see and feel a design before a single decision is fixed.</p>
  <p>I offer architectural visuals, concept design and planning drawings for homeowners, small businesses and community projects. The work is personal, considered and honest about what each stage involves.</p>
  <p>Good design should feel like it belongs. My aim is to create spaces that respect where they come from and are ready for what comes next.</p></div>
</div></section>

<section><div class="wrap">
  <div class="stack" style="max-width:640px"><span class="eyebrow">How I work</span><h2>Site first, then sketch, then decide together</h2></div>
  <div class="steps">
    <div><h3>Listen</h3><p class="muted">Your site, how you want to live or work there, and the practical needs: space, light, budget and planning rules.</p></div>
    <div><h3>Explore</h3><p class="muted">I research the site and its context, then test ideas through sketches, drawings and 3D models.</p></div>
    <div><h3>Decide</h3><p class="muted">You're involved at each step, so you can see the design develop and make decisions with confidence.</p></div>
  </div>
</div></section>
{CTA}'''

contact = f'''
<section class="hero"><div class="wrap grid-2" style="align-items:start">
  <div class="stack">
    <span class="eyebrow">Contact</span><h1>Let's talk about your project</h1>
    <p class="lead">Tell me a little about your site and what you have in mind. I'll reply within two working days with how I can help and what the next steps would be.</p>
    <div class="aside-card" id="book"><span class="eyebrow">Prefer to talk?</span><h3>Book a free 30-minute intro call</h3><p>A relaxed chat about your site and your ideas, what's possible, and which service fits best.</p>
      <a class="btn light" style="justify-self:start" href="{ACUITY if ACUITY_EXTERNAL else 'mailto:' + EMAIL + '?subject=Intro%20call'}"{BOOK_ATTR}>Book a call</a></div>
    <div class="aside-card" style="background:var(--oak)"><span class="eyebrow">Ready to start?</span><h3>Design consultation · 1 hour · £95</h3><p>A focused hour on your project, by video or on site. We'll look at your site, brief and budget, sketch out options together and agree clear next steps.</p>
      <a class="btn light" style="justify-self:start" href="{CONSULT}" target="_blank" rel="noopener">Book a consultation</a></div>
    <p class="muted">Or email <a href="mailto:{EMAIL}">{EMAIL}</a></p>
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
    <fieldset class="opts"><legend>What are you interested in? <span>(tick any)</span></legend><div class="opt-grid"><label class="check"><input type="checkbox" name="Interested in: Planning drawings: new home" value="Yes"><span>Planning drawings: new home</span></label><label class="check"><input type="checkbox" name="Interested in: Planning drawings: extension or alteration" value="Yes"><span>Planning drawings: extension or alteration</span></label><label class="check"><input type="checkbox" name="Interested in: Certificate of Lawfulness" value="Yes"><span>Certificate of Lawfulness</span></label><label class="check"><input type="checkbox" name="Interested in: Concept design" value="Yes"><span>Concept design</span></label><label class="check"><input type="checkbox" name="Interested in: Architectural visuals" value="Yes"><span>Architectural visuals</span></label><label class="check"><input type="checkbox" name="Interested in: Design consultation" value="Yes"><span>Design consultation</span></label><label class="check"><input type="checkbox" name="Interested in: Not sure yet" value="Yes"><span>Not sure yet</span></label></div></fieldset>
    <label for="message">Message<textarea id="message" name="Message" required placeholder="Where is the site, and what would you like to do?"></textarea></label>
    <label for="found"><span style="font-weight:600">How did you hear about us? <span class="muted" style="font-weight:400">(optional)</span></span><select id="found" name="How they found us" style="font:inherit;font-weight:400;color:var(--oak);background:var(--paper);border:1.5px solid var(--stone);border-radius:8px;padding:12px 14px;width:100%;margin-top:6px"><option value="">Choose one</option><option>Instagram</option><option>Facebook</option><option>Google search</option><option>Recommended by someone</option><option>A builder or trade partner</option><option>Saw my work or a sign</option><option>Other</option></select></label>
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
  }} catch(x) {{}}
}});
</script>'''

thanks = f'''
<section class="hero"><div class="wrap stack" style="max-width:720px">
  <span class="eyebrow">Message sent</span><h1>Thank you, your enquiry has been sent.</h1>
  <p class="lead">I'll read it properly and come back to you within two working days. In the meantime, you can see recent work on Instagram.</p>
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
 ("Liability and law", "<p>I take care to keep this site accurate, but I can't guarantee it is always complete or available. Nothing on it limits your rights as a consumer. These terms are governed by the law of Northern Ireland.</p>"),
], "Last updated: December 2026")

privacy = legal("Legal", "Privacy Statement", "How Studio Dúchas collects, uses and looks after your personal data.", [
 ("Who I am", f"<p>Studio Dúchas is a design studio based in Northern Ireland, and is responsible for the personal data collected through this website. Contact: <a href=\"mailto:{EMAIL}\">{EMAIL}</a>.</p>"),
 ("What I collect", "<ul><li>Your name, email and message when you use the contact form</li><li>Your name, email, phone (if given) and appointment details when you book a call</li><li>Your email, if you tick the box for news and new work</li></ul>"),
 ("Why I use it", "<p>To reply to your enquiry, arrange and hold consultations, and prepare a quote if you ask for one. That's because you asked me to, or because it's needed to provide a service. News emails are sent only if you opt in, and you can unsubscribe at any time.</p>"),
 ("Who else handles it", "<p>Your data passes through the services that run this site: GitHub Pages (hosting), Web3Forms (delivering contact form messages by email), Supabase (storing enquiries and any feedback you choose to give, securely, in London), Cal.com (bookings), Stripe (consultation payments) and Google Workspace (email). Some of these may store data outside the UK under approved safeguards. I never sell your data or share it for marketing.</p>"),
 ("How long I keep it", "<p>Enquiries that don't become projects are deleted after 12 months. Project records are kept for 6 years, for tax and insurance reasons. Mailing list details are kept until you unsubscribe.</p>"),
 ("Your rights", "<p>You can ask to see, correct or delete your data, or object to how it's used. Email me and I'll reply within one month. If you're unhappy with how I've handled your data, you can complain to the Information Commissioner's Office at <a href=\"https://ico.org.uk\" target=\"_blank\" rel=\"noopener\">ico.org.uk</a>.</p>"),
 ("Cookies", "<p>This website doesn't use cookies, analytics or tracking, and its fonts are hosted on the site itself. The booking pages, run by Cal.com, and the payment page, run by Stripe, may set their own essential cookies.</p>"),
], "Last updated: December 2026")

access = legal("Legal", "Accessibility Statement", "I want everyone to be able to use this website.", [
 ("My commitment", "<p>This site is built to work for people who use screen readers, keyboard navigation, magnification or other assistive technology.</p>"),
 ("What I've done", "<ul><li>Text and background colours chosen for clear contrast</li><li>Descriptions (alt text) on images and drawings</li><li>Clear headings and plain language throughout</li><li>Forms that can be completed using a keyboard, and a skip link to the main content</li><li>A layout that works on phones, tablets and desktops, and respects reduced-motion settings</li></ul>"),
 ("Known limits", "<p>Some drawings and visuals may not fully describe their detail in text. If you need a description of any project image, or a drawing in another format, just ask.</p>"),
 ("Other formats", "<p>I'm happy to provide information by email, phone, large print or another format that suits you, and to meet in an accessible location or by video.</p>"),
 ("Feedback", f"<p>If anything on the site is hard to use, please tell me at <a href=\"mailto:{EMAIL}\">{EMAIL}</a>. I aim to reply within five working days and fix problems where I can.</p>"),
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

def stage_details(name):
    import feeguide
    pid = STAGE_MAP.get(name)
    if not (INLINE_STAGES and pid): return ""
    stages = next(p[3] for p in feeguide.PACKAGES if p[0] == pid)
    rows = "".join(f'<div class="stg"><span class="sn">Stage {i}</span><div><h4>{n}</h4><ul>{"".join(f"<li>{x}</li>" for x in inc)}</ul></div><div class="pp"><span class="now">£{a:,}</span><span class="was">usually £{b:,}</span></div></div>' for i, (n, a, b, inc) in enumerate(stages, 1))
    return f'<details class="stages"><summary>See the stage breakdown</summary>{rows}</details>'

def prow(name, note, founding, standard):
    return f'<div class="prow"><div><h3>{name}</h3><p class="muted">{note}</p></div><div class="pp"><span class="from">from</span><span class="now">£{founding}</span><span class="was">usually from £{standard}</span></div></div>' + stage_details(name)

FEE_LINK = ("" if os.environ.get("INLINE_STAGES", "1") == "1" else '<p><a class="link" href="fee-guide.html">See what\'s included at each stage</a></p>') if os.environ.get("FEE_GUIDE", "1") == "1" else ""
pricing = f'''
<section class="hero" style="padding-bottom:24px"><div class="wrap stack">
  <span class="eyebrow"><a href="services.html" style="color:inherit">Services</a> · Pricing</span><h1 style="max-width:16ch">Clear, fixed fees. No surprises.</h1>
  <p class="lead">Every project gets a written, fixed-fee quote before any work starts. Prices below are starting points, so you know what to expect before we talk. Larger or more complex projects are quoted individually.</p>{FEE_LINK}
</div></section>
<section style="padding-top:8px;padding-bottom:8px"><div class="wrap">
  <div class="founding"><span class="eyebrow">Founding client offer</span><p><strong>The studio is new, so the first 10 clients get founding prices,</strong> shown below. Standard prices apply after that.</p></div>
</div></section>
<section><div class="wrap">
  <div class="pgroup" id="consult"><span class="eyebrow">Start here</span><h2>Consultations</h2>
    <div class="prow"><div><h3>Intro call · 30 minutes</h3><p class="muted">A relaxed chat about your site and ideas, and which service fits.</p></div><div class="pp"><span class="now">Free</span></div></div>
    <div class="prow"><div><h3>Design consultation · 1 hour</h3><p class="muted">A focused hour by video or on site: options sketched together and clear next steps. The fee comes off your first invoice if you go ahead with a project.</p></div><div class="pp"><span class="now">£95</span></div></div>
  </div>
  <div class="pgroup" id="concept"><span class="eyebrow">01</span><h2>Concept Design</h2>
    {prow("Concept pack", "Site visit, brief, hand-sketched options and a preferred layout with a short design summary.", "450", "650")}
  </div>
  <div class="pgroup" id="planning"><span class="eyebrow">02 · Planning Drawings</span><h2>New Homes</h2>
    {prow("Outline planning", "Site location and layout plans with an indicative design, to establish the principle of a house on the site.", "650", "850")}
    {prow("Full planning: one new or replacement house", "Survey of any existing building, full plans, elevations, sections, site layout and a design statement, for homes up to about 200 m².", "2,450", "3,350")}
    {prow("Reserved matters", "Detailed design drawings after outline permission is granted.", "1,950", "2,750")}
  </div>
  <div class="pgroup" id="extensions"><span class="eyebrow">02 · Planning Drawings</span><h2>Extensions and alterations</h2>
    {prow("Single-storey extension or dormer", "Survey, existing and proposed plans, elevations and sections, site and location plans.", "950", "1,350")}
    {prow("Two-storey extension", "As above, for larger or two-storey additions.", "1,550", "2,100")}
    {prow("Certificate of Lawfulness", "Drawings to confirm your project doesn't need full planning permission.", "550", "800")}
  </div>
  <div class="pgroup" id="visuals"><span class="eyebrow">03</span><h2>Architectural Visuals</h2>
    {prow("Concept visual", "A single clear image to test an idea or explain a design.", "175", "250")}
    {prow("Photoreal still", "One high-quality interior or exterior image.", "325", "450")}
    {prow("Set of three photoreal stills", "Three views of the same project, ideal for marketing or approval.", "800", "1,100")}
  </div>
</div></section>
<section class="band-paper"><div class="wrap grid-2" style="align-items:start">
  <div class="stack"><span class="eyebrow">Good to know</span><h2>What's included, and what isn't</h2>
    <ul class="ticks"><li>A fixed quote in writing before work starts</li><li>One round of changes on each stage</li><li>Drawings sent as PDF, ready to submit or print</li><li>Travel free within 15 miles of Derry, then 45p a mile</li><li>Extra work beyond the quote at £60 an hour, always agreed first</li></ul></div>
  <div class="stack"><h3 style="margin-top:44px">Not included</h3>
    <ul class="ticks no"><li>Council planning fees, paid directly to the council (currently about £347 for a householder application and £307 for a Certificate of Lawfulness)</li><li>Structural engineer, topographical survey or specialist reports</li><li>Building Regulations or construction drawings</li></ul>
    <p class="muted" style="font-size:14px">Payment: 50% to start, 50% on delivery. No VAT is charged. Prices are starting points; your written quote is fixed.</p></div>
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
    {projcard(1, "Concept Design", "Project title", "A short description of the site, the brief and the design idea will go here.")}
    {projcard(2, "Planning Drawings", "Project title", "A short description of the site, the brief and the design idea will go here.")}
    {projcard(3, "Architectural Visuals", "Project title", "A short description of the site, the brief and the design idea will go here.")}
    {projcard(4, "Concept Design", "Project title", "A short description of the site, the brief and the design idea will go here.")}
    {projcard(5, "Planning Drawings", "Project title", "A short description of the site, the brief and the design idea will go here.")}
    {projcard(6, "Architectural Visuals", "Project title", "A short description of the site, the brief and the design idea will go here.")}
  </div>
  <div class="btn-row" style="margin-top:48px"><a class="btn" href="{INSTAGRAM}" target="_blank" rel="noopener">See recent work on Instagram</a></div>
</div></section>
{CTA}'''

FB_REASONS = ["The price", "I went with another designer", "The project is on hold or cancelled", "The timing didn't suit", "I wasn't sure it was the right fit", "Something else"]
feedback = f'''<section class="hero"><div class="wrap stack" style="max-width:640px">
<span class="eyebrow">Quick feedback</span>
<h1>Thank you for considering Studio Dúchas</h1>
<p class="lead">If you have a moment, what made you decide not to go ahead? Tap whichever fits best. Your answer comes straight to me and nowhere else, and there are no wrong answers.</p>
<form id="fb" class="stack" style="margin-top:8px">
  <div class="fbopts" style="display:grid;gap:10px">{"".join(f'<label class="fbopt" style="display:flex;gap:12px;align-items:center;background:var(--paper,#fff);border:1.5px solid var(--stone);border-radius:10px;padding:14px 16px;cursor:pointer;font-weight:500"><input type="radio" name="r" value="{r}" required style="accent-color:var(--slate);width:20px;height:20px"> {r}</label>' for r in FB_REASONS)}</div>
  <label for="fbc" style="font-weight:600">Anything you'd like to add? (optional)</label>
  <textarea id="fbc" maxlength="1000" placeholder="Even one line really helps." style="min-height:110px"></textarea>
  <div class="btn-row"><button class="btn" type="submit" id="fbSend">Send feedback</button></div>
  <p id="fbErr" style="color:#a4462f;display:none">Sorry, that didn't send. Please try again, or just reply to my email instead.</p>
</form>
<div id="fbDone" class="stack" style="display:none"><h2>Thank you, that really helps</h2><p class="lead">I appreciate you taking the time. If anything changes in the future, I'd be delighted to help with your project.</p><div class="btn-row"><a class="btn ghost" href="index.html">Visit the website</a></div></div>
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

PAGES = {
 "index.html": ("Home", "Studio Dúchas: architectural design, concept design, planning drawings and visuals, rooted in heritage and designed for place.", home),
 "services.html": ("Services", "Concept design, planning drawings and architectural visuals from Studio Dúchas.", services),
 "about.html": ("About Us", "Studio Dúchas is a design studio founded on heritage: build forward from where you come from.", about),
**({"fee-guide.html": ("Fee guide", "Stage-by-stage fee guide for Studio Dúchas planning packages.", __import__("feeguide").build(CTA))} if os.environ.get("FEE_GUIDE", "1") == "1" else {}),
 "pricing.html": ("Pricing", "Guide prices for concept design, planning drawings and architectural visuals from Studio Dúchas.", pricing),
 "projects.html": ("Projects", "Selected work from Studio Dúchas: concept design, planning drawings and architectural visuals.", projects),
 "contact.html": ("Contact", "Tell Studio Dúchas about your project, or book a free 30-minute intro call.", contact),
 "thanks.html": ("Thank you", "Your enquiry has been sent.", thanks),
 "feedback.html": ("Feedback", "Quick feedback for Studio Dúchas.", feedback),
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
open(os.path.join(OUT, "robots.txt"), "w").write(f"User-agent: *\nAllow: /\nSitemap: {SITE}/sitemap.xml\n")
urls = "".join(f"<url><loc>{SITE}/{'' if f=='index.html' else f}</loc></url>" for f in PAGES if f not in ("thanks.html", "fee-guide.html", "feedback.html"))
open(os.path.join(OUT, "sitemap.xml"), "w").write(f'<?xml version="1.0" encoding="UTF-8"?><urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">{urls}</urlset>\n')
print("built", len(PAGES) + 1, "pages")

# Private quote builder (not linked, noindex, not in sitemap). Built by default; QUOTE_BUILDER=0 hides it.
if os.environ.get("QUOTE_BUILDER", "1") == "1":
    import json, feeguide
    PK = {p[0]: p for p in feeguide.PACKAGES}
    def pkg(pid, name):
        return {"id": pid, "name": name, "stages": [{"name": n, "f": a, "s": b, "inc": inc} for n, a, b, inc in PK[pid][3]]}
    qdata = {"rate": 60,
     "tierNote": {"f": "Founding client prices apply.", "s": ""},
     "notIncluded": ["Council planning fees, paid directly to the council (about £347 for a householder application, £307 for a Certificate of Lawfulness)",
                     "Structural engineering and calculations", "Topographical, drainage, tree, bat or other specialist surveys",
                     "Building Regulations drawings and building control fees", "Travel beyond 15 miles of Derry, unless listed above"],
     "groups": [
      {"name": "Consultation and concept", "items": [
        {"id": "consult", "name": "Design consultation (1 hour)", "f": 95, "s": 95, "inc": "Video or on-site session with options sketched together"},
        {"id": "concept", "name": "Concept pack", "f": 450, "s": 650, "inc": "Site visit, brief, hand-sketched options and a preferred layout with a short design summary"}]},
      {"name": "Planning drawings: new homes", "items": [pkg("outline", "Outline planning"), pkg("newhome", "Full planning: one new or replacement house"), pkg("rm", "Reserved matters")]},
      {"name": "Planning drawings: extensions", "items": [pkg("ext1", "Single-storey extension or dormer"), pkg("ext2", "Two-storey extension"), pkg("clopud", "Certificate of Lawfulness")]},
      {"name": "Architectural visuals (enter how many)", "items": [
        {"id": "vconcept", "name": "Concept visual", "f": 175, "s": 250, "qty": 1, "inc": "A single clear image to test an idea or explain a design"},
        {"id": "vphoto", "name": "Photoreal still", "f": 325, "s": 450, "qty": 1, "inc": "One high-quality interior or exterior image"},
        {"id": "vset", "name": "Set of three photoreal stills", "f": 800, "s": 1100, "qty": 1, "inc": "Three views of the same project"}]}]}
    q = open(os.path.join(HERE, "quote.html"), encoding="utf-8").read().replace("/*DATA*/", json.dumps(qdata, ensure_ascii=False))
    open(os.path.join(OUT, "quote-builder.html"), "w", encoding="utf-8").write(q)
    print("built quote-builder.html")
    import re as _re
    _style = _re.search(r"<style>(.*?)</style>", open(os.path.join(HERE, "quote.html"), encoding="utf-8").read(), _re.S).group(1)
    _jp = open(os.path.join(HERE, "jobpick.js"), encoding="utf-8").read()
    _stage = open(os.path.join(HERE, "stage.js"), encoding="utf-8").read()
    inv = open(os.path.join(HERE, "invoice.html"), encoding="utf-8").read().replace("/*STYLE*/", _style).replace("/*STAGE*/", _stage).replace("/*JOBPICK*/", _jp)
    open(os.path.join(OUT, "invoice-builder.html"), "w", encoding="utf-8").write(inv)
    print("built invoice-builder.html")
    _recs = open(os.path.join(HERE, "recs.js"), encoding="utf-8").read()
    _recs_css = _re.search(r"RECS_CSS = `(.*?)`;", _recs, _re.S).group(1)
    apt = open(os.path.join(HERE, "appointment.html"), encoding="utf-8").read().replace("/*STYLE*/", _style).replace("/*RECS*/", _recs).replace("/*RECSCSS*/", _recs_css).replace("/*JOBPICK*/", _jp)
    open(os.path.join(OUT, "appointment-builder.html"), "w", encoding="utf-8").write(apt)
    print("built appointment-builder.html")
    trk = open(os.path.join(HERE, "tracker.html"), encoding="utf-8").read().replace("/*STYLE*/", _style)
    open(os.path.join(OUT, "projects-tracker.html"), "w", encoding="utf-8").write(trk)
    print("built projects-tracker.html")
    sv = open(os.path.join(HERE, "sitevisit.html"), encoding="utf-8").read().replace("/*STYLE*/", _style).replace("/*STAGE*/", _stage)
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
    ex = open(os.path.join(HERE, "expenses.html"), encoding="utf-8").read().replace("/*STYLE*/", _style)
    open(os.path.join(OUT, "expenses-log.html"), "w", encoding="utf-8").write(ex)
    print("built expenses-log.html")
    cb = open(os.path.join(HERE, "contacts.html"), encoding="utf-8").read().replace("/*STYLE*/", _style)
    open(os.path.join(OUT, "contacts-book.html"), "w", encoding="utf-8").write(cb)
    print("built contacts-book.html")
    if SB_URL and SB_KEY:
        _cl = open(os.path.join(HERE, "cloud.js"), encoding="utf-8").read().replace("__SB_URL__", SB_URL).replace("__SB_KEY__", SB_KEY)
        open(os.path.join(OUT, "cloud.js"), "w", encoding="utf-8").write(_cl)
        _sh.copy(os.path.join(HERE, "supabase.js"), os.path.join(OUT, "supabase.js"))
        _tag = '<meta name="robots" content="noindex, nofollow">'
        for _f in ["quote-builder.html","invoice-builder.html","appointment-builder.html","projects-tracker.html","site-visit.html","planning-checklist.html","handover-pack.html","expenses-log.html","contacts-book.html"]:
            _pth = os.path.join(OUT, _f); _h = open(_pth, encoding="utf-8").read()
            assert _tag in _h, _f
            _h = _h.replace(_tag, _tag + '\n<script src="supabase.js"></script>\n<script src="cloud.js"></script>', 1)
            open(_pth, "w", encoding="utf-8").write(_h)
        print("added sign-in and cloud saving to the private tools")
