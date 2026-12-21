"""upgrades' requirement groups upgrade of the test modules (r82, r83, r85, r86, i1771), each handler a `local` taken
before upgrades_handlers_groups' and migration-tools' own, of those scenarios alone, told by their requirement tag
(`mine`). The files are written at the When, which runs a plugin of the scenario's release whose one step is
"requirement groups": of r82 the capability `GROUPED` (its group g1, its requirement r2) and the handler module of its
feature, `notes_handlers.py`, which holds g1 as a key and as a tag; of r83 a module that names no feature and holds g1;
of r85 the same module, its capability `EMPTY` left in groups by its group g3 of no requirement; of r86 the same
module, its capability `SEVERAL`, whose group g1 has the requirements r2 and r3. The Thens read each module as the
upgrade left it, whole, and what the upgrade printed."""
import re
import sys
from pathlib import Path

from scenarios import migration_tools_handlers as M
from scenarios import upgrades_handlers_groups as G

local = M.local
IDS = {"r82", "r83", "r85", "r86"}
BOUND = (G.LAYOUT.scenarios / "notes_handlers.py").as_posix()
LOOSE = (G.LAYOUT.scenarios / "shared.py").as_posix()
MODULE = '''"""The handlers of the notes."""
WORLDS = {"%s": "a note kept"}


def kept(step):
    return "@%s" in step.tags
'''
# the fixture's group ids written "g%d", which the upgrade of this context's own groups leaves (i1776)
G1, G4 = "g%d" % 1, "g%d" % 4
LOOSE_TEXT = 'TAGS = ["%s"]\n' % G1
EMPTY = G.GROUPED + "### [g3] A note removed is gone\nserves: keep-notes\n"
SEVERAL = G.GROUPED.replace("  keep the note.\n", "  keep the note.\n- [r3] When the person adds a note, the notes "
                            "service shall\n  date the note.\n") + (
    "### [g4] A note shown is kept\n- [r5] When the person shows a note, the notes service shall keep the note.\n")
CAPABILITIES = {"r82": G.GROUPED, "r85": EMPTY, "r86": SEVERAL}
ALSO = 'SHOWN = "%s"\n'     # of r86, a group id of one requirement beside g1, rewritten while g1 is kept


def module(which, gid, shown=G4):
    """The bound module's text, holding g1 as `gid`, and of r86 g4 as `shown`."""
    return MODULE % (gid, gid) + (ALSO % shown if which == "r86" else "")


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
        # imported here: the audit loads this file over a base without it
        from upgrades import migrate_upgrade_groups
        step.context["step of the release"] = migrate_upgrade_groups.NAME
        if which == "r83":
            M.held(step)[LOOSE] = LOOSE_TEXT
        else:
            M.held(step).update({G.CAPABILITY: CAPABILITIES[which], BOUND: module(which, G1)})
    return False


def named(step, path):
    """The line of what the upgrade printed that names the module at `path` and the group id g1."""
    said = M.said(step)
    assert step.context["done"].returncode == 0, said
    assert re.search(r"^.*%s.*\bg1\b.*$" % re.escape(path), said, re.MULTILINE), said


@local("ThenDoes")
def then(step):
    """What the upgrade changed, kept and named, and what the requirement and the module hold."""
    which = mine(step)
    if not which:
        return False
    said = re.sub(r"\b[a-z]\d+\b", "_", step.text).split(" ", 1)[1]    # its subject, the service or `migrate`, out
    if said in ("changes the test module _", "test module _ holds the requirement id _"):
        assert BOUND in G.committed(step) and M.read(step, BOUND) == MODULE % ("r2", "r2"), M.read(step, BOUND)
    elif said == "keeps the test module _":
        assert (step.repo / BOUND).is_file(), BOUND
    elif said in ("requirement _ has the requirement id _", "requirement group _ has the requirement _"):
        G.part(G.whole(step, G.CAPABILITY), "###", "r2")
    elif said in ("names the test module _", "names the group id _"):
        named(step, LOOSE if which == "r83" else BOUND)
    else:
        raise AssertionError("upgrades_handlers_groups_tests takes no Then: %s" % step.text)
    return None


@local("ThenDoesNot")
def then_not(step):
    """The module left as it was, byte for byte, and of r85 no group id named."""
    which = mine(step)
    if not which:
        return False
    said = re.sub(r"\b[a-z]\d+\b", "_", step.text).split(" ", 1)[1]
    path, text = (LOOSE, LOOSE_TEXT) if which == "r83" else (BOUND, module(which, G1, "r5"))
    assert step.context["done"].returncode == 0, M.said(step)
    if said == "does not name the group id _":
        assert not re.search(r"\bg1\b", M.said(step)), M.said(step)
    elif said in ("does not change the test module _", "does not change the group id _"):
        assert M.read(step, path) == text, M.read(step, path)
        assert which != "r83" or path not in G.committed(step), path
    else:
        raise AssertionError("upgrades_handlers_groups_tests takes no Then: %s" % step.text)
    return None
