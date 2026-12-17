"""The scenario repository of features/readiness.feature and features/intake.feature (not a handler module, so the
glob does not load it): the codified spec of tests/scripts/fixtures/generate/repo/ written over the repository's
`spec/` (plan 3, D17), an item given requirement lines, `work` run with no input, and what `work line` is given in
readiness's scenarios (the pieces, the ids it retires, spec/universal.md). The readiness_handlers*.py and
intake_handlers.py load it by path as `shop_readiness_world`; `mine` tells a step of readiness's feature."""
import contextlib
import io
import re
import shutil
import subprocess
import sys
from pathlib import Path

SPEC = Path(__file__).resolve().parents[1] / "scripts" / "fixtures" / "generate" / "repo" / "spec"
# A line that passes the bar in the fixture's spec, and one that does not parse there (`frobnicate` is no word of it).
PASSING = ("While an initiative is `started`, when the person runs `work abandon` on the initiative, `work` shall set the status of the initiative to "
           "`abandoned`.")
FAILING = ("While an initiative is `proposed`, when the person runs `work start` on the initiative, `work` shall frobnicate the "
           "initiative.")
# Two lines of one group that pass the bar but for the rule v15k (a group's statements differ in trigger or
# condition, b333): PASSING and one of another While, both in the group `g4`, the id the item's block gives it.
DIFFERING = PASSING + ("\n- [r6] While an initiative is `proposed`, when the person runs `work abandon` on the "
                       "initiative, `work` shall set the status of the initiative to `abandoned`.")
DIFFERING_GROUP = "work-queue#g4"
DIFFERING_RULE = "v15k"
# A line that parses there but that `spec logic` has no translation of (a count of other than an object), which
# the bar's `features generate` does not see: a line of the guarantees capability `review`, which has no scenarios
# (r41).
UNREAD = ("When the person runs `work start` on an initiative, `work` shall give a brief to at most two stages.")
UNREAD_CAPABILITY = "review"
# Lines of a requirement that has no parse (in work-queue) and of one that has no translation (in review), one of each
# for each such requirement a scenario names, in the order it names them (r41, r50); an item's ids from r5 on, and a
# requirement no Given puts in the item an id of the world's other item `OTHER` (b305).
NO_PARSE = [FAILING] + [FAILING.replace("frobnicate", w) for w in ("wibble", "zorble")]
NO_TRANSLATION = [UNREAD] + [UNREAD.replace("two", w) for w in ("three", "four")]
OTHER = "i8"


def give_faults(step):
    """Each item a Given put a requirement of no parse or no translation in (`owner`, `fault`) written with one line
    for each, by capability, as `<capability>#r5` on (g4); one a Given kept out of the item in the world's other item
    `OTHER`, as `<capability>#r8` on; what `work` names each requirement by."""
    codify(step)
    owner, fault = step.context.get("owner", {}), step.context.get("fault", {})
    items = {}
    for req, kind in fault.items():
        if req in owner:
            item = owner[req][1] if owner[req][0] == "item" else OTHER
            items.setdefault(item, {}).setdefault(kind, []).append(req)
    for item, kinds in items.items():
        blocks, first = [], 8 if item == OTHER else 5
        for kind, reqs in kinds.items():
            capability, texts = (CAPABILITY, NO_PARSE) if kind == "parse" else (UNREAD_CAPABILITY, NO_TRANSLATION)
            lines = ["- [r%d] %s" % (first + k, texts[k]) for k in range(len(reqs))]
            blocks.append("### %s\n\n#### [g4] Lines of %s\n%s" % (capability, kind, "\n".join(lines)))
            for k, req in enumerate(reqs):
                step.context.setdefault("says", {})[req] = "%s#r%d" % (capability, first + k)
        B().write_item(step, item, status="shaped", sections={"Requirements": "\n\n".join(blocks)})


# A term bullet that brings a lexicon problem the fixture's lexicon does not have (v_t12: a condition whose gloss
# names another kind, the brief, with "the"), and its term.
ILL_TERM = "briefed"
ILL_TERMED = "- **%s** (adjective of initiative): an initiative that the brief names." % ILL_TERM
# What `work` must answer with no person there: no stdin, and a ceiling on the run (D16).
NO_INPUT = {"stdin": subprocess.DEVNULL, "timeout": 120}


