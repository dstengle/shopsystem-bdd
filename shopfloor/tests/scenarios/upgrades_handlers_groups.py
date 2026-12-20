"""upgrades' upgrade that writes each requirement group as its requirement (r71-r77, i1542), each handler a `local` of
work_queue_world's table taken before migration-tools' own, of those scenarios alone, told by their requirement tag
(`mine`). The files are written at the When, which runs a plugin of the scenario's release whose one step is
"requirement groups" (an earlier step would scaffold a capability of today's form again): of r71 the given block's capability; of r72-r76 the capability `GROUPED`, its group the
scenario's (a job served, an operation joined, a given block), and the item `ITEM`, whose block of the capability holds
a group with a given block and graph lines of that group and of the capability's; of r77 `UNGROUPED`, as the upgrade
leaves `GROUPED`. The Thens read each file as the upgrade's one commit left it, whole, and the part a Then says. Of r80
(i1770, i1773) the capability `GROUPED` and the item `ITEM` under a plugin of 0.85.x whose one step is "requirement
groups" at its own release, 0.86.0 (i1774), in a repository of any release (an earlier step would rewrite
`GROUPED`): the step not run, the upgrade
records the release alone and leaves the capability `GROUPED`."""
import re
import sys
from pathlib import Path

from plumbing import layout

from scenarios import migration_tools_handlers as M
from scenarios.migration_old import CONTEXT

local = M.local
IDS = {"r%d" % n for n in range(71, 78)} | {"r80"}
LAYOUT = layout.default()
CAPABILITY = LAYOUT.capability("notes").as_posix()
BACKLOG = (LAYOUT.backlog / "i1.md").as_posix()
HEAD = """---
id: capability/%s/notes
kind: capability
title: Notes
narrator: the person
group: service
module: notes
language: codified-2
retired: []
unbuilt: []
---
# Notes
## Purpose
Notes kept.
## Behaviour
""" % CONTEXT
GROUPED = HEAD + """### [g1] A note added is kept
serves: keep-notes
graph: notes.add
- [r2] When the person adds a note, the notes service shall
  keep the note.
```given
the file `a.txt` holds:
  one line
```
"""
UNGROUPED = HEAD + """### [r2] A note added is kept
When the person adds a note, the notes service shall keep the note.
serves: keep-notes
graph: notes.add

```given
the file `a.txt` holds:
  one line
```
"""
GIVEN_BLOCK = HEAD + """### [r1] A note added is kept
When the person adds a note, the notes service shall keep the note.
"""
ITEM_HEAD = """---
id: item/%s/i1
kind: item
status: shaped
provenance: own
value: high-value
urgency: high-urgency
size: small
depends_on: []
---

# Notes are archived

## Requirements

### notes

""" % CONTEXT
ITEM = ITEM_HEAD + """graph: [g1 notes.list, g7 notes.archive]

#### [g7] A note archived is kept
- [r9] When the person archives a note, the notes service shall keep the note.

```given
the file `b.txt` holds:
  another line
```

## Notes

The group g7 is new.
"""
ITEM_NEW = ITEM_HEAD + """graph: [r2 notes.list, r9 notes.archive]

#### [r9] A note archived is kept
When the person archives a note, the notes service shall keep the note.

```given
the file `b.txt` holds:
  another line
```

## Notes

The group g7 is new.
"""


def mine(step):
    """The requirement tag of a scenario of these, else None."""
    found = sys.modules["vocab"].vocab4.requested.scenario(step.request.node)
    if found is None or Path(found.feature.filename).stem != "upgrades":
        return None
    return next(iter(IDS & set(found.tags)), None)


@local("WhenRuns")
def runs(step):
    """The scenario's files written before migration-tools' own When runs the upgrade."""
    which = mine(step)
    if which:
        # imported here: the audit loads this file over a base without the step
        from upgrades import migrate_upgrade_groups
        step.context["step of the release"] = migrate_upgrade_groups.NAME
        if which == "r80":   # the step alone, at its own release: none a 0.85.x plugin runs, whatever the repository's
            step.context["step at its own release"] = True
            M.held(step).update({CAPABILITY: GROUPED, BACKLOG: ITEM})
        elif which == "r77":
            M.held(step)[CAPABILITY] = UNGROUPED
        elif which != "r71":
            M.held(step).update({CAPABILITY: GROUPED, BACKLOG: ITEM})
    return False


