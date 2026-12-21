"""spec_apply's `apply` parses the lines of the state it laid side by side (i1797): by spec_prefetch's pool, of the size
its caller gives, before the specification is prepared, so that no line is parsed in the applying process."""
import backlog_items
import spec_apply
import spec_grammar4
import spec_prefetch
import toolchain
from batch_testing import ready_item
from test_batch_pick import SECOND


def test_apply_parses_the_laid_lines_by_the_pool_before_it_prepares(ready_repo, monkeypatch, tmp_path):
    toolchain.require()
    monkeypatch.setenv("XDG_CACHE_HOME", str(tmp_path / "cache"))
    ready_item(ready_repo, "b1", "Exit", SECOND)
    pools, prepare, here, inside = [], spec_apply.prepare, [], []

    def pooled(jobs, processes, pgf_path, words):
        """The pool's workers stood in for in this process, its parses not counted as the applying process's: a
        worker that fails under a loaded machine falls back to the serial parse by design (the real pool's test is
        test_readiness_speed's)."""
        pools.append((sorted(line for _, line, _ in jobs), processes))
        inside.append(True)
        for k in range(processes):
            spec_prefetch._work({"pgf": pgf_path, "sha": jobs[0][0], "words": sorted(words),
                                 "jobs": [(line, slot) for _, line, slot in jobs[k::processes]]})
        inside.clear()

    def prepared(tree, *rest):
        lines = spec_prefetch.texts(tree)
        assert SECOND in lines and spec_prefetch.misses(tree, lines) == []
        assert pools == [(sorted(lines), 2)]
        return prepare(tree, *rest)
    trees = spec_grammar4._gf_trees

    def parsed(*args):
        if not inside:
            here.append(args[2])
        return trees(*args)
    monkeypatch.setattr(spec_prefetch, "_pool", pooled)
    monkeypatch.setattr(spec_apply, "prepare", prepared)
    monkeypatch.setattr(spec_grammar4, "_gf_trees", parsed)
    reply = spec_apply.apply(ready_repo, [backlog_items.find(ready_repo, "b1")], processes=2)
    assert reply.outcome == "done" and pools
    assert here == []