# `work line`'s option: (kind of its piece, a piece that conforms to its form, one that does not), in the fixture's
# spec (kinds initiative, work-item); `--given`'s piece goes into the group g4 the item's lines open.
PIECES = {
    "--relation": ("relation row", "| initiative | holds | work-item | many |", "| initiative | holds | frobnicator |"),
    "--universal": ("universal condition", "`work` shall commit every transition.", None),
    "--upstream": ("upstream entry", "bounded-context/ex.com/prod/up: the upstream, github: ex/up",
                   "the upstream, github: ex/up"),
    "--given": ("given block", "the file `notes.md` holds:\n  The first line.\n  The second line.",
                "an initiative i1 that is `proposed`"),
}
INTO = {"--relation": ["--into", "work-queue"], "--given": ["--into", "work-queue", "--given", "g4"]}
# `work line --retires`: a live requirement of the fixture's work-queue, an id it does not hold, and the new line.
LIVE = "work-queue#r1"
NONEXISTENT = "work-queue#r99"
LINE = ("While an initiative is `proposed`, when the person runs `work start` on the initiative, `work` shall set the status of the initiative to "
        "`started` and commit the initiative.")
# `work line --universal --retires`: spec/universal.md of one live condition U1 in the old language.
LIVE_U = "universal#U1"
NONEXISTENT_U = "universal#U9"
CONDITION = "`work` shall commit every transition and push it."
UNIVERSAL = ("---\nid: capability/ex.com/prod/ctx/universal\ntitle: Universal conditions\ngroup: guarantees\n"
             "language: codified-1\nretired: []\n---\n\n# Universal conditions\n\n## Behaviour\n\n"
             "- [U1] `work` shall commit every transition.\n")
CAPABILITY = "work-queue"       # the fixture's capability: the capability a scenario recodifies, put back to codified-1


def mine(step):
    """True when the step is of a scenario of features/readiness.feature."""
    return sys.modules["vocab"].origin(step.request.node) == "readiness"


def universal(step):
    """The fixture's codified spec, with a spec/universal.md of one live condition U1 in the old language."""
    codify(step)
    (step.repo / "spec" / "universal.md").write_text(UNIVERSAL)


def B():
    return sys.modules["shop_backlog_world"]


def codify(step, old=False):
    """D17's spec over the repository's `spec/`, once: the fixture less its uncodified `legacy.md`, its index naming
    the context `ex.com/prod/ctx`; with `old`, its work-queue in `language: codified-1`, as a recodify finds it."""
    if step.context.get("codified"):
        return
    spec = step.repo / "spec"
    shutil.copytree(SPEC, spec, dirs_exist_ok=True)
    (spec / "capabilities" / "legacy.md").unlink()
    index = spec / "index.md"
    index.write_text(re.sub(r"(?m)^id: .*$", "id: bounded-context/ex.com/prod/ctx", index.read_text(), count=1))
    if old:     # a Given that the capability has no language: no `language:` line at all (i1665)
        path = spec / "capabilities" / ("%s.md" % CAPABILITY)
        bare = step.context.get("languageless")
        path.write_text(path.read_text().replace("language: codified-2\n" if bare else "language: codified-2",
                                                 "" if bare else "language: codified-1"))
    step.context["codified"] = True


def block(title, text, terms=(), capability=CAPABILITY):
    return "### %s\n\n%s#### [g4] %s\n- [r5] %s" % (capability, "".join("%s\n\n" % t for t in terms), title, text)


# A universal condition of an item that `spec logic` reads a translation of, in the fixture's spec, and the id the
# item's universal block gives it, or UNREAD's (b203).
TRANSLATED_U = "When the person runs `work start` on an initiative, `work` shall commit the initiative."
ITEM_U = "U1"


def give_universal(step, name, condition):
    """The item `name` given the passing line and the universal condition `condition` as `U1` of its universal
    block; with no requirement line when a Given said the item holds no requirement (`lineless`, b516)."""
    codify(step)
    step.context.setdefault("universal_of", {})[name] = condition
    fields = step.context.get("item_fields", {}).get(name, {})
    lines = "" if name in step.context.get("lineless", ()) else block(fields.get("title", "Title of %s" % name),
                                                                       PASSING) + "\n\n"
    text = lines + "### universal\n\n- [%s] %s" % (ITEM_U, condition)
    B().write_item(step, name, sections={"Requirements": text})


def give_lines(step, name, text, terms=(), capability=CAPABILITY):
    """The item `name` given the one requirement line `text`, as `<capability>#r5` (work-queue's by default) in a
    group `g4`, after the term bullets `terms`."""
    codify(step)
    fields = step.context.get("item_fields", {}).get(name, {})
    B().write_item(step, name, sections={"Requirements": block(fields.get("title", "Title of %s" % name), text,
                                                               terms, capability)})


