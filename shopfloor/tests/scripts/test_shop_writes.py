"""Two requests that write one shop at the same moment both keep what they wrote (shop_writes, i1893): eight ideas noted
at once are eight items, eight notes on one item at once are eight notes, the product's actors declared at once are all
kept, a command that only reads and a review's tests hold none of them back, and a context's two
locks are taken in one order."""
import re
import subprocess
import sys
import threading

import batch_git
import pytest
import shop_writes
from backlog_testing import SCRIPTS, git, work, write_item
from plumbing import layout

AT_ONCE = 8


def at_once(repo, *commands):
    """Each of `commands` (a tool and its arguments) run in a process of its own, all at once; what each said."""
    procs = [subprocess.Popen([sys.executable, str(SCRIPTS / tool), "--root", str(repo), *args], stdin=subprocess.DEVNULL,
                              stdout=subprocess.PIPE, stderr=subprocess.STDOUT, text=True) for tool, *args in commands]
    said = [p.communicate(timeout=120)[0] for p in procs]
    assert all(p.returncode == 0 for p in procs) and all("outcome: done" in out for out in said), said
    return said


def backlog(repo):
    """{item id: its file's text} of the backlog as HEAD holds it."""
    lay = layout.located(repo)
    files = git(repo, "ls-tree", "--name-only", "HEAD", lay.relative(lay.backlog) + "/").split()
    return {re.search(r"([bi]\d+)\.md$", rel).group(1): git(repo, "show", "HEAD:%s" % rel) for rel in files}


def test_eight_ideas_at_once_are_eight_items(backlog_repo):
    at_once(backlog_repo, *[("work", "idea", "Idea %d" % k) for k in range(AT_ONCE)])
    kept = backlog(backlog_repo)
    assert sorted(kept) == ["i%d" % n for n in range(1, AT_ONCE + 1)]
    assert sorted(re.search(r"(?m)^# (.*)$", text).group(1) for text in kept.values()) == [
        "Idea %d" % k for k in range(AT_ONCE)]
    assert git(backlog_repo, "status", "--porcelain") == ""


def test_eight_notes_on_one_item_at_once_are_eight_notes(backlog_repo):
    write_item(backlog_repo, "b1")
    at_once(backlog_repo, *[("work", "annotate", "b1", "Note %d." % k) for k in range(AT_ONCE)])
    text = backlog(backlog_repo)["b1"]
    assert all("Note %d." % k in text for k in range(AT_ONCE)), text


def test_product_actors_declared_at_once_are_all_kept(backlog_repo):
    at_once(backlog_repo, ("spec", "product", "ex.com/prod", "--purpose", "Keep notes."))
    at_once(backlog_repo, *[("spec", "actor", "the actor %s" % name) for name in "abcd"])
    lay = layout.located(backlog_repo)
    text = git(backlog_repo, "show", "HEAD:%s" % lay.relative(lay.product))
    assert all("the actor %s" % name in text for name in "abcd"), text


def test_a_write_waits_for_a_batch_command_and_a_reading_does_not(backlog_repo):
    write_item(backlog_repo, "b1")
    with batch_git.locked(backlog_repo):
        assert work(backlog_repo, "show", "b1").returncode == 0
        noted = subprocess.Popen([sys.executable, str(SCRIPTS / "work"), "--root", str(backlog_repo), "idea", "Later"],
                                 stdout=subprocess.PIPE, stderr=subprocess.STDOUT, text=True)
        with pytest.raises(subprocess.TimeoutExpired):
            noted.wait(2)
        assert list(backlog(backlog_repo)) == ["b1"]
    assert "outcome: done" in noted.communicate(timeout=60)[0]
    assert sorted(backlog(backlog_repo)) == ["b1", "i2"]


def test_a_review_s_tests_hold_no_write_back(backlog_repo):
    with batch_git.locked(backlog_repo, writes=False):
        done = work(backlog_repo, "idea", "Noted while a batch is tested")
    assert done.returncode == 0 and list(backlog(backlog_repo)) == ["i1"], done.stderr


def test_the_batch_lock_is_never_taken_under_the_lock_of_writes(backlog_repo):
    with batch_git.locked(backlog_repo), shop_writes.held(backlog_repo), batch_git.locked(backlog_repo):
        pass
    late = pytest.raises(RuntimeError, match="before its lock of writes")
    with shop_writes.held(backlog_repo), late, batch_git.locked(backlog_repo):
        pass
    freed = threading.Event()

    def take():
        with batch_git.locked(backlog_repo):        # both given back
            freed.set()
    threading.Thread(target=take, daemon=True).start()
    assert freed.wait(10)


def test_a_folder_of_no_repository_is_refused_by_the_write_itself(tmp_path):
    with shop_writes.held(tmp_path):
        pass
