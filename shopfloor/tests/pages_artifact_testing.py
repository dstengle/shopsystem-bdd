"""The shop of pages_testing with an item `i20` connected to one thing by each way an item can be, and a chain of what it
came from through an item, a review finding and another item to a quote (i1859, `write`, `commit`ted in a repository of
its own). `FIELDS` and `CHAIN` are what the data of `i20` is to give of its fields and its origins, `CONNECTED` what the
data of each artifact is to give as its connections, `{a name: {a connection kind: the things}}`, and `THINGS` the kind,
the title and the status of each thing; `PAGES` the names of each kind whose page is the front end's (i1846). For pages_handlers_artifact, `tests/scripts/test_spec_page_connections.py` and
`tests/web/test_item_page_app.py`. `read(root, name)` is what the pages' server answers for the data of `name`."""
import json
import subprocess
from urllib.parse import quote

import batch_findings
import pages_data_testing as T
import pages_testing as P
from plumbing import layout

ITEM = "i20"
URL = "https://github.com/ex/ctx/issues/7"
OILED = "design-decision/drawers-are-oiled"
SPOON, LADLE = "utensils/spoon.py", "drawer/ladle.py"
FINDING = "batch-9/f1"
NOTES = ["Ask quotes 5 and 11 of it 🥄, then <b>oil</b> it.", "", "- one: decision 0009", "- two `i1`", "",
         "| a | b |", "|---|---|", "| 1 | **bold** |"]
# {an item: (its status, its fields, its title, what its text says after)}
ITEMS = {
    "i20": ("in-batch", (("value", "high-value"), ("urgency", ""), ("size", "small"), ("depends_on", "[i1]"),
                         ("origin", "i21"), ("derives_from", "b3"), ("request", "q3"), ("quotes", "[quote-5]"),
                         ("decisions", "[%s]" % OILED), ("reports", "[%s]" % URL), ("capability", "kitchen")),
            "The <drawer> is oiled", "## Notes\n\n%s\n\n## Requirements\n\n### kitchen\n\n#### [r4] A drawer is locked\n"
            "When the person locks a drawer, the kitchen service shall keep the key.\n" % "\n".join(NOTES)),
    "i21": ("delivered", (("origin", FINDING),), "Oil what squeaks", ""),
    "i22": ("delivered", (("origin", "quote-11"),), "Hear what squeaks", ""),
    "i23": ("idea", (("depends_on", "[i20]"), ("origin", "batch-4")), "Close it too", ""),
    "i24": ("withdrawn", (), "Oil the drawer", '## Withdrawn\n\nMerged into i20 "The <drawer> is oiled"\n'),
    "i25": ("idea", (("derives_from", "i20"),), "Oil the hinge", ""),
    "i26": ("idea", (("origin", "i20"),), "Oil the lock", ""),
    "i27": ("idea", (), "Look at i20 again", ""),
}
FIELDS = {"id": ["item/%s/i20" % P.CONTEXT], "provenance": ["self"], "value": ["high-value"], "urgency": [], "size": ["small"],
          "depends_on": ["i1"], "origin": ["i21"], "derives_from": ["b3"], "request": ["q3"], "quotes": ["quote-5"],
          "decisions": [OILED], "reports": [URL], "capability": ["kitchen"]}
CHAIN = ["i21", FINDING, "i22", "quote-11"]

THINGS = {      # {a thing: (its kind, its title, its status)}
    **{name: ("item", title, status) for name, (status, _, title, _) in ITEMS.items()},
    **{held.artifact: (held.kind, held.title, held.status) for held in P.HELD if held.name == held.artifact},
    "kitchen#r3": ("requirement", "A drawer is closed", None), "kitchen#r4": ("requirement", "A drawer is locked", None),
    "i2": ("item", "An item that mentions the others", "idea"), "quote-11": ("quote", "it squeaks", None),
    "batch-9": ("batch", "batch-9", "building"), "batch-9/review-1": ("review", "batch-9/review-1", None),
    "epic-10": ("epic", "Quiet drawers", "started"), "q3": ("request", "Oil for us", "accepted"),
    URL: ("report", URL, None), FINDING: ("review finding", "It squeaks still", None),
    LADLE: ("Python file", LADLE, None)}
NO_PAGE = ("q3", URL, FINDING)
RECORD, MEASURED = "2026-12-14-a-record", "2026-12-14-batch-4"
PAGES = {kind: [held.name for held in P.HELD if held.kind == kind]
         for kind in ("item", "batch", "review", "epic", "quote", "directive", "handoff", "design-decision")}
PAGES["record"] = [RECORD, "record/%s/%s" % (P.CONTEXT, RECORD), MEASURED]

