"""Handlers of parsing's scenario of a requirement that says only one K (parsing r59, i1807), a
`work_queue_world.local` that takes only a step of its group (`mine`). The world is the smallest context importing the
request pack whose words the given line uses: the module `tables` with an item that holds operations and their operation
tables, the drafting service that exposes an operation table in an item, and the person.

The When runs `spec parse --form` of the requirement r1 the given block holds. The Thens read the response of the form it
printed: an `only` box over the act on an operation table, and beside it, at its indent, a `count exactly 1` box over
the same act and the same restriction of an operation table."""
import re
import sys

import spec_modules
from plumbing import layout

W = sys.modules["shop_work_queue_world"]
GROUP = "r59"
MODULE = "tables"
STATE = "only one"
BOX = r"(?m)^( *)%s \[(x\d+): operation table\]\n((?:\1 +\S.*\n?)+)"
INDEX = ("---\nid: bounded-context/example.org/fixture/only-one\nkind: bounded-context\ntitle: Only one\n"
         "language: codified-2\nimports: [request]\n---\n\n# Only one\n")
MODEL = ("---\nid: module/example.org/fixture/%s\nkind: module\nimports: []\n---\n\n# Tables\n\n## Purpose\n\n"
         "Items and the operation tables they hold.\n\n```model\n"
         "object item\n  relations: holds → operation table | operation (many)\n\n"
         "object operation\n  relations: has → operation table (one)\n\nobject operation table\n\n"
         "service drafting\n  operation expose(operation table, item)  outcomes: done\n\n"
         "actor the person kind of agent\n```\n" % MODULE)
TERMS = ("---\nid: vocabulary/example.org/fixture/%s\nkind: vocabulary\nmodule: %s\n---\n\n# The words of %s\n\n"
         "## Terms\n\n"
         "- **the person** (proper noun) → actor the person. The human who runs the tools.\n"
         "- **item** (noun) → object item. Work to do. Plural: items.\n"
         "- **operation** (noun) → object operation. What a service does. Plural: operations.\n"
         "- **operation table** (noun) → object operation table. How an operation is requested. Plural: operation "
         "tables.\n"
         "- **expose** (verb, action) → operation drafting.expose. Forms: exposes, exposed. Frame: <actor> exposes "
         "<operation table> in <item>.\n"
         "- **the drafting service** (proper noun) → service drafting.\n" % (MODULE, MODULE, MODULE))


def mine(step):
    found = sys.modules["vocab"].vocab4.requested.scenario(step.request.node)
    return found is not None and found.feature.filename.endswith("parsing.feature") and GROUP in found.tags


def world(step):
    return step.context.setdefault(STATE, {})


def given(step):
    """The given block's requirement line, kept for the When; a requirement r1 that uses `only` and `one`: that line."""
    if not mine(step):
        return False
    if step.template == "GivenCode" and step.kind == "requirement":
        world(step)["line"] = step.quoted[0].strip('"')
    elif step.template == "GivenDoes":
        code = step.nps[-1].strip("`")
        assert re.search(r"\b%s\b" % code, world(step)["line"]), (step.text, world(step)["line"])
    return None


def build(repo):
    lay = layout.located(repo)
    model, vocabulary = spec_modules.path(repo, MODULE), lay.vocabulary / ("%s.md" % MODULE)
    for path, text in ((lay.index, INDEX), (model, MODEL), (vocabulary, TERMS)):
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(text)


def runs(step):
    if not mine(step) or "line" not in world(step):
        return False
    build(step.repo)
    world(step)["ran"] = step.run("spec", "parse", "--form", world(step)["line"])
    return None


def box(form, op):
    """(the indent, the lines with the referent said `x`) of the one `op` box of an operation table in the form's
    response."""
    found = re.findall(BOX % op, form.partition("\n  response")[2])
    assert len(found) == 1, ("%d boxes `%s` of an operation table in the response" % (len(found), op), form)
    indent, ref, lines = found[0]
    return indent, re.sub(r"\be\d+\b", "e", re.sub(r"\b%s\b" % ref, "x", lines)).strip()


def then(step):
    """The language service returns the logical form l1: `spec parse --form` printed one; l1 uses `only`: its `only`
    box; the language service returns the count c1, which l1 holds: its `count exactly 1` box, beside the `only` box and
    of the same restriction and act."""
    if not mine(step) or "ran" not in world(step):
        return False
    done = world(step)["ran"]
    form = done.stdout
    assert done.returncode == 0 and re.search(r"(?m)^shall \[", form), form + done.stderr
    if "the count c1" in step.text:
        assert box(form, "count exactly 1") == box(form, "only"), form
    elif step.nps == ["`only`"]:
        assert "keep(e, " in box(form, "only")[1], form
    return None


for _template in ("GivenK", "GivenDoes", "GivenCode"):
    W.local(_template)(given)
W.local("WhenRuns")(runs)
for _template in ("ThenPrints", "ThenDoes"):
    W.local(_template)(then)
