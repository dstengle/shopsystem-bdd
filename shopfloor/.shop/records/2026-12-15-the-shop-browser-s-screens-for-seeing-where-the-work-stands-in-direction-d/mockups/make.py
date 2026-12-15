"""Draws the shop browser's three screens of the job 'see where the work stands', in direction D:
work.html (the current batch, then upcoming work by epic and feature), batch.html, feature.html."""
import html
import sys

OUT = sys.argv[1]
GREEN, BLUE, GREY, AMBER = "#2c8a4b", "#4f74e8", "#d5d9e3", "#b45309"
E = html.escape

ICONS = {
    "Work": '<rect x="2" y="3" width="4" height="12" rx="1"/><rect x="7.5" y="3" width="4" height="8" rx="1"/><rect x="13" y="3" width="3" height="5" rx="1"/>',
    "Product": '<circle cx="9" cy="9" r="6.5"/><circle cx="9" cy="9" r="2"/>',
    "Requirements": '<path d="M3 4h12M3 9h12M3 14h7"/>',
    "Goals": '<path d="M4 16V3M4 3h10l-2.5 3.5L14 10H4"/>',
    "Decisions": '<path d="M9 2v5M9 7 4 12v4M9 7l5 5v4"/>',
}

CSS = """
body{margin:0;background:#f4f5f8;color:#151a26;font:15px/1.5 Inter,system-ui,sans-serif}
a{color:#1d4ed8;text-decoration:none}a:hover{text-decoration:underline}
.app{display:flex;flex-wrap:wrap}
nav{flex:1 1 200px;max-width:232px;padding:24px 16px;box-sizing:border-box;display:flex;flex-direction:column;gap:4px}
nav .home{font-size:17px;font-weight:700;color:#151a26;padding:0 12px 20px}
nav .m{display:flex;align-items:center;gap:12px;min-height:44px;padding:0 12px;border-radius:8px;color:#4a5264;font-weight:450}
nav .m.on{font-weight:600;color:#10224f;background:#dfe7fb}
main{flex:999 1 560px;min-width:0;padding:24px 32px 48px 16px;box-sizing:border-box}
.top{display:flex;flex-wrap:wrap;gap:16px;align-items:center;justify-content:space-between;margin-bottom:24px}
h1{margin:0;font-size:26px;line-height:1.2;letter-spacing:-.01em}
.crumb{font-size:14px;color:#4a5264;margin-bottom:6px}.crumb a{color:#4a5264}
input[type=search]{width:100%;box-sizing:border-box;min-height:44px;padding:0 14px;font:inherit;border:1px solid #868da0;border-radius:8px;background:#fff}
.sub{margin:4px 0 14px;color:#4a5264}
.card{background:#fff;border:1px solid #dfe2ea;border-radius:12px;padding:22px 24px 24px;box-sizing:border-box}
.bar{display:flex;gap:3px;width:100%}.bar span{flex:1;height:8px;border-radius:2px}
.row{display:flex;gap:14px;padding:16px 18px;border-radius:8px;align-items:flex-start}
.row .t{font-size:16px;font-weight:600;color:#151a26}.row p{margin:3px 0 0;color:#424a5c}
.row .s{margin-left:auto;flex:none;font-size:13px;font-weight:600;text-align:right}
.done{background:#e4f4e9}.done .s{color:#14532d}
.building{background:#e6ecfd}.building .s{color:#1f3f9e}
.waiting{background:#f1f2f6}.waiting .s{color:#4a5264}
.idea{background:#fff;border:1px solid #e6e8ee}.idea .s{color:#4a5264}
.ask{color:#8a4600;font-size:13px;font-weight:600;margin-top:3px}
ul.l{list-style:none;margin:0;padding:0;display:flex;flex-direction:column;gap:8px}
h2{margin:0;font-size:21px}h3{margin:22px 0 10px;font-size:15px;font-weight:600;color:#424a5c}
.grid{display:grid;grid-template-columns:repeat(auto-fill,minmax(min(100%,300px),1fr));gap:16px;align-items:start}
.feat{padding:18px 20px 12px;border:1px solid #dfe2ea;border-radius:10px;background:#fff}
.feat h4{margin:0;font-size:16px}.feat h4 a{color:#151a26}
.feat .n{font-size:13px;color:#4a5264}
.feat ul{list-style:none;margin:0;padding:0}.feat li{padding:9px 0;border-top:1px solid #e6e8ee}.feat li a{color:#151a26}
.chip{display:inline-block;font-size:12px;font-weight:600;padding:1px 8px;border-radius:99px;background:#eef0f5;color:#424a5c;margin-left:6px;vertical-align:2px}
.stages{display:flex;gap:6px;margin:16px 0 4px;flex-wrap:wrap}
.stage{flex:1 1 120px;padding:10px 12px;border-radius:8px;font-size:13px;font-weight:600}
.stage small{display:block;font-weight:450;margin-top:2px}
.st-done{background:#1f6b3a;color:#fff}.st-done small{color:#d3ecd9}
.st-now{background:#2f56d0;color:#fff}.st-now small{color:#dfe7fb}
.st-next{background:#eef0f5;color:#4a5264}
.side h2{margin-bottom:4px}
.shipped{display:block;padding:14px 16px;border-radius:8px;background:#1f6b3a;color:#fff;font-weight:600;line-height:1.35}
.shipped div{font-size:13px;margin-top:4px;color:#d3ecd9;font-weight:450}
.big{font-size:40px;font-weight:700;line-height:1;letter-spacing:-.02em}
dl{display:grid;grid-template-columns:max-content 1fr;gap:6px 16px;margin:0}dt{color:#4a5264}dd{margin:0}
"""


