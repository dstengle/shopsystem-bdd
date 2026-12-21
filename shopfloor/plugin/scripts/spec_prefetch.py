"""A state's parse misses parsed side by side (b430): the lines of a context's codified-2 capabilities and universal
conditions (`texts`) that spec_parse_cache does not hold for its grammar 4 (`misses`, looked up by their footprint
exactly as spec_grammar4's parse looks them up, b877; the grammar compiled only when there is one) parsed by a pool
of processes and kept in the cache (`prefetch`), so that the readers after it (the model facts,
`spec logic`, `features generate`) only read the cache. The footprints a state's cache lacks are found by a pool too
when they are many (`slotted`, i1797). The pool is at most min(16, cpus // 2) processes
(`workers`), each a fresh interpreter (the parent has loaded clingo and pgf; nothing of the caller's runs again in it)
that loads the compiled grammar once; a pool that fails leaves the misses to be parsed one by one, as before."""
import contextlib
import json
import os
import subprocess
import sys
import threading

import spec_gf
import spec_grammar4
import spec_parse_cache
import spec_read
from plumbing import layout, phases, plugin_home

FEW = 100          # footprints fewer than these are found in this process: a pool costs its start


def workers(cpus=None):
    """The pool's size for `cpus` processors (os.cpu_count's when None): half of them, at most 16, at least 1."""
    cpus = (os.cpu_count() or 1) if cpus is None else cpus
    return max(1, min(16, cpus // 2))


def texts(root):
    """The requirement lines of the codified-2 capabilities of `root` and its universal conditions when
    `spec/universal.md` says codified-2, each once, in file order."""
    out = []
    for path in sorted(layout.located(root).capabilities.glob("*.md")):
        if spec_read.codified(path, (spec_read.MARKER4,)):
            out += [r.text for g in spec_read.capability(path, (spec_read.MARKER4,)).groups for r in g.requirements]
    universal = layout.located(root).universal
    if universal.is_file() and spec_read.codified(universal, (spec_read.MARKER4,)):
        out += [c.text for c in spec_read.read_universal(root).conditions]
    return list(dict.fromkeys(out))


def shared(jobs):
    """The pool's size of each of `jobs` prefetches run side by side: `workers`, no more in all than the processors."""
    return max(1, min(workers(), (os.cpu_count() or 1) // max(1, jobs)))


def slotted(root, lines, processes):
    """The footprints of `lines` (spec_parse_cache's slots) that the cache does not hold for the grammar 4 of `root`,
    found by a pool and kept there, for the serial look up after it to read; nothing when they are few, and a pool
    that fails leaves them to be found one by one."""
    vocab, srcs, name = spec_grammar4._context(root)
    words = spec_grammar4._words_of(vocab)
    texts = [spec_gf.gf_text(spec_gf.tokenise(line)) for line in lines]
    left = [t for t in texts if not spec_parse_cache.slotted(name, spec_grammar4.GRAMMAR, t, words, spec_grammar4.LIMIT)]
    if processes < 2 or len(left) < FEW:
        return
    with contextlib.suppress(OSError, RuntimeError):
        _run([{"srcs": srcs, "sha": name, "words": sorted(words), "texts": left[k::processes]}
              for k in range(processes)])


def _keyed(root, lines):
    """(sha, words, [(line, its slot)]) of the lines of `lines` whose parse the cache does not hold, in the grammar 4
    of `root`."""
    vocab, srcs, name = spec_grammar4._context(root)
    words = spec_grammar4._words_of(vocab)
    out = []
    for line in lines:
        slot, hit = spec_parse_cache.lookup(name, srcs, spec_grammar4.GRAMMAR, spec_gf.gf_text(spec_gf.tokenise(line)),
                                            words, spec_grammar4.LIMIT)
        if hit is None:
            out.append((line, slot))
    return name, words, out


def misses(root, lines):
    """The lines of `lines` whose parse the cache does not hold, in order."""
    return [line for line, _ in _keyed(root, lines)[2]]


def _work(order):
    """A worker's lines (`order`: the PGF's path, the sha, the words and [(line, slot)]) parsed and kept in the
    cache; or, of an order of `texts`, their footprints in the sources `srcs` found and kept there."""
    if "texts" in order:
        words = frozenset(order["words"])
        for text in order["texts"]:
            spec_parse_cache.lookup(order["sha"], order["srcs"], spec_grammar4.GRAMMAR, text, words, spec_grammar4.LIMIT)
        return
    import pgf
    gram, words = pgf.readPGF(order["pgf"]), set(order["words"])
    for line, slot in order["jobs"]:
        found = spec_grammar4._gf_trees(gram, words, spec_gf.tokenise(line))
        spec_parse_cache.keep(order["sha"], spec_grammar4.GRAMMAR, slot, *found)


def prefetch(root, lines, processes=None):
    """The misses of `lines` parsed and kept in the cache: by a pool of `processes` (`workers()`'s when None) when there
    are more of them than one, else (or when the pool fails) one by one in this process; timed as the phase of the
    lines' parse (b876)."""
    with phases.phase(phases.PARSE):
        _prefetch(root, lines, processes)


def beside(root, lines, processes):
    """`prefetch` of a state whose grammars are to be compiled anyway (i1797): grammar 4 compiled while the lines'
    footprints are found, its step grammar while the misses are parsed. A compile that fails is left to the readers
    after it, which say so."""
    import spec_rgl_steps

    def quiet(work, *args):
        with contextlib.suppress(OSError, ImportError, spec_gf.GrammarError):
            work(*args)
    try:
        _, srcs, name = spec_grammar4._context(root)
    except (ImportError, spec_gf.GrammarError):         # no grammar: the readers after it say so
        return
    compiling = threading.Thread(target=quiet, args=(spec_gf.compiled, srcs, name, spec_grammar4.GRAMMAR))
    steps = threading.Thread(target=quiet, args=(spec_rgl_steps.load, root))
    compiling.start()
    quiet(slotted, root, lines, processes)
    compiling.join()
    steps.start()
    prefetch(root, lines, processes)
    steps.join()


def _prefetch(root, lines, processes):
    if not lines:           # a specification with no codified line: no grammar read
        return
    processes = workers() if processes is None else processes
    try:
        slotted(root, lines, processes)
        name, words, keyed = _keyed(root, lines)
    except (ImportError, spec_gf.GrammarError):        # no grammar: the readers after it say so
        return
    jobs = [(name, line, slot) for line, slot in keyed]
    if not jobs:
        return
    try:
        spec_grammar4._named(root)          # the grammar compiled, for the misses alone
    except (ImportError, spec_gf.GrammarError):
        return
    processes = min(processes, len(jobs))
    if processes > 1:
        try:
            _pool(jobs, processes, str(spec_gf.cache() / name / ("%s.pgf" % spec_grammar4.GRAMMAR)), words)
            return
        except (OSError, RuntimeError, ImportError, EOFError):     # the serial parse below, as before
            pass
    for job in jobs:
        spec_grammar4._trees(spec_grammar4._named(root)[1], words, spec_gf.tokenise(job[1]), name)


def _pool(jobs, processes, pgf_path, words):
    """The jobs dealt round to `processes` workers, each this file run by a fresh interpreter (nothing of the caller's
    loaded, its `__main__` never run again), its order on stdin; a worker that fails a RuntimeError."""
    _run([{"pgf": pgf_path, "sha": jobs[0][0], "words": sorted(words),
           "jobs": [(line, slot) for _, line, slot in jobs[k::processes]]} for k in range(processes)])


def _run(orders):
    """A worker run on each order side by side, each this file by a fresh interpreter."""
    workers = [subprocess.Popen([sys.executable, str(plugin_home.script("spec_prefetch.py"))], stdin=subprocess.PIPE,
                                stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL, text=True) for _ in orders]
    for worker, order in zip(workers, orders):
        with contextlib.suppress(BrokenPipeError):
            worker.stdin.write(json.dumps(order))
            worker.stdin.close()
    failed = [code for code in (w.wait() for w in workers) if code != 0]
    if failed:
        raise RuntimeError("a parse worker exited %d" % failed[0])


if __name__ == "__main__":
    _work(json.load(sys.stdin))
