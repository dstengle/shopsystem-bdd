"""A small shop that holds one artifact of each kind the pages service opens, for the tests of `shop work open`
(features/pages.feature's world and tests/scripts/test_spec_pages.py): `write(root)` writes it, `HELD` says what each
page is to give, and `MENTIONS` and `NOTHING` are the artifact mentions the item `i2` holds that identify an artifact
of the shop and that identify none; `NAMED_BY` says which other artifacts name each one or hold it; `PROGRESS` and
`JOBS` what the page of the capability `kitchen` is to say of its requirements and its jobs (i1556). `history(root)`
makes, in the git repository `root` is in, the commits that change its Python files (i1538): `PASSAGES` says which items
each passage of one is to be marked with, and `CHANGED` which Python files the commits of an item changed; before
them, `kitchen#r1` taken out of the file of its capability, which retires it. `BROUGHT`, `REPLACED`, `SCENARIO` and
`module` say what the page of a requirement is to give besides its own line (i1557), `SEARCHES` what a search phrase
matches and `UNMATCHED` the phrases that match nothing (i1558)."""
import subprocess
from collections import namedtuple

from plumbing import layout

CONTEXT = "ex.com/prod/ctx"
Held = namedtuple("Held", "name kind title status words artifact")   # words: some of its text; artifact: the one name
LINE = "When the person opens a drawer, the kitchen service shall return the spoon."
NAMED = "When the person names a drawer, the kitchen service shall keep the name."
SLAMMED = "When the person slams a drawer, the kitchen service shall complain <loudly>."

HELD = [
    Held("i1", "item", "The drawer opens <quietly>", "delivered", "It squeaked on Tuesday.", "i1"),
    Held("b3", "item", "An item of the earlier id form", "idea", "Noted early.", "b3"),
    Held("batch-4", "batch", "batch-4", "merged", "One task for the drawer.", "batch-4"),
    Held("batch-4/review-1", "review", "batch-4/review-1", None, "The drawer is built.", "batch-4/review-1"),
    Held("review 1 of batch-4", "review", "batch-4/review-1", None, "The drawer is built.", "batch-4/review-1"),
    Held("quote-5", "quote", "the drawer should open quietly", None, "So what is wrong with it?", "quote-5"),
    Held("epic-6", "epic", "A kitchen that works", "started", "Every drawer opens.", "epic-6"),
    Held("directive-7", "directive", "say drawer and never cupboard", "live", "say drawer", "directive-7"),
    Held("handoff-8", "handoff", "handoff-8", "open", "The drawer is next.", "handoff-8"),
    Held("design-decision/drawers-are-oiled", "design-decision", "0009. Drawers are oiled", "accepted",
         "Oil, never grease.", "design-decision/drawers-are-oiled"),
    Held("decision 0009", "design-decision", "0009. Drawers are oiled", "accepted", "Oil, never grease.",
         "design-decision/drawers-are-oiled"),
    Held("kitchen", "capability", "Kitchen", None, "What the kitchen does.", "kitchen"),
    Held("kitchen#r2", "requirement", "A drawer opened gives its spoon", None, LINE, "kitchen#r2"),
    Held("kitchen r2", "requirement", "A drawer opened gives its spoon", None, LINE, "kitchen#r2"),
    Held("kitchen#r1", "requirement", "A drawer has a name", None, NAMED, "kitchen#r1"),        # retired, its words git's
    Held("kitchen#r5", "requirement", "A drawer is slammed", None, SLAMMED, "kitchen#r5"),      # retired, i1 wrote it
    Held("kitchen#r9", "capability", "Kitchen", None, "What the kitchen does.", "kitchen"),     # retired, its words lost
    Held("utensils/spoon.py", "Python file", "utensils/spoon.py", None, "STIRRED = True", "utensils/spoon.py"),
    Held("utensils/whisk", "Python file", "utensils/whisk", None, "print('whisked')", "utensils/whisk"),
]
# {a Python file: [(the first line, the last line, the items)] of its passages}; the commits of line 7 cite an item the
# shop does not hold, those of line 3 and line 4 the same one
PASSAGES = {"utensils/spoon.py": [(1, 2, []), (3, 4, ["i1"]), (5, 5, []), (6, 6, ["i1", "b3"]), (7, 7, []),
                                  (8, 8, ["b3"])],
            "utensils/whisk": [(1, 2, [])]}
