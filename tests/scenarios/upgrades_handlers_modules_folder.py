"""upgrades' upgrade to 0.47.0 that moves the old modules folder (r56, r57, b931, b964), each handler a `local` of
work_queue_world's table taken before migration-tools' own, of upgrades' g56 and g57 alone (`mine`): the given block's
model file `spec/model/cart.md` is m1, in the old modules folder, and `spec/index.md`, which mentions it, the index file.
The tracked files that rely on the folder are g57's README.md (t1) and spec/index.md (t2); the one that does not is
CHANGELOG.md (t3), which mentions it and is never edited in place. The Thens read the upgrade's one commit: the model
file moved byte for byte into `spec/modules/`, no old folder left, the index file changed only in the path it names; and
what `migrate upgrade` printed: each file that relies on the old folder named, the one that does not not."""
import sys
from pathlib import Path

from scenarios import migration_tools_handlers as M
from scenarios import requested

local = M.local
OLD, NEW, NAME, INDEX = "spec/model", "spec/modules", "cart.md", "spec/index.md"
FILES = {"t1": "README.md", "t2": INDEX, "t3": "CHANGELOG.md"}
NEVER_EDITED = (".shop/", "spec/decisions/", "spec/capabilities/", "features/", "CHANGELOG.md")
KINDS = ("model file", "old modules folder", "tracked file", "index file")


def mine(step):
    found = sys.modules["vocab"].vocab4.requested.scenario(step.request.node)
    return (found is not None and Path(found.feature.filename).stem == "upgrades" and {"g56", "g57"} & set(found.tags)
            and M.migration(step))


def given_thing(step):
    """`a model file m1`, `an old modules folder o1`, `a tracked file t1`: the given block's."""
    return None if mine(step) else False


for _kind in KINDS:
    local("GivenK", _kind)(given_thing)


def given_state(step, held):
    """`the old modules folder o1 holds the model file m1`; `this bounded context has the index file i1`; `the index file
    i1 mentions the old modules folder o1`; `the tracked file t1 relies on the old modules folder o2`."""
    if not mine(step):
        return False
    if step.term in ("hold", "holds"):
        assert held and "%s/%s" % (OLD, NAME) in M.held(step), step.text
    elif step.term in ("have", "has"):
        assert held and "index file" in step.text and INDEX in M.held(step), step.text
    elif step.term in ("mention", "mentions"):
        assert held and "index file" in step.text and OLD + "/" in M.held(step)[INDEX], step.text
    else:
        assert step.term in ("rely on", "relies on"), step.text
        rel = FILES[step.names[0]]
        assert OLD + "/" in M.held(step)[rel], step.text     # t3 too: it mentions the folder and does not rely on it
        assert (not rel.startswith(NEVER_EDITED)) == held, step.text
    return None


local("GivenDoes")(lambda step: given_state(step, True))
local("GivenDoesNot")(lambda step: given_state(step, False))


def committed(step):
    """The paths of the upgrade's one commit, a move as its two."""
    assert step.context["done"].returncode == 0, M.said(step)
    old = step.context["old"]
    assert len(old.git("log", "--oneline").stdout.splitlines()) == step.context["commits"] + 1
    return old.git("show", "--name-only", "--no-renames", "--format=", "HEAD").stdout.split()


def folder(step, held):
    """`keeps the modules folder m2`, `does not keep an old modules folder`, `the modules folder m2 holds the model file
    m1`."""
    files = committed(step)
    if not held:
        assert step.term in requested.KEEPS, step.text
        assert not (step.repo / OLD).exists() and "%s/%s" % (OLD, NAME) in files, files
    elif step.term in ("hold", "holds"):
        rel = "%s/%s" % (NEW, NAME)
        assert rel in files and M.read(step, rel) == M.held(step)["%s/%s" % (OLD, NAME)], files
    else:
        assert step.term in requested.KEEPS, step.text
        assert (step.repo / NEW).is_dir(), step.text


def changed(step):
    """`changes the index file i1`: in the commit, as given but for the path of the modules folder."""
    assert step.term in requested.VERBS["change"], step.text
    assert INDEX in committed(step)
    assert M.read(step, INDEX) == M.held(step)[INDEX].replace(OLD + "/", NEW + "/"), M.read(step, INDEX)


def returned(step, held):
    """`returns the tracked file t1`: named with the old folder in a line `migrate upgrade` printed."""
    committed(step)
    rel = FILES[step.names[-1]]
    said = [line for line in M.said(step).splitlines() if OLD + "/" in line and rel in line.replace(":", " ").split()]
    assert bool(said) == held, (rel, M.said(step))


def then(step, held):
    if not mine(step):
        return False
    if "modules folder" in step.text:
        folder(step, held)
    elif "index file" in step.text:
        changed(step)
    elif "tracked file" in step.text:
        returned(step, held)
    else:
        raise AssertionError("upgrades_handlers_modules_folder takes no Then %s: %s" % (step.term, step.text))
    return None


for _does, _does_not in (("ThenDoes", "ThenDoesNot"), ("ThenPrints", "ThenPrintsNot")):     # "returns": printed
    local(_does)(lambda step: then(step, True))
    local(_does_not)(lambda step: then(step, False))
