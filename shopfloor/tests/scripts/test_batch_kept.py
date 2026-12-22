"""A task's kept changes that join a requirement to an operation (batch_kept's `joining`, batches r524): its own commits
and what a merge's author wrote are judged, never what the merge brings in from another task's branch (batch-537)."""
import subprocess

import pytest

import batch_kept

CAPABILITY = "spec/capabilities/batches.md"


@pytest.fixture
def repo(tmp_path):
    def git(*args):
        return subprocess.run(["git", "-c", "user.name=t", "-c", "user.email=t@example.org", *args], cwd=tmp_path,
                              check=True, capture_output=True, text=True).stdout.strip()

    def commit(subject, text):
        (tmp_path / CAPABILITY).write_text(text)
        git("add", "-A")
        git("commit", "-q", "-m", subject)

    git("init", "-q", "-b", "main")
    (tmp_path / CAPABILITY).parent.mkdir(parents=True)
    (tmp_path / "spec" / "index.md").write_text("---\nid: bounded-context/example.org/notes\n---\n")
    commit("base", "a\nb\nc\nd\ne\n")
    git("checkout", "-q", "-b", "other")
    commit('batch-1: the requirement lines of i1 "One"', "a\ngraph: batches.run\nb\nc\nd\ne\n")
    git("checkout", "-q", "-b", "mine", "main")
    return tmp_path, git, commit


def found(repo):
    return [entry.split(" ", 1)[1] for entry in batch_kept.joining(repo[0], "main", "mine", "batch-1")]


def test_a_graph_line_a_merge_brings_in_is_not_the_tasks(repo):
    _, git, commit = repo
    commit("work", "a\nb\nc\nd\nE\n")
    git("merge", "-q", "--no-ff", "-m", "other merged", "other")
    assert "graph:" in (repo[0] / CAPABILITY).read_text()
    assert found(repo) == []


def test_a_graph_line_a_commit_of_the_task_writes_is_found(repo):
    repo[2]("by hand", "a\nb\nc\nd\ngraph: batches.run\ne\n")
    assert found(repo) == ['"by hand"']


def test_a_graph_line_a_merge_itself_writes_is_found(repo):
    _, git, commit = repo
    commit("work", "a\nb\nc\nd\nE\n")
    git("merge", "-q", "--no-ff", "--no-commit", "other")
    commit("other merged", "a\ngraph: batches.run\nb\nc\nd\ngraph: batches.start\nE\n")
    assert found(repo) == ['"other merged"']


def test_an_amends_apply_is_not_found(repo):
    repo[2]('batch-1: the requirement lines of i2 "Two" amended', "a\nb\ngraph: batches.run\nc\nd\ne\n")
    assert found(repo) == []
