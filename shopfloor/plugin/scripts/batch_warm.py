"""The warming of a base's state (b588): what the next `work batch start` reads of the base, made ahead of it, so that
opening a batch after a merge that changed the vocabulary does not wait on it. `work batch merged` starts it
(`start`): this file run by a fresh interpreter in a session of its own, its output dropped, never waited on, and a
start that fails or a warming that fails nothing more than a batch opened cold, and nothing started while
`$SHOPSYSTEM_NO_WARM` is set (b592: the tests set it, so a test that merges leaves no warming loading the others). The warming (`warm`) is the readiness
bar's before state of a copy of the base (readiness_before, as readiness_bar's `well_formed` copies `spec/` and the
construct catalogue for the first item it checks), whose computing compiles grammar 4 and parses every line of the
base into spec_parse_cache side by side (spec_prefetch); a state already kept is read, not computed again. Then the
states the next pick checks, each ready item's lines laid, are checked and their results kept (batch_ahead, i1797,
i1814). An item given its go-ahead, or readied with it, starts the same warming (backlog_go_ahead, backlog_moves).
A warming that stops, one given a folder that is no context of a shop among them, says why in a line of
`${XDG_CACHE_HOME:-~/.cache}/shopsystem-bdd/warming.log` (`run`, i1827).

`work batch start` starts the warming of each task's worktree likewise (`start(tree, task=True)`, i1732): its laid
state, as the task's first `work batch done` reads it, warmed while the implementer works (`warm_task`: every live line
parsed side by side, grammar 4 and its step grammar compiled), so that a batch whose lines change the vocabulary does
not run its first done cold; a done started before it ends reads what is kept so far and computes the rest."""
import contextlib
import os
import shutil
import subprocess
import sys
import tempfile
import time
from pathlib import Path

from plumbing import layout, plugin_home


@contextlib.contextmanager
def copied(root):
    """A copy of `root`'s `spec/` and construct catalogue, as the readiness bar makes it, removed afterwards."""
    import spec_catalogued
    copy = Path(tempfile.mkdtemp(prefix="readiness-"))
    try:
        layout.located(root).copy_spec(copy)
        spec_catalogued.copy(root, copy)
        yield copy
    finally:
        shutil.rmtree(copy, ignore_errors=True)


def before(root):
    """The before state of the base at `root` kept: grammar 4 compiled, its lines parsed on the way."""
    import readiness_bar
    import readiness_before
    import spec_held
    import spec_lexicon
    import spec_lexicon_problems
    import spec_prefetch
    import spec_rgl_vocab
    with copied(root) as copy, spec_held.held(copy):
        outer = spec_rgl_vocab.outer(copy)

        def unlaid():          # readiness_bar's state before the lay, computed as it computes it
            spec_prefetch.prefetch(copy, spec_prefetch.texts(copy))
            return spec_lexicon_problems.counted(spec_lexicon.read(copy), outer), readiness_bar._violations(copy)[0]
        readiness_before.before(copy, unlaid)


def warm(root):
    """The base at `root` warmed: its before state kept, and the states the next pick checks checked, so that its
    opening waits on none (i1797)."""
    import batch_ahead
    before(root)
    batch_ahead.prepared(root)


def warm_task(tree):
    """The task's worktree at `tree` warmed in place: its live lines parsed into spec_parse_cache side by side, grammar
    4 compiled on the way (spec_prefetch) and its step grammar compiled last."""
    import spec_grammar4
    import spec_held
    import spec_prefetch
    import spec_rgl_steps
    with spec_held.held(tree):
        spec_prefetch.prefetch(tree, spec_prefetch.texts(tree))
        spec_grammar4._named(tree)          # compiled even when every line was parsed already
        spec_rgl_steps.load(tree)


def start(root, task=False):
    """The warming of `root` (a base, or a task's worktree when `task`) started detached; its process, or None when it
    could not be started or is switched off."""
    if os.environ.get("SHOPSYSTEM_NO_WARM"):
        return None
    try:
        # the warming runs in another folder, where a relative path would name another one (i1827)
        argv = [sys.executable, str(plugin_home.script("batch_warm.py")), str(Path(root).resolve())]
        argv += ["--task"] if task else []
        return subprocess.Popen(argv, cwd=tempfile.gettempdir(),
                                stdin=subprocess.DEVNULL, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL,
                                start_new_session=True)
    except OSError:
        return None


def _stopped(root, why):
    """One line added to `warming.log` in the shop's cache: when the warming of `root` stopped, and why."""
    import spec_gf
    log = spec_gf.cache().parent / "warming.log"
    with contextlib.suppress(OSError):
        log.parent.mkdir(parents=True, exist_ok=True)
        with log.open("a", encoding="utf-8") as handle:
            handle.write("%s %s: %s\n" % (time.strftime("%Y-%m-%dT%H:%M:%S%z"), root, " ".join(why.split())))


def run(root, task=False):
    """The warming `start` starts, in its own process: one that stops leaves the next batch to open cold, nothing more,
    and says why in the shop's cache (i1827)."""
    if not layout.holds_context(root):
        return _stopped(root, "it is no context of a shop")
    try:
        (warm_task if task else warm)(root)
    except Exception as why:       # noqa: BLE001  whatever stops it is said, never raised
        _stopped(root, "%s: %s" % (type(why).__name__, why))


if __name__ == "__main__":
    run(sys.argv[1], task=sys.argv[2:] == ["--task"])
