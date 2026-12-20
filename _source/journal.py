# Studio Dúchas Journal: one short article a week, reusing the best approved Instagram post.
# Add new articles at the TOP of ARTICLES. Image goes in website-source/journal-img/<slug>.jpg (copied to img/journal/).
# Each: slug, date (YYYY-MM-DD), title, summary (one line for the list and meta description), alt, body (HTML paragraphs),
#       service (anchor on services.html), cta (link text).
import html, os, shutil, datetime

ARTICLES = [
 {"slug": "bubbles-first-walls-later", "date": "2026-12-19", "title": "Bubbles first, walls later",
  "summary": "Before drawing a single wall, I sketch a bubble diagram of how the rooms connect. Here's why it makes for a better plan.",
  "alt": "Concept sketch: a bubble diagram of garden, living, kitchen, hall, bath and bed joined by lines, with an arrow to a simple floor plan of the same rooms.",
  "body": """<p>Before I draw a single wall, I draw bubbles. Each bubble is a room or space, and a line between two bubbles means "these need to be next to each other".</p>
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
<ul><li>An up-to-date Ordnance Survey map at a standard scale, usually 1:1250 or 1:2500</li>
<li>A red line drawn round the whole application site, including any access to the road</li>
<li>A blue line round any other land next to it that you own</li>
<li>A north point and a scale, so the planners can find and measure it</li></ul>
<h2>Why the red line matters</h2>
<p>The red line sets out exactly what you're asking permission for. It needs to include everything the works will touch, such as visibility splays, new entrances and drainage. If part of the work falls outside it, the council may ask for a new plan, and the clock can start again.</p>
<p>It's the first drawing in every planning set I prepare, whether the project is in Northern Ireland or Donegal.</p>""",
  "service": "planning", "cta": "See planning drawings"},
]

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
  <div class="btn-row" style="margin-top:28px"><a class="btn" href="services.html#{a["service"]}">{html.escape(a["cta"])}</a><a class="btn ghost" href="journal.html">More from the journal</a></div>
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
