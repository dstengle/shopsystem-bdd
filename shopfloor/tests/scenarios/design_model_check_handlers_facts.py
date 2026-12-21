"""Handlers of design-model-check's Givens in grammar 4 (b152, b240 phase 23): each state a Given says is kept as a
fact (`the term t1 violates `v_t4`` as "term violate `v_t4`"), and at the When the facts pick the world that
design_model_check_worlds.py builds of them (`H.built`), with what the output names each instance by. The Thens of a
refusal (`refuse`, `name`) and of what `spec` used, read, wrote or translated read the run back.

The keys are the registry's (`features vocab --check` reads it). A key other codified-2 features say too (`has`,
`holds`, `violate`, `refuse`, `name`, `use`, a rule, a requirement id, a text) is world_fallbacks' or another
feature's: a `work_queue_world.local` of this feature only takes the step first and passes any other feature's on."""
import importlib.util
import re
import sys
from pathlib import Path

from vocab import handler


def _sibling(name, module):
    if module not in sys.modules:
        spec = importlib.util.spec_from_file_location(module, Path(__file__).with_name(name))
        sys.modules[module] = loaded = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(loaded)
    return sys.modules[module]


W = _sibling("work_queue_world.py", "shop_work_queue_world")
H = _sibling("design_model_check_handlers.py", "shop_design_model_check_handlers")
WORLDS = _sibling("design_model_check_worlds.py", "shop_design_model_check_worlds")
CACHE = _sibling("design_model_check_handlers_cache.py", "shop_design_model_check_handlers_cache")
local = W.local
FEATURE = "design-model-check.feature"
LANGUAGE = ("parsing",)     # the language service's features whose worlds are this feature's (b369)
NAME = re.compile(r"^[a-z][a-z-]*[1-9]\d*$")


def ours(step):
    """True for a step of features/design-model-check.feature, or of the language service's (parsing)."""
    return sys.modules["vocab"].origin(step.request.node) in (FEATURE.removesuffix(".feature"),) + LANGUAGE


def phrase(text):
    """A noun phrase as a fact says it: an instance by its kind (`the term t1` "term"), else its words without the
    article (`the request form` "request form", `no section`, `` `v_t4` ``)."""
    words = re.sub(r"^(the|an?) ", "", text).split()
    return " ".join(words[:-1] if len(words) > 1 and NAME.match(words[-1]) else words)


def remember(step, fact):
    step.context.setdefault("facts", []).append(fact)
    step.context["build"] = WORLDS.build


# The kinds only this feature's Givens bring in: nothing is written of one, the world its facts pick writes it.
KINDS = ("act", "catalogue entry", "code", "comparison", "compiled grammar", "consequence", "count", "fact", "file form",
         "frame", "index entry", "invariant", "joint precondition", "logical form", "option", "order", "pack", "parse", "parse cache", "precondition", "preposition",
         "refusal", "relation", "self-comparison", "self-relation", "sense", "trigger", "value order", "verb", "zero count")
SHARED = ("rule", "requirement id", "subject", "text", "universal condition", "word", "response", "response request")


def instance(step):
    """`a precondition p1`: its name kept under its kind."""
    step.context.setdefault("kinds", {}).setdefault(step.kind, []).append(step.names[0])


for _kind in KINDS:
    handler("GivenK", _kind)(instance)


@local("GivenK")
def shared_instance(step):
    """An instance of a kind other features bring in too (world_fallbacks' key)."""
    if not ours(step) or step.kind not in SHARED:
        return False
    instance(step)


def state(step):
    """`the requirement r1 uses the negation n1`: "requirement use negation"; negated, "not" before the verb."""
    verb = ("not " if step.template.endswith("Not") else "") + step.event
    remember(step, " ".join([phrase(step.subject), verb] + [phrase(np) for np in step.nps]))
    if step.template.endswith("Not") and len(step.names) == 2:     # a counter-example's thing (b273), by its name
        step.context.setdefault("outside", []).append(step.names[1])
    if step.subject.startswith("the pack") and step.event == "has" and step.nps[0].startswith("the term ") \
            and not step.template.endswith("Not"):       # what the world's pack p1 defines (design_model_check_worlds)
        step.context.setdefault("pack_terms", []).append(step.names[1])
    if step.subject == "this bounded context" and step.nps and step.nps[0].startswith("the fact "):
        fact(step, step.names[0], not step.template.endswith("Not"))


