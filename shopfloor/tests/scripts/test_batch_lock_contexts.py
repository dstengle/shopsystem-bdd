"""The locks of the batch commands in a repository of several bounded contexts (i1822): a command of one context runs to
its end while another context's lock is held, two of one context run one after the other, commits of two contexts made
at once are both on the base, git's own index.lock is waited for, and the wait for a lock is a phase of the opening."""
import subprocess
import sys
import threading
import time

import batch_git
import batch_timings
import pytest
import toolchain
from backlog_testing import git, work
from batch_testing import ready_item
from plumbing import phases, repo_lock, shop_files
from test_backlog_lines import ABANDON

CONTEXTS = ("one", "two")

HOLD = """
import sys, time
sys.path.insert(0, %r)
import batch_git
with batch_git.locked(sys.argv[1]):
    start = time.monotonic()
    time.sleep(0.5)
    end = time.monotonic()
print(start, end)
""" % str(batch_git.SCRIPTS)

COMMITS = """
import sys
from pathlib import Path
sys.path.insert(0, %r)
import batch_git
from plumbing import shop_files
root = Path(sys.argv[1])
for k in range(8):
    with batch_git.locked(root):
        shop_files.committed(root, ["kept.txt"], "%%s %%d" %% (root.name, k),
                             lambda: (root / "kept.txt").write_text(str(k)))
""" % str(batch_git.SCRIPTS)


@pytest.fixture
def contexts(tmp_path):
    """A repository whose base branch holds two context folders, `one` and `two`."""
    git(tmp_path, "init", "-q", "-b", "main")
    git(tmp_path, "config", "user.name", "t")
    git(tmp_path, "config", "user.email", "t@e")
    for name in CONTEXTS:
        (tmp_path / name).mkdir()
        (tmp_path / name / "kept.txt").write_text("")
    git(tmp_path, "add", "-A")
    git(tmp_path, "commit", "-q", "-m", "two contexts")
    return tmp_path


def run(code, *roots):
    """`code` run at once in a process for each root; what each printed."""
    procs = [subprocess.Popen([sys.executable, "-c", code, str(root)], stdout=subprocess.PIPE, stderr=subprocess.PIPE,
                              text=True) for root in roots]
    said = [p.communicate(timeout=60) for p in procs]
    assert [p.returncode for p in procs] == [0] * len(procs), said
    return [out for out, _ in said]


def test_a_command_completes_while_another_context_holds_its_lock(batch_repo):
    toolchain.require()
    ready_item(batch_repo, "b1", "Abandon", ABANDON, value="high-value", urgency="high-urgency", size="small")
    other = batch_repo / "messaging"
    other.mkdir()
    with batch_git.locked(other):
        done = work(batch_repo, "batch", "start")       # given up on after its timeout when it waits
    assert done.returncode == 0, done.stderr
    assert done.stdout.startswith("batch-1 building"), done.stdout
    kept = [p["phase"] for p in batch_timings.figures(batch_repo, "batch-1")["opening_phases"]]
    assert phases.WAIT in kept, kept


def test_two_commands_of_one_context_run_one_after_the_other(contexts):
    first, second = sorted(tuple(map(float, out.split())) for out in run(HOLD, contexts / "one", contexts / "one"))
    assert first[1] <= second[0], (first, second)


def test_a_worktree_of_a_context_takes_its_context_s_lock(contexts):
    git(contexts, "worktree", "add", "-q", "-b", "side", str(contexts / "tree"))
    first, second = sorted(tuple(map(float, out.split())) for out in run(
        HOLD, contexts / "one", contexts / "tree" / "one"))
    assert first[1] <= second[0], (first, second)


def test_two_contexts_commit_at_once_and_both_are_on_the_base(contexts):
    run(COMMITS, *[contexts / name for name in CONTEXTS])
    made = git(contexts, "log", "--format=%s", "main").splitlines()
    assert sorted(made) == sorted(["two contexts"] + ["%s %d" % (n, k) for n in CONTEXTS for k in range(8)])
    for name in CONTEXTS:       # each commit holds its own context's file alone
        assert git(contexts, "log", "--format=", "--name-only", "--grep=^%s [0-9]" % name).split() == [
            "%s/kept.txt" % name] * 8
    assert git(contexts, "status", "--porcelain") == ""


def test_a_commit_waits_for_another_command_s_index_lock(contexts):
    lock, root = batch_git.common_dir(contexts) / "index.lock", contexts / "one"
    lock.write_text("")
    freed = threading.Timer(0.5, lock.unlink)
    freed.start()
    shop_files.committed(root, ["kept.txt"], "waited", lambda: (root / "kept.txt").write_text("waited"))
    freed.join()
    assert git(contexts, "log", "-1", "--format=%s").strip() == "waited"


def test_an_index_lock_never_freed_is_refused(contexts, monkeypatch):
    monkeypatch.setattr(repo_lock, "PATIENCE", 0.2)
    lock, root = batch_git.common_dir(contexts) / "index.lock", contexts / "one"
    lock.write_text("")
    with pytest.raises(shop_files.Refused, match="index.lock"):
        shop_files.committed(root, ["kept.txt"], "never", lambda: (root / "kept.txt").write_text("never"))
    assert (root / "kept.txt").read_text() == ""


def test_the_wait_for_a_lock_is_a_phase_of_its_own(contexts):
    held, root = threading.Event(), contexts / "one"

    def hold():
        with batch_git.locked(root):
            held.set()
            time.sleep(0.5)
    holder = threading.Thread(target=hold)
    holder.start()
    held.wait(10)
    phases.started()
    with batch_git.locked(root):
        waited = phases.stopped()
    holder.join()
    assert waited[phases.WAIT] >= 0.3, waited


def test_the_shared_lock_is_taken_second_and_again_by_its_holder(contexts):
    with batch_git.locked(contexts / "one"), repo_lock.shared(contexts / "one"), repo_lock.shared(contexts / "one"):
        pass
    early = pytest.raises(RuntimeError, match="before the repository's")
    with repo_lock.shared(contexts / "one"), early, batch_git.locked(contexts / "one"):
        pass
    with batch_git.locked(contexts / "one"):        # both given back
        pass
