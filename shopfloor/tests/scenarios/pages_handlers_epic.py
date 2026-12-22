"""Handlers of the scenarios of features/pages.feature that open an epic (i1575): the shop of pages_epic_testing, whose
epic holds items of every status, and `work open epic-<n> --json` run. An item a scenario names stands for each item of
that shop its Givens are true of (`meant`), and a Then is checked of each of them."""
import json
import re
import sys

import pages_epic_testing as E

W = sys.modules["shop_work_queue_world"]
local = W.local
four = sys.modules["shop_world_four"].four   # loaded before the handlers, by the glob of world_*.py


def mine(step):
    said = " / ".join(W.scenario_texts(step))
    return (sys.modules["vocab"].vocab4.requested.capability(step.request.node) == "pages"
            and "an epic e1" in said and " a front end " not in said)


@local("WhenRuns")
def when_opened(step):
    if not mine(step):
        return False
    E.write(step.repo)
    W.init(step.repo)
    step.context["epic"] = step.run("work", "open", E.EPIC, "--json")
    return None


def page(step):
    """The page of the epic the run returned."""
    done = step.context["epic"]
    assert done.gave("returned"), (step.text, done.stderr)
    found = json.loads(done.stdout)["content"]
    assert found["opens"] == E.EPIC and found["search_box"] == {"holds": None}, (step.text, found)
    return found


def meant(step, name):
    """The items of the shop the Givens on the item `name` are true of."""
    said = W.scenario_texts(step)
    if any("does not hold the item %s" % name in text for text in said):
        return [E.OUTSIDE]
    of = "the status of the item %s is " % name
    statuses = [text.partition(of)[2] for text in said if of in text]
    return [item for item, status in E.ITEMS.items()
            if all(("`%s`" % status in text) != text.startswith("not ") for text in statuses)]


def named(step):
    """The items each item a step names stands for, in the step's order."""
    found = [meant(step, name) for name in re.findall(r"\bthe item (i\d+)", step.text)]
    assert found and all(found), (step.text, found)
    return found


@local("ThenPrints")
def then_returns(step):
    """Returns `the link l1`, the title, the status, the item, or a number of items."""
    if not mine(step):
        return False
    got = page(step)
    items = {item["name"]: item for item in got["items"]}
    if " the number of items " in step.text:
        key, want = ("delivered", E.DELIVERED) if "`delivered`" in step.text else ("items_counted", E.LEFT + E.DELIVERED)
        assert got[key] == len(want), (step.text, got)
    elif " the link " in step.text:
        assert got["links"], (step.text, got)
    elif " the title " in step.text:
        assert {name: item["title"] for name, item in items.items()} == {n: E.title(n) for n in E.ITEMS}, (step.text, got)
    elif " the status " in step.text:
        assert {name: item["status"] for name, item in items.items()} == E.ITEMS, (step.text, got)
    else:
        assert all(name in items for some in named(step) for name in some), (step.text, got)
    return None


@local("ThenK_A")
def then_is(step):
    """`the status of the item i2 is `delivered``, as the page says it."""
    if not mine(step):
        return False
    said = {item["name"]: item["status"] for item in page(step)["items"]}
    assert all("`%s`" % said[name] in step.text for some in named(step) for name in some), (step.text, said)
    return None


@local("ThenDoes")
def then_is_for(step):
    """The links are for each item of the epic."""
    if not mine(step) or " is for the item " not in step.text:
        return False
    got = [link["opens"] for link in page(step)["links"]]
    assert sorted(name for name in got if name.startswith("i")) == sorted(E.ITEMS), (step.text, got)
    return None


@local("ThenDoes")
@local("ThenDoesNot")
@four("ThenDoes", "precede", "pages")       # the key `features vocab` finds; the locals are tried first
@four("ThenDoesNot", "precede", "pages")
def then_precedes(step):
    """Each item the first stands for is before each the second does; one that is not in the epic is not there at all."""
    if not mine(step) or step.term != "precede":
        return False
    order = [item["name"] for item in page(step)["items"]]
    first, then = named(step)
    if step.template == "ThenDoesNot":
        assert not set(first) & set(order) and set(then) <= set(order), (step.text, order)
    else:
        assert all(order.index(a) < order.index(b) for a in first for b in then), (step.text, order)
    return None