def fact(step, name, had):
    """A fact past those every world prints (`H.PRINTED`): the node of a capability of its own, in the context's
    `spec/capabilities/` (had) or in a folder below it, which `spec facts` does not read (a counter-example's, b273)."""
    if int(re.sub(r"\D", "", name)) <= len(H.PRINTED["fact"]):
        return
    folder = "spec/capabilities/" if had else "spec/capabilities/drafts/"
    H.write(step.repo, "%sfact-%s.md" % (folder, name), H.cap("fact-%s" % name, ["- [r1] **When** asked, it is."]))
    H.says(step, name, 'node("%s"' % H.full("capability", "fact-%s" % name))


OWN = {"GivenDoes": ("add", "allow", "contradict", "exist", "forbid", "import", "lack", "mean", "mention", "oblige", "override",
                     "permit", "preclude", "redefine", "refer", "repeat", "rule out", "take", "use"),
       "GivenDoesNot": ("contradict", "import","override", "preclude", "unify", "use")}
for _template, _verbs in OWN.items():
    for _verb in _verbs:
        handler(_template, _verb)(state)


@local("GivenDoes")
@local("GivenDoesNot")
def shared_state(step):
    """`has`, `holds` and `violate` of this feature (world_fallbacks' keys), `conform` (codified2_world's), a row's
    `on` ("the order o1 is on the term t1", b275) and `govern` ("the requirement r2 governs the operation o1", b545:
    other features' handlers' key)."""
    if not ours(step) or step.term not in ("has", "holds", "violate", "conform", "on", "govern"):
        return False
    state(step)


@local("GivenK_A", "item")
def item_value(step):
    """The status of an item a catalogue entry mentions (b370), in this feature's scenarios only."""
    if not ours(step):
        return False
    value(step)


@local("GivenK_A", "section")
def section_value(step):
    """`no section of the capability c1 whose heading is `Behaviour` exists` (b716): "capability has no section", in
    this feature's scenarios only."""
    owner = re.match(r"no section of the (.+) \w+ whose ", step.text)
    if not ours(step) or not owner:
        return False
    remember(step, "%s has no section" % owner.group(1))


@handler("GivenK_A", "capability")
@handler("GivenK_A", "relation")
@handler("GivenK_A", "rule")
@handler("GivenK_A", "term")
def value(step):
    """`the term t1 is `state``: "term is `state`"; `the term t1 has no part of speech`: "term has no part of
    speech"; `no rule whose severity is `error` exists`: "no rule is `error`"; `the status of the item i1 is not
    `delivered``: "item is not `delivered`"."""
    if step.values:
        negated = "not " if re.search(r" is not `", step.text) else ""
        remember(step, "%s%s is %s%s" % ("no " if step.text.startswith("no ") else "", step.kind, negated,
                                        step.values[0]))
    else:
        remember(step, "%s has no %s" % (step.kind, step.attribute))


