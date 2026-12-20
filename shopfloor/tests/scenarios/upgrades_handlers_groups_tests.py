"""upgrades' requirement groups upgrade of the test modules (r82, r83, i1771), each handler a `local` taken before
upgrades_handlers_groups' and migration-tools' own, of those scenarios alone, told by their requirement tag (`mine`).
The files are written at the When, which runs a plugin of the scenario's release whose one step is "requirement
groups": of r82 the capability `GROUPED` (its group g1, its requirement r2) and the handler module of its feature,
`notes_handlers.py`, which holds g1 as a key and as a tag; of r83 a module that names no feature and holds g1. The
Thens read each module as the upgrade's one commit left it, whole, and what the upgrade printed."""
import re
import sys
from pathlib import Path

from scenarios import migration_tools_handlers as M
from scenarios import upgrades_handlers_groups as G

local = M.local
IDS = {"r82", "r83"}
BOUND = (G.LAYOUT.scenarios / "notes_handlers.py").as_posix()
LOOSE = (G.LAYOUT.scenarios / "shared.py").as_posix()
MODULE = '''"""The handlers of the notes."""
WORLDS = {"%s": "a note kept"}


def kept(step):
    return "@%s" in step.tags
'''
LOOSE_TEXT = 'TAGS = ["g1"]\n'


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
        if which == "r82":
            M.held(step).update({G.CAPABILITY: G.GROUPED, BOUND: MODULE % ("g1", "g1")})
        else:
            M.held(step)[LOOSE] = LOOSE_TEXT
    return False


@local("ThenDoes")
def then(step):
    """What the upgrade changed, kept and named, and what the requirement and the module hold."""
    which = mine(step)
    if not which:
        return False
    said = re.sub(r"\b[a-z]\d+\b", "_", step.text).split(" ", 1)[1]    # its subject, the service or `migrate`, out
    if said in ("rewrites the test module _", "test module _ holds the requirement id _"):
        assert BOUND in G.committed(step) and M.read(step, BOUND) == MODULE % ("r2", "r2"), M.read(step, BOUND)
    elif said == "keeps the test module _":
        assert (step.repo / BOUND).is_file(), BOUND
    elif said == "requirement _ has the requirement id _":
        G.part(G.whole(step, G.CAPABILITY), "###", "r2")
    elif said == "names the test module _":
        assert step.context["done"].returncode == 0 and LOOSE in M.said(step), M.said(step)
    elif said == "names the group id _":
        assert re.search(r"^.*%s.*\bg1\b.*$" % re.escape(LOOSE), M.said(step), re.MULTILINE), M.said(step)
    else:
        raise AssertionError("upgrades_handlers_groups_tests takes no Then: %s" % step.text)
    return None


@local("ThenDoesNot")
def then_not(step):
    """The module that holds a group id no capability it binds has, byte for byte."""
    which = mine(step)
    if not which:
        return False
    assert "the test module" in step.text, step.text
    assert LOOSE not in G.committed(step) and M.read(step, LOOSE) == LOOSE_TEXT, M.read(step, LOOSE)
    return None
