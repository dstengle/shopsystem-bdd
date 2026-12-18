"""i1732: `work batch start` starts the warming of each task's worktree (batch_warm's `warm_task`), detached and never
waited on, so that the task's first `work batch done` finds the laid state's grammar 4 and step grammar compiled and
its live lines parsed; a done started before the warming ends still works."""
import time

import batch_start
import batch_warm
import pytest
import spec_gf
import spec_grammar4
import spec_parse_cache
import spec_prefetch
import spec_rgl
import spec_rgl_steps
import toolchain
from backlog_testing import work
from batch_git import tree_path
from batch_testing import ready_item
from test_backlog_lines import ABANDON
from test_batch_pick import SECOND
from test_batch_tasks import build, resumed


@pytest.fixture
def warmed(batch_repo, monkeypatch, tmp_path):
    """A batch of two tasks opened with the warming switched on (the conftest switches it off, b592), its cache under
    `tmp_path`; (the repository, the cache)."""
    toolchain.require()
    monkeypatch.delenv("SHOPSYSTEM_NO_WARM", raising=False)
    cache = tmp_path / "cache"
    monkeypatch.setenv("XDG_CACHE_HOME", str(cache))
    ready_item(batch_repo, "b1", "Abandon", ABANDON, value="high-value", urgency="high-urgency", size="small")
    ready_item(batch_repo, "b2", "Exit", SECOND)
    done = work(batch_repo, "batch", "start")
    assert done.returncode == 0, done.stderr
    return batch_repo, cache


def _unparsed(tree):
    """The live lines of `tree` whose parse the cache does not hold, looked up without compiling anything."""
    vocab, _, name = spec_grammar4._context(tree)
    words = {w.replace(" ", spec_rgl.TOKEN) for w in vocab.words}
    return [line for line in spec_prefetch.texts(tree) if spec_parse_cache.get(name, spec_grammar4.GRAMMAR,
            spec_parse_cache.key(name, spec_grammar4.GRAMMAR, spec_gf.gf_text(spec_gf.tokenise(line)), words,
                                 spec_grammar4.LIMIT)) is None]


def _steps_compiled(cache):
    return list((cache / "shopsystem-bdd").rglob("%s.pgf" % spec_rgl_steps.GRAMMAR))


def _warm(trees, cache, seconds=300):
    """Wait for the detached warmings of `trees`: the step grammar is their last write, every line parsed before it."""
    end = time.monotonic() + seconds
    while time.monotonic() < end:
        if _steps_compiled(cache) and not any(_unparsed(t) for t in trees):
            return
        time.sleep(0.5)
    pytest.fail("the warming of the task worktrees did not end in %d s" % seconds)


def test_start_warms_each_task_worktree(warmed):
    repo, cache = warmed
    trees = [tree_path(repo, "batch-1-t%d" % k) for k in (1, 2)]
    _warm(trees, cache)
    for tree in trees:
        _, _, name = spec_grammar4._context(tree)
        assert (spec_gf.cache() / name / ("%s.pgf" % spec_grammar4.GRAMMAR)).is_file()
        assert spec_prefetch.texts(tree) and _unparsed(tree) == []
    assert _steps_compiled(cache)


def test_warm_task_compiles_both_grammars_and_parses_every_line(ready_repo, monkeypatch, tmp_path):
    toolchain.require()
    cache = tmp_path / "cache"
    monkeypatch.setenv("XDG_CACHE_HOME", str(cache))
    # no grammar loaded in this process: one an earlier test loaded from another cache would not be compiled into this
    for module, memo in ((spec_rgl_steps, "_loaded"), (spec_rgl_steps, "_by_context"), (spec_grammar4, "_loaded")):
        monkeypatch.setattr(module, memo, {})
    assert _unparsed(ready_repo)
    batch_warm.warm_task(ready_repo)
    _, _, name = spec_grammar4._context(ready_repo)
    assert (spec_gf.cache() / name / ("%s.pgf" % spec_grammar4.GRAMMAR)).is_file()
    assert _unparsed(ready_repo) == [] and _steps_compiled(cache)


def test_a_done_started_before_the_warming_ends_works(warmed):
    repo, cache = warmed
    resumed(repo)
    build(repo, "t1", "b1", ["r5"])
    done = work(repo, "batch", "done", "batch-1", "t1")
    assert done.returncode == 0, done.stdout + done.stderr
    _warm([tree_path(repo, "batch-1-t1")], cache)


def test_start_starts_a_warming_of_each_kept_task_worktree(batch_repo, monkeypatch, tmp_path):
    toolchain.require()
    monkeypatch.setenv("XDG_CACHE_HOME", str(tmp_path / "cache"))
    ready_item(batch_repo, "b1", "Abandon", ABANDON, value="high-value", urgency="high-urgency", size="small")
    ready_item(batch_repo, "b2", "Exit", SECOND)
    started = []
    monkeypatch.setattr(batch_warm, "start", lambda root, task=False: started.append((root, task)))
    batch, _ = batch_start.start(batch_repo)
    assert batch is not None and len(batch.tasks) == 2
    assert started == [(tree_path(batch_repo, "batch-1-t%d" % k), True) for k in (1, 2)]


def test_no_warming_is_started_while_it_is_switched_off(monkeypatch, tmp_path):
    monkeypatch.setenv("SHOPSYSTEM_NO_WARM", "1")
    assert batch_warm.start(tmp_path, task=True) is None