# {an item: the Python files its commits changed}, b3's ladle moved since by a commit of no item, its sieve deleted
CHANGED = {"i1": ["utensils/spoon.py"], "b3": ["drawer/ladle.py", "utensils/spoon.py"], "i2": []}

# what the item i2 mentions: {the mention: the artifact it identifies}
MENTIONS = {"i1": "i1", "b3": "b3", "batch-4": "batch-4", "review 1 of batch-4": "batch-4/review-1",
            "batch-4 review 1": "batch-4/review-1", "quote-5": "quote-5", "epic-6": "epic-6",
            "directive-7": "directive-7", "handoff-8": "handoff-8", "decision 0009": "design-decision/drawers-are-oiled",
            "design-decision/drawers-are-oiled": "design-decision/drawers-are-oiled", "kitchen#r2": "kitchen#r2",
            "kitchen r2": "kitchen#r2", "kitchen#r1": "kitchen#r1",
            "item/%s/i1" % CONTEXT: "i1", "utensils/spoon.py": "utensils/spoon.py", "utensils/whisk": "utensils/whisk"}
NOTHING = ["utensils/sieve.py", "spoon.py", "utensils/spoon.txt", "/etc/utensils/spoon.py",
"i99", "batch-99", "review 9 of batch-4x", "quote-99", "epic-99", "directive-99", "handoff-99",
           "decision 0099", "design-decision/no-such-thing", "kitchen#r99", "pantry#r1", "item/else.com/prod/ctx/i1"]
# {an artifact: each other one that names it}; i1 writes its own line of kitchen#r2 under `### kitchen` as `- [r2]`
NAMED_BY = {"i1": ["i2", "epic-6", "batch-4"], "b3": ["i2", "epic-6"], "i2": [], "batch-4": ["i2", "batch-4/review-1"],
            "batch-4/review-1": ["i2"], "quote-5": ["i1", "i2", "epic-6", "directive-7"], "epic-6": ["i2"],
            "directive-7": ["i2"], "handoff-8": ["i2"], "design-decision/drawers-are-oiled": ["i2"],
            "kitchen": ["i1", "i2"],"kitchen#r2": ["i1", "i2"], "kitchen#r3": [],
            "kitchen#r1": ["i2"], "kitchen#r5": ["i1"],
            "utensils/spoon.py": ["i2"], "utensils/whisk": ["i2"]}

# the live requirements of the capability kitchen, each with its progress, and {a job it serves: its job statement}
PROGRESS = {"kitchen#r2": "built", "kitchen#r3": "unbuilt", "kitchen#r4": "built"}
JOBS = {"stir-soup": "When the soup is hot, the cook wants a spoon at hand, so they can stir <it> in time."}
# {a requirement the item writes: (the item, the merged batch that delivered it)}, {a requirement: the one it replaced},
# the ones the capability retires whose words are known, and the steps of the scenario of kitchen#r2 alone
BROUGHT = {"kitchen#r2": ("i1", "batch-4"), "kitchen#r5": ("i1", "batch-4")}
REPLACED = {"kitchen#r2": "kitchen#r1"}
RETIRED = ("kitchen#r1", "kitchen#r5")
SCENARIO = ["Given a drawer d1 that says <open>", "When the person opens the drawer d1", "Then the spoon is returned"]

# {a search phrase: the artifacts it matches (i1558, i1571)}: the one it names or titles first, then by kind, what the
# shop does now before its history and its Python files last, a word of four letters or more found in its other forms;
# and the phrases that match none, a part of a word among them
SEARCHES = {"i1": ["i1", "i2", "epic-6", "batch-4"], "oiled DRAWERS": ["i2", "design-decision/drawers-are-oiled"],
            "kitchen#r2": ["kitchen#r2", "i2"], "review 1 of batch-4": ["batch-4/review-1", "i2"],
            "<loudly>, slams": ["kitchen#r5", "i1"], "Tuesday opens": ["i1"], "WHISKED": ["i2", "utensils/whisk"]}
