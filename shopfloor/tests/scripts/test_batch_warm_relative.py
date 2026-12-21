"""i1827: batch_warm's `start` given a relative path, as `work batch merged` run in the context folder gives it, warms the
folder that path names where the session runs, though the detached warming runs in another; and a warming that stops
says why in a line of the shop's cache."""
import batch_pick
import batch_warm
import pytest
import readiness_bar
import readiness_before
import toolchain
from batch_testing import ready_item
from test_batch_pick import SECOND


@pytest.fixture(autouse=True)
def cache(monkeypatch, tmp_path):
    """The warming switched on again (the conftest switches it off, b592), its cache the test's own."""
    monkeypatch.delenv("SHOPSYSTEM_NO_WARM", raising=False)
    monkeypatch.setenv("XDG_CACHE_HOME", str(tmp_path / "cache"))
    return tmp_path / "cache" / "shopsystem-bdd"


def _ended(process, seconds=300):
    assert process is not None and process.wait(timeout=seconds) == 0


@pytest.mark.parametrize("inside", [True, False], ids=["in the base", "in the folder above it"])
def test_a_relative_path_keeps_the_states_of_the_base(ready_repo, monkeypatch, cache, inside):
    toolchain.require()
    ready_item(ready_repo, "b1", "Item b1", SECOND, size="small")
    monkeypatch.chdir(ready_repo if inside else ready_repo.parent)
    _ended(batch_warm.start("." if inside else ready_repo.name))
    assert not (cache / "warming.log").exists(), (cache / "warming.log").read_text()
    with batch_warm.copied(ready_repo) as copy:
        assert readiness_before.get(copy, readiness_before.key(copy)) is not None
    computed, real = [], readiness_bar._laid
    monkeypatch.setattr(readiness_bar, "_laid", lambda *a: computed.append(a) or real(*a))
    found = batch_pick.pick(ready_repo)
    assert [i.name for i in found.picked] == ["b1"], (found.returned, found.left_out)
    assert computed == []


@pytest.mark.parametrize("task", [False, True])
def test_a_folder_that_is_no_context_is_said_in_the_cache(tmp_path, cache, task):
    empty = tmp_path / "empty"
    empty.mkdir()
    _ended(batch_warm.start(empty, task=task))
    (line,) = (cache / "warming.log").read_text().splitlines()
    assert "%s: it is no context of a shop" % empty in line
    assert not (cache / "readiness").exists()


def test_a_warming_that_fails_is_said_in_the_cache(tmp_path, monkeypatch, cache):
    monkeypatch.setattr(batch_warm, "warm", lambda _root: 1 / 0)
    monkeypatch.setattr(batch_warm.layout, "holds_context", lambda _folder: True)
    batch_warm.run(tmp_path)
    (line,) = (cache / "warming.log").read_text().splitlines()
    assert "%s: ZeroDivisionError: division by zero" % tmp_path in line
