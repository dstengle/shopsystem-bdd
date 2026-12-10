"""batches' done task finished again (r335, r336, i1371): a task `done` before a refused submit's repair, given its
worktree by batches_handlers_parked's `batch_done`, which finishes it with `work batch done`; the Then, first in its
key's chain, that the refusal names the item's scenario test the tests failed on (batches_handlers_parked's
`failing_tests`), past the item's label and the tests' command."""
import re
import sys

import batch_broken

W, F = (sys.modules[n] for n in ("shop_work_queue_world", "shop_world_four"))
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


@first("ThenDoes", "name")
def names_refused_scenario(step):
    """`the batches service names the scenario s1` of a refused `work batch done`: its refusal names the scenario's
    test."""
    (_, _), (k, name) = parts(step)
    done = step.context["result"]
    finishing = " finishes the task " in " ".join(W.scenario_texts(step))
    if k != "scenario" or name not in step.context.get("scenario_of", {}) or not finishing or not done.returncode:
        return False
    title = step.context["item_fields"][step.context["scenario_of"][name]]["title"]
    said = re.sub(r'\bb\d+ "%s"|`[^`]*`' % re.escape(title), "", done.stderr)     # nor in the tests' command
    assert batch_broken.test_name(title) in said, (step.text, title, done.stderr)
