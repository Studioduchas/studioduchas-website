# Studio Dúchas Journal: one short article a week, reusing the best approved Instagram post.
# Add new articles at the TOP of ARTICLES. Image goes in website-source/journal-img/<slug>.jpg (copied to img/journal/).
# Each: slug, date (YYYY-MM-DD), title, summary (one line for the list and meta description), alt, body (HTML paragraphs),
#       service (anchor on services.html) or href (any page), cta (link text).
import html, os, shutil, datetime

ARTICLES = [
 {"slug": "garage-conversion-the-room-you-already-own", "date": "2026-12-23", "title": "Garage conversions: the room you already own",
  "summary": "Plenty of garages hold a lawnmower and some boxes but no car. Here's what it takes to turn one into a proper room.",
  "alt": "Example sketch: a garage plan with a car and boxes behind an up-and-over door, and an arrow to the same space converted into a warm room with a sofa, a desk, storage and a new wall with a window.",
  "body": """<p>A lot of garages in Northern Ireland hold a lawnmower, some boxes and no car. Converting one can give you a snug, a home office, a playroom or a guest room without building an extension.</p>
<h2>The usual moves</h2>
<ul><li>Swap the up-and-over door for a wall and a window</li>
<li>Insulate the floor, walls and roof</li>
<li>Raise or level the floor and get the damp-proofing right</li>
<li>Think about light, heat and how you get in from the house</li></ul>
<h2>Make it feel like part of the house</h2>
<p>The difference between a converted garage and a real room is usually in the details: a floor level with the rest of the house, a window that lines up with the others on the front, and a door from the hall rather than through the utility room. Getting those right at the drawing stage costs very little.</p>
<h2>Permission and approval</h2>
<p>Whether you need planning permission depends on the house and the changes. Turning a garage into a room for your own house is often mostly internal work, but check the original permission for your house first, because some have conditions that limit changes. The new front wall and window can matter too. Building Control approval is normally needed, so it's worth checking early.</p>
<p>We can check what applies to your house and prepare the drawings you need.</p>""",
  "href": "house-extensions.html", "cta": "See extensions and conversions"},
 {"slug": "extension-planning-permission-northern-ireland", "date": "2026-12-22", "title": "Do I need planning permission for an extension in Northern Ireland?",
  "summary": "Often you don't, if the extension stays within set limits. Here are the main ones in plain English, and how to get the answer in writing.",
  "alt": "Diagram: a house plan with three rear extension limits. Single storey on a detached house up to 4 metres, single storey on other houses up to 3 metres, and two storey up to 3 metres.",
  "body": """<p>Smaller extensions are often "permitted development". That means the permission is already given in law, as long as you stay inside the limits. Go past any one of them and you need to apply.</p>
<h2>Extending out the back</h2>
<table><tr><th>Type</th><th>How far from the original rear wall</th><th>Other limits</th></tr>
<tr><td>Single storey, detached house</td><td>Up to 4 m</td><td>No higher than 4 m, and at least 3.5 m from a road boundary behind</td></tr>
<tr><td>Single storey, any other house</td><td>Up to 3 m</td><td>The same</td></tr>
<tr><td>Two storey</td><td>Up to 3 m</td><td>At least 7 m from the boundary behind</td></tr></table>
<p>The "original" house matters. If someone has already extended it, that counts towards the limit.</p>
<h2>Extending to the side</h2>
<p>A side extension can be up to 4 m high and no wider than half the width of the original house. It can't come forward of a front or side wall that faces a road.</p>
<h2>Limits for every extension</h2>
<ul><li>Extensions and outbuildings together can cover no more than half the land around the original house</li>
<li>It can't be higher than the existing roof, and its eaves can't be higher than the existing eaves</li>
<li>Within 2 m of a boundary, the eaves can be no higher than 3 m</li>
<li>The materials should look similar to the existing house</li>
<li>Upstairs side windows close to a neighbour may need obscured glass</li></ul>
<h2>Lofts, dormers and garages</h2>
<p>Converting a loft inside the existing roof doesn't usually need planning permission. A dormer may not either, if it stays below the ridge and at least half a metre in from the ridge, eaves and party walls. It also can't stand more than 15 cm out from a roof slope that faces a road.</p>
<p>Turning a garage into a room for your own house is often mostly internal work. Check the original permission for your house first, because some have conditions that limit changes.</p>
<h2>When the rules are tighter</h2>
<ul><li>Conservation areas and Areas of Outstanding Natural Beauty, where extensions are limited to one storey and some cladding needs permission. In a conservation area, dormers need permission too</li>
<li>Listed buildings and their grounds, where you're likely to need listed building consent</li>
<li>Flats and shared houses, which don't have these extension rights</li>
<li>Homes where a past planning condition has removed the rights</li></ul>
<h2>Get it in writing</h2>
<p>A Certificate of Lawfulness is the council's written confirmation that your extension doesn't need planning permission. You don't have to have one, but it's useful when you sell. For a planned house extension the council's fee is half the planning fee, so about £174 instead of £347.</p>
<h2>Already built?</h2>
<p>In Northern Ireland, the council generally has five years from when building work was substantially finished to take enforcement action. After that you may be able to apply for a Certificate of Lawfulness for what's there, unless enforcement action has already been taken. If it's more recent, a retrospective planning application may be the route.</p>
<h2>Building Control is separate</h2>
<p>Even if you don't need planning permission, most extensions and all loft conversions need Building Control approval from your council.</p>
<p><small>Checked on 22 December 2026 against the <a href="https://www.legislation.gov.uk/nisr/2015/70/schedule/part/1/made">permitted development rules for houses</a>, the <a href="https://www.legislation.gov.uk/nisr/2025/49/made">2025 planning fees</a>, the <a href="https://www.legislation.gov.uk/nia/2011/25/section/132">enforcement time limits</a> and <a href="https://www.derrystrabane.com/services/building-control/frequently-asked-questions">Derry City and Strabane's Building Control advice</a>. This is general guidance, not advice on your house. The rules are different in Donegal.</small></p>""",
  "href": "house-extensions.html", "cta": "See house extensions"},
 {"slug": "bubbles-first-walls-later", "date": "2026-12-19", "title": "Bubbles first, walls later",
  "summary": "Before drawing a single wall, we sketch a bubble diagram of how the rooms connect. Here's why it makes for a better plan.",
  "alt": "Concept sketch: a bubble diagram of garden, living, kitchen, hall, bath and bed joined by lines, with an arrow to a simple floor plan of the same rooms.",
  "body": """<p>Before we draw a single wall, we draw bubbles. Each bubble is a room or space, and a line between two bubbles means "these need to be next to each other".</p>
<h2>Start with the links</h2>
<p>The kitchen should open to the living room. The living room should open to the garden. The hall should lead straight to the kitchen, and the bathroom should be close to the bedroom. Once those links are right, the plan almost draws itself.</p>
<p>If you start with walls, it's easy to end up with a lovely room in the wrong place.</p>
<h2>Quick, cheap and easy to change</h2>
<p>A bubble diagram takes minutes, and changing it costs nothing, which is exactly what you want at the start of a project. It's also a good way to talk through a brief together, because anyone can read one.</p>
<p>It's how every concept pack starts: a site visit, your brief, then bubbles, before any hand-sketched layouts.</p>""",
  "service": "concept", "cta": "See concept design"},
 {"slug": "red-line-round-your-site", "date": "2026-12-20", "title": "A red line round your site",
  "summary": "Every planning application starts with a site location plan. Here's what goes on it, and why the red line matters.",
  "alt": "Example site location plan: house plots either side of a road, one outlined in red as the site and the plot next to it outlined in a dashed blue line as other land owned, with a north arrow.",
  "body": """<p>Every planning application starts with a site location plan. It's usually the simplest drawing in the set, but if it's wrong the application can stall before anyone looks at the design.</p>
<h2>What goes on it</h2>
<ul><li>An up-to-date official map (Ordnance Survey, or Tailte Éireann in Donegal) at a standard scale, usually 1:1250 or 1:2500</li>
<li>A red line drawn round the whole application site, including any access to the road</li>
<li>A blue line round any other land next to it that you own</li>
<li>A north point and a scale, so the planners can find and measure it</li></ul>
<h2>Why the red line matters</h2>
<p>The red line sets out exactly what you're asking permission for. It needs to include everything the works will touch, such as visibility splays, new entrances and drainage. If part of the work falls outside it, the council may ask for a new plan, and the clock can start again.</p>
<p>It's the first drawing in every planning set we prepare, whether the project is in Northern Ireland or Donegal.</p>""",
  "service": "planning", "cta": "See planning drawings"},
]

