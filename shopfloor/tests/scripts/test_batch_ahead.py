"""batch_ahead (i1797): the grammar states the next pick checks, found as the pick goes over the ready items and prepared
side by side, so that the pick compiles no grammar and parses no line; one that fails stops nothing; and the warming
after a merge (batch_warm) prepares them too."""
import backlog_items
import batch_ahead
import batch_pick
import batch_warm
import pytest
import spec_apply
import spec_gf
import spec_grammar4
import spec_prefetch
import spec_rgl_steps
from backlog_testing import git, work, write_item
from plumbing import layout
from plumbing.shop_refused import Refused
from test_batch_pick import size
from test_batch_start import ARCHIVE
from test_readiness_speed import ADDS, LINE, MODEL, TERM, modelled  # noqa: F401  (the fixture)

NOUN = "- **scrap** (noun) → object scrap. A torn piece of a note."
OBJECT = "object scrap"


def ready(repo, name, *pieces, **fields):
    """A `ready` item `name` with the go-ahead that holds the `pieces`, each the arguments of a `work line` of it."""
    write_item(repo, name, title="Item %s" % name, status="shaped",
               **{"go_ahead": "granted", "value": "high-value","urgency": "high-urgency", "size": "small", **fields})
    for args in pieces:
        done = work(repo, "line", name, *args)
        assert done.returncode == 0, done.stderr
    path = layout.located(repo).backlog / ("%s.md" % name)
    path.write_text(path.read_text().replace("status: shaped", "status: ready", 1))
    git(repo, "add", "-A")
    git(repo, "commit", "-q", "--allow-empty", "-m", "%s ready" % name)


PIN = (("--into", "notebook", "--model", MODEL), ("--into", "notebook", "--term", TERM), ("--into", "notebook", LINE),
       ("--expose", "notes.pin"))
SCRAP = (("--into", "notebook", "--model", OBJECT), ("--into", "notebook", "--term", NOUN), ("--into", "notebook", ARCHIVE))


@pytest.fixture
def repo(modelled, monkeypatch, tmp_path):  # noqa: F811
    """The domain-model fixture's repository, its cache of the test's own and no grammar loaded in this process."""
    monkeypatch.setenv("XDG_CACHE_HOME", str(tmp_path / "cache"))
    for module, memo in ((spec_rgl_steps, "_loaded"), (spec_rgl_steps, "_by_context"), (spec_grammar4, "_loaded")):
        monkeypatch.setattr(module, memo, {})
    return modelled


def test_the_states_are_each_adding_item_alone_and_laid_over_those_before_it(repo):
    ready(repo, "b2", *PIN)
    ready(repo, "b3", ("--into", "notebook", ADDS), value="medium-value")
    ready(repo, "b4", *SCRAP, value="low-value")
    assert batch_ahead.states(repo) == [["b2"], ["b4"], ["b2", "b3", "b4"]]
    size(repo, 2)
    assert batch_ahead.states(repo) == [["b2"]]


def test_the_states_leave_out_an_item_the_pick_passes_over(repo):
    ready(repo, "b2", *PIN, depends_on="b1")          # b1 is shaped: b2 is blocked
    ready(repo, "b4", *SCRAP, value="low-value")
    ready(repo, "b5", *PIN, go_ahead="")
    assert batch_ahead.states(repo) == [["b4"]]


def test_the_pick_after_the_warming_of_a_merge_compiles_and_parses_nothing(repo, monkeypatch):
    ready(repo, "b2", *PIN)
    ready(repo, "b4", *SCRAP, value="low-value")
    batch_warm.warm(repo)
    compiled, parsed, compile_, trees = [], [], spec_gf.compile, spec_grammar4._gf_trees
    monkeypatch.setattr(spec_gf, "compile", lambda *a, **k: compiled.append(a[2]) or compile_(*a, **k))
    monkeypatch.setattr(spec_grammar4, "_gf_trees", lambda *a: parsed.append(a[2]) or trees(*a))
    found = batch_pick.pick(repo)
    assert [i.name for i in found.picked] == ["b2", "b4"], (found.returned, found.left_out)
    assert (compiled, parsed) == ([], [])


def test_a_state_that_fails_stops_nothing(repo):
    ready(repo, "b2", *PIN)
    path = layout.located(repo).backlog / "b2.md"
    path.write_text(path.read_text().replace(MODEL.splitlines()[1], "  operation (note)  outcomes: done"))
    git(repo, "commit", "-qam", "a model line that is none")
    ready(repo, "b4", *SCRAP, value="low-value")
    assert batch_ahead.states(repo) == [["b2"], ["b4"], ["b2", "b4"]]
    batch_ahead.prepared(repo)
    with batch_warm.copied(repo) as tree:       # b4's alone, prepared though b2's could not be
        spec_apply.lay(tree, backlog_items.find(repo, "b4"))
        sha = spec_grammar4._context(tree)[2]
        assert (spec_gf.cache() / sha / ("%s.pgf" % spec_grammar4.GRAMMAR)).is_file()
        assert spec_prefetch.misses(tree, spec_prefetch.texts(tree)) == []
    with pytest.raises(Refused, match="an operation is"):       # the pick says why
        batch_pick.pick(repo)
