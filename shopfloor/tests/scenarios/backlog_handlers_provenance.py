"""items r232-r242 (i1880): an item's provenance, worked out from its origin. Of r232-r239 the Givens of the origin and
the run are backlog_handlers_origin's; here a source item is given the provenance said by what it came from (`FROM`), or
by its header alone when nothing says it, and the Then reads the `provenance:` line of `work show`. Of r240-r242 `work
idea` runs with the provenance the When says, and the Thens read the item it wrote, or its refusal."""
import re
import sys
from pathlib import Path

W, B, F = (sys.modules[n] for n in ("shop_work_queue_world", "shop_backlog_world", "shop_world_four"))
four, parts = F.four, F.parts
WORKED_OUT = {"r%d" % n for n in range(232, 240)}
NOTED = {"r240", "r241", "r242"}
FROM = {"human": ("quote", "q90"), "other-bounded-context": ("context request", "c91"), "product": ("job", "j92")}


def _origin():
    """backlog_handlers_origin.py, looked up when a step first uses it."""
    return next(m for m in list(sys.modules.values())
                if (getattr(m, "__file__", None) or "").endswith("/backlog_handlers_origin.py"))


def first(ids, template, *terms):
    """`four`, the handler put first in the chain of each term's key, taking the steps of the scenarios of `ids` alone."""
    def mark(fn):
        def run(step):
            found = sys.modules["vocab"].vocab4.requested.scenario(step.request.node)
            ours = found is not None and Path(found.feature.filename).stem == "items" and ids & set(found.tags)
            return fn(step) if ours else False
        for term in terms:
            four(template, term, "backlog")(run)
            chain = F.CHAINS[(template, term)]
            chain.insert(0, chain.pop())
        return fn
    return mark


@first(WORKED_OUT, "GivenK", "source item")
def given_source(step):
    B.write_item(step, step.names[0])


@first(WORKED_OUT, "GivenK_A", "source item")
def given_provenance(step):
    """The source item came from a thing that says the provenance; one that is `self` came from nothing."""
    name, value = step.names[0], B.bare(step.values[0])
    if value not in FROM:
        B.write_item(step, name, provenance=value)
        return
    known = _origin().facts(step)
    known["names"]["o90"] = FROM[value]
    known["given"].append("o90")
    known["of"][("source item", name)] = "o90"


@first(WORKED_OUT, "ThenK_A", "item")
def then_worked_out(step):
    """`work show` gives the provenance; the header of an item with an origin keeps none it could disagree with."""
    done = step.context["result"]
    assert done.returncode == 0, (step.text, done.stderr)
    said = dict(re.findall(r"(?m)^  ([a-z ]+): (.*)$", done.stdout))
    assert said["provenance"] == B.bare(step.values[0]), (step.text, done.stdout)


@first(NOTED, "GivenK", "idea", "session")
def given_noted(step):
    """An idea and the session that notes it: the words `work idea` is given."""


@first(NOTED, "WhenRuns", "`work idea --provenance self`", "`work idea --provenance product`", "`work idea`")
def work_idea(step):
    """The options as the command of the step says them."""
    B.run_work(step, "idea", "A new idea", *B.bare(step.term).split()[2:])


@first(NOTED, "ThenDoes", "write")
def then_keeps(step):
    """The run wrote the item, whatever name the scenario gives it, and committed it."""
    done = step.context["result"]
    assert done.returncode == 0, (step.text, done.stderr)
    B.in_commits(step, B.bind_written(step, parts(step)[-1][1]))


@first(NOTED, "ThenDoes", "name", "names")
def then_names(step):
    """The refusal names the provenance it does not take, and nothing was written."""
    done = step.context["result"]
    assert done.returncode == 1 and "the provenance product " in done.stderr, (step.text, done.stderr)
    assert not B.changed(step), (step.text, B.changed(step))
