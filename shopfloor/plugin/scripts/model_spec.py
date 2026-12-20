"""The codified reading of scripts/spec (design model v5; the GF conversion's design §7, §8, §10, §13.4; CNL 4's
I19): a part of Model (model_facts).

A capability file with `language: codified-2` is read by spec_read into groups `<cap>#g<n>`, each requirement
`<cap>#r<n>` a member of one, and every requirement parsed in grammar 4 (spec_language): parsed(Q), unparsed(Q, Why)
or ambiguous(Q), its preconditions and trigger as pre(Q, Key) (v15k, v15n); exemplified(Q, Literal) for a code or
quoted string naming no declared constant (spec_example, w_example); given_condition(G, Line) for a given line that
is not example data (spec_read_given, v15m). `spec/universal.md` in `codified-2` gives the universal conditions (in
any other language it is v_p0), `spec/restated.json` the 0.29 ids a group may restate, and a typed glossary
(spec_lexicon) the terms with their categories. A scenario of a codified capability names its group by `@g<n>`:
generates(G, S); a requirement no group has is a member of itself, its scenario naming it by `@r<n>` (i1759); one of a derived requirement names it by its tag: derives(D, S) (spec_derive_scenarios, i1607)."""

import re
from collections import Counter

import spec_example
import spec_frames
import spec_lexicon
import spec_meaning
import spec_packs
import spec_read
import spec_read_given
import spec_read_ungrouped
import spec_rgl_vocab
import spec_value_kinds
from plumbing import layout

GRAMMAR_MISSING = object()


def term_word(t, shared=False):
    """The word a term's id is made of, as the 0.29 reader keyed it: a relation `<term> of <k1> to <k2>`, an attribute
    or condition entry with no gloss (it opens with a field), or a condition that is `shared` (another entry has its
    word), `<term> of <kind>`, any other the term."""
    word = t.term.replace("`", "").strip()
    if t.category == "relation" and len(t.kinds) == 2:
        return f"{word} of {t.kinds[0]} to {t.kinds[1]}"
    if t.category in ("attribute", "condition") and t.kinds and (shared and t.category == "condition" or not spec_lexicon.gloss(t.text)):
        return f"{word} of {', '.join(t.kinds)}"
    return word


def attribute_senses(terms, word):
    """True when `word`'s attribute entries are more than one and each is of other kinds: one quality said of two
    kinds (the availability of a shared store and of a channel) is two senses, which their kinds tell apart (b538)."""
    kinds = [tuple(sorted(u.kinds)) for u in terms if u.term == word and u.category == "attribute"]
    return len(kinds) > 1 and all(kinds) and len(set(kinds)) == len(kinds)


def bare(value):
    return value.replace("`", "").strip()