UNMATCHED = ["cup","draw", "drawer zebra", "i99999", "<b>\"nothing\"</b>"]


def known(artifact):
    """What HELD says of the artifact, or of the item i2, which it leaves out."""
    return next((held for held in HELD if held.artifact == artifact),
                Held("i2", "item", "An item that mentions the others", "idea", "", "i2"))


def _file(path, kind, name, fields, body):
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text("---\nid: %s/%s/%s\nkind: %s\n%s---\n\n%s" % (
        kind, CONTEXT, name, kind, "".join("%s: %s\n" % f for f in fields), body))


def write(root):
    """The shop written in the context folder `root`."""
    lay = layout.default(root)
    _file(lay.index, "bounded-context", "", (), "# Kitchen\n")
    lay.index.write_text(lay.index.read_text().replace(CONTEXT + "/\n", CONTEXT + "\n"))
    item = (("provenance", "own"), ("value", ""), ("urgency", ""), ("size", ""), ("depends_on", "[]"))
    _file(lay.backlog / "i1.md", "item", "i1", (("status", "delivered"), *item),
          "# The drawer opens <quietly>\n\n## Notes\n\nIt squeaked on Tuesday. The person said so in quote-5.\n\n"
          "## Requirements\n\n### kitchen\n\nretired: [r1]\nretires: [r2 r1]\n\n"
          "#### [g2] A drawer opened gives its spoon\n- [r2] %s\n\n#### [g5] A drawer is slammed\n- [r5] %s\n" % (
              LINE, SLAMMED))
    _file(lay.backlog / "b3.md", "item", "b3", (("status", "idea"), *item),
          "# An item of the earlier id form\n\n## Notes\n\nNoted early.\n")
    _file(lay.backlog / "i2.md", "item", "i2", (("status", "idea"), *item, ("source", "[quote-5]"),
                                              ("capability", "kitchen")),
          "# An item that mentions the others\n\n## Notes\n\n%s\n\n## Question\n\n%s\n" % (
              "\n".join("- See %s." % m for m in MENTIONS), "\n".join("- Nor %s." % m for m in NOTHING)))
    _file(lay.batches / "4" / "plan.md", "batch", "batch-4",
          (("status", "merged"), ("base", "main"), ("forked_from", "0a" * 20), ("branch", "batch-4"),
           ("pull_request", "")),
          "# batch-4\n\n## Tasks\n\n| task | item | status | branch |\n|---|---|---|---|\n"
          "| t1 | i1 | done | batch-4-i1 |\n\n## Plan\n\nOne task for the drawer.\n")
    _file(lay.batches / "4" / "review-1.md", "review", "batch-4/review-1",
          (("batch", "batch-4"), ("result", "clean")), "# batch-4 review 1\n\n## Verdict\n\nThe drawer is built.\n")
    _file(lay.quotes / "5.md", "quote", "quote-5", (("session", "s1"), ("message", "m1"), ("date", "2026-12-12")),
          "# quote-5\n\n> the drawer should\n> open quietly\n\n## Messages\n\n### the session, then, m0\n\n"
          "```text\nSo what is wrong with it? <script>alert(1)</script>\n```\n")
    _file(lay.epics / "6.md", "epic", "epic-6", (("status", "started"), ("quotes", "[quote-5]"), ("items", "[i1, b3]")),
          "# A kitchen that works\n\n## Goal\n\nEvery drawer opens.\n")
    _file(lay.directives / "7.md", "directive", "directive-7",
          (("status", "live"), ("date", "2026-12-12"), ("quote", "quote-5")),
          "# directive-7\n\n> say drawer and never cupboard\n")
    _file(lay.handoffs / "8.md", "handoff", "handoff-8", (("status", "open"), ("date", "2026-12-12")),
          "# handoff-8\n\n## Summary\n\nThe drawer is next.\n")
    _file(lay.decisions / "0009-drawers-are-oiled.md", "design-decision", "drawers-are-oiled",
          (("summary", '"Drawers are oiled."'), ("status", "accepted"), ("tier", "judgement")),
          "# 0009. Drawers are oiled\n\n## Decision\n\nOil, never grease.\n")
    _file(lay.capability("kitchen"), "capability", "kitchen",
          (("title", "Kitchen"), ("language", "codified-2"), ("retired", "[g1, r1, g5, r5, g9, r9]"),
           ("unbuilt", "[r3]")),
          "# Kitchen\n\n## Purpose\nWhat the kitchen does.\n\n## Behaviour\n### [r2] A drawer opened gives its spoon\n"
          "%s\nserves: stir-soup\n\n### [r3] A drawer is closed\nWhen the person closes a drawer, the "
          "kitchen service shall keep the drawer.\n\n### [r4] A drawer is locked\nWhen the person locks a drawer, the "
          "kitchen service shall keep the key.\n" % LINE)
    lay.product.parent.mkdir(parents=True, exist_ok=True)
    lay.product.write_text('id = "ex.com/prod"\npurpose = "A meal."\nactors = ["the cook"]\n\n[jobs."stir-soup"]\n'
                           'actors = ["the cook"]\nstatement = "%s"\nneeds = []\n' % JOBS["stir-soup"])
    lay.feature("kitchen").parent.mkdir(parents=True, exist_ok=True)
    lay.feature("kitchen").write_text("Feature: Kitchen\n" + "".join(
        "\n  %s\n  Scenario: %s\n%s" % (tags, title, "".join("    %s\n" % step for step in steps))
        for tags, title, steps in (("@r3 @r3", "A drawer is closed", ["Given a shut drawer"]),
                                   ("@r2 @r2", "A drawer opened gives its spoon", SCENARIO),
                                   ("@r4 @r22", "Another", ["Given a key"]))))
    path = lay.scenario_test("kitchen")
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text('from pytest_bdd import scenarios\n\nscenarios("kitchen.feature")\n')
    code(root, "utensils/spoon.py", *SPOON)
    code(root, "utensils/spoon.txt", "no Python")
    code(root, "utensils/whisk", "#!/usr/bin/env python3", "print('whisked')")


