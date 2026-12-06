"""Grammar 4 of a context (the CNL 4 design, I7a): the base grammar `grammar/Base.gf` with the module `Context`
spec_rgl generates from the context's vocabulary, compiled against the RGL and cached by spec_gf, a line parsed in it, linearised back, and the refusal of a line it does not parse, naming a verb that does not
agree in number with its subject or whose aspect is not the one its clause takes (a state verb in a trigger, an
action verb in a While clause; call 3).

`model parse` reads a line in grammar 4 when `spec/index.md` says `language: codified-2` (`marked`); every other
reader keeps grammar 3 until the switch (I19). A line with more than one tree keeps one when they all mean one thing,
and is refused naming the words that read two ways when they do not (spec_meaning, by their logical forms; call 2,
I9, I11a).

Its sources, their sha and the vocabulary are computed once a process for one state of the context's spec files, the
plugin's packs and the base grammar's files that its vocabulary reads (`_context`, spec_held); its parses are kept on
disk by spec_parse_cache, keyed by the line's footprint in those sources (spec_footprint, b877), and the grammar is
compiled and loaded only when a parse is not kept or a refusal linearises a tree (`_Lazy`).
"""
import difflib
import hashlib
import os
from dataclasses import dataclass, field
from itertools import islice

import model_parse
import spec_follow4
import spec_gf
import spec_held
import spec_meaning
import spec_one_thing
import spec_parse_cache
import spec_refusal4
import spec_rgl
import spec_rgl_np
import spec_rgl_rel
import spec_rgl_time
import spec_rgl_vocab
import spec_value_kinds
import tools_grammar
from plumbing import layout, phases

MARKER = "codified-2"
GRAMMAR = "Context"
BASE = ("Base.gf", "BaseEng.gf", "Time.gf", "TimeEng.gf")
LIMIT = 50
_loaded, _contexts, _rgls, _sources = {}, {}, {}, {}


@dataclass
class Parse:
    """`tree` (a pgf expression's text) when the line has one meaning, `trees` all its trees; else `refusal` says
    why, and `trees` holds the trees of a line with more than one meaning."""
    tree: str = None
    refusal: str = None
    trees: list = field(default_factory=list)


def marked(root):
    """True when `spec/index.md` of the context at `root` says `language: codified-2`."""
    path = layout.located(root).index
    data, _ = model_parse.frontmatter(path.read_text()) if path.is_file() else ({}, "")
    return str(data.get("language", "")).strip() == MARKER


def sources(root):
    """(vocab, {file name: text}) of grammar 4: the base grammar's files and the generated Context; the dict is the
    caller's own."""
    vocab, srcs, _ = _context(root)
    return vocab, dict(srcs)


def sha(srcs):
    """The name of a set of grammar 4's sources: its compiled PGF's folder and its parses' key."""
    return hashlib.sha256(("rgl %s\0" % tools_grammar.RGL_RELEASE + "".join(
        "%s\0%s\0" % kv for kv in sorted(srcs.items()))).encode()).hexdigest()[:32]


def _context(root):
    """(vocab, sources, sha) of the context at `root`, computed again when an input of its vocabulary changes
    (spec_held's state: statted once while the root is held), or when `spec_rgl_vocab.read` is replaced (a stub)."""
    resolved = spec_held.resolved(root)
    key, state = (spec_rgl_vocab.read, str(resolved)), spec_held.state(resolved)
    hit = _contexts.get(key)
    if hit is None or hit[0] != state:
        vocab = spec_rgl_vocab.read(root)
        out = {name: (spec_gf.GRAMMARS / name).read_text() for name in BASE}
        out.update(spec_rgl.modules(vocab, spec_rgl_np.noun_phrases, _clauses))
        if len(_contexts) >= 16:
            _contexts.clear()
            _sources.clear()
        hit = _contexts[key] = (state, (vocab, out, sha(out)))
        _sources[hit[1][2]] = out
    return hit[1]


class _Lazy:
    """The compiled grammar of `root`, loaded at its first use (`languages`)."""

    def __init__(self, root):
        self.root, self.gram = root, None

    @property
    def languages(self):
        if self.gram is None:
            self.gram = _named(self.root)[1]
        return self.gram.languages


def _words_of(vocab):
    """The vocabulary's words as GF's tokens, which the literal slot refuses, kept on it once built (b956)."""
    if "tokens" not in vars(vocab):
        vocab.tokens = frozenset(w.replace(" ", spec_rgl.TOKEN) for w in vocab.words)
    return vocab.tokens


