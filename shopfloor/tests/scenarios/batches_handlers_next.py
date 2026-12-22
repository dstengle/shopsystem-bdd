"""Handlers of a batch's brief and its triaged findings (b683; the poll, `work batch next`, retired, i1637): over
batches_world's batch (its tasks, review folders, and batches_handlers_finding's review with its `fix now` findings),
the batch brief a Given gives the batch written where `work batch start` writes it (batch_driver's `path`). A scenario
of an item that breaks in the batch's workspace once every task is done (b696) has `[batch] tests` that fail naming
the item's scenario test, as pytest's short summary names it (`failing_suite`)."""
import sys

import batch_broken
import batch_driver

W, B, T, F = (sys.modules[n] for n in ("shop_work_queue_world", "shop_backlog_world", "shop_batches_world",
                                       "shop_world_four"))
four, parts = F.four, F.parts
BOTH = ("backlog", "batches")


def first(template, term):
    """`four`, the handler put first in its key's chain."""
    def mark(fn):
        four(template, term, *BOTH)(fn)
        chain = F.CHAINS[(template, term)]
        chain.insert(0, chain.pop())
        return fn
    return mark


@four("GivenK", "batch brief", *BOTH)
def given_brief(step):
    """The batch brief, written once its batch is (`briefed`)."""
    T.given(step, "batch brief", step.names[0])


@first("GivenDoes", "has")
def has_brief(step):
    """`the batch b1 has the batch brief b2`."""
    (k1, n1), (k2, n2) = parts(step)
    if (k1, k2) != ("batch", "batch brief"):
        return False
    T.given(step, "batch", n1)
    T.given(step, "batch brief", n2)["batch"] = n1


@first("GivenDoes", "cite")
def none_cites(step):
    """`no kept change cites the item i1`: its task's branch holds no commit after the batch's lines commit."""
    if not (step.subject or "").startswith("no ") or step.text.startswith("no review finding "):      # r570's
        return False
    kind, name = parts(step)[-1]
    assert kind == "item", step.text
    T.given(step, "item", name)["unbuilt"] = True


@four("GivenK_A", "review finding", *BOTH)
def given_triage(step):
    """`the triage of the review finding r2 is `fix now``: batches_handlers_finding records each as `fix now`."""
    assert step.values and step.values[0].strip("`") == "fix now", step.text


def briefed(step, name):
    """Each batch brief of the batch `name` written where `work batch start` writes it (T.AFTER_BATCH)."""
    for brief, found in step.context.get("given", {}).get("batch brief", {}).items():
        if found.get("batch") == name:
            path = batch_driver.path(step.repo, T.batch_name(step, name))
            path.parent.mkdir(parents=True, exist_ok=True)
            path.write_text("the batch brief %s\n" % brief)
            step.context.setdefault("briefs", {})[brief] = str(path)


T.AFTER_BATCH.append(briefed)


def failing_suite(step, item):
    """`[batch] tests` that fail naming the scenario test of the item's group (titled as the item is)."""
    test = "tests/scenarios/test_work_queue.py::%s" % batch_broken.test_name(step.context["item_fields"][item]["title"])
    return "[batch]\ntests = '''python3 -c \"print('FAILED %s - broken'); raise SystemExit(1)\"'''\n" % test
