"""Guards on grammar 4's size and parse time (b441), so that a generator that multiplies is caught before a release.

Grammar 4's Context is generated from a context's vocabulary (spec_rgl), and a generator that writes a fun per pair
of things (b437's `K_Obj_S_O`, a fun per gap and kind, made 44.5% of the compiled grammar's productions) grows it with
the square of the kinds, and GF's parse time with it. The guards read the generated Context.gf of this repository and
of the construct catalogue's contexts, with no compile:

- the funs taking a VPSlash, ClSlash or RS (a gap, a slashed clause, a relative clause) at most `SLASH_PER_KIND` a
  kind;
- the whole grammar's funs at most `FUNS_PER_KIND` a kind;
- spec_rgl_np.senses' funs, 2A(A-1) for A attribute entries sharing a word (79,600 at A = 200), at most `SENSES`;

and, compiled, the parse of a fixed set of lines within `BUDGET` seconds, parsed once more before it fails.

The line set parses in 1.6 s alone. `LOADED` is the slowest parse measured under load (b442, 2026-11-21, 32 CPUs):
the whole suite under `python3 -m pytest -n 32` took 6.1 s (load average 20), and seven such suites at once in one
worktree, as `work batch done` runs seven tasks' suites, took 5.3 s to 18.1 s over two rounds of seven (load average
220 to 254). Twice `LOADED` reaches the 28.6 s of the grammar before b437, so `BUDGET` is not doubled: it sits between
`LOADED` and 28.6 s, and a parse over it is retried once, so a passing load does not fail the guard while a grammar
that multiplies, slower than 28.6 s under any load, fails both.

The grammar before b437's factoring had, in this repository, 1480 funs taking a slash category for 218 kinds (6.8 a
kind) and 8929 funs (41.0 a kind), and parsed the line set in 28.6 s; after it, 820 (3.8 a kind), 7824 (35.9 a kind)
and 1.5 s. A construct that adds funs a kind may raise a bound, as a change of its own, never to let a multiplying
generator through. `FUNS_PER_KIND` went from 41 to 42 with b1209's epics lines (14440 funs for 352 kinds, 41.02 a
kind): its attribute and verb `rank` add 32 funs, as any term of one kind does, and no generator multiplies.
`SENSES` went from 400 to 460 with b1191's handoffs lines: the handoff's `status` is the 14th attribute entry of the
word (2A(A-1) = 364 of the 404 senses' funs), and 460 holds a 15th (420 + 40); the bound is what A says, not a
generator that multiplies. `SENSES` went from 460 to 480 with i1461's tool call lines: `effect`, an attribute of agent
tool and of tool call, is a second word of two entries (2A(A-1) = 4, 464 in all), a word's own pairs, not a generator.
`SENSES` went from 480 to 530 with i1472's driving run lines: the driving run's `status` is the 16th attribute entry of
the word (2A(A-1) = 480 of the 528 senses' funs, 420 of 468 before it), again the word's own pairs.
`SENSES` went from 530 to 540 with i1475's driver setting lines: `chosen driver`, an attribute of driver setting and of
driving instruction, is another word of two entries (2A(A-1) = 4, 532 in all), a word's own pairs, not a generator.
`SENSES` went from 540 to 560 with i1547's graph library lines: the graph library's `availability` is the 4th attribute
entry of the word (2A(A-1) = 24 of the 544 senses' funs, 12 of 532 before it), and 560 holds a 5th (520 + 40).
`FUNS_PER_KIND` went from 42 to 43 with i1668's no command line lines (19417 funs for 462 kinds, 42.03 a kind, 19389
before it): the bounded context's attribute `cli` and its values `present` and `absent` add 28 funs and no kind, the
funs of a term of one kind, not a generator that multiplies.
`FUNS_PER_KIND` went from 43 to 44 with i1701's inherited relations (20661 funs for 479 kinds, 43.13 a kind, 19908
before it): a row's modifier on the noun of each kind under its first kind with no row of its own (spec_rgl_np's
`inherited`), 753 funs, at most one a kind for each row of a kind above it, never one a pair of kinds.
`SENSES` went from 560 to 680 with i1689's slice run lines: the slice's and the transaction's `status` are the 17th and
18th attribute entries of the word (2A(A-1) = 612 of the 676 senses' funs, 480 of 544 before them), the word's own pairs.
`FUNS_PER_KIND` went from 44 to 45 with i1698's superseded design-decision lines (21214 funs for 482 kinds, 44.01 a
kind, 21188 before them): the verbs `cite` (three relations), `serve` and `rework` add 26 funs and no kind, the funs of
terms of one kind each, not a generator that multiplies.
`SENSES` went from 680 to 750 with i1705's context run lines: the context run's `status` is the 19th attribute entry
of the word (2A(A-1) = 684 of the 748 senses' funs, 612 of 676 before it), the word's own pairs, not a generator.
`SENSES` went from 750 to 760 with i1694's slice and goal run mode lines: `mode`, an attribute of job and of slice,
is another word of two entries (2A(A-1) = 4, 752 in all), a word's own pairs, not a generator.
`SENSES` went from 760 to 780 with i1885's session start lines: the plugin notice's `release` is the 4th attribute
entry of the word (2A(A-1) = 24 of the 772 senses' funs, 12 of 760 before it), the word's own pairs, not a generator.
"""
import json
import pathlib
import re
import sys
import time
from types import SimpleNamespace

