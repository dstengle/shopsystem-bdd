"""A transcript that cannot be read (b1114): a dangling link or a file removed while it is read, in Claude Code's store,
is passed over by `measure batch` and the batch summary of `work batch merged`, and named in what they print, instead
of crashing them."""
import measure_batch
import measure_batch_read
import measure_batch_show
from batch_summary import merged as summary_merged
from measure_batch_testing import store_rows, write_agent, write_session
from test_measure_batch import merged, store, times  # noqa: F401  (merged, store: the fixtures)
from test_measure_batch_roles import FIGURES


def dangle(path):
    """A symbolic link at `path` to a transcript that no longer exists."""
    path.parent.mkdir(parents=True, exist_ok=True)
    path.symlink_to(path.parent / "gone-elsewhere.jsonl")
    return path


def test_a_dangling_transcript_is_passed_over_and_named(tmp_path):
    write_session(tmp_path, "m", store_rows("m", ["2026-11-05T10:00:00+00:00"]))
    gone = dangle(tmp_path / "m" / "subagents" / "agent-a1.jsonl")
    assert [r.session for r in measure_batch_read.requests_of(tmp_path)] == ["m"]
    assert measure_batch_read.unreadable(tmp_path) == [str(gone)]


def test_a_dangling_transcripts_meta_file_is_passed_over_and_named(tmp_path):
    write_agent(tmp_path, "m", "a2", store_rows("m", ["2026-11-05T10:00:00+00:00"], agent="a2"), agent_type="t")
    gone = dangle(tmp_path / "m" / "subagents" / "agent-a1.meta.json")
    assert measure_batch_read.agent_types(tmp_path) == {"a2": ("t", None)}
    assert measure_batch_read.unreadable(tmp_path) == [str(gone)]


def test_a_dangling_transcript_leaves_a_batchs_figures_and_summary_whole(merged):  # noqa: F811
    project = measure_batch_read.project_dir(merged)
    write_session(project, "m", store_rows("m", [times(merged)[1]]))
    gone = dangle(project / "m" / "subagents" / "agent-a1.jsonl")
    found = measure_batch.figures_of(str(merged), "batch-1")
    assert found["cost"] > 0 and found["unreadable_transcripts"] == [str(gone)]
    said = summary_merged(str(merged), "batch-1")
    assert said[0] == "batch summary of batch-1", said
    assert any(str(gone) in line for line in said[1:]) and "- cost: unknown" not in said, said


def test_the_measurement_summary_names_a_dangling_transcript():
    text = measure_batch_show.summary(dict(FIGURES, unreadable_transcripts=["/store/projects/-repo/x.jsonl"]))
    assert "cannot be read" in text and "/store/projects/-repo/x.jsonl" in text, text
    assert "cannot be read" not in measure_batch_show.summary(FIGURES)
