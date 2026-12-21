"""batch_ahead (i1797, i1814): the states the next pick checks, each item alone and all of them together, taken from the
pick's own walk and checked by the bar side by side, so that the pick computes none, compiles no grammar and parses no
line; one that fails stops nothing; no lock file stays behind; and the warming after a merge (batch_warm) and after a
go-ahead checks them too."""
import backlog_go_ahead
import backlog_items
import backlog_moves
import batch_ahead
import batch_pick
import batch_plan
import batch_warm
import pytest
import readiness_bar
import readiness_before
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
    """The domain-model fixture's repository, its cache of the test's own, the bar's results in it as in the processes
    batch_ahead starts, and no grammar loaded in this process."""
    monkeypatch.setenv("XDG_CACHE_HOME", str(tmp_path / "cache"))
    monkeypatch.setattr(readiness_before, "_base", lambda: tmp_path / "cache" / "shopsystem-bdd" / "readiness")
    for module, memo in ((spec_rgl_steps, "_loaded"), (spec_rgl_steps, "_by_context"), (spec_grammar4, "_loaded")):
        monkeypatch.setattr(module, memo, {})
    return modelled


@pytest.fixture
def computed(monkeypatch):
    """The names of the items of each state the bar computes in this process, none read."""
    out, real = [], readiness_bar._laid
    monkeypatch.setattr(readiness_bar, "_laid",
                        lambda copy, parts, *a: out.append([i.name for i, _ in parts]) or real(copy, parts, *a))
    return out


def test_the_states_are_each_item_alone_and_all_of_them_together(repo):
    ready(repo, "b2", *PIN)
    ready(repo, "b3", ("--into", "notebook", ADDS), value="medium-value")
    ready(repo, "b4", *SCRAP, value="low-value")
    assert batch_ahead.states(repo) == [["b2"], ["b3"], ["b4"], ["b2", "b3", "b4"]]
    size(repo, 1)
    assert batch_ahead.states(repo) == [["b2"]]


def test_the_states_leave_out_an_item_the_pick_passes_over(repo):
    ready(repo, "b2", *PIN, depends_on="b1")          # b1 is shaped: b2 is blocked
    ready(repo, "b4", *SCRAP, value="low-value")
    ready(repo, "b5", *PIN, go_ahead="")
    assert batch_ahead.states(repo) == [["b4"]]


def test_the_pick_after_the_warming_of_a_merge_computes_compiles_and_parses_nothing(repo, computed, monkeypatch):
    ready(repo, "b2", *PIN)
    ready(repo, "b3", ("--into", "notebook", ADDS), value="medium-value")
    ready(repo, "b4", *SCRAP, value="low-value")
    batch_warm.warm(repo)
    compiled, parsed, compile_, trees = [], [], spec_gf.compile, spec_grammar4._gf_trees
    monkeypatch.setattr(spec_gf, "compile", lambda *a, **k: compiled.append(a[2]) or compile_(*a, **k))
    monkeypatch.setattr(spec_grammar4, "_gf_trees", lambda *a: parsed.append(a[2]) or trees(*a))
    found = batch_pick.pick(repo)
    assert [i.name for i in found.picked] == ["b2", "b3", "b4"], (found.returned, found.left_out)
    assert (computed, compiled, parsed) == ([], [], [])
    assert list((repo.parent / "cache").rglob(".ahead-*")) == []
    assert list(readiness_before._base().rglob(".lock-*")) == []


def test_only_the_state_of_all_together_is_left_once_each_item_was_readied(repo, monkeypatch):
    ready(repo, "b2", *PIN)
    ready(repo, "b4", *SCRAP, value="low-value")
    for name in ("b2", "b4"):
        done = work(repo, "ready", name)
        assert done.returncode == 0, done.stderr
    started, popen = [], batch_ahead.subprocess.Popen
    monkeypatch.setattr(batch_ahead.subprocess, "Popen", lambda argv, **k: (
        started.append(argv[1]) if argv[1].endswith("batch_ahead.py") else None) or popen(argv, **k))
    batch_ahead.prepared(repo)
    assert len(started) == 1
    batch_ahead.prepared(repo)          # all kept now
    assert len(started) == 1


def test_the_states_are_numbered_past_a_batch_awaiting_its_merge(repo, computed, monkeypatch):
    ready(repo, "b2", ("--into", "notebook", ADDS))
    own = batch_ahead._states(repo)[0][0].sections["Requirements"]
    path = layout.located(repo).backlog / "b2.md"
    waiting = layout.located(repo).backlog / "b7.md"
    waiting.write_text(path.read_text().replace("status: ready", "status: in-batch").replace("/b2\n", "/b7\n"))
    batch = batch_plan.Batch(name="batch-1", ident="batch/x/batch-1", status="awaiting-merge", base="main",
                             forked_from="0", branch="batch-1", pull_request=None,
                             tasks=[batch_plan.Task("t1", "b7", "done", "batch-1-b7")])
    monkeypatch.setattr(batch_plan, "batches", lambda root: [batch])
    (item,), = batch_ahead._states(repo)
    assert item.sections["Requirements"] != own
    batch_ahead.prepared(repo)
    found = batch_pick.pick(repo)
    assert found.picked[0].sections["Requirements"] == item.sections["Requirements"]
    assert computed == []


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


def test_a_go_ahead_given_starts_the_warming_and_one_withdrawn_does_not(repo, monkeypatch):
    started = []
    monkeypatch.setattr(batch_warm, "start", lambda root: started.append(root))
    ready(repo, "b2", *PIN, go_ahead="")
    backlog_go_ahead.set_go_ahead(repo, "b2", "granted")
    assert started == [repo.resolve()]
    backlog_go_ahead.set_go_ahead(repo, "b2", "granted")        # it has it already
    backlog_go_ahead.set_go_ahead(repo, "b2", "withheld")
    assert len(started) == 1


def test_an_item_readied_with_its_go_ahead_starts_the_warming_and_one_without_does_not(repo, monkeypatch):
    started = []
    monkeypatch.setattr(batch_warm, "start", lambda root: started.append(root))
    for name, go_ahead in (("b2", ""), ("b3", "granted")):
        write_item(repo, name, status="shaped", go_ahead=go_ahead)
        assert work(repo, "line", name, "--into", "notebook", ADDS).returncode == 0
    backlog_moves.ready(repo, "b2")
    assert started == []
    backlog_moves.ready(repo, "b3")
    assert started == [repo.resolve()]
