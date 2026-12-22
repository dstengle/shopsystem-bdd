"""batch_watched and batch_route_watched (reviews r48, r49, r51, r52, batches r566, r567, i1840): the context checks of a shop, which
of them a batch's changes reach, what a refusal names of several and which task each is laid to; what the scenarios of
one check and one task do not tell apart."""
import subprocess

import backlog_testing  # noqa: F401  (the scripts directory on the path)
import batch_queries
import batch_refusals
import batch_rerun
import batch_route  # noqa: F401  (every routing decision registered)
import batch_route_build
import batch_timings
import batch_watched
import delivery_settings
import langgraph_prompts
import pytest
from batch_plan import Batch, Task
from plumbing import layout, shop_layout, toml_edit
from plumbing.shop_files import Refused

RUN = "python3 -c \"import sys; print('FAILED t.py::%s - boom'); sys.exit(1)\""


def git(root, *args):
    return subprocess.run(["git", "-c", "user.name=a", "-c", "user.email=a@example.com", *args], cwd=root, check=True,
                          capture_output=True, text=True).stdout.strip()


def commit(root, path, item):
    where = root / path
    where.parent.mkdir(parents=True, exist_ok=True)
    where.write_text(where.read_text() + "more\n" if where.is_file() else "made\n")
    git(root, "add", "-A")
    git(root, "commit", "-q", "-m", "change %s\n\nItem: %s" % (path, item))


@pytest.fixture
def shop(tmp_path):
    """A repository of three contexts, `one` on a batch's branch: `write(checks)` gives `two` and `three` theirs."""
    git(tmp_path, "init", "-q", "-b", "main")
    shop_layout.file(tmp_path).write_text(shop_layout.render({"one": "one", "two": "two", "three": "three"}))

    def write(**checks):
        for name in ("one", "two", "three"):
            settings = layout.default(tmp_path / name).delivery
            settings.parent.mkdir(parents=True, exist_ok=True)
            settings.write_text(toml_edit.with_key("", ("context_checks",), ("c",), checks[name]) if name in checks else "")
        git(tmp_path, "add", "-A")
        git(tmp_path, "commit", "-q", "-m", "the shop")
        forked = git(tmp_path, "rev-parse", "HEAD")
        git(tmp_path, "checkout", "-q", "-b", "batch-1")
        tasks = [Task("t%d" % k, "i%d" % k, "done", "batch-1") for k in (1, 2)]
        return tmp_path / "one", Batch("batch-1", "batch/x/batch-1", "building", "main", forked, "batch-1", None, tasks)
    return write


def own():
    return ["own"]


def test_only_the_checks_that_watch_a_changed_file_run(shop):
    root, batch = shop(two={"watches": ["one/src"], "tests": RUN % "two"},
                       three={"watches": ["one/src/page*.py", "one/docs"], "tests": RUN % "three"})
    commit(root.parent, "one/other/page.py", "i1")
    assert batch_watched.tested(root, root, batch, "review", own) == ["own"]
    assert batch_timings.of(root, "batch-1") == []
    commit(root.parent, "one/src/deep/page.py", "i1")     # below the folder, and no match of the glob
    with pytest.raises(Refused) as refused:
        batch_watched.tested(root, root, batch, "review", own)
    assert refused.value.names == ["context name:two", "file:one/src/deep/page.py", "test:two/t.py::two",
                                   "failure:FAILED t.py::two - boom"]
    assert [(e["context"], e["passed"]) for e in batch_timings.of(root, "batch-1")] == [("two", False)]
    assert batch_watched.kept(root, batch) == ["two/t.py::two"]


def test_the_batch_s_own_refusal_comes_first_and_keeps_its_names(shop):
    root, batch = shop(two={"watches": ["one/src"], "tests": RUN % "two"})
    commit(root.parent, "one/src/a.py", "i1")

    def broke():
        raise Refused("own broke", reason=batch_watched.BREAKING, names=["scenario:s", "failure:f"])
    with pytest.raises(Refused) as refused:
        batch_watched.tested(root, root, batch, "review", broke)
    assert str(refused.value).startswith("own broke\n") and refused.value.reason == batch_watched.BREAKING
    assert refused.value.names[:3] == ["scenario:s", "failure:f", "context name:two"]
    assert batch_watched.groups(refused.value.names) == []      # a scenario broke: no repair of r566


