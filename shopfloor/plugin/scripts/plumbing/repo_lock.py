"""The locks of a repository several bounded contexts share (i1822), files of its git common directory, and git run
past another command's index.lock. `context` is one context's, of two kinds: `BATCH`, held by its batch command from its
first read to its commit (batch_git's `locked`), and `WRITES`, held by every command that writes its shop from the
reading the write rests on to its commit (batch_git's `writing`, shop_writes; i1893). `shared` is the repository's, held
only for one write of what the contexts share: the base branch's index, commits and push, a branch or a worktree made
or removed; never during a test run, a check, an agent or a compile. A command takes its context's batch lock first,
its lock of writes second and the shared one last, so none waits for ever. The time waited for any is the phase
`phases.WAIT`. Standard library and the plumbing's phases only."""
import contextlib
import fcntl
import subprocess
import threading
import time
from pathlib import Path
from urllib.parse import quote

from plumbing import phases

PATIENCE = 5.0      # the seconds a git command waits for another's index.lock
PAUSE = 0.1
BATCH, WRITES = "batch", "writes"       # the two locks of a context
_held = threading.local()       # `depth`: whether this thread holds the shared lock; `contexts`: the contexts' it holds


def run(root, *args):
    """git run in `root`, its output captured, tried again for `PATIENCE` seconds while another git command holds the
    index: git takes its index.lock before it changes anything, so a run refused for it did nothing."""
    until = time.monotonic() + PATIENCE
    while True:
        done = subprocess.run(["git", *args], cwd=root, capture_output=True, text=True)
        if done.returncode == 0 or "index.lock': File exists" not in done.stderr or time.monotonic() >= until:
            return done
        time.sleep(PAUSE)


@contextlib.contextmanager
def _flocked(path):
    with open(path, "a") as handle:
        with phases.phase(phases.WAIT):
            fcntl.flock(handle, fcntl.LOCK_EX)
        try:
            yield
        finally:
            fcntl.flock(handle, fcntl.LOCK_UN)


@contextlib.contextmanager
def context(common, folder, kind=BATCH):
    """The lock `kind` (`BATCH` or `WRITES`) of the context whose folder in the repository is `folder` (`.` for the top
    level); a thread that holds it already goes on."""
    name = "" if folder == "." else "-" + quote(folder, safe="")
    path = (Path(common) / ("shop-%s%s.lock" % (kind, name))).resolve()
    mine = _held.__dict__.setdefault("contexts", {})
    if path in mine:
        yield
        return
    if getattr(_held, "depth", 0):
        raise RuntimeError("a context's lock is taken before the repository's, never while it is held")
    if kind == BATCH and WRITES in mine.values():
        raise RuntimeError("a context's batch lock is taken before its lock of writes, never while that is held")
    with _flocked(path):
        mine[path] = kind
        try:
            yield
        finally:
            del mine[path]


@contextlib.contextmanager
def shared(root):
    """The repository's lock; a thread that holds it already goes on."""
    depth = getattr(_held, "depth", 0)
    if depth:
        yield
        return
    common = subprocess.run(["git", "rev-parse", "--git-common-dir"], cwd=root, capture_output=True, text=True)
    if common.returncode != 0:      # no repository: nothing is shared, and the git command says so itself
        yield
        return
    with _flocked(Path(root) / common.stdout.strip() / "shop-shared.lock"):
        _held.depth = 1
        try:
            yield
        finally:
            _held.depth = 0