def bar(parts):
    return '<div class="bar" aria-hidden="true">%s</div>' % "".join(
        '<span style="background:%s"></span>' % {"d": GREEN, "b": BLUE, "w": GREY}[p] for p in parts)


def icon(state):
    if state == "done":
        return ('<svg aria-hidden="true" width="20" height="20" viewBox="0 0 20 20" style="flex:none;margin-top:2px">'
                '<circle cx="10" cy="10" r="10" fill="%s"/><path d="m5.8 10.3 2.8 2.8 5.6-6" fill="none" stroke="#fff" '
                'stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/></svg>' % GREEN)
    if state == "building":
        return ('<svg aria-hidden="true" width="20" height="20" viewBox="0 0 20 20" style="flex:none;margin-top:2px">'
                '<circle cx="10" cy="10" r="8.5" fill="none" stroke="#b9c9f3" stroke-width="3"/><path d="M10 1.5a8.5 8.5 '
                '0 0 1 8.5 8.5" fill="none" stroke="#2f56d0" stroke-width="3" stroke-linecap="round"/></svg>')
    return ('<svg aria-hidden="true" width="20" height="20" viewBox="0 0 20 20" style="flex:none;margin-top:2px">'
            '<circle cx="10" cy="10" r="8.5" fill="none" stroke="#a3a9b8" stroke-width="2" stroke-dasharray="3 3"/></svg>')


LABEL = {"done": "Done", "building": "Being built", "waiting": "Waiting its turn", "idea": "An idea",
         "ready": "Ready", "shaped": "Being shaped"}


def item_row(title, why, state, extra="", label=None):
    return ('<li class="row %s">%s<div style="min-width:0"><a class="t" href="#">%s</a><p>%s</p>%s</div>'
            '<span class="s">%s</span></li>' % ("idea" if state in ("ready", "shaped", "idea") else state,
                                               icon(state), E(title), E(why), extra, label or LABEL[state]))


def page(name, title, body, on="Work", crumb=""):
    menu = "".join('<a class="m%s" href="#"><svg aria-hidden="true" width="18" height="18" viewBox="0 0 18 18" '
                   'fill="none" stroke="currentColor" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round">'
                   '%s</svg>%s</a>' % (" on" if k == on else "", v, k) for k, v in ICONS.items())
    doc = ('<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width">'
           '<title>%s</title><link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Inter:wght@450;500;600;700'
           '&display=swap"><style>%s</style></head><body><div class="app"><nav aria-label="Shop"><a class="home" href="#">'
           'shopfloor</a>%s</nav><main><div class="top"><div>%s<h1>%s</h1></div><label style="flex:0 1 320px">'
           '<span style="position:absolute;clip-path:inset(50%%)">Search the shop</span><input type="search" '
           'placeholder="Search the shop"></label></div>%s</main></div></body></html>'
           % (E(title), CSS, menu, crumb, E(title), body))
    open("%s/%s.html" % (OUT, name), "w").write(doc)


