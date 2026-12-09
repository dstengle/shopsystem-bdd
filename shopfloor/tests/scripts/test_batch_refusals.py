"""batch_refusals' reason (review-1 f1, i1330): a task's tests that keep failing give one reason whether `work batch
done` ran the whole of `[batch] tests` or only the ids batch_rerun kept, and in whichever order the ids were kept, so
the third refusal in a row is counted the third."""
import subprocess

import batch_refusals
import batch_rerun
import batch_tasks
import pytest
from plumbing import layout
from plumbing.shop_files import Refused


@pytest.fixture
def repo(tmp_path):
    subprocess.run(["git", "init", "-q", "-b", "main", str(tmp_path)], check=True, capture_output=True)
    return tmp_path


def refused(repo, key):
    with pytest.raises(Refused) as refusal:
        batch_tasks.tests_pass(repo, repo, "work batch done", key=key)
    return batch_refusals.reason(refusal.value, batch_rerun.kept(repo, key))


def test_a_failing_suite_is_counted_one_reason_from_its_whole_run_to_its_focused_runs(repo):
    delivery = layout.located(repo).delivery
    delivery.parent.mkdir(parents=True)
    delivery.write_text('[batch]\ntests = "python3 -m pytest -q -p no:cacheprovider"\n')
    (repo / "test_a.py").write_text("def test_ok():\n    pass\n\ndef test_bad():\n    assert False\n")
    key = "batch-1-t1"
    whys = [refused(repo, key) for _ in range(3)]
    assert batch_rerun.kept(repo, key) == ["test_a.py::test_bad"]
    assert whys[0] == whys[1] == whys[2]
    assert [batch_refusals.count(repo, key, why) for why in whys] == [1, 2, batch_refusals.PARK_AT]


def test_the_failed_ids_in_another_order_give_one_reason():
    refusal = "work batch done: the tests `pytest` failed in /w (exit 1):\nboom"
    assert batch_refusals.reason(refusal, ["t.py::b", "t.py::a"]) == batch_refusals.reason(refusal, ["t.py::a", "t.py::b"])
