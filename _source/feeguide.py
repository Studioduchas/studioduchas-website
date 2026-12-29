# Fee guide (stage-by-stage breakdown). DRAFT: only built when FEE_GUIDE=1.
# Each package: (id, title, intro, [(stage, launch, standard, [included...])])
PACKAGES = [
 ("ext1", "Single-storey extension or dormer", "From first visit to planning decision.", [
   ("Survey and brief", 125, 200, ["Site visit and conversation about what you need", "Measured survey of the parts of the house affected", "Photos and a check of the site's planning history and constraints"]),
   ("Concept options", 155, 250, ["Two layout options as hand sketches", "One meeting (on site or by video) to choose a direction", "One round of changes"]),
   ("Planning drawings", 220, 350, ["Existing and proposed floor plans and elevations", "Sections where needed", "Site and location plans"]),
   ("Submission and support", 95, 150, ["Application forms completed and submitted for you", "Replies to the planning officer's questions", "Small amendments if requested, until a decision"]),
 ]),
 ("ext2", "Two-storey extension", "The same four stages, for larger additions.", [
   ("Survey and brief", 155, 300, ["Site visit and brief", "Measured survey of the house", "Planning history and constraints check"]),
   ("Concept options", 205, 400, ["Two or three layout options as hand sketches", "One meeting to choose a direction", "One round of changes"]),
   ("Planning drawings", 310, 600, ["Existing and proposed plans, elevations and sections", "Site and location plans", "A short design statement where needed"]),
   ("Submission and support", 125, 250, ["Forms and submission", "Liaison with the planning officer until a decision"]),
 ]),
 ("newhome", "New or replacement house (full planning)", "For one-off homes up to about 200 m².", [
   ("Site appraisal and brief", 230, 350, ["Site visit, photos and planning policy check", "Brief: rooms, budget, how you want to live", "Advice on what's likely to be acceptable"]),
   ("Concept design", 425, 650, ["Two or three design options as sketches, showing layout and siting", "One meeting to choose a direction", "One round of changes"]),
   ("Planning drawings", 685, 1050, ["Floor plans, elevations and sections", "Site layout, location plan and landscaping outline", "Design statement"]),
   ("Submission and support", 255, 400, ["Forms and submission", "Coordinating any surveys the council asks for (charged by others)", "Liaison and amendments until a decision"]),
 ]),
 ("outline", "Outline planning", "Establishes whether a house can go on the site.", [
   ("Site appraisal", 150, 250, ["Site visit and planning policy check", "Advice on siting and access"]),
   ("Outline drawings and submission", 245, 400, ["Site location and layout plans with an indicative design", "Forms, submission and liaison until a decision"]),
 ]),
 ("rm", "Reserved matters", "Detailed design after outline permission.", [
   ("Design development", 530, 800, ["Brief review against the outline conditions", "Design options, one meeting, one round of changes"]),
   ("Planning drawings", 565, 850, ["Floor plans, elevations, sections and site layout", "Design statement where needed"]),
   ("Submission and support", 200, 300, ["Forms and submission", "Liaison until a decision"]),
 ]),
 ("clopud", "Certificate of Lawfulness", "Confirms in writing that your project doesn't need planning permission.", [
   ("Survey and check", 125, 175, ["Site visit and measured survey", "Check against permitted development rules"]),
   ("Drawings", 200, 275, ["Existing and proposed plans and elevations", "Site and location plans"]),
   ("Submission", 70, 100, ["Forms and submission", "Liaison until the certificate is issued"]),
 ]),
]

def money(n): return f"£{n:,}"

def build(CTA):
    blocks = ""
    for pid, title, intro, stages in PACKAGES:
        f = sum(s[1] for s in stages); st = sum(s[2] for s in stages)
        rows = ""
        for i, (name, a, b, inc) in enumerate(stages, 1):
            lis = "".join(f"<li>{x}</li>" for x in inc)
            rows += f'<div class="stg"><span class="sn">Stage {i}</span><div><h4>{name}</h4><ul>{lis}</ul></div><div class="pp"><span class="now">{money(a)}</span><span class="was">standard {money(b)}</span></div></div>'
        blocks += f'''<div class="pgroup" id="{pid}"><h2>{title}</h2><p class="muted">{intro}</p>{rows}
<div class="stg tot"><span class="sn"></span><div><h4>Total, all stages</h4></div><div class="pp"><span class="now">{money(f)}</span><span class="was">standard {money(st)}</span></div></div></div>'''
    return f'''<section class="hero" style="padding-bottom:16px"><div class="wrap stack">
  <span class="eyebrow"><a href="pricing.html" style="color:inherit">Pricing</a> · Fee guide</span><h1 style="max-width:18ch">What's included, stage by stage</h1>
  <p class="lead">Every planning package is split into clear stages, so you know exactly what you get and when. Payment is 50% upfront and 50% on completion. Launch prices are shown first, with standard prices underneath.</p>
  <div class="btn-row"><button class="btn ghost" onclick="window.print()">Print or save as PDF</button></div>
</div></section>
<section style="padding-top:8px"><div class="wrap">{blocks}
<p class="muted" style="font-size:14px">Added to each planning application: £60 for the Ordnance Survey map and licence used for the site location plan. Not included: council planning fees, structural engineer, topographical or specialist surveys, Building Regulations drawings (these can be discussed and quoted case by case). No VAT is charged on Northern Ireland projects. For Donegal, your written quote will confirm whether VAT applies. Your written quote is fixed before work starts.</p>
</div></section>
{CTA}'''