def committed(step):
    """The paths of the upgrade's one commit, which left nothing uncommitted."""
    assert step.context["done"].returncode == 0, M.said(step)
    old = step.context["old"]
    assert len(old.git("log", "--oneline").stdout.splitlines()) == step.context["commits"] + 1
    assert old.git("status", "--porcelain").stdout == "", old.git("status", "--porcelain").stdout
    return old.git("show", "--name-only", "--format=", "HEAD").stdout.split()


def whole(step, rel):
    """The file the upgrade changed, in its commit and as it is to be, whole."""
    text, files = M.read(step, rel), committed(step)
    wanted = ITEM_NEW if rel == BACKLOG else GIVEN_BLOCK if mine(step) == "r71" else UNGROUPED
    assert rel in files and text == wanted, (files, text)
    return text


def part(text, level, ident):
    """The lines of the requirement `ident` under its own heading: its title, then what stands under it."""
    found = re.search(r"(?ms)^%s \[%s\] (.*?)(?=^#|\Z)" % (level, ident), text)
    assert found, (ident, text)
    return found.group(1).split("\n")


BLOCK = {CAPABILITY: ["```given", "the file `a.txt` holds:", "  one line", "```"],
         BACKLOG: ["```given", "the file `b.txt` holds:", "  another line", "```"]}


def holds(lines, some):
    return any(lines[n:n + len(some)] == some for n in range(len(lines)))


@local("ThenDoes")
def then(step):
    """What the upgrade changed and kept, and what the requirement and the item hold."""
    which = mine(step)
    if not which:
        return False
    said = re.sub(r"\b[a-z]\d+\b", "_", step.text)
    ident = "r1" if which == "r71" else "r2"
    if said.endswith(("the capability _", "keeps the requirement _", "writes the requirement _",
                      "commits the requirement _", "posts the requirement _")):
        part(whole(step, CAPABILITY), "###", ident)
    elif said == "the requirement _ has the requirement title _":
        assert part(whole(step, CAPABILITY), "###", ident)[0] == "A note added is kept"
    elif said == "the requirement _ serves the job _":
        assert "serves: keep-notes" in part(whole(step, CAPABILITY), "###", ident)
    elif said == "the requirement _ joins the operation _":
        assert "graph: notes.add" in part(whole(step, CAPABILITY), "###", ident)
    elif said == "the requirement _ has the given block _" and which == "r73":
        assert holds(part(whole(step, CAPABILITY), "###", ident), BLOCK[CAPABILITY])
    elif said in ("the requirement _ has the given block _", "the item _ holds the given block _"):
        assert holds(part(whole(step, BACKLOG), "####", "r9"), BLOCK[BACKLOG])
    elif said in ("the graph line _ is for the requirement _", "the item _ holds the graph line _"):
        assert "graph: [r2 notes.list, r9 notes.archive]" in whole(step, BACKLOG).split("\n")
    elif said.endswith(" the item _"):
        whole(step, BACKLOG)
    else:
        raise AssertionError("upgrades_handlers_groups takes no Then: %s" % step.text)
    return None


@local("ThenDoesNot")
def then_not(step):
    """No requirement group kept in the capability; the capability no group has a requirement of, byte for byte."""
    which = mine(step)
    if not which:
        return False
    if which == "r71":
        assert "requirement group" in step.text and "[g" not in whole(step, CAPABILITY), step.text
    else:
        kept = GROUPED if which == "r80" else UNGROUPED
        assert "the capability" in step.text, step.text
        assert CAPABILITY not in committed(step) and M.read(step, CAPABILITY) == kept, M.read(step, CAPABILITY)
    return None
