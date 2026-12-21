"""Handlers of features/composition.feature (i1741, i1743, i1745, i1749, i1751, i1755, i1756, i1746, i1750,
i1752, i1763, i1766), each a `work_queue_world.local` that takes only a step of that feature. The context, the line forms and what each is
to give are world_composition's.

The Givens say only what the world is; the When composes the group's line form (`FORMS`) with `spec compose --json`,
or lists its slots with `spec slots --json`; in g10 it parses, with `spec parse`, the line the form composes. The
Thens of a composition read its response against what `spec parse` says of the line the form is to give (`LINES`): its
tree is the tree t1, its logical form the logical form l2, its While clause the precondition p1, its refusal the
service's acts of the logical form (`REFUSAL`); a construct it uses is told in its tree as `spec constructs` tells it.
In g3 the form slot f1 is the trigger object, which holds an item: the verb show takes a roadmap (e1) or a board (e2),
and no epic (e3). In g17 the response object holds the roadmap e1 and the epic e2; in g18 the parameter slots p1 and
p2 give the show's heading and its scale, and in g19 the missing parameter slot m1 its heading. In g20 the refusal
names the roadmap and no reason. In g24 the trigger second object s1 holds the roadmap r2 the item is joined to. In
g31, g32, g34, g35, g43, g44 and g45 the slot's construct is the one `CONSTRUCT` says, which the line of the form without the slot does
not use."""
import json
import re
import sys

import model_constructs
import spec_grammar4
from model_constructs_table import CONSTRUCTS

W = sys.modules["shop_work_queue_world"]
C = sys.modules["shop_world_composition"]
STATE, TREE = "composition", "composition tree"
MODULE, FORM, FORMS, LINES, LISTED, build = C.MODULE, C.FORM, C.FORMS, C.LINES, C.LISTED, C.build
PARAMETERS, REFUSAL, RECIPIENT, SLOT, ACCEPTED, OTHER, CONSTRUCT = (
    C.PARAMETERS, C.REFUSAL, C.RECIPIENT, C.SLOT, C.ACCEPTED, C.OTHER, C.CONSTRUCT)


def group(step):
    found = sys.modules["vocab"].vocab4.requested.scenario(step.request.node)
    if found is None or not found.feature.filename.endswith("composition.feature"):
        return None
    return next(g for g in FORMS if g in found.tags)


def given(step):
    """Each Given: the world the When writes says it."""
    return None if group(step) else False


def runs(step):
    """`the person composes the line form l1`: `spec compose` of the group's form; `lists the form slots`: `spec
    slots` of it; `parses the requirement r1`: `spec parse` of the line the group's form composes."""
    if group(step) is None or step.term not in ("`spec compose`", "`spec slots`", "`spec parse`"):
        return False
    build(step.repo)
    command = step.term.strip("`").split()
    if command[1] == "parse":
        step.context[STATE] = step.run("spec", "compose", json.dumps(FORMS[group(step)]), "--json", timeout=300)
        made = response(step, "returned")["content"]
        assert made["requirement"] == LINES[group(step)], made
        step.context[TREE] = made["tree"]
        step.context[STATE] = step.run(*command, made["requirement"], timeout=300)
        return
    step.context[STATE] = step.run(*command, json.dumps(FORMS[group(step)]), "--json", timeout=300)


def response(step, outcome):
    done = step.context[STATE]
    assert done.stdout.strip(), done.stderr
    got = json.loads(done.stdout)
    assert got["outcome"] == outcome, done.stdout + done.stderr
    return got


def parsed(step, *options):
    """What `spec parse` prints of the line the group's form is to give."""
    done = step.run("spec", "parse", LINES[group(step)], *options, timeout=300)
    assert done.gave("done"), done.stdout + done.stderr
    return done.stdout.strip()


def unslotted(step):
    """The tree `spec compose` gives the group's form without the slot its requirement is of (`SLOTTED`), as without
    its comparison slot the whole condition."""
    whole = FORMS[group(step)]
    form = {slot: held for slot, held in whole.items() if not slot.endswith(C.SLOTTED[group(step)])}
    assert form != whole, form
    done = step.run("spec", "compose", json.dumps(form), "--json", timeout=300)
    return json.loads(done.stdout)["content"]["tree"]


def then_returned(step):
    """What the service returns, and what the requirement and the line form have: the line word for word, the tree
    `spec parse` reads it as, its logical form, its precondition, the form's While part, its refusal, and a construct it
    uses; of a line parsed back (g10), the tree its form gave."""
    if group(step) not in LINES:
        return False
    if TREE in step.context:
        done = step.context[STATE]
        assert done.gave("done") and done.stdout.strip() == step.context[TREE], done.stdout + done.stderr
        return
    content = response(step, "returned")["content"]
    if " uses `" in step.text:
        code = step.text.rsplit("`", 2)[1]
        entry = next(e for e in CONSTRUCTS if e["code"] == code)
        if code == "request-params":     # its `uses` is its example's, a parameter given and one absent
            entry = {**entry, "uses": PARAMETERS[group(step)]}
        frames = model_constructs.roles(spec_grammar4.load(step.repo)[0])     # what `frame:intransitive` is here
        assert model_constructs.uses(entry, content["tree"], frames), (code, content)
        return
    if " the construct " in step.text:
        entry = next(e for e in CONSTRUCTS if e["code"] == CONSTRUCT[group(step)])
        if entry["code"] == "value-compare":     # its `uses` is its example's, the sizes of two entries of the word
            entry = {**entry, "uses": C.COMPARED}
        assert model_constructs.uses(entry, content["tree"], {}), (entry["code"], content)
        assert not model_constructs.uses(entry, unslotted(step), {}), entry["code"]     # it is the slot's
        return
    thing = step.text.rsplit(" the ", 1)[1].rsplit(" ", 1)[0]
    if thing == "requirement":
        assert content["requirement"] == LINES[group(step)], content
    elif thing == "tree":
        assert content["tree"] == parsed(step), content
    elif thing == "logical form":
        assert content["logical form"].strip() == parsed(step, "--form"), content
    elif thing == "precondition":
        parts = [line.strip() for line in content["logical form"].splitlines()]
        assert any(p.startswith("while") for p in parts) and "status(x1) = `ready`" in parts, content
    elif thing == "refusal":
        form = content["logical form"]
        assert all(said in form for said in REFUSAL[group(step)]), content
        assert ("reason" in form) == ("refusal reason" in FORMS[group(step)]), content
    elif thing == "recipient":
        assert re.search(RECIPIENT, content["logical form"]), content
    else:
        raise AssertionError("no reading of the step: %s" % step.text)