def _clauses(w, vocab, states):
    """The relative clauses (spec_rgl_rel) and the time constructs (spec_rgl_time) of `vocab`."""
    spec_rgl_rel.clauses(w, vocab, states)
    spec_rgl_time.constructs(w, vocab)


def load(root):
    """(vocab, the compiled grammar as a pgf.PGF), compiled once per set of sources and RGL release."""
    return _named(root)[:2]


def _named(root):
    """(vocab, the PGF, the sources' sha): load's, and parse's with one look at the files' state."""
    pgf = spec_gf.pgf_module()
    if not _rgl():
        raise spec_gf.no_rgl()
    vocab, srcs, name = _context(root)
    if name not in _loaded:
        target = spec_gf.cache() / name / ("%s.pgf" % GRAMMAR)
        if not target.is_file():
            spec_gf.compile(srcs, name, GRAMMAR)
        _loaded[name] = pgf.readPGF(str(target))
    return vocab, _loaded[name], name


def _rgl():
    """The built RGL's path, once found kept a process for one data directory and one lookup (a stub)."""
    key = (tools_grammar.rgl_path, os.environ.get("XDG_DATA_HOME"), os.environ.get("HOME"))
    if not _rgls.get(key):
        _rgls.clear()
        _rgls[key] = tools_grammar.rgl_path()
    return _rgls[key]


def _literal(words, text):
    """GF's String callback: a code is one backticked token that is no word of the vocabulary (a value's, an
    actor's), as spec_gf reads one; a bare word is never a code."""
    read = spec_gf.literal(words, text)

    def code(cat, start):
        found = read(cat, start)
        return found if found and text[start:].lstrip().startswith("`") else None
    return code


def _trees(gram, words, tokens, name=None):
    """(the distinct trees of a parse, or [] and the index of the token GF stopped at); kept in spec_parse_cache
    by the line's footprint in the sources named `name` when one is given (b877)."""
    if name is None:
        return _gf_trees(gram, words, tokens)[:2]
    slot, hit = spec_parse_cache.lookup(name, _sources.get(name), GRAMMAR, spec_gf.gf_text(tokens), words, LIMIT)
    if hit is None:
        with phases.phase(phases.PARSE):      # a parse of grammar 4's, timed (b876)
            found = _gf_trees(gram, words, tokens)
        spec_parse_cache.keep(name, GRAMMAR, slot, *found)
        hit = found[:2]
    return list(hit[0]), hit[1]


def _gf_trees(gram, words, tokens):
    """GF's parse of `tokens`, as `_trees` gives it, and whether it holds every tree (fewer than LIMIT); its trees
    shortest first, then by their text, not in GF's order, which the grammar's other functions change."""
    pgf = spec_gf.pgf_module()
    text = spec_gf.gf_text(tokens)
    try:
        parses = list(islice(gram.languages[GRAMMAR + "Eng"].parse(
            text, callbacks=[("String", _literal(words, text))]), LIMIT))
        trees = sorted({str(e) for _, e in parses}, key=lambda t: (len(t), t))
        return trees, None, len(parses) < LIMIT
    except pgf.ParseError as err:
        return [], (len(tokens) if err.incomplete else spec_gf.position(tokens, err.offset)), True


def disagreeing(gram, vocab, tokens, at, name=None):
    """The verb whose form at token `at` would parse in the other number, a relation's has, holds too: its term."""
    words = _words_of(vocab)
    pairs = [(spec_rgl.spec_frames.s3(v.term), v.term.term) for v in vocab.verbs] + list(spec_rgl_np.RELATION_VERBS)
    for singular, plural in pairs:
        other = {singular: plural, plural: singular}.get(tokens[at] if at < len(tokens) else None)
        if other and len(other.split()) == 1 and _trees(gram, words, tokens[:at] + [other] + tokens[at + 1:], name)[0]:
            return plural
    return None


# the aspect a clause takes, by the word that opens it (call 3): a trigger an action, a While clause a state, and the
# response after shall an action (b175)
CLAUSES = {"when": ("action", "a trigger"), "if": ("action", "a trigger"), "while": ("state", "a While clause"),
           "shall": ("action", "a response")}
ASPECT = {"action": "an action", "state": "a state"}


def misaspected(vocab, tokens, at):
    """The refusal of a verb at token `at` whose aspect is not the one its clause takes, or None: the clause is the
    one the nearest When, If, While or shall before it opens."""
    if at is None or at >= len(tokens):
        return None
    clause = next((CLAUSES[w.lower()] for w in reversed(tokens[:at]) if w.lower() in CLAUSES), None)
    if clause and clause[0] == "action" and tokens[at] in ("exists", "exist"):     # "x exists" (b240): a state
        return "refused: the verb exist is a state, and %s takes an action" % clause[1]
    for v in vocab.verbs:
        forms = {spec_rgl.spec_frames.s3(v.term).split()[0], v.term.term.split()[0]}
        if clause and tokens[at] in forms and v.aspect != clause[0]:
            return "refused: the verb %s is %s, and %s takes %s" % (v.term.term, ASPECT[v.aspect], clause[1],
                                                                    ASPECT[clause[0]])
    return None