# The batch being built: the two gap items the features need, and one from epic-16.
BATCH = [
    ("A feature shows its items and how far it has got", "You can open a feature and see what is delivered, "
     "what is being built and what is left.", "done", "See a feature's progress"),
    ("Upcoming work is grouped by epic and by feature", "The work page can show what comes next by what "
     "it is for, not as one long list.", "building", "See upcoming work by epic and feature"),
    ("A batch's date is the day it was merged", "Not the day the merge was written down.", "waiting",
     "The front page"),
]


def work():
    rows = "".join(item_row(t, w, s, '<div style="font-size:13px;color:#4a5264;margin-top:4px">For <a href="#">%s</a>'
                                     '</div>' % E(f), "Built" if s == "done" else None) for t, w, s, f in BATCH)
    current = ('<section class="card" style="flex:999 1 460px;min-width:0"><div style="display:flex;justify-content:'
               'space-between;gap:12px;flex-wrap:wrap;align-items:baseline"><h2><a href="batch.html" style="color:#151a26">'
               'Batch 416</a></h2><a href="batch.html">See the batch</a></div><p class="sub">One of three changes is '
               'built, one is being built. Started 25 minutes ago.</p>%s<ul class="l" style="margin-top:18px">%s</ul>'
               '</section>' % (bar("dbw"), rows))
    side = ('<section class="side" style="flex:1 1 280px;min-width:0"><h2>Just delivered</h2><p class="sub">The three '
            'batches before this</p><ul class="l">%s</ul></section>' % "".join(
                '<li><a class="shipped" href="#">%s<div>%s</div></a></li>' % (E(a), E(b)) for a, b in [
                    ("A product declares its features", "Batch 415, yesterday"),
                    ("Every item gets a short plain title", "Batch 414, yesterday"),
                    ("A capability's page says each job once", "Batch 413, 2 days ago")]))

    def feature(name, done, building, total, left, href="#"):
        parts = "d" * done + "b" * building + "w" * (total - done - building)
        n = "%d of %d delivered" % (done, total) + (", %d in a batch" % building if building else "")
        lis = "".join('<li><a href="#">%s</a>%s</li>' % (E(t), '<div class="ask">Waiting for your answer</div>' if a
                                                          else "") for t, a in left)
        return ('<section class="feat"><div style="display:flex;flex-wrap:wrap;gap:2px 12px;justify-content:'
                'space-between;align-items:baseline"><h4><a href="%s">%s</a></h4><span class="n">%s</span></div>'
                '<div style="margin:10px 0 12px">%s</div><ul>%s</ul></section>' % (href, E(name), n, bar(parts), lis))

    def epic(title, summary, feats, loose=None):
        more = ""
        if loose:
            more = ('<div style="margin-top:16px;padding:14px 18px;border:1px dashed #868da0;border-radius:10px;'
                    'color:#424a5c">%s <a href="#">See them</a></div>' % E(loose))
        return ('<section style="margin-top:28px"><div style="display:flex;flex-wrap:wrap;gap:2px 14px;align-items:'
                'baseline;margin-bottom:14px"><h3 style="margin:0;font-size:18px;color:#151a26"><a href="#" style="color:'
                '#151a26">%s</a></h3><span style="color:#4a5264">%s</span></div><div class="grid">%s</div>%s</section>'
                % (E(title), E(summary), "".join(feats), more))

    up = ('<section style="margin-top:44px"><h2>Up next</h2><p class="sub" style="margin-bottom:0">Nothing is ready for '
          'the next batch yet. This is what is left, by epic and feature.</p>%s%s%s</section>' % (
              epic("See where the work stands", "1 of 5 items delivered, 2 in batch 416", [
                  feature("See the current batch", 1, 0, 3, [("A batch's items show their titles, not only ids", 0),
                                                             ("A batch shows what it has cost so far", 0)],
                          "feature.html"),
                  feature("See upcoming work by epic and feature", 0, 1, 1, []),
                  feature("See a feature's progress", 0, 1, 1, [])]),
              epic("The shop can be explored in a browser", "14 of 25 items delivered, 1 in batch 416", [
                  feature("The front page", 4, 1, 6, [("How many requirements there are and how many are built", 0)]),
                  feature("A requirement's page", 2, 0, 5, [("The code that does a requirement", 1),
                                                            ("Whether its test last passed", 0),
                                                            ("Several quotes named at once are each a link", 0)]),
                  feature("Search and lists", 2, 0, 4, [("Replaced decisions are marked and come last", 0),
                                                        ("Lists of epics, batches, items and decisions", 0)])]),
              epic("Batches run as an execution graph", "145 of 199 items delivered", [],
                   "The 54 items left are in no feature yet.")))
    page("work", "Work", '<div style="display:flex;flex-wrap:wrap;gap:24px;align-items:flex-start">%s%s</div>%s'
         % (current, side, up))