class SpecReading:
    """The part of Model that reads codified files."""

    def read_lexicon(self):
        """The typed glossary: a term for each entry (a word given in a second category gets `-<category>`), and a term
        for each value of each kind's attribute, with category, value_of and linearises facts."""
        self.fact("typed", self.context)
        lay = layout.located(self.root)
        index, where = lay.index, lay.relative(lay.index)
        for n, bullet in enumerate(spec_lexicon._bullets(index.read_text(), "Glossary"), 1):
            if spec_lexicon.entry(bullet, where) is None:
                self.problems.append(f"{where}: glossary bullet {n} is not '- **<term>** (<part of speech>): <text>'")
        lexicon = spec_lexicon.read(self.root)
        cats, n, terms = {}, 0, lexicon.terms
        words, known, kinds = Counter(t.term for t in terms), spec_frames.names(lexicon, spec_rgl_vocab.outer(self.root)), lexicon.kind_names()
        overlapping = spec_frames.overlapping(lexicon)
        unmarked = spec_packs.unmarked(self.root, lexicon)     # v_t16, and v_t17 of an import of no pack
        beside = {(t.where, t.term): p for t, p, _ in spec_packs.overlapping(self.root, lexicon)}     # v_t15, b847
        for name in spec_packs.missing(self.root):
            self.fact("misimported", self.context, name)
        for n, t in enumerate(terms, 1):
            word = " ".join(term_word(t, words[t.term] > 1).lower().split())
            ident = self.term_id(word)
            if cats.get(ident, t.category) != t.category:
                word = f"{word} {t.category}"
                ident = self.term_id(word)
            cats[ident] = t.category
            self.term(word, n, [" ".join(w.lower().split()) for w in t.nots])
            if t.category:
                self.fact("category", ident, t.category)
            misread = t.category == "event" and spec_frames.misread(t, known, shown=True)
            if misread:
                self.fact("misframed", ident, misread)
            elif t.category == "event" and spec_frames.frame(t, known) is None:
                self.fact("frameless", ident)
            if t.category == "event" and not t.aspect:
                self.fact("aspectless", ident)
            if lexicon.spelled(t):      # v_t6: a word the grammar spells itself (b847)
                self.fact("spelled", ident)
            if (t.where, t.term) in beside:
                self.fact("overlaps_pack", ident, beside[(t.where, t.term)])
            if t.category == "event" and sum(u.category == "event" for u in terms if u.term == t.term) > 1:
                # two senses of one verb, a noun of its word beside them another term (`<word> event`, b475)
                self.fact("senses", ident)
                if t.term in overlapping:
                    self.fact("overlapping", ident)
            if t.category == "attribute" and attribute_senses(terms, t.term):
                self.fact("senses", ident)     # one attribute word of two kinds (b538)
            for name in unmarked.get((t.where, t.term), ()):
                self.fact("unmarked", ident, name)
            if t.category == "condition" and spec_frames.relational(t, kinds):
                self.fact("relational", ident)
            self.fact("linearises", ident, f"{t.category} {t.term} ({', '.join(t.kinds)})")
            if t.category == "attribute" and spec_value_kinds.undeclared(t):     # b257
                self.fact("undeclared_values", ident)
            if t.category == "attribute":
                for k in t.kinds:
                    for v in t.values:
                        vid = f"term/{self.path}/{re.sub(r'[^a-z0-9]+', '-', f'{bare(v)} of {k}'.lower()).strip('-')}"
                        self.node(vid, "term")
                        self.fact("term_of", vid, self.context)
                        self.fact("category", vid, "value")
                        self.fact("value_of", vid, self.term_id(k), ident)

    def read_restated(self):
        self.restated = spec_read.restated(self.root)
        for key in self.restated:
            self.fact("restated_id", f"{key}@0.29")

    def parsed(self, ident, text, universal=False):
        """parsed, unparsed or ambiguous for one statement, in grammar 4 (spec_language), and its pre (v15k, v15n)
        unless it is a universal condition."""
        if self._grammar is GRAMMAR_MISSING:
            return
        import spec_gf
        import spec_language
        try:
            p = spec_language.parse(self.root, text)
        except (ImportError, spec_gf.GrammarError) as err:      # no pgf, no gf, or gf refused the sources
            self._grammar = GRAMMAR_MISSING
            self.toolless = err if isinstance(err, spec_gf.Missing) else None
            self.problems.append(f"the codified statements are not parsed: {err}"
                                 f"; run `{spec_gf.tools_grammar.install_command()}`")
            return
        if p.tree is not None and not universal:
            self.pre4(ident, p.tree)
        self.parsed4(ident, p)

    def parsed4(self, ident, p):
        """parsed, unparsed or ambiguous of a grammar 4 line (CNL 4's I19): a line of two meanings is ambiguous."""
        if p.tree is not None:
            self.fact("parsed", ident)
            self.unmentioned.add(ident)
        elif "more than one meaning" in (p.refusal or ""):
            self.fact("ambiguous", ident)
        else:
            self.fact("unparsed", ident, p.refusal)

    def pre4(self, ident, tree):
        """pre(Q, Key) of a grammar 4 line (v15k, v15n): its preconditions (While, Where) and its trigger, as their
        trees' text; a line with no trigger and no precondition has none."""
        t = spec_meaning.read(tree)
        if not isinstance(t, list) or t[0] not in ("Ubiq", "When", "If", "Necessary"):
            return
        pre, trig = t[1], t[2] if t[0] in ("When", "If") else None
        if pre != "NoPre" or trig is not None:
            self.fact("pre", ident, " | ".join("-" if x is None else spec_meaning.write(x) for x in (pre, trig)))

    def read_codified(self, cap, path, entry):
        doc = spec_read.capability(path)
        where = self.rel(path)
        self.problems += [f"{where}: {p}" for p in doc.problems]
        self.fact("codified", cap)
        entry["codified"] = True
        for r in doc.retired:
            m = re.fullmatch(r"([rg])(\d+)", str(r))
            if not m:
                self.problems.append(f"{where}: retired {r!r} is not r<n> or g<n>")
            elif m.group(1) == "g":
                self.fact("retired_group", cap, int(m.group(2)))
            else:
                self.retired.add((cap, int(m.group(2))))
                self.fact("retired_id", cap, int(m.group(2)))
        for g in doc.groups:
            gid = f"{cap}#{g.id}"
            if not spec_read_ungrouped.alone(g):     # else the requirement itself, a member of itself (i1759)
                self.node(gid, "requirement-group")
                self.fact("group_id", gid, cap, int(g.id[1:]))
            self.fact("in", gid, cap)
            self.groups[gid] = g
            for job in g.serves:    # decision 0140 (b641): a job a group serves is one this context has
                job = self.qualify(job, "job")
                self.node(job, "job")
                self.fact("serves", gid, job)
            for operation in g.graphs:      # its `graph:` line: the operation whose graph it joins (i1260)
                self.fact("joins", gid, operation)
            for name, n in g.restates:
                old = f"{name}#r{n}@0.29"
                self.fact("restates", gid, old)
                self.restated_by.setdefault(old, []).append(gid)
            for q in g.requirements:
                n = int(q.id[1:])
                qid = f"{cap}#{q.id}"
                self.node(qid, "requirement")
                self.fact("req_id", qid, cap, n)
                self.fact("member_of", qid, gid)
                entry["reqs"][n] = qid
                self.req_text[qid] = q.text
                self.group_of[qid] = gid
                self.parsed(qid, q.text)
                self.domain_line(path, qid, q.text)     # v_m1 (model_domain)
                for ref in q.supports:      # a port line's `Relied on by:`: each a requirement there is (b548)
                    found = self.resolve_req(ref, where)
                    if found:
                        self.fact("supports", qid, found)
                        self.want(found, "requirement", where)
                for word in spec_example.parameters(q.text, self.example_constants()):     # w_example (I18)
                    self.fact("exemplified", qid, word)
            for n, rid, text in g.odd:      # v15a with no id, v15b with an id used before
                qid = f"{cap}#line{n}" if rid is None else f"{cap}#{rid}~{n}"
                self.node(qid, "requirement")
                self.fact("member_of", qid, gid)
                if rid is not None:
                    self.fact("req_id", qid, cap, int(rid[1:]))
                self.req_text[qid] = text
            for line, block in g.given:     # v15m: a condition the statement has, not example data
                if not spec_read_given.example(line, block):
                    self.fact("given_condition", gid, line)

    def example_constants(self):
        """The declared constants a literal of a line may name (spec_example), read once."""
        if getattr(self, "_constants", None) is None:
            self._constants = spec_example.constants(spec_lexicon.read(self.root), self.root)
        return self._constants

    def read_universal(self):
        doc = spec_read.read_universal(self.root)
        if not doc.path.is_file():
            return
        if not spec_read.codified(doc.path, (spec_read.MARKER4,)):
            self.fact("uncodified", layout.located(self.root).relative(doc.path))
            return
        self.problems += [f"{layout.located(self.root).relative(doc.path)}: {p}" for p in doc.problems]
        self.history.update(f"universal-condition/{self.path}/u{str(r)[1:]}"     # a retired U<n> is history
                            for r in doc.frontmatter.get("retired") or [])
        for u in doc.conditions:
            uid = f"universal-condition/{self.path}/u{u.id[1:]}"
            self.node(uid, "universal-condition")
            self.fact("u_id", uid, int(u.id[1:]))
            self.req_text[uid] = u.text
            self.unmentioned.add(uid)
            self.parsed(uid, u.text, universal=True)

    def derived_names(self, cap):
        """The names of the derived requirements whose scenarios the capability's feature holds, read once."""
        entry = self.caps[cap]
        if "derived" not in entry:
            import spec_derive_scenarios
            entry["derived"] = {d.name for d in spec_derive_scenarios.of(self.root, entry["name"])}
        return entry["derived"]

    def codified_scenario(self, cap, key, title, tags, s):
        """generates(G, S) for each @g<n> tag naming a group of the capability and each @r<n> tag naming a requirement
        no group has (i1759), derives(D, S) for each tag that is the name of a derived requirement D whose scenario the
        capability's feature holds."""
        self.unmentioned.add(s)
        for tag in tags:
            if f"{cap}#{tag[1:]}" in self.groups and tag.startswith("@r"):
                self.fact("generates", f"{cap}#{tag[1:]}", s)
                continue
            m = re.fullmatch(r"@(g\d+)", tag)
            if not m:
                if "/" in tag and tag[1:] in self.derived_names(cap):
                    self.fact("derives", tag[1:], s)
                continue
            gid = f"{cap}#{m.group(1)}"
            if self.nodes.get(gid) == "requirement-group":
                self.fact("generates", gid, s)
            else:
                self.dangling.append(f"{key}: scenario {title!r} names {gid}, which {cap} does not have")
