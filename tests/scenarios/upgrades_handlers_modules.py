"""upgrades' upgrade to 0.46.0 (r49, b920), each handler a `local` of work_queue_world's table taken before
migration-tools' own, of upgrades' g49 alone (`mine`): the given block's model file `spec/model/cart.md`, vocabulary
file `spec/vocabulary/cart.md` and capability `spec/capabilities/checkout.md`, each in its 0.45 form (`area:`, a model
file's `kind: core` and id `model/...`, a capability with no `specifies:`), are the scenario's model files, vocabulary
files and capabilities by kind (`FILES`), whatever their names. The Givens of them record nothing; the Thens read the
upgrade's one commit: each file changed (in the commit, not as given, of its form), kept (in the repository) and of
its form (module_forms)."""
import re
import sys
from pathlib import Path

from scenarios import migration_tools_handlers as M
from scenarios import module_forms

local = M.local
FILES = {"model file": ("spec/model/cart.md", lambda text: module_forms.model(text, "cart")),
         "vocabulary file": ("spec/vocabulary/cart.md", lambda text: module_forms.vocabulary(text, "cart")),
         "capability": ("spec/capabilities/checkout.md", module_forms.capability)}


def mine(step):
    found = sys.modules["vocab"].vocab4.requested.scenario(step.request.node)
    return (found is not None and Path(found.feature.filename).stem == "upgrades" and "g49" in found.tags
            and M.migration(step))


def _kind(np):
    return re.sub(r"^(the|a|an|this) ", "", np).rsplit(" ", 1)[0]


@local("GivenK")
def given_file(step):
    """`a model file m1`: one of the given block's, by its kind."""
    if not mine(step) or step.kind not in FILES:
        return False
    return None


def _form(step):
    if not mine(step) or step.term not in ("conform", "conforms") or _kind(step.subject) not in FILES:
        return False
    return None


local("GivenDoes")(_form)
local("GivenDoesNot")(_form)


@local("ThenDoes")
def upgraded(step):
    """`the upgrades service changes the model file m1` (`migrate rewrites ...`): the file in the upgrade's commit,
    other than given, of its form; `keeps the model file m3`: the file in the repository; `the model file m3 conforms to the model form`: the
    file of its form."""
    if not mine(step):
        return False
    np = step.subject if step.term in ("conform", "conforms") else (step.nps[0] if step.nps else "")
    if _kind(np) not in FILES:
        return False
    assert step.context["done"].returncode == 0, M.said(step)
    rel, form = FILES[_kind(np)]
    assert (step.repo / rel).is_file(), rel
    text = M.read(step, rel)
    if step.term in ("change", "rewrite"):     # requested's VERBS tries "change" as "rewrite" first
        old = step.context["old"]
        assert rel in old.git("show", "--name-only", "--format=", "HEAD").stdout.split(), rel
        assert text != M.held(step)[rel] and not form(text), (form(text), text)
    elif step.term in ("conform", "conforms"):
        assert not form(text), (form(text), text)
    elif step.term not in ("keep", "keeps"):
        raise AssertionError("upgrades_handlers_modules takes no Then %s: %s" % (step.term, step.text))
    return None