def batch():
    stages = ('<div class="stages">%s</div>' % "".join('<div class="stage %s">%s<small>%s</small></div>' % s for s in [
        ("st-done", "Started", "25 min ago"), ("st-now", "Building", "1 of 3 built"),
        ("st-next", "Reviewed", "after every change is built"), ("st-next", "Merged", "you merge it")]))
    rows = []
    for t, w, s, f in BATCH:
        extra = '<div style="font-size:13px;color:#4a5264;margin-top:6px">For <a href="#">%s</a>' % E(f)
        extra += {"done": " · built in 11 min, its 4 checks pass", "building": " · being built for 9 min",
                  "waiting": " · starts when a builder is free"}[s] + "</div>"
        rows.append(item_row(t, w, s, extra, "Built" if s == "done" else None))
    body = ('<section class="card"><p class="sub" style="margin-top:0">Three changes, for two features of '
            '<a href="#">See where the work stands</a> and one of <a href="#">The shop can be explored in a browser</a>.'
            '</p>%s%s<h3>What is in it</h3><ul class="l">%s</ul></section>'
            '<section class="card" style="margin-top:24px"><h2 style="font-size:18px">What happens next</h2><p class="sub">'
            'When the last change is built, a reviewer reads the whole batch. Findings it must fix are fixed here, and '
            'the batch waits for you to merge it. Nothing here needs you now.</p><dl><dt>Started</dt><dd>Today, 14:02, '
            'from the three ready items at the top of the backlog</dd><dt>Cost so far</dt><dd>$1.84</dd></dl></section>'
            % (stages, bar("dbw"), "".join(rows)))
    page("batch", "Batch 416", body, crumb='<div class="crumb"><a href="work.html">Work</a> / Batch</div>')


def feature():
    head = ('<section class="card"><div style="display:flex;gap:28px;flex-wrap:wrap;align-items:center"><div><div class='
            '"big">1 of 3</div><div style="color:#4a5264;margin-top:6px">items delivered</div></div><div style="flex:1 '
            '1 280px">%s<p class="sub" style="margin:10px 0 0">Counted from the items placed under this feature: an '
            'item counts once its batch is merged. None is in a batch now.</p></div></div></section>' % bar("dww"))
    what = ('<section class="card" style="margin-top:24px"><h2 style="font-size:18px">What it is for</h2><dl style='
            '"margin-top:12px"><dt>Serves</dt><dd><a href="#">See where the work stands</a>: when they open the shop '
            'between conversations with its agents, the product owner wants to see the batch being built with its items '
            'and the work coming up by epic and feature, so they can tell how far the product has come and what to '
            'decide next.</dd><dt>Made of</dt><dd>Following a batch <span class="chip">query</span><br>Showing an item '
            '<span class="chip">query</span></dd></dl></section>')
    items = ('<h3>Delivered</h3><ul class="l">%s</ul><h3>Not started</h3><ul class="l">%s%s</ul>' % (
        item_row("The work page shows the batch being built", "Batch 399, 4 days ago.", "done", label="Delivered"),
        item_row("A batch's items show their titles, not only ids", "Its lines are written; it is not ready yet.",
                 "shaped"),
        item_row("A batch shows what it has cost so far", "An idea, not shaped yet.", "idea")))
    body = head + what + '<section class="card" style="margin-top:24px"><h2 style="font-size:18px">Its items</h2>%s' \
        '</section>' % items
    page("feature", "See the current batch", body, crumb='<div class="crumb"><a href="work.html">Work</a> / '
         '<a href="#">See where the work stands</a> / Feature</div>')


work()
batch()
feature()
