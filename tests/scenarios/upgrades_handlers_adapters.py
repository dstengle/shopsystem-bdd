"""upgrades' upgrade to 0.48.0 of an adapter spec (r58, r59, b963), each handler a `local` of work_queue_world's
table taken before migration-tools' own, of upgrades' g58 and g59 alone (`mine`): the given block's
`adapters/depot/spec/`, an adapter spec, is a1 and its capability `stock.md` c1. The Thens read the upgrade's one
commit: the capability changed and in the kind form or the capability form (module_forms), the adapter spec's index file still `kind: adapter`."""
import sys
from pathlib import Path

from scenarios import migration_tools_handlers as M
from scenarios import module_forms, requested

local = M.local
ADAPTER = "adapters/depot/"
INDEX, CAPABILITY = ADAPTER + "spec/index.md", ADAPTER + "spec/capabilities/stock.md"
GROUPS = {"g58", "g59"}
KINDS = ("adapter spec", "capability")


def mine(step):
    found = sys.modules["vocab"].vocab4.requested.scenario(step.request.node)
    return (found is not None and Path(found.feature.filename).stem == "upgrades" and GROUPS & set(found.tags)
            and M.migration(step))


def misfit(text, form):
    """What keeps the capability file `text` from the form the sentence `form` names."""
    if form.endswith(" the capability form"):
        return module_forms.capability(text)
    assert form.endswith(" the kind form"), form
    return module_forms.kind(text, CAPABILITY[len(ADAPTER):])


def given_thing(step):
    """`an adapter spec a1`, `a capability c1`: the given block's."""
    return None if mine(step) else False


for _kind in KINDS:
    local("GivenK", _kind)(given_thing)


def given_state(step, held):
    """`the adapter spec a1 holds the capability c1`; `the capability c1 does not conform to the kind form`."""
    if not mine(step):
        return False
    if step.term in ("conform", "conforms"):
        assert bool(misfit(M.held(step)[CAPABILITY], step.text)) != held, step.text
    else:
        assert step.term in ("hold", "holds") and held, step.text
        assert "\nkind: adapter\n" in M.held(step)[INDEX] and CAPABILITY in M.held(step), step.text
    return None


local("GivenDoes")(lambda step: given_state(step, True))
local("GivenDoesNot")(lambda step: given_state(step, False))


def committed(step):
    """The paths of the upgrade's one commit, a move as its two."""
    assert step.context["done"].returncode == 0, M.said(step)
    old = step.context["old"]
    assert len(old.git("log", "--oneline").stdout.splitlines()) == step.context["commits"] + 1
    files = old.git("show", "--name-only", "--no-renames", "--format=", "HEAD").stdout.split()
    assert "\nkind: adapter\n" in M.read(step, INDEX), M.read(step, INDEX)
    return files


def capability(step):
    """`changes the capability c1`, `keeps the capability c2`, `the capability c2 conforms to the kind form`."""
    files, text = committed(step), M.read(step, CAPABILITY)
    if step.term in ("conform", "conforms"):
        assert not misfit(text, step.text), (misfit(text, step.text), text)
    elif step.names[-1] == "c1":     # told by its thing: requested tries "change" and "keep" both as "rewrite"
        assert step.term in requested.VERBS["change"], step.text
        assert CAPABILITY in files and text != M.held(step)[CAPABILITY], (files, text)
    else:
        assert step.names[-1] == "c2" and step.term in requested.KEEPS, step.text


@local("ThenDoes")
def then(step):
    if not mine(step):
        return False
    assert "capability" in step.text, "upgrades_handlers_adapters takes no Then %s" % step.text
    capability(step)
    return None