ARTICLES.sort(key=lambda a: a["date"], reverse=True)  # newest first, whatever order they were added in

def _d(s): return datetime.date.fromisoformat(s).strftime("%-d %B %Y")

def build(OUT, HERE, page, CTA):
    """Writes journal.html and one page per article. Returns the list of file names (for the sitemap)."""
    os.makedirs(os.path.join(OUT, "img", "journal"), exist_ok=True)
    files = []
    cards = ""
    for a in ARTICLES:
        src = os.path.join(HERE, "journal-img", a["slug"] + ".jpg")
        img = ""
        if os.path.exists(src):
            shutil.copy(src, os.path.join(OUT, "img", "journal", a["slug"] + ".jpg"))
            img = f'img/journal/{a["slug"]}.jpg'
        fn = f'journal-{a["slug"]}.html'
        t = html.escape(a["title"])
        cards += f'''<a class="jcard" href="{fn}">{f'<img src="{img}" alt="" loading="lazy" width="1080" height="1350">' if img else ""}<span class="num">{_d(a["date"])}</span><h3>{t}</h3><p class="muted">{html.escape(a["summary"])}</p><span class="link">Read more</span></a>'''
        body = f'''<article class="hero jart"><div class="wrap" style="max-width:760px">
  <span class="eyebrow"><a href="journal.html" style="color:inherit">Journal</a> · {_d(a["date"])}</span>
  <h1>{t}</h1>
  <p class="lead">{html.escape(a["summary"])}</p>
  {f'<figure class="jfig"><img src="{img}" alt="{html.escape(a["alt"])}" width="1080" height="1350"></figure>' if img else ""}
  <div class="jbody">{a["body"]}</div>
  <div class="btn-row" style="margin-top:28px"><a class="btn" href="{a.get("href") or "services.html#" + a["service"]}">{html.escape(a["cta"])}</a><a class="btn ghost" href="journal.html">More from the journal</a></div>
</div></article>
{CTA}'''
        open(os.path.join(OUT, fn), "w", encoding="utf-8").write(page(fn, a["title"], a["summary"], body))
        files.append(fn)
    listing = f'''<section class="hero" style="padding-bottom:24px"><div class="wrap stack">
  <span class="eyebrow">Journal</span><h1 style="max-width:18ch">Notes on homes, heritage and planning</h1>
  <p class="lead">Short pieces from the studio each week: how planning works in Northern Ireland and Donegal, materials, Irish building traditions and ideas for your home.</p>
</div></section>
<section style="padding-top:8px"><div class="wrap"><div class="jgrid">{cards}</div></div></section>
{CTA}'''
    open(os.path.join(OUT, "journal.html"), "w", encoding="utf-8").write(page("journal.html", "Journal", "Weekly notes from Studio Dúchas in Derry on planning, materials, Irish building heritage and ideas for your home.", listing))
    return ["journal.html"] + files