import pytest
import spec_gf
import spec_grammar4
import spec_rgl
import spec_rgl_np

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1]))
import toolchain
from plumbing import plugin_home

REPO = pathlib.Path(__file__).resolve().parents[2]
CONSTRUCTS = plugin_home.CORPUS / "constructs"
ROOTS = {"repository": REPO, "constructs": CONSTRUCTS, "constructs/request": CONSTRUCTS / "request"}
# the lines b437 kept with their logical forms: every tenth of this repository's, in id order, is the line set
FORMS = REPO / "tests" / "scripts" / "fixtures" / "grammar4-factored" / "forms.json"

SLASHED = ("VPSlash", "ClSlash", "RS")
SLASH_PER_KIND = 5
FUNS_PER_KIND = 45
SENSES = 780
LOADED = 18.1
BUDGET = 25.0
SENSE = re.compile(r"^t_\w+_\d+_(CmpT|SameAs)_t_\w+_\d+$")


def signatures(srcs):
    """[(fun, [its argument categories' lincats])] of the generated Context."""
    head = srcs["ContextEng.gf"].split("\n  lin\n")[0]
    lincats = dict(re.findall(r"^\s+(\w+) = (.+?) ;$", head, re.MULTILINE))
    body = srcs["Context.gf"].split("\n  fun\n", 1)[1]
    return [(name, [lincats.get(cat.strip(), cat.strip()) for cat in typ.split("->")[:-1]])
            for name, typ in re.findall(r"^\s+(\w+) : (.+?) ;$", body, re.MULTILINE)]


def oversized(vocab, srcs):
    """The guards a grammar's sources break, each said with its count and bound; [] when none."""
    kinds, funs = len(vocab.kinds), signatures(srcs)
    slashed = [name for name, args in funs if set(args) & set(SLASHED)]
    senses = [name for name, _ in funs if SENSE.match(name)]
    return [said for said, count, bound in (
        ("funs taking %s" % "/".join(SLASHED), len(slashed), SLASH_PER_KIND * kinds),
        ("funs", len(funs), FUNS_PER_KIND * kinds),
        ("senses' funs", len(senses), SENSES)) if count > bound
        for said in ["%d %s for %d kinds, over %d" % (count, said, kinds, bound)]]


def fired(found):
    """The names of the guards `oversized` said broke, in its order, without the counts a context's size gives."""
    return [said.split(" for ")[0].split(" ", 1)[1] for said in found]


