"""What may follow where grammar 4 stopped in a refused line (the CNL 4 design, I10): GF's completion of the tokens
before it, each candidate kept only when the line's prefix with it still parses with the code literals read as
spec_grammar4 reads them, and written as the terms of the vocabulary it is a form of (a kind's noun in either
number, a verb's form, an actor, an attribute). Words that are no term (a determiner, a comma) are left out; when
only such words may follow, the terms that may follow each word among them are given.

The candidates whose parse spec_parse_cache does not hold are checked side by side (i1780) by at most as many
processes as the machine has cores (`workers`), each this file run by a fresh interpreter that loads the compiled
grammar once, keeps its parses in the cache and answers, for each of its candidates in order, whether it is kept; the
candidates of one that fails are checked by this process."""
import json
import os
import subprocess
import sys
import tempfile

import spec_frames
import spec_rgl
from plumbing import phases, plugin_home

FEWEST = 16     # the fewest candidates worth workers: a parse is some 50 ms, a worker's start some 600 ms
SHARE = 4       # the fewest a worker is given


def spellings(vocab):
    """{token: term} of every form a term is spelled with in grammar 4, a multi-word term as one token."""
    out = {}

    def add(text, term):
        out.setdefault(text.replace(" ", spec_rgl.TOKEN), term)
    for kind, (singular, plural) in vocab.nouns.items():
        add(singular, kind)
        add(plural, kind)
    for v in vocab.verbs:
        add(spec_frames.s3(v.term), v.term.term)
        add(v.term.term, v.term.term)
    for term, _ in vocab.actors:
        add(term, term)
    for t, _ in vocab.attributes:
        add(t.term, t.term)
    return out


def workers(jobs, cpus=None):
    """The number of processes for `jobs` candidates on `cpus` processors (os.cpu_count's when None)."""
    cpus = (os.cpu_count() or 1) if cpus is None else cpus
    return max(1, min(cpus, jobs // SHARE)) if jobs >= FEWEST else 1


def _candidates(concrete, prefix):
    """The tokens GF's completion offers after the token list `prefix`, sorted."""
    import pgf
    import spec_gf
    try:
        return sorted({token for _, token, _, _ in concrete.complete(spec_gf.gf_text(prefix) + " ")})
    except pgf.ParseError:
        return []


def _begins(tokens, found):
    """True when `tokens`, parsed as `found` (its trees, the index GF stopped at), are a line or begin one."""
    return bool(found[0]) or found[1] == len(tokens)


def _next(gram, vocab, prefixes, name):
    """The tokens that keep each token list of `prefixes` the beginning of a line, prefix by prefix, each's sorted."""
    import spec_gf
    import spec_grammar4
    import spec_parse_cache as cache
    grammar, words = spec_grammar4.GRAMMAR, spec_grammar4._words_of(vocab)
    lists = [prefix + [token] for prefix in prefixes for token in _candidates(gram.languages[grammar + "Eng"], prefix)]
    kept, missed = {}, []
    for k, tokens in enumerate(lists):
        hit = cache.get(name, grammar, cache.key(name, grammar, spec_gf.gf_text(tokens), words, spec_grammar4.LIMIT))
        if hit is None:
            missed.append((k, tokens))
        else:
            kept[k] = _begins(tokens, hit)
    processes = workers(len(missed))
    if processes > 1:
        with phases.phase(phases.PARSE):
            kept.update(_pool(missed, processes, words, name))
    for k, tokens in missed:
        if k not in kept:
            kept[k] = _begins(tokens, spec_grammar4._trees(gram, words, tokens, name))
    return [tokens[-1] for k, tokens in enumerate(lists) if kept[k]]


def _pool(missed, processes, words, name):
    """{k: whether its candidate is kept} of the candidates `missed` ([(k, its tokens)]), dealt round to `processes`
    workers, which read one order; those of a worker that fails are left out."""
    import spec_gf
    import spec_grammar4
    started, out = [], {}
    try:
        with tempfile.TemporaryDirectory() as folder:
            order = os.path.join(folder, "order.json")
            with open(order, "w", encoding="utf-8") as given:
                json.dump({"pgf": str(spec_gf.cache() / name / ("%s.pgf" % spec_grammar4.GRAMMAR)), "sha": name,
                           "words": sorted(words), "sources": spec_grammar4._sources.get(name),
                           "lists": [tokens for _, tokens in missed]}, given)
            try:
                for n in range(processes):
                    started.append(subprocess.Popen(
                        [sys.executable, str(plugin_home.script("spec_follow4.py")), order, str(n), str(processes)],
                        stdin=subprocess.DEVNULL, stdout=subprocess.PIPE, stderr=subprocess.DEVNULL, text=True))
            finally:
                for n, worker in enumerate(started):
                    said = worker.communicate()[0]
                    if worker.returncode == 0:
                        out.update(zip([k for k, _ in missed[n::processes]], json.loads(said)))
    except OSError:     # no order written or no more workers started: the rest is this process's
        pass
    return out


def _work(path, n, processes):
    """The answers of worker `n` of `processes` for its candidates of the order at `path`, each parse kept in the
    cache as spec_grammar4 keeps it."""
    import pgf
    import spec_grammar4
    with open(path, encoding="utf-8") as given:
        order = json.load(given)
    gram, words, name = pgf.readPGF(order["pgf"]), frozenset(order["words"]), order["sha"]
    spec_grammar4._sources[name] = order["sources"]
    return [_begins(tokens, spec_grammar4._trees(gram, words, tokens, name)) for tokens in order["lists"][n::processes]]


def terms(gram, vocab, tokens, at, name):
    """The terms that may follow tokens[:at] in the grammar `gram` of the sources named `name`, in order of their
    spelling; when only words that are no term may (a preposition, "to"), the terms that may follow each of them."""
    names = spellings(vocab)
    first = _next(gram, vocab, [tokens[:at]], name)
    found = [names[t] for t in first if t in names]
    if not found:
        after = _next(gram, vocab, [tokens[:at] + [word] for word in first if word.isalpha()], name)
        found = [names[t] for t in after if t in names]
    return list(dict.fromkeys(found))


if __name__ == "__main__":
    json.dump(_work(sys.argv[1], int(sys.argv[2]), int(sys.argv[3])), sys.stdout)
