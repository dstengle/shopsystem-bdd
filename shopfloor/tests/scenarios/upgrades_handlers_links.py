"""upgrades' upgrade that links each item to the quotes and the design-decisions its notes name (r88, r89, r94-r97,
i1863), each handler a `local` of work_queue_world's table taken before migration-tools' own, of those scenarios alone,
told by their requirement tag (`mine`). The files are written at the When, which runs a plugin of the scenario's release
whose one step is migrate_upgrade_links': the given block's items under an item's header, or, where the scenario has no
given block, one item whose note names two quotes (r88), or, of a second run (r94, r95), an item whose header names
already the one its note names, beside one of the same note not linked yet, which shows the step ran; with them the
quotes and the design-decision they name, and its index entry. The Thens read each item as the upgrade's one commit
left it."""
import sys
from pathlib import Path

import backlog_items
from plumbing import layout

from scenarios import migration_tools_handlers as M
from scenarios.migration_old import CONTEXT

local = M.local
LAYOUT = layout.default()
ITEM, OTHER = ((LAYOUT.backlog / ("i%d.md" % n)).as_posix() for n in (1, 2))
DECISION = "design-decision/a-note-is-kept"
HEAD = ("---\nid: item/%s/%%s\nkind: item\nstatus: idea\nprovenance: own\nvalue:\nurgency:\nsize:\ndepends_on: []\n%%s"
        "---\n\n") % CONTEXT
LINKED = {"r94": "quotes: [quote-1]\n", "r95": "decisions: [%s]\n" % DECISION}     # the header of ITEM alone
BY_QUOTE = "# Notes print\n\n## Notes\n\nThe person: quote-1.\n"
BY_DECISION = "# Notes print\n\n## Notes\n\nAs decision 0001 says.\n"
NOTES = {"r88": {ITEM: "# Notes print\n\n## Notes\n\nThe person: quote-1. Settled with quote-2.\n"},
         "r94": {ITEM: BY_QUOTE, OTHER: BY_QUOTE}, "r95": {ITEM: BY_DECISION, OTHER: BY_DECISION}}
IDS = {"r88", "r89", "r94", "r95", "r96", "r97"}
WANTED = {"r88": ("quote-1", "quote-2"), "r94": ("quote-1",), "r96": ("quote-1",)}     # else the one design-decision
KEEPS = ("keeps", "writes", "commits", "posts")     # how requested words a Then of a thing kept
BESIDE = {(LAYOUT.quotes / ("%d.md" % n)).as_posix(): "---\nid: quote/%s/quote-%d\nkind: quote\n---\n" % (CONTEXT, n)
          for n in (1, 2)}
BESIDE[(LAYOUT.decisions / "0001-a-note-is-kept.md").as_posix()] = (
    "---\nid: design-decision/%s/a-note-is-kept\nkind: design-decision\nstatus: accepted\n---\n\n# A note is kept\n"
    % CONTEXT)
BESIDE[(LAYOUT.decisions / "index.md").as_posix()] = "# Decisions\n\n- 0001 a-note-is-kept: A note is kept.\n"


def mine(step):
    """The requirement tag of a scenario of these, else None."""
    found = sys.modules["vocab"].vocab4.requested.scenario(step.request.node)
    if found is None or Path(found.feature.filename).stem != "upgrades":
        return None
    return next(iter(IDS & set(found.tags)), None)


@local("WhenRuns")
def runs(step):
    """The scenario's files written before migration-tools' own When runs the upgrade, once: a When is tried again
    under each command its request may be."""
    which = mine(step)
    if which and "bodies" not in step.context:
        # imported here: the audit loads this file over a base without the step
        from upgrades import migrate_upgrade_links
        step.context["step of the release"] = migrate_upgrade_links.NAME
        held = M.held(step)
        held.update(NOTES.get(which, {}))
        bodies = step.context["bodies"] = {rel: t for rel, t in held.items() if Path(rel).parent == LAYOUT.backlog}
        assert bodies, "the scenario has no item"
        for rel, text in bodies.items():
            held[rel] = HEAD % (Path(rel).stem, LINKED.get(which, "") if rel == ITEM else "") + text
        held.update(BESIDE)
    return False


def items(step):
    """{path: (the item as the upgrade left it, its text)}: the upgrade made one commit and left nothing uncommitted,
    and that commit has each item it linked and none linked before."""
    assert step.context["done"].returncode == 0, M.said(step)
    old = step.context["old"]
    assert len(old.git("log", "--oneline").stdout.splitlines()) == step.context["commits"] + 1
    assert old.git("status", "--porcelain").stdout == "", old.git("status", "--porcelain").stdout
    changed = set(old.git("show", "--name-only", "--format=", "HEAD").stdout.split())
    texts = {rel: M.read(step, rel) for rel in step.context["bodies"]}
    linked = {ITEM} if mine(step) in LINKED else set()
    assert changed & set(texts) == set(texts) - linked, changed
    assert all(texts[rel] == M.held(step)[rel] for rel in linked), texts
    return {rel: (backlog_items.parse(text, rel), text) for rel, text in texts.items()}


@local("ThenDoes")
def then(step):
    """Each item kept, and its header naming what its notes name, each once."""
    which = mine(step)
    if not which:
        return False
    if " refers to " in step.text:
        field = "quotes" if "quote" in step.text else "decisions"
        for rel, (item, text) in items(step).items():
            assert getattr(item, field) == WANTED.get(which, (DECISION,)), (rel, text)
    else:
        assert any(" %s the item " % word in step.text for word in KEEPS), (
            "upgrades_handlers_links takes no Then: %s" % step.text)
        items(step)
    return None


@local("ThenDoesNot")
def then_not(step):
    """The notes of each item as they were, byte for byte."""
    if not mine(step):
        return False
    assert " the shaping note " in step.text, "upgrades_handlers_links takes no Then: %s" % step.text
    for rel, (_, text) in items(step).items():
        assert text.split("\n---\n\n", 1)[1] == step.context["bodies"][rel], text
    return None
