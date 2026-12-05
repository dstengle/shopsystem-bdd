"""`measure batch` and `work batch merged` (through measure_batch's `figures_of`) of a context below the git top (b1077):
sessions run at the shop's root, the git top, so with no `--sessions` the transcripts are read from the context
folder's project directory in Claude Code's store when it has any, else from the git top's."""
import subprocess

import measure_batch
import measure_batch_read
import pytest
from measure_batch_testing import store_rows, write_session
from plumbing import layout
from test_measure_batch import merged, store, times  # noqa: F401  (merged, store: the fixtures)


@pytest.fixture
def below(tmp_path, monkeypatch):
    """A git repository whose context folder `ctx` is below its top, and a store of the test's own."""
    monkeypatch.setenv("CLAUDE_CONFIG_DIR", str(tmp_path / "store"))
    top = tmp_path / "top"
    (top / "ctx").mkdir(parents=True)
    subprocess.run(["git", "init", "-q", str(top)], check=True, capture_output=True)
    return top


def test_a_context_with_no_transcripts_reads_the_git_tops(below):
    write_session(measure_batch_read.project_dir(below), "s", store_rows("s", ["2026-11-05T10:00:00+00:00"]))
    assert measure_batch_read.sessions_dir(below / "ctx") == measure_batch_read.project_dir(below)


def test_the_context_folders_own_transcripts_come_first(below):
    for where in (below, below / "ctx"):
        write_session(measure_batch_read.project_dir(where), "s", store_rows("s", ["2026-11-05T10:00:00+00:00"]))
    assert measure_batch_read.sessions_dir(below / "ctx") == measure_batch_read.project_dir(below / "ctx")


def test_with_no_transcripts_anywhere_the_context_folders_is_named(below):
    assert measure_batch_read.sessions_dir(below / "ctx") == measure_batch_read.project_dir(below / "ctx")


def test_a_batch_of_a_context_below_the_top_is_measured_from_the_tops_sessions(merged, tmp_path, monkeypatch):  # noqa: F811
    """The merged batch's repository is its own git top; its top is taken as a folder above it, which holds the only
    transcripts: the cost is above 0."""
    top = tmp_path / "shop-root"
    top.mkdir()
    monkeypatch.setattr(layout, "top_level", lambda start: top)
    write_session(measure_batch_read.project_dir(top), "m", store_rows("m", [times(merged)[1]]))
    found = measure_batch.figures_of(str(merged), "batch-1")
    assert found["sessions_from"] == str(measure_batch_read.project_dir(top))
    assert found["cost"] > 0
