"""upgrades' upgrade to 0.46.0 (r49, b920; r50, b933), each handler (but a section's heading, the registry's) a `local`
of work_queue_world's table taken before migration-tools' own, of upgrades' g49 and g50 alone (`mine`): the given
block's model file `spec/model/cart.md`, which the upgrade moves to `spec/modules/cart.md` (b931), vocabulary file `spec/vocabulary/cart.md` and capability
`spec/capabilities/checkout.md`, each in its 0.45 form (`area:`, a model file's `kind: core` and id `model/...`, a
capability with no `specifies:`), are the scenario's model files, vocabulary files and capabilities by kind (`FILES`),
whatever their names. The Givens of them record nothing; the Thens read the upgrade's one commit: each file changed
(in the commit, not as given, of its form), kept (in the repository) and of its form (module_forms); a capability has
a section, told by its heading, as a `## ` line of its file."""
import re
import sys
from pathlib import Path

from scenarios import migration_tools_handlers as M
from scenarios import module_forms

local, handler = M.local, M.handler
FILES = {"model file": ("spec/modules/cart.md", lambda text: module_forms.model(text, "cart")),
         "vocabulary file": ("spec/vocabulary/cart.md", lambda text: module_forms.vocabulary(text, "cart")),
         "capability": ("spec/capabilities/checkout.md", module_forms.capability)}
GIVEN = {"spec/modules/cart.md": "spec/model/cart.md"}     # the given block's path of a file the upgrade moved


def mine(step):
    found = sys.modules["vocab"].vocab4.requested.scenario(step.request.node)
    return (found is not None and Path(found.feature.filename).stem == "upgrades" and {"g49", "g50"} & set(found.tags)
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


def _has_section(step, heading):
    text = M.read(step, FILES["capability"][0])
    assert re.search(r"(?m)^## %s[ \t]*$" % re.escape(heading), text), (heading, text)


@handler("ThenK_A", "section")
def section_heading(step):
    """`the heading of the section s1 is `Behaviour``: the heading of a section of the capability as the upgrade kept it."""
    assert mine(step) and step.attribute == "heading", step.text
    name, heading = step.names[0], M.bare(step.values[0])
    step.context.setdefault("headings", {})[name] = heading
    _has_section(step, heading)


@local("ThenDoes")
def has_section(step):
    """`the capability c1 has the section s1`."""
    if not mine(step) or step.term not in ("have", "has") or _kind(step.subject) != "capability":
        return False
    _has_section(step, step.context["headings"][step.names[-1]])
    return None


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
        assert text != M.held(step)[GIVEN.get(rel, rel)] and not form(text), (form(text), text)
    elif step.term in ("conform", "conforms"):
        assert not form(text), (form(text), text)
    elif step.term not in ("keep", "keeps"):
        raise AssertionError("upgrades_handlers_modules takes no Then %s: %s" % (step.term, step.text))
    return None