def test_a_check_that_names_no_test_is_refused_with_no_breaking_scenario(shop):
    root, batch = shop(two={"watches": ["one/src"], "tests": "no-such-program"})
    commit(root.parent, "one/src/a.py", "i1")
    with pytest.raises(Refused, match="names no test that broke") as refused:
        batch_watched.tested(root, root, batch, "review", own)
    assert refused.value.reason != batch_watched.BREAKING


def test_a_check_that_holds_forgets_the_tests_that_broke(shop):
    root, batch = shop(two={"watches": ["one/src"], "tests": "python3 -c pass"})
    commit(root.parent, "one/src/a.py", "i1")
    batch_rerun.keep(root, "batch-1.watched", ["two/t.py::two"])
    assert batch_watched.tested(root, root, batch, "review", own) == ["own"]
    assert batch_watched.kept(root, batch) == []
    assert [(e["context"], e["passed"]) for e in batch_timings.of(root, "batch-1")] == [("two", True)]


@pytest.mark.parametrize("value", ({"watches": [], "tests": "x"}, {"watches": ["../a"], "tests": "x"},
                                   {"watches": ["/a"], "tests": "x"}, {"watches": ["a"]},
                                   {"watches": ["a"], "tests": " "}))
def test_a_setting_out_of_the_form_is_refused_naming_it(shop, value):
    root, batch = shop(two=value)
    text = layout.default(root.parent / "two").delivery.read_text()
    assert delivery_settings.problems(text) == ["context_checks.c"]
    with pytest.raises(Refused) as refused:
        batch_watched.tested(root, root, batch, "review", own)
    assert refused.value.names == ["setting:context_checks.c"]


def test_each_task_is_repaired_for_the_checks_its_own_change_breaks_then_its_item_parked(shop, monkeypatch):
    root, batch = shop()
    commit(root.parent, "one/a.py", "i1")
    commit(root.parent, "one/b.py", "i2")
    monkeypatch.setattr(batch_queries, "tasks", lambda *_: batch.tasks)
    monkeypatch.setattr(batch_refusals, "kept", lambda *_: {"reason": "why", "count": 2})
    run = batch_route_build.Run(root, batch, reasons=[batch_watched.BREAKING], names=[
        "context name:two", "file:one/a.py", "test:two/t.py::a", "failure:A",
        "context name:three", "file:one/b.py", "file:one/a.py", "test:three/t.py::b", "failure:B"])

    def decide(line):
        return next(d for d in batch_route_build.DECISIONS if d.line == line).decide(run)
    assert [(r["task"], r["file"], r["test"], r["failure"]) for r in decide("batches#r566")] == [
        ("t1", ["one/a.py"], ["two/t.py::a", "three/t.py::b"], ["A", "B"]),
        ("t2", ["one/b.py"], ["three/t.py::b"], ["B"])]
    assert decide("batches#r567") is None
    monkeypatch.setattr(batch_refusals, "kept", lambda *_: {"reason": "why", "count": 3})
    assert decide("batches#r566") is None
    assert [r["item"] for r in decide("batches#r567")] == ["i1", "i2"]


def test_the_repair_is_asked_with_the_tests_the_files_and_the_failures():
    because = {"node": "batches.submit", "outcome": "refused", "reason": batch_watched.BREAKING, "errors": []}
    said = langgraph_prompts.prompt_of("implementers.repair", {
        "batch": "batch-7", "task": "t2", "item": "i9", "branch": "batch-7-i9", "file": ["one/a.py"], "scenario": [],
        "test": ["two/t.py::a"], "failure": ["boom"], "batch brief": "/b/brief.md"}, because, "/ctx")
    assert 'on batch-7-i9 touches one/a.py, which another bounded context' in said and '["two/t.py::a"]' in said
    assert "Each one's failure:\n\nboom" in said and "The batch brief is /b/brief.md." in said
    assert "whole-suite run" not in said
