"""Handlers of a batch opened, or reopened, beside another open batch (batches r513-r515, reviews r38, i1737), each
taking only a step of a scenario of its group (`mine`), first in its key's chain. Before `work batch start` runs, each
batch a Given gives a status is made by batches_world with an in-batch item of its own; before `work batch reopen`
runs, each batch a Given names gets one. The batch a Then names first (`names the batch b3`) is the one the refusal
says has a status; the Then of its status reads its plan."""
import re
import sys
from pathlib import Path

W, B, T, F = (sys.modules[n] for n in ("shop_work_queue_world", "shop_backlog_world", "shop_batches_world",
                                       "shop_world_four"))
parts = F.parts
OPENED = {("batches", "r513"), ("batches", "r514"), ("batches", "r515")}
REOPENED = {("reviews", "r38")}


def mine(step, groups=OPENED | REOPENED):
    found = sys.modules["vocab"].vocab4.requested.scenario(step.request.node)
    return found is not None and bool(groups & {(Path(found.feature.filename).stem, tag) for tag in found.tags})


def first(template, term):
    """`four`, the handler put first in its key's chain."""
    def mark(fn):
        F.four(template, term, "batches", "reviews")(fn)
        chain = F.CHAINS[(template, term)]
        chain.insert(0, chain.pop())
        return fn
    return mark


def _own_item(step, batch):
    """An in-batch item of the batch `batch` alone, with a done task."""
    name = "i%d" % (94 + int(re.sub(r"\D", "", batch)))
    B.write_item(step, name, title="an item the batch %s builds" % batch, status="in-batch")
    given = step.context["given"]
    given.setdefault("item", {})[name] = {"batch": batch}
    given.setdefault("task", {})["_%s" % name] = {"batch": batch, "item": name, "status": "done"}


def open_beside(step):
    """T.ON_START: each batch a Given gives a status made before the run opens another."""
    if not mine(step, OPENED):
        return
    for name in [n for n, f in step.context["given"]["batch"].items() if f.get("status")]:
        _own_item(step, name)
        T.make_batch(step, name)


def each_with_an_item(step):
    """T.BEFORE_BATCH: each batch a Given names has an item of its own; the batch only a Then names is none of them."""
    if not mine(step, REOPENED):
        return
    batches = step.context["given"]["batch"]
    for name in [n for n, f in batches.items() if not f.get("status")]:
        del batches[name]
    for name in batches:
        _own_item(step, name)


T.ON_START.append(open_beside)
T.BEFORE_BATCH.append(each_with_an_item)


@first("ThenDoes", "name")
def names_open_batch(step):
    """`the batches service names the batch b3`: the one batch the refusal says is in a status."""
    if not mine(step) or parts(step)[-1][0] != "batch":
        return False
    done = step.context["result"]
    assert done.returncode != 0, (step.text, done.stdout)
    said = re.findall(r"\b(batch-\d+) is (?:building|in-review|awaiting-merge)\b", done.stderr)
    assert len(said) == 1, (step.text, done.stderr)
    step.context["batches"][parts(step)[-1][1]] = said[0]
