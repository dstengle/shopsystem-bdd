"""An item readied while a scenario of a new line of it passes with nothing of it built (items r246, i1359), `local`
handlers that take only a step of that scenario (`mine`). The Givens say one world, which the When writes (`build`):
readiness_world's codified spec, the item with one line that passes the bar, retires nothing and joins no graph, and
`[batch] tests` that run the line's scenario of the worktree they run in with every step bound to one that passes
(batches_handlers_parked's `bound_tests`). `shop work ready` then refuses, naming the line and its scenario, nothing is
changed and the scratch copy is gone."""
import re
import sys

from plumbing import layout

W, B, T = (sys.modules[n] for n in ("shop_work_queue_world", "shop_backlog_world", "shop_batches_world"))
TITLE = "A line whose behaviour is there already"
LINE = "work-queue#r5"          # the id readiness_world's `block` gives the item's line
KINDS = (None, "item", "requirement", "requirement id", "scenario", "scratch copy")


def mine(step):
    vocab = sys.modules["vocab"]
    found = vocab.vocab4.requested.scenario(step.request.node)
    return found is not None and "r246" in found.tags and vocab.vocab4.requested.capability(step.request.node) == "items"


def given(step):
    """The item's status kept; every other Given is what `build` writes."""
    if not mine(step):
        return False
    status = re.fullmatch(r"the status of the item (\w+) is `(\w+)`", step.text)
    if status:
        step.context["scratch_item"] = status.groups()
    return None


def build(step):
    R = sys.modules["shop_readiness_world"]
    parked = next(m for m in list(sys.modules.values())
                  if (getattr(m, "__file__", None) or "").endswith("/batches_handlers_parked.py"))
    item, status = step.context["scratch_item"]
    R.codify(step)
    B.write_item(step, item, status=status, sections={"Requirements": R.block(TITLE, R.PASSING)})
    layout.located(step.repo).delivery.write_text(parked.bound_tests(step, None, TITLE))
    return item


def readies(step):
    if not mine(step):
        return False
    item = build(step)
    B.run_work(step, "ready", B.ident(item), **sys.modules["shop_readiness_world"].NO_INPUT)
    return None


def then(step):
    """refuses: the outcome refused, no commit, the item's status kept, no worktree left; names the requirement: its
    id; names the scenario: its title."""
    if not mine(step):
        return False
    done = step.context["result"]
    assert done.gave("refused"), (done.outcome, done.stdout, done.stderr)
    if step.term == "name":
        said = {"r": LINE, "s": '"%s"' % TITLE}[step.names[-1][0]]
        assert said in done.stderr, (step.text, said, done.stderr)
        return None
    item, status = step.context["scratch_item"]
    assert W.head(step.repo) == step.context["head"], step.text
    assert not W.git(step.repo, "status", "--porcelain").strip(), step.text
    assert W.field(B.item_file(step, item), "status") == status, step.text
    assert len(W.git(step.repo, "worktree", "list").splitlines()) == 1, step.text
    return None


for _kind in KINDS:
    for _template in ("GivenK", "GivenK_A", "GivenR", "GivenDoes", "GivenDoesNot", "GivenCode", "GivenK_C"):
        W.local(_template, _kind)(given)
W.local("WhenRuns")(readies)
for _kind in KINDS:
    for _template in ("ThenDoes", "ThenPrints", "ThenExits", "ThenExitsErr"):
        W.local(_template, _kind)(then)
