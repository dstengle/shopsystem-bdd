"""review_reply's `found` (b1005, batches r219-r222): a pr-reviewer dispatch naming the brief is its reply only when it
follows the brief, started after the brief was written and finished; a dispatch still running, or one started before
the brief, as on an earlier brief written to the same path, is none."""
import datetime
import json
import os

import backlog_testing  # noqa: F401  (the scripts directory on the path)
import measure_batch_read
import pytest
import review_reply

WRITTEN = datetime.datetime(2026, 11, 5, 10, 0, tzinfo=datetime.UTC)


@pytest.fixture
def brief(tmp_path, monkeypatch):
    """A brief written at WRITTEN in a repository whose store is the test's own."""
    monkeypatch.setenv("CLAUDE_CONFIG_DIR", str(tmp_path / "store"))
    (tmp_path / "repo").mkdir()
    path = tmp_path / "repo" / "brief.md"
    path.write_text("# The review\n")
    os.utime(path, (WRITTEN.timestamp(), WRITTEN.timestamp()))
    return path


def dispatch(brief, agent, minutes, meta=None, stop="end_turn"):
    """A pr-reviewer transcript naming `brief`, started `minutes` after it was written, its last row ending with
    `stop`, and its meta file `meta`."""
    where = measure_batch_read.project_dir(brief.parent) / "s-1" / "subagents"
    where.mkdir(parents=True, exist_ok=True)
    at = (WRITTEN + datetime.timedelta(minutes=minutes)).isoformat()
    rows = [{"type": "user", "timestamp": at, "message": {"role": "user", "content": "Review %s" % brief}},
            {"type": "assistant", "timestamp": at, "message": {"role": "assistant", "stop_reason": stop,
                                                               "content": [{"type": "text", "text": "## Verdict"}]}}]
    path = where / ("agent-%s.jsonl" % agent)
    path.write_text("".join(json.dumps(r) + "\n" for r in rows))
    data = {"agentType": "shopsystem-bdd:pr-reviewer"}
    data.update(meta or {})
    (where / ("agent-%s.meta.json" % agent)).write_text(json.dumps(data))
    return path


def test_a_finished_dispatch_started_after_the_brief_is_its_reply(brief):
    path = dispatch(brief, "a1", 5, {"finished": True}, stop="tool_use")
    assert review_reply.found(brief.parent, brief) == path


def test_a_dispatch_whose_last_row_ended_its_turn_is_finished(brief):
    path = dispatch(brief, "a1", 5)
    assert review_reply.found(brief.parent, brief) == path


def test_a_dispatch_still_running_is_no_reply(brief):
    dispatch(brief, "a1", 5, stop="tool_use")
    assert review_reply.found(brief.parent, brief) is None


def test_a_dispatch_started_before_the_brief_is_no_reply(brief):
    dispatch(brief, "a1", -5, {"finished": True})
    assert review_reply.found(brief.parent, brief) is None
