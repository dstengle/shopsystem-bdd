"""batch_violations' `finish` with `others`, over a capability whose one line is in a requirement group (batches r519,
r520, i1761, i1758): the group `ledger#g1` has no scenario, which spec check fails as `v_s3`. The finish lets it
through when another item of the batch holds the group, and refuses naming it when the task's own item holds it.
The scenarios of r519 and r520 take a requirement no group has."""
import backlog_items
import batch_violations
import pytest
import toolchain
from backlog_testing import write_item
from batch_plan import Batch, Task
from plumbing import layout
from plumbing.shop_files import Refused

LINES = "[g1] An initiative fulfils a request\n- [r1] An initiative always fulfils a request.\n"
LEDGER = ("---\nid: capability/ex.com/prod/ctx/ledger\nkind: capability\ntitle: Ledger\nnarrator: the person\n"
          "group: service\nlanguage: codified-2\nretired: []\n---\n\n# Ledger\n\n## Behaviour\n\n### " + LINES)
HELD = "\n## Requirements\n\n### ledger\n\n#### " + LINES


def finish(repo, holder):
    """The finish of b1's task in `repo`, whose one capability is the ledger (the fixture's, its groups with no scenario
    too, taken out), the item `holder` of the batch's two holding its group."""
    toolchain.require()
    layout.located(repo).capability("work-queue").unlink()
    layout.located(repo).capability("ledger").write_text(LEDGER)
    for name in ("b1", "b2"):
        write_item(repo, name, body=HELD if name == holder else "")
    tasks = [Task("t%d" % k, "b%d" % k, "building", "batch-1-b%d" % k) for k in (1, 2)]
    batch = Batch("batch-1", "batch/ex.com/prod/ctx/batch-1", "building", "main", "abc", "batch-1", None, tasks)
    others = batch_violations.others(repo, batch, backlog_items.find(repo, "b1"))
    batch_violations.finish(repo, "batch-1-b1", "work batch done", others)


def test_a_group_with_no_scenario_that_another_item_holds_is_let_through(batch_repo):
    finish(batch_repo, "b2")


def test_a_group_with_no_scenario_that_the_tasks_own_item_holds_is_refused_by_its_id(batch_repo):
    with pytest.raises(Refused) as refused:
        finish(batch_repo, "b1")
    assert "v_s3" in str(refused.value) and "ledger#g1" in str(refused.value)
    assert refused.value.names == ["rule:v_s3"]