def test_each_context_s_grammar_is_within_its_bounds():
    assert {name: oversized(*spec_grammar4.sources(root)) for name, root in ROOTS.items()} == {
        name: [] for name in ROOTS}


def multiplying(per):
    """noun_phrases that also write `per(w, vocab)`'s funs, as a generator that multiplies would."""
    def write(w, vocab):
        states = spec_rgl_np.noun_phrases(w, vocab)
        per(w, vocab)
        return states
    return write


def generated(root, per):
    """(vocab, sources) of `root` with `per`'s funs written beside the generated ones."""
    vocab, srcs = spec_grammar4.sources(root)
    srcs.update(spec_rgl.modules(vocab, multiplying(per), spec_grammar4._clauses))
    return vocab, srcs


def a_gap_per_pair_of_kinds(w, vocab):
    """A fun per gap and kind, as `K_Obj_S_O` was before b437: here a gap of each kind on the noun of each kind."""
    for o in vocab.kinds:
        w.cat("%s_Gap_Guard" % spec_rgl.kid(o), "VPSlash")
        for k in vocab.kinds:
            w.fun("%s_Obj_%s_Guard" % (spec_rgl.kid(k), spec_rgl.kid(o)),
                  "%s_Gap_Guard -> %s_CN" % (spec_rgl.kid(o), spec_rgl.kid(k)), "x", "x")


def test_the_guards_catch_a_fun_per_gap_and_kind():
    found = oversized(*generated(CONSTRUCTS, a_gap_per_pair_of_kinds))
    assert fired(found) == ["funs taking VPSlash/ClSlash/RS", "funs"]


def test_the_guards_catch_a_fun_per_pair_of_values():
    """A fun per pair of the funs of a kind's values: the whole grammar's bound, with no slash category in it."""
    def per(w, vocab):
        for k in vocab.kinds:
            for n in range(60):
                w.fun("%s_Pair_Guard_%d" % (spec_rgl.kid(k), n), "%s_NP -> Cond" % spec_rgl.kid(k), "x", "x")
    found = oversized(*generated(CONSTRUCTS, per))
    assert fired(found) == ["funs"]


def test_the_senses_guard_catches_two_hundred_entries_of_one_word():
    """spec_rgl_np.senses over 200 attribute entries of the word "status": 2A(A-1) = 79,600 funs."""
    w, entry = spec_rgl.Writer(), SimpleNamespace(term="status")
    spec_rgl_np.senses(w, SimpleNamespace(attributes=[(entry, ["thing"])] * 200))
    vocab, srcs = spec_grammar4.sources(CONSTRUCTS)
    srcs["Context.gf"] = srcs["Context.gf"].replace("\n  fun\n", "\n  fun\n%s\n" % "\n".join(w.funs), 1)
    # 79,600 beside the catalogue's own; the whole grammar's bound breaks too
    assert fired(oversized(vocab, srcs)) == ["funs", "senses' funs"]


def line_set():
    """Every tenth line of this repository kept in FORMS, in id order: a fixed line set."""
    kept = json.loads(FORMS.read_text())["repository"]
    return [kept[rid]["line"] for rid in sorted(kept)[::10]]


def parse_time(root, lines):
    """Seconds GF takes to parse `lines` in `root`'s compiled grammar, its parse cache passed over."""
    vocab, gram = spec_grammar4.load(root)
    words = {w.replace(" ", spec_rgl.TOKEN) for w in vocab.words}
    start = time.perf_counter()
    for line in lines:
        spec_grammar4._gf_trees(gram, words, spec_gf.tokenise(line))
    return time.perf_counter() - start


@pytest.mark.timing
def test_the_line_set_parses_within_its_budget():
    toolchain.require()
    lines = line_set()
    assert len(lines) == 42
    assert LOADED < BUDGET < 28.6
    # a parse over the budget is retried once: a load passes, a grammar that multiplies fails both
    assert parse_time(REPO, lines) <= BUDGET or parse_time(REPO, lines) <= BUDGET