def parse(root, line):
    """One line parsed in grammar 4; once a state of the root's inputs while it is held (spec_held)."""
    return spec_held.memo(root, ("grammar4", line), lambda: _parse(root, line))


def _parse(root, line):
    (vocab, _, name), gram = _context(root), _Lazy(root)
    tokens, words = spec_gf.tokenise(line), _words_of(vocab)
    trees, at = _trees(gram, words, tokens, name)
    several = {t: spec_one_thing.plural(vocab, spec_meaning.read(t)) for t in trees}     # b420, decision 0111
    if trees and all(several.values()):
        return Parse(refusal=spec_one_thing.refusal(several[min(trees, key=lambda t: (len(t), t))],
                                                    lambda x: _words(gram, line, spec_meaning.write(x))),
                     trees=trees)
    trees = [t for t in trees if not several[t]]
    if trees:
        try:
            kept, two = spec_meaning.one(trees, vocab)
        except ValueError as error:     # no tree of the line translates: refused, not a traceback
            return Parse(refusal="refused: %s" % error, trees=trees)
        noun = kept and spec_value_kinds.refusal(vocab, kept)     # a noun value's short form (b257)
        if kept:
            return Parse(refusal=noun, trees=[kept]) if noun else Parse(tree=kept, trees=trees)
        return Parse(refusal=_two(gram, vocab, line, two), trees=trees)
    term = disagreeing(gram, vocab, tokens, at, name)
    if term:
        return Parse(refusal="refused: the verb %s does not agree in number with its subject" % term)
    aspect = (misaspected(vocab, tokens, at) or spec_rgl_time.unitless(vocab, tokens, at)
              or spec_refusal4.refusal(vocab, tokens, at))
    if aspect:
        return Parse(refusal=aspect)
    if at >= len(tokens):
        return Parse(refusal="the line ends before its sentence does (after %d tokens)" % len(tokens))
    return Parse(refusal="does not parse at %s (token %d of %d)" % (tokens[at], at + 1, len(tokens)))


def _words(gram, line, tree):
    """A subtree's words as the line spells them."""
    words = spec_gf.detokenise(gram.languages[GRAMMAR + "Eng"].linearize(_expr(tree)).split(" "))
    return words if words in spec_gf.normalise(line) else words[:1].lower() + words[1:]


def _two(gram, vocab, line, two):
    """The refusal of a line of two meanings: the words that read two ways, the nearest subtree with words of its own
    above a verb phrase's (which has none alone), and the frames of a verb its readings differ by (b420)."""
    pairs = two[2]
    words = next((w for a, _ in reversed(pairs) for w in [_words(gram, line, spec_meaning.write(a))] if w.strip()),
                 spec_gf.normalise(line))
    frames = spec_one_thing.frames(vocab, *pairs[-1])
    by = "; by the frames %s" % " and ".join(frames) if frames else ""
    return 'refused: more than one meaning: "%s" reads %d ways%s' % (words, two[1], by)


def _expr(tree):
    pgf = spec_gf.pgf_module()
    return pgf.readExpr(tree)


def linearise(root, tree):
    """A tree of grammar 4 written back as a line."""
    _, gram = load(root)
    text = gram.languages[GRAMMAR + "Eng"].linearize(_expr(tree))
    return spec_gf.detokenise(text.split(" "))


def hint(root, line):
    """For a refused line: the longest prefix that parsed, the vocabulary's words nearest the token after it, and the
    terms that may follow the prefix (GF's completion, spec_follow4)."""
    (vocab, _, name), gram = _context(root), _Lazy(root)
    tokens, words = spec_gf.tokenise(line), _words_of(vocab)
    _, at = _trees(gram, words, tokens, name)
    if at is None:
        return {"prefix": spec_gf.normalise(line), "near": [], "follow": []}
    follow = spec_follow4.terms(gram.languages[GRAMMAR + "Eng"], vocab, tokens, at,
                                lambda some: _trees(gram, words, some, name))
    if at >= len(tokens):
        return {"prefix": spec_gf.normalise(line), "near": [], "follow": follow}
    return {"prefix": spec_gf.detokenise(tokens[:at]) if at else "",
            "near": difflib.get_close_matches(tokens[at], sorted(vocab.words), n=5), "follow": follow}