SPOON = ["# quote-5 is said here, and is no mention", "STIRRED = True", "a = '<b>'", "b = 2", "c = 3"]
LADLE = ["LADLE = %d" % n for n in range(9)]


def module(root):
    """The artifact name of the test module that binds the scenarios of kitchen."""
    lay = layout.default(root)
    return lay.relative(lay.scenario_test("kitchen"))


def code(root, name, *lines):
    path = root / name
    path.parent.mkdir(exist_ok=True)
    path.write_text("".join(line + "\n" for line in lines))


def commit(root, *items):
    """Everything in `root` committed, citing `items`."""
    cites = [word for item in items for word in ("--trailer", "Item: " + item)]
    for words in (["add", "-A"], ["commit", "-q", "-m", "a change"] + cites):
        subprocess.run(["git", "-c", "user.name=someone", "-c", "user.email=someone@example.com",
                        "-c", "commit.gpgsign=false", *words], cwd=root, check=True, capture_output=True)


def history(root):
    """The commits after the one that holds the shop: what they leave is PASSAGES and CHANGED."""
    kitchen = layout.default(root).capability("kitchen")
    text = kitchen.read_text()
    for held in (text.replace("[g1, r1, g5", "[g5") + "\n### [g1] A drawer has a name\n- [r1] %s\n" % NAMED, text):
        kitchen.write_text(held)
        commit(root)
    said = list(SPOON)
    for at, line, items in ((2, "a = '<i>'", ["i1"]), (3, "b = 20", ["i1"]), (5, "d = 4", ["i1", "b3"]),
                            (6, "e = 5", ["i99"]), (7, "f = 6", ["b3"])):
        said[at:at + 1] = [line]
        code(root, "utensils/spoon.py", *said)
        if items == ["b3"]:
            code(root, "utensils/ladle.py", *LADLE)
            code(root, "utensils/sieve.py", "SIEVE = 1")
        commit(root, *items)
    (root / "utensils/ladle.py").unlink()
    (root / "utensils/sieve.py").unlink()
    code(root, "drawer/ladle.py", *LADLE, "MOVED = 1")
    commit(root)
