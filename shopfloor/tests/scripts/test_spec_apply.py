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
    pools, pool, prepare, here = [], spec_prefetch._pool, spec_apply.prepare, []

    def pooled(jobs, processes, *rest):
        pools.append((sorted(line for _, line, _ in jobs), processes))
        return pool(jobs, processes, *rest)

    def prepared(tree, *rest):
        lines = spec_prefetch.texts(tree)
        assert SECOND in lines and spec_prefetch.misses(tree, lines) == []
        assert pools == [(sorted(lines), 2)]
        return prepare(tree, *rest)
    trees = spec_grammar4._gf_trees
    monkeypatch.setattr(spec_prefetch, "_pool", pooled)
    monkeypatch.setattr(spec_apply, "prepare", prepared)
    monkeypatch.setattr(spec_grammar4, "_gf_trees", lambda *a: here.append(a[2]) or trees(*a))
    reply = spec_apply.apply(ready_repo, [backlog_items.find(ready_repo, "b1")], processes=2)
    assert reply.outcome == "done" and pools
    assert here == []
