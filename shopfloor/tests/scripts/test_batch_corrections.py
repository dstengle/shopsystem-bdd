"""batch_corrections (batches r399, r402-r404, i1486): a correction kept once, whichever of two node runs routed at
once asks first, beside the batch brief in the ignored worktrees folder, and none kept once the batch is resumed."""
from concurrent.futures import ThreadPoolExecutor

import batch_corrections
import batch_driver
import batch_git
import pytest

BATCH = "batch-1"


@pytest.fixture
def root(tmp_path):
    batch_git.git(tmp_path, "init", "-q")
    return tmp_path


def test_a_correction_is_claimed_once(root):
    assert batch_corrections.kept(root, BATCH) == []
    assert batch_corrections.claim(root, BATCH, ["f1", "f2"]) == ["f1", "f2"]
    assert batch_corrections.claim(root, BATCH, ["f2", "f3"]) == ["f3"]
    assert batch_corrections.kept(root, BATCH) == ["f1", "f2", "f3"]
    assert batch_corrections.kept(root, "batch-2") == []


def test_of_node_runs_routed_at_once_one_claims_a_correction(root):
    with ThreadPoolExecutor(8) as pool:
        claims = list(pool.map(lambda _: batch_corrections.claim(root, BATCH, ["f1"]), range(40)))
    assert sorted(claims, reverse=True) == [["f1"]] + [[]] * 39


def test_no_correction_is_kept_once_dropped(root):
    batch_corrections.drop(root, BATCH)      # none kept yet
    batch_corrections.claim(root, BATCH, ["f1"])
    batch_corrections.drop(root, BATCH)
    assert batch_corrections.kept(root, BATCH) == []
    assert batch_corrections.claim(root, BATCH, ["f1"]) == ["f1"]


def test_the_corrections_are_beside_the_batch_brief_and_never_committed(root):
    batch_corrections.claim(root, BATCH, ["f1"])
    assert batch_corrections.where(root, BATCH).parent == batch_driver.path(root, BATCH).parent
    assert batch_git.git(root, "status", "--porcelain").stdout == ""