@local("ThenDoes")
def then_does(step):
    """What a tool did: refused the command (an error exit), named an instance (by what a Given said it is named by)
    or a code; `spec` used the compiled grammar, read the parse cache, wrote the rule catalogue or the parse cache;
    the requirement r3 uses the refusal r4 (its line in `spec explain`'s output says the tool shall refuse); the
    requirement r1 has the trigger t2 (its line opens with When or If)."""
    if not ours(step):
        return False
    done = step.context["result"]
    if step.event == "refuse":
        assert done.returncode != 0, (step.text, done.stdout)
    elif step.event == "name":
        for word in H.named(step):
            assert word in done.stdout + done.stderr, (step.text, word, done.stdout, done.stderr)
    elif step.event == "use" and step.nps[0].startswith("the refusal"):
        ident = step.context["says"][step.names[0]]
        lines = [line for line in done.stdout.splitlines() if line.strip().startswith(ident + "  ")]
        assert lines and any(" shall refuse " in line for line in lines), (ident, done.stdout)
    elif step.event == "use" and step.subject.startswith("the finding "):     # i1635: the finding names a construct
        said, words = step.context["says"][step.names[0]], step.nps[0].strip("`").replace("-", " ")
        lines = [line for line in done.stdout.splitlines() if said in line]
        assert lines and all(words in line for line in lines), (said, words, done.stdout)
    elif step.event == "has" and step.nps[0].startswith("the trigger"):     # b175: r1's line opens a trigger
        lines = [line for path in sorted((step.repo / "spec" / "capabilities").glob("*.md"))
                 for line in path.read_text().splitlines() if line.startswith(("When ", "If "))]
        assert lines and re.match(r"(When|If) ", lines[0]), lines
    elif step.event == "write" and step.nps[0].startswith("the rule catalogue"):
        assert done.returncode == 0 and (step.repo / "grammar" / "rules.md").is_file(), (done.stdout, done.stderr)
    elif step.event in ("use", "read", "write"):
        return CACHE.then(step, done)
    else:
        return False


@local("ThenDoesNot")
def then_does_not(step):
    """`spec` does not write a compiled grammar (design_model_check_handlers_cache); `spec` does not name the trigger
    t2: what a Given said it is named by is not in the output (b175)."""
    if not ours(step) or step.event not in ("write", "name"):
        return False
    done = step.context["result"]
    if step.event == "name":
        for word in H.named(step):
            assert word not in done.stdout + done.stderr, (step.text, word, done.stdout, done.stderr)
        return None
    return CACHE.then(step, done)


@handler("ThenDoes", "read")
@handler("ThenDoes", "translate")
def then_own(step):
    """`spec` reads the parse cache p1; `spec` translates the requirement r1: `spec logic` reached the check with
    the requirement (an exit with no line it could not translate, and none it left unread: i1344)."""
    done = step.context["result"]
    if step.event == "translate":
        assert done.returncode == 0 and "no translation" not in done.stdout + done.stderr, (done.stdout, done.stderr)
        assert not re.search(r"^unread ", done.stdout + done.stderr, re.MULTILINE), (done.stdout, done.stderr)
    else:
        assert CACHE.then(step, done) is not False, step.text


@local("ThenDoes")
def has_translation(step):
    """`the requirement r1 has the translation t1`: the translation the Then before it found (the reword)."""
    if not ours(step) or step.term != "has" or not step.nps or not step.nps[0].startswith("the translation"):
        return False
    step.event = "translate"
    return then_own(step)


@local("ThenPrints")
@local("ThenPrintsNot")
def prints(step):
    """`spec` prints the file form f1 (design_model_check_handlers_forms'); `spec` does not print the capability
    c1."""
    if not ours(step):
        return False
    if step.nps and step.nps[0].startswith("the translation") and step.template == "ThenPrints":   # the reword
        step.event = "translate"
        return then_own(step)
    if step.nps and step.nps[0].startswith("the parse ") and step.template == "ThenPrints":     # read from the cache
        step.event, step.nps = "read", ["the parse cache"]
        return then_own(step)
    if step.nps and step.nps[0].startswith("the file form"):
        return _sibling("design_model_check_handlers_forms.py", "shop_design_model_check_handlers_forms") \
            .prints_every_form(step)
    if step.template != "ThenPrintsNot":
        return False
    done = step.context["result"]
    if step.nps and step.nps[0].startswith("the term "):     # a term the pack has not (b273): not shown as the pack's
        for word in H.named(step):
            assert not re.search(r"^\s*%s\s+\[pack " % re.escape(word), done.stdout, re.MULTILINE), done.stdout
        return None
    for word in H.named(step):
        assert word not in done.stdout, (step.text, word, done.stdout)
    return None