CONNECTED = {
    ITEM: {"waits for": ["i1"], "derives from": ["b3"], "requests": ["q3"], "quotes": ["quote-5"],
           "design-decisions": [OILED], "reports": [URL], "capabilities": ["kitchen"], "requirements": ["kitchen#r4"],
           "waited for by": ["i23"], "merged into it": ["i24"], "derived from it": ["i25"], "items": ["i26"],
           "named by": ["i27"], "epics": ["epic-10"], "batches": ["batch-9"]},
    "i23": {"waits for": [ITEM]}, "i24": {"merged into": [ITEM]}, "i25": {"derives from": [ITEM]},
    "i1": {"requirements": ["kitchen#r2", "kitchen#r5"], "Python files": [SPOON], "waited for by": [ITEM],
           "named by": ["i2"], "epics": ["epic-6"], "batches": ["batch-4"]},
    "quote-5": {"items": ["i2", ITEM], "named by": ["i1"], "epics": ["epic-6"], "directives": ["directive-7"]},
    "quote-11": {"items": ["i22"], "named by": [ITEM]},
    OILED: {"items": [ITEM], "named by": ["i2"]},
    "epic-10": {"items": [ITEM]},
    "epic-6": {"quotes": ["quote-5"], "items": ["i1", "b3"], "named by": ["i2"]},
    "batch-9": {"items": [ITEM], "reviews": ["batch-9/review-1"], "named by": ["i21"]},
    "batch-9/review-1": {"batches": ["batch-9"]}, "i22": {"named by": ["batch-9/review-1"]},
    "directive-7": {"quotes": ["quote-5"], "named by": ["i2"]},
    "kitchen#r4": {"capabilities": ["kitchen"], "items": [ITEM]},
    SPOON: {"items": ["b3", "i1"], "named by": ["i2"]},
}


def _quote(root, number, said):
    P._file(layout.default(root).quotes / ("%d.md" % number), "quote", "quote-%d" % number, (("date", "2026-12-13"),),
            "# quote-%d\n\n> %s\n" % (number, said))


def write(root):
    """The shop written in the context folder `root` and committed, its Python files changed by the items P says."""
    P.write(root)
    subprocess.run(["git", "init", "-q", "-b", "main"], cwd=root, check=True)
    P.commit(root)
    P.history(root)
    lay = layout.default(root)
    for name, (status, fields, title, body) in ITEMS.items():
        kept = () if "origin" in dict(fields) else (("provenance", "own"),)     # as an item's file keeps it (i1880)
        P._file(lay.backlog / (name + ".md"), "item", name, (("status", status), *kept, *fields),
                "# %s\n%s" % (title, "\n" + body if body else ""))
    _quote(root, 11, "it squeaks")
    P._file(lay.epics / "10.md", "epic", "epic-10", (("status", "started"), ("items", "[i20]")), "# Quiet drawers\n")
    P._file(lay.requests / "q3.md", "request", "q3", (("status", "accepted"),), "# Oil for us\n")
    P._file(lay.batches / "9" / "plan.md", "batch", "batch-9", (("status", "building"), ("pull_request", "")),
            "# batch-9\n\n## Tasks\n\n| task | item | status | branch |\n|---|---|---|---|\n| t1 | i20 | building | b |\n")
    P._file(lay.records / (RECORD + ".md"), "record", RECORD, (("date", RECORD[:10]),), "# Spoons\n\nWeighed.\n")
    P._file(lay.records / "measurements" / (MEASURED + ".md"), "measurement", MEASURED, (("date", MEASURED[:10]),),
            "# Measurement of batch-4\n\nBuilt in an hour.\n")
    finding = batch_findings.Finding("f1", "Minor", "observation", "It squeaks still", "i22", None, "Oil it.")
    (lay.batches / "9" / "review-1.md").write_text(batch_findings.render(batch_findings.Review(
        1, "batch-9", "review/%s/batch-9/review-1" % P.CONTEXT, "none", "a" * 40, "a..b", "clean", "Good.", [finding])))
    P.commit(root)


def address(name):
    import spec_page_artifact_data  # imported when run, so an audit by an earlier plugin loads this file
    return "%s?name=%s" % (spec_page_artifact_data.ADDRESS, quote(name, safe=""))


def read(root, name):
    """(the status, the JSON object) of the answer for the data of the artifact `name`."""
    status, kind, text = T.asked(root, address(name))
    assert kind == "application/json", (kind, text[:200])
    return status, json.loads(text)


def connected(data):
    """{a connection kind: the names} of a data object's connections, in its order."""
    out = {}
    for each in data["connections"]:
        out.setdefault(each["connection"], []).append(each["name"])
    return out