# The world's own request, which a request line of an item is a line of: a peer's, in the upstream's turn.
REQUEST = "q9"
PEER = "bounded-context/ex.com/prod/peer"


def request_text(outcome=None):
    return ("---\nid: request/ex.com/prod/ctx/%s\nkind: request\nasker: %s\npart_of: job-thread/ex.com/prod/t1\n"
            "status: open\nturn: upstream\n---\n\n# A peer's request\n\n## Lines\n1. %s\n\n## Questions\n\n"
            "## Answers\n\n## Outcomes\n%s\n## Resolution\n" % (REQUEST, PEER, PASSING,
                                                               "1. %s\n" % outcome if outcome else ""))


def write_request(step, outcome=None):
    """The world's request `q9`, its one line with the line outcome `outcome` (none when None)."""
    path = step.repo / ".shop" / "requests" / ("%s.md" % REQUEST)
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(request_text(outcome))
    step.context.setdefault("nodes", {})[REQUEST] = ("request", path.relative_to(step.repo).as_posix())


def link_request(step, line, item):
    """`the request line r1 is of the item i1`: the world's request q9 written with the line, the item taken in from it
    (`request: q9`), and the line kept as line 1 of q9, which is what `work` names it by."""
    write_request(step, step.context.get("lines", {}).get(line))
    B().write_item(step, item, request=REQUEST)
    step.context.setdefault("line_of", {})[line] = (REQUEST, 1)
    step.context.setdefault("says", {})[line] = "line 1 of request %s" % REQUEST


# The counter-proposal `work outcome rewritten` gives: a line that parses in the fixture's spec.
COUNTER = PASSING


_FEATURES = {}      # the spec's texts: {capability: its feature, None of one that does not generate}, once a process


def _generated(root, path):
    import features_generate
    try:
        with contextlib.redirect_stderr(io.StringIO()):     # what it leaves out of a group, said by its own tests
            return features_generate.generate(root, path)
    except features_generate.GenerateError:     # a line a scenario's spec makes not parse: no feature written
        return None


# The commands of the lines batches_world gives a batch's items, one each in turn, `work abandon` the first.
TRIGGERS = ("abandon", "sweep", "pause", "hold", "split", "sort")


def batch_group(step, title, k, line):
    """(title, line) of the `k`-th item batches_world gives a line: `line` with the k-th of TRIGGERS for its command, so
    no two items' lines share a trigger (v15n), and the title with `k` after it when an item before had it, so no two
    groups generate one scenario (v_s2): a batch's merged specification violates no rule (reviews r36, i1704)."""
    seen = step.context.setdefault("laid_titles", set())
    title = title if title not in seen else "%s %d" % (title, k)
    seen.add(title)
    return title, line.replace("`work abandon`", "`work %s`" % TRIGGERS[(k - 1) % len(TRIGGERS)])


# What the fixture's work-queue#g1 holds that spec check fails, taken out for a batch's world: its second statement
# (v15l) and its given block (v15m), so a batch's merged specification violates no rule (reviews r36, i1704).
UNRULED = (("- [r2] While an initiative is `proposed`, when the person runs `work start` on the initiative, `work` shall "
           "exit successfully.\n"), "\n```given\nan initiative i1 that is `proposed`\n```\n")


def featured(step):
    """The fixture's work-queue without what spec check fails (`UNRULED`); the feature of each capability of the
    codified spec that has none written, as `features generate` writes it, and a capability written so a group of
    which still has no scenario (the fixture's supervision, whose g2 no step words) left out, so a batch's merged
    specification has no group with no scenario (reviews r35, i1702)."""
    import batch_scenarioless
    from plumbing import layout
    found = layout.located(step.repo)
    queue = found.capability(CAPABILITY)
    text = queue.read_text()
    for part in UNRULED:
        text = text.replace(part, "", 1)
    queue.write_text(text)
    key = tuple((p.as_posix(), p.read_text()) for p in sorted(found.spec.rglob("*.md")))
    if key not in _FEATURES:
        _FEATURES[key] = {p.stem: _generated(step.repo, p) for p in sorted(found.capabilities.glob("*.md"))
                          if not found.feature(p.stem).is_file()}
    written = {name for name, text in _FEATURES[key].items() if text is not None}
    for name in written:
        found.feature(name).parent.mkdir(parents=True, exist_ok=True)
        found.feature(name).write_text(_FEATURES[key][name])
    for name in dict.fromkeys(g.split("#")[0] for g in batch_scenarioless.scenarioless(step.repo)):
        if name in written:
            found.capability(name).unlink()
            found.feature(name).unlink()
