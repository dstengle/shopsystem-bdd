"""The grammar states a pick checks, made ready side by side (i1797): each ready item that `work batch start` may pick
laid alone on the base, and laid over those before it, is a state of the vocabulary of its own when its lines add to
it, whose grammar 4 is compiled and whose lines are parsed before the readiness bar can judge it. One after another
they were most of an opening. `prepared(root)` prepares each such state in a process of its own, on a copy of `spec/`:
grammar 4 compiled while the lines' footprints are found, the misses parsed by a pool (spec_prefetch), the step
grammar compiled; all of it kept in the caches the bar and the apply read. It decides nothing: a state that fails is
left to the pick, which says why. A state is prepared under a lock of its own, so that the preparing a merge starts in
the background (batch_warm) and the next opening's never do the same work twice: the second waits, then reads."""
import contextlib
import copy
import fcntl
import json
import subprocess
import sys
import threading

import backlog_items
import backlog_lines
import backlog_view
import batch_estimate
import batch_go_ahead
import batch_pick
import spec_prefetch
from plumbing import plugin_home


def _adds(item):
    """Whether the item's pieces can change the vocabulary: any but its lines, its serves and its adapters."""
    blocks = backlog_lines.read(item, item.rel)
    return bool(blocks.models or blocks.packs or blocks.imports or blocks.moves or blocks.retirements) or any(
        b.new or b.terms or b.relations for b in blocks)


def states(root):
    """[[item name, ...]] the states the next pick checks that add to the vocabulary: each item alone, then each laid
    over those before it, were the bar to pass every one."""
    out, adding, before = [], False, []
    for item in _likely(root):
        adds = _adds(item)
        before.append(item.name)
        if adds:
            out.append([item.name])
        if adds and adding:
            out.append(list(before))
        adding = adding or adds
    return out


def _likely(root):
    """The items the next pick takes were the bar to pass every one, in batch_pick's order and by its limits."""
    everything = backlog_items.items(root)
    by_name = {i.name: i for i in everything}
    ready = batch_pick.by_epic(root, next((its for s, its in backlog_view.ordered(everything) if s == "ready"), []))
    ready, _ = batch_go_ahead.split(root, ready)
    size, limit, spent, picked, done = batch_pick.batch_size(root), batch_estimate.limit(root), 0, [], set()
    while len(picked) < size:
        before = len(done)
        for item in ready:
            if len(picked) >= size:
                break
            if item.name in done or batch_pick._blocked(item, by_name, picked):
                continue
            done.add(item.name)
            if not batch_estimate.exceeds(spent, item, len(picked), limit):
                spent += batch_estimate.estimate(item)
                picked.append(item)
        if len(done) == before:
            break
    return picked


def prepared(root):
    """Each of `states` prepared side by side; waited for. One that fails, or cannot be started, is passed over."""
    found, running = states(root), []
    share = spec_prefetch.shared(len(found))
    for names in found:
        with contextlib.suppress(OSError):
            running.append(subprocess.Popen(
                [sys.executable, str(plugin_home.script("batch_ahead.py")), str(root), json.dumps(names), str(share)],
                stdin=subprocess.DEVNULL, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL))
    for process in running:
        process.wait()


def prepare(root, names, processes):
    """The state of `root` with the items `names` laid in order prepared."""
    import batch_warm
    import spec_apply
    import spec_gf
    import spec_grammar4
    import spec_held
    import spec_rgl_steps
    taken = {}
    with batch_warm.copied(root) as tree:
        for name in names:
            item = copy.deepcopy(backlog_items.find(root, name))
            backlog_lines.renumber(root, item, taken)
            spec_apply.lay(tree, item)
        with spec_held.held(tree):
            _, srcs, sha = spec_grammar4._context(tree)
            spec_gf.cache().mkdir(parents=True, exist_ok=True)
            with open(spec_gf.cache() / (".ahead-" + sha), "w") as lock:
                fcntl.flock(lock, fcntl.LOCK_EX)
                steps = threading.Thread(target=spec_rgl_steps.load, args=(tree,))
                compiling = threading.Thread(target=spec_gf.compiled, args=(srcs, sha, spec_grammar4.GRAMMAR))
                compiling.start()
                lines = spec_prefetch.texts(tree)
                spec_prefetch.slotted(tree, lines, processes)
                compiling.join()
                steps.start()
                spec_prefetch.prefetch(tree, lines, processes)
                steps.join()


if __name__ == "__main__":
    prepare(sys.argv[1], json.loads(sys.argv[2]), int(sys.argv[3]))
