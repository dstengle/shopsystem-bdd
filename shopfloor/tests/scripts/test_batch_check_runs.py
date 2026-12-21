"""batch_check_runs (i1736): the checks of a review brief run beside the submit's whole test run and read by `work batch
brief` at the same head, and what they made thrown away when the submit does not end done."""
import json

import batch_check_runs
import pytest
from backlog_testing import git, work
from plumbing import layout
from review_testing import ok, published, scratch


@pytest.fixture
def counted(batch_repo, tmp_path_factory):
    """batch_repo with one check, which adds a line to the file returned with it each time it runs, kept apart from the
    folders `published` copies over."""
    ran = tmp_path_factory.mktemp("counted") / "ran.txt"
    (batch_repo / "check.py").write_text("print('ran', file=open(%r, 'a'))\n" % str(ran))
    settings = layout.located(batch_repo).delivery
    settings.write_text(settings.read_text().replace("checks = []", 'checks = ["python3 check.py"]'))
    git(batch_repo, "add", "-A")
    git(batch_repo, "commit", "-q", "-m", "a counted check")
    return batch_repo, ran


def test_the_brief_reads_the_runs_made_beside_the_submit(counted):
    repo, ran = counted
    published(repo)
    assert ran.read_text().split() == ["ran"] * 2       # at the head and at the base
    path = ok(work(repo, "batch", "brief", "batch-1")).stdout.strip().splitlines()[-1]
    with open(path) as brief:
        assert "### `python3 check.py`\n\nExit code: 0 (base: 0)" in brief.read()
    assert ran.read_text().split() == ["ran"] * 2


def test_runs_kept_at_another_head_are_run_again(counted):
    repo, ran = counted
    published(repo)
    kept = scratch(repo) / batch_check_runs.KEPT
    kept.write_text(json.dumps(dict(json.loads(kept.read_text()), head="another")))
    ok(work(repo, "batch", "brief", "batch-1"))
    assert ran.read_text().split() == ["ran"] * 3       # at the head alone: the base's are kept once a batch


class Batch:
    name = "batch-1"


@pytest.fixture
def folders(tmp_path, monkeypatch):
    """The folders of the batch's first review, recorded, and of its next, neither made."""
    monkeypatch.setattr(batch_check_runs, "trees_path", lambda root: tmp_path)
    monkeypatch.setattr(batch_check_runs.batch_findings, "reviews", lambda root, name: ["one"])
    return tmp_path / "batch-1-review-1", tmp_path / "batch-1-review-2"


def test_a_submit_not_done_leaves_the_review_folders_as_they_were(folders, tmp_path):
    first, second = folders
    first.mkdir()
    (first / "brief.md").write_text("the first review's")
    (first / batch_check_runs.BASE).write_text("{}")
    with pytest.raises(batch_check_runs.Refused), batch_check_runs.thrown_away(tmp_path, Batch):
        (first / batch_check_runs.BASE).write_text('{"check": 0}')
        second.mkdir()
        (second / batch_check_runs.KEPT).write_text("{}")
        raise batch_check_runs.Refused("the push failed")
    assert (first / batch_check_runs.BASE).read_text() == "{}" and (first / "brief.md").is_file()
    assert not second.exists()


def test_checks_that_cannot_be_run_refuse_no_submit(folders, tmp_path):
    def runs(root, tree, batch, after=None):
        raise batch_check_runs.Refused("[review] checks is not a list of strings")
    with batch_check_runs.beside(tmp_path, tmp_path, Batch, runs):
        pass
    assert not folders[1].exists()
