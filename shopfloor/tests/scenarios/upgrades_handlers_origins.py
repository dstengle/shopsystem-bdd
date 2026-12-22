"""upgrades' upgrade that gives each item its origin (r98-r103, i1880), each handler a `local` of work_queue_world's
table taken before migration-tools' own, of those scenarios alone, told by their requirement tag (`mine`). The files are
written at the When from what the Givens say, which runs a plugin of the scenario's release whose one step is
migrate_upgrade_origins': the source item, and the item i1 with the thing it derives from, its origin, the context
request it was taken in from, and an opening note that names each thing a Given says it mentions; a second note names
another quote, which gives no origin. The Thens read each item as the upgrade's one commit left it."""
import re
import sys
from pathlib import Path

import backlog_items
import batch_findings
import batch_plan
from plumbing import layout

from scenarios import migration_tools_handlers as M
from scenarios.migration_old import CONTEXT

local = M.local
LAYOUT = layout.default()
IDS = {"r%d" % n for n in range(98, 104)}
ITEM, SOURCE = ((LAYOUT.backlog / ("i%d.md" % n)).as_posix() for n in (1, 81))
HEAD = "---\nid: item/%s/%%s\nkind: item\nstatus: idea\nprovenance: own\nvalue:\nurgency:\nsize:\ndepends_on: []\n" % CONTEXT
LATER = "Settled with quote-7."
HAD = "quote-8"      # the origin of an item that has one
KEEPS = ("keeps", "writes", "commits", "posts")     # how requested words a Then of a thing kept
NAMES = {"source item": "i8%s", "context request": "q%s", "quote": "quote-%s", "review finding": "batch-9/f%s",
         "batch": "batch-%s"}
THING = re.compile(r"\bthe (%s) [a-z]+(\d+)\b" % "|".join(NAMES))


def mine(step):
    """The requirement tag of a scenario of these, else None."""
    found = sys.modules["vocab"].vocab4.requested.scenario(step.request.node)
    if found is None or Path(found.feature.filename).stem != "upgrades":
        return None
    return next(iter(IDS & set(found.tags)), None)


def named(text):
    """The id of the thing a step names last, or None."""
    found = THING.findall(text)
    return NAMES[found[-1][0]] % found[-1][1] if found else None


def beside():
    """The quotes, the batches and the review the notes name."""
    finding = batch_findings.Finding("f1", "Minor", "observation", "A fault", None, None, "What is wrong.")
    review = batch_findings.Review(1, "batch-9", "review/%s/batch-9/review-1" % CONTEXT, "none", "a" * 40, "a..b", "clean",
                                   "Good.", [finding])
    out = {(LAYOUT.quotes / ("%d.md" % n)).as_posix(): "---\nid: quote/%s/quote-%d\nkind: quote\n---\n" % (CONTEXT, n)
           for n in (1, 2, 7, 8)}
    for name in ("batch-1", "batch-9"):
        out[(LAYOUT.batches / name[6:] / "plan.md").as_posix()] = batch_plan.render(batch_plan.Batch(
            name, "batch/%s/%s" % (CONTEXT, name), "merged", "main", "a" * 40, name, None,
            [batch_plan.Task("t1", "i99", "done", name + "-i99")]))
    out[(LAYOUT.batches / "9" / "review-1.md").as_posix()] = batch_findings.render(review)
    return out


@local("WhenRuns")
def runs(step):
    """The scenario's files written before migration-tools' own When runs the upgrade, once: a When is tried again
    under each command its request may be."""
    if mine(step) and "item text" not in step.context:
        # imported here: the audit loads this file over a base without the step
        from upgrades import migrate_upgrade_origins
        step.context["step of the release"] = migrate_upgrade_origins.NAME
        said = [s.name for s in sys.modules["vocab"].vocab4.requested.scenario(step.request.node).steps if s.type == "given"]
        header = "".join("%s: %s\n" % (key, value) for key, value in (
            ("origin", next((HAD for text in said if re.search(r" has the origin o\d", text)), None)),
            ("derives_from", next((named(text) for text in said if " derives from the " in text), None)),
            ("request", next((named(text) for text in said if " refers to the context request " in text), None))) if value)
        note = "Met by %s." % " and ".join([named(t) for t in said if " mentions the " in t] or ["the person"])
        held = M.held(step)
        held.update(beside())
        held[SOURCE] = HEAD % "i81" + "---\n\n# The source\n"
        held[ITEM] = step.context["item text"] = "%s%s---\n\n# Notes print\n\n## Notes\n\n%s\n%s\n" % (
            HEAD % "i1", header, note, LATER)
    return False


def item(step):
    """The item as the upgrade left it: one commit, nothing uncommitted, all but its header as it was, and its header
    with neither a provenance, which its origin says, nor what it derives from."""
    assert step.context["done"].returncode == 0, M.said(step)
    old = step.context["old"]
    assert len(old.git("log", "--oneline").stdout.splitlines()) == step.context["commits"] + 1
    assert old.git("status", "--porcelain").stdout == "", old.git("status", "--porcelain").stdout
    text = M.read(step, ITEM)
    head, body = text.split("\n---\n\n", 1)
    assert body == step.context["item text"].split("\n---\n\n", 1)[1], text
    assert "provenance:" not in head and "derives_from:" not in head, head
    return backlog_items.parse(text, ITEM)


@local("ThenDoes")
def then(step):
    """The origin names the thing, the item has the one origin, and the item is kept."""
    if not mine(step):
        return False
    if " names the " in step.text:
        assert item(step).origin == named(step.text), (step.text, item(step).origin)
        step.context["wanted origin"] = named(step.text)
    elif " has the origin " in step.text:
        assert item(step).origin == step.context["wanted origin"], (step.text, item(step).origin)
    else:
        assert any(" %s the item " % word in step.text for word in KEEPS), (
            "upgrades_handlers_origins takes no Then: %s" % step.text)
        item(step)
    return None


@local("ThenDoesNot")
def then_not(step):
    """The origin the item had is its origin still."""
    if not mine(step):
        return False
    if " the origin " not in step.text:
        return derives_not(step)
    assert item(step).origin == HAD, (step.text, item(step).origin)
    step.context["wanted origin"] = HAD
    return None


@M.handler("ThenDoesNot", "derive")     # the key `features vocab --check` reads
def derives_not(step):
    """The item derives from nothing any more."""
    assert mine(step) and " derive from the source item " in step.text, (
        "upgrades_handlers_origins takes no Then: %s" % step.text)
    item(step)
