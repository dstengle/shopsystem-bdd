"""readiness_kept (i1814): the bar's result of one laid state is kept on disk, read while the base and the item are
unchanged, computed again when either changes or the file cannot be read, and never kept when the solver did not
finish; its lock lets one process compute at a time and leaves no file."""
import copy as copies
import threading
import time

import readiness_bar
import readiness_before
import readiness_kept
from backlog_testing import work
from plumbing import layout
from test_readiness_speed import ADDS, BROKEN, item, modelled  # noqa: F401  (the fixture)


def _computed(monkeypatch):
    out, real = [], readiness_bar._laid
    monkeypatch.setattr(readiness_bar, "_laid", lambda *a: out.append(1) or real(*a))
    return out


def test_a_result_is_read_until_the_base_or_the_item_changes(modelled, monkeypatch):  # noqa: F811
    computed = _computed(monkeypatch)
    first = readiness_bar.check(modelled, item(modelled))
    assert readiness_bar.check(modelled, item(modelled)) == first and len(computed) == 1
    path = layout.located(modelled).capability("notebook")
    path.write_text(path.read_text() + "\n")
    readiness_bar.check(modelled, item(modelled))
    assert len(computed) == 2
    assert work(modelled, "line", "b1", "--into", "notebook", ADDS).returncode == 0
    readiness_bar.check(modelled, item(modelled))
    assert len(computed) == 3


def test_the_check_of_work_ready_is_read_by_the_next(modelled, monkeypatch, tmp_path):  # noqa: F811
    monkeypatch.setenv("XDG_CACHE_HOME", str(tmp_path / "cache"))
    monkeypatch.setattr(readiness_before, "_base", lambda: tmp_path / "cache" / "shopsystem-bdd" / "readiness")
    done = work(modelled, "ready", "b1")
    assert done.returncode == 0, done.stderr
    computed = _computed(monkeypatch)
    assert readiness_bar.kept(modelled, [item(modelled)])
    assert readiness_bar.check(modelled, item(modelled)) == ([], [])
    assert computed == []


def test_the_reasons_of_a_failing_item_are_read_as_they_were(modelled, monkeypatch):  # noqa: F811
    assert work(modelled, "line", "b1", "--into", "notebook", BROKEN).returncode == 0
    computed = _computed(monkeypatch)
    first = readiness_bar.check(modelled, item(modelled))
    assert first[0]
    assert readiness_bar.check(modelled, item(modelled)) == first and len(computed) == 1


def test_a_result_that_cannot_be_read_is_computed_again(modelled, monkeypatch):  # noqa: F811
    computed = _computed(monkeypatch)
    first = readiness_bar.check(modelled, item(modelled))
    (kept,) = readiness_kept._base().glob("*.json")
    kept.write_text("{")
    assert readiness_bar.check(modelled, item(modelled)) == first and len(computed) == 2


def test_a_result_the_solver_did_not_finish_is_not_kept(tmp_path, monkeypatch):
    monkeypatch.setattr(readiness_kept, "_base", lambda: tmp_path)
    readiness_kept.put(tmp_path / "copy", "a", ["L0 the check did not finish"], [])
    assert readiness_kept.get(tmp_path / "copy", "a") is None
    readiness_kept.put(tmp_path / "copy", "b", ["%s says so" % (tmp_path / "copy")], ["L3 a transition"])
    assert readiness_kept.get(tmp_path / "other", "b") == (["%s says so" % (tmp_path / "other")], ["L3 a transition"])


def test_the_key_names_the_items_laid_in_order(modelled, tmp_path):  # noqa: F811
    first = item(modelled)
    second = copies.deepcopy(first)
    second.name = "b2"
    keys = [readiness_kept.key(modelled, laid) for laid in ([first], [second], [first, second], [second, first])]
    assert len(set(keys)) == 4


def test_the_lock_lets_one_in_at_a_time_and_leaves_no_file(tmp_path):
    inside, most = [], []

    def held():
        with readiness_before.locked(tmp_path, "a"):
            inside.append(1)
            most.append(len(inside))
            time.sleep(0.01)
            inside.pop()
    threads = [threading.Thread(target=held) for _ in range(12)]
    for thread in threads:
        thread.start()
    for thread in threads:
        thread.join()
    assert most == [1] * 12
    assert list(tmp_path.iterdir()) == []
