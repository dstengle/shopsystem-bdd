"""upgrades' upgrade refused while a batch is open (r64, b997), each handler a `local` of work_queue_world's table taken
before migration-tools' own, of upgrades' g64 alone (`mine`): the scenario's batch b1 is `batch-1`, its file
`.shop/batches/1/plan.md` written with the status the Given says; the Then that the upgrades service names it reads its
name and its status in what `migrate upgrade` printed, and that no file changed each file of the repository, its tree
and its commits."""
import re
import sys
from pathlib import Path

from scenarios import migration_tools_handlers as M
from scenarios.migration_old import CONTEXT

local = M.local
PLAN = ("---\nid: batch/" + CONTEXT + "/batch-1\nkind: batch\nstatus: %s\nbase: main\nforked_from: " + "0" * 40 +
        "\nbranch: batch-1\npull_request:\n---\n\n# batch-1\n\n## Tasks\n\n| task | item | status | branch |\n"
        "|---|---|---|---|\n| t1 | b1 | running | batch-1-b1 |\n\n## Plan\n\nOne task.\n")


def mine(step):
    found = sys.modules["vocab"].vocab4.requested.scenario(step.request.node)
    return (found is not None and Path(found.feature.filename).stem == "upgrades" and "g64" in found.tags
            and M.migration(step))


@local("GivenK", "batch")
def batch(step):
    return None if mine(step) else False


@local("GivenK_A", "batch")
def status(step):
    if not mine(step) or step.attribute != "status":
        return False
    step.context["batch status"] = M.bare(step.values[0])
    M.held(step)[".shop/batches/1/plan.md"] = PLAN % step.context["batch status"]
    return None


@local("ThenDoes")
def names(step):
    if not mine(step) or step.term != "name" or not re.fullmatch(r"the batch b1", step.nps[0] if step.nps else ""):
        return False
    done = step.context["done"]
    assert done.gave("refused"), M.said(step)
    assert re.search(r"\bbatch-1 is %s\b" % step.context["batch status"], M.said(step)), M.said(step)
    return None


@local("ThenChangesNothing")
def changes_no_file(step):
    if not mine(step):
        return False
    old = step.context["old"]
    before = dict(old.before)
    old.keep()
    assert before == old.before and old.status == "", old.status
    assert len(old.git("log", "--oneline").stdout.splitlines()) == step.context["commits"]
    return None