def then_listed(step):
    """The slots listed: a slot by its name, the necessity of one, an element where its slot accepts it, and the
    element no slot accepts in none of them, or, where `LISTED` says its slot, not in that one (`absent`)."""
    if group(step) not in LISTED:
        return False
    slots = {s["form slot"]: s for s in response(step, "returned")["content"]["form slots"]}
    name = step.text.rsplit(" ", 1)[1]
    said = LISTED[group(step)][name]
    if "does not return" in step.text and isinstance(said, tuple):
        absent, element = said
        assert slots[absent]["accepts"] and element not in slots[absent]["accepts"], (said, slots)
    elif "does not return" in step.text:
        assert said not in slots and not any(said in s["accepts"] for s in slots.values()), (said, slots)
    elif "the necessity of" in step.text:
        assert slots[said[0]]["necessity"] == said[1], (said, slots)
    elif isinstance(said, str):
        assert said in slots, (said, slots)
    else:
        assert said[1] in slots[said[0]]["accepts"], (said, slots)


def then_refused(step):
    """The refusal: it names the trigger object and every element the slot accepts, and no other element."""
    if group(step) != "r3":
        return False
    errors = response(step, "refused")["errors"]
    assert len(errors) == 1, errors
    named, said = errors[0]["names"], step.context[STATE].stderr
    name = step.names[-1] if step.names else ""
    if "not name" in step.text:
        assert "element:" + OTHER not in named and OTHER not in said, (named, said)
        assert {n for n in named if n.startswith("element:")} == {"element:" + e for e in ACCEPTED.values()}, named
    elif name == "f1":
        assert "form slot:" + SLOT in named and SLOT in said, (named, said)
    elif name in ACCEPTED:
        assert "element:" + ACCEPTED[name] in named and ACCEPTED[name] in said, (named, said)
    else:
        assert step.term in ("refuse", "refuses"), step.text


def then_refused_beside_setting(step):
    """The refusal of a response verb beside a setting (g50): of that slot, naming the second act's verb slot too."""
    if group(step) != "r50":
        return False
    errors = response(step, "refused")["errors"]
    assert len(errors) == 1, errors
    named, said = errors[0]["names"], step.context[STATE].stderr
    name = step.names[-1] if step.names else ""
    if name == "s2":
        assert "form slot:" + C.BESIDE_SETTING[name] in named and C.BESIDE_SETTING[name] in said, (named, said)
    else:
        assert step.term in ("refuse", "refuses"), step.text
        assert named[0] == "form slot:" + C.BESIDE_SETTING["r1"], named


def then_refusal_slot(step):
    """The refusal of a refusal verb (r49): it names the refusal object alone, a slot the line form has."""
    if group(step) != "r49":
        return False
    errors = response(step, "refused")["errors"]
    if " has the " in step.text:
        listed = step.run("spec", "slots", json.dumps(FORMS["r49"]), "--json", timeout=300)
        assert C.REFUSED in [s["form slot"] for s in json.loads(listed.stdout)["content"]["form slots"]], listed.stdout
    elif "names the refusal slot" in step.text:
        assert [e["names"] for e in errors] == [["form slot:" + C.REFUSED]], errors
        assert C.REFUSED in step.context[STATE].stderr, step.context[STATE].stderr
    else:
        assert step.term in ("refuse", "refuses"), step.text


for _template in ("GivenK", "GivenDoes", "GivenDoesNot", "GivenNo", "GivenK_A"):
    W.local(_template)(given)
W.local("WhenRuns")(runs)
for _template in ("ThenPrints", "ThenK_A", "ThenDoes", "ThenHas"):
    W.local(_template)(then_returned)
for _template in ("ThenPrints", "ThenPrintsNot", "ThenDoes", "ThenDoesNot", "ThenHas"):
    W.local(_template)(then_listed)
for _template in ("ThenDoes", "ThenDoesNot", "ThenExitsErr", "ThenPrintsNot"):
    W.local(_template)(then_refused)
for _template in ("ThenDoes", "ThenExitsErr"):
    W.local(_template)(then_refused_beside_setting)
for _template in ("ThenDoes", "ThenExitsErr", "ThenHas"):
    W.local(_template)(then_refusal_slot)


def untaken(step):
    """The registry's key of `the trigger slot t1 accepts the agent object a1`, which `features vocab --check` reads:
    what is left when the locals take no step."""
    raise AssertionError("no handler of this scenario's feature took the step: %s" % step.text)


sys.modules["vocab"].handler("ThenDoes", "accept")(untaken)     # `features vocab --check`
