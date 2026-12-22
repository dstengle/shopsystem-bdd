"""The domain contract's part of scripts/spec (its design, §5.5 and §8): a part of Model (model_facts).

In a context with a domain model (`spec/modules/`): `model_problem(S, Why)` of each of domain_model_check's v_m8 and
`row_twice(S, Why)` of each of its v_t10 (a relation row an object declares twice, i1701), the
vocabulary's problems (spec_vocabulary) as `elementless(T, Why)` (v_t18), `unresolved(T, Why)` (v_t19),
`named_twice(T, Why)` (v_t20), `misfit(T, Why)` (v_t22), `unnamed_relation(R, Why)` (w_unnamed_relation,
spec_relation_phrases), `unnamed_object`, `location_definition`, `unseen_id_form` and `unrevised_term(T, Why)` (the
w_ warnings of spec_term_drift, i1682) and `retired_import(C, P)` (v_t21), `interface_word(Q, W)` of each interface
word a parsed requirement uses that spells no element of the model and `specifies_pages(C)`
(spec_interface_words, i1803), and
`foreign_term(Q, W, Why)` (v_m1) of each word a parsed requirement of a capability with a `module:` uses (a kind, a verb, an attribute or an actor of its logical form)
whose entries are all in vocabulary layers its module does not read; the facts of model_domain_lines of the model and of
each parsed requirement (v_m2-v_m7); `graph_decl(D, O)` of each graph declaration and `node_binding(B, O)` of each node binding (model_graphs); the facts of the aggregates and the use cases (domain_model_aggregates) and
`says_derived(Q, D)` of each requirement whose logical form is that of a requirement D an aggregate's structure gives (spec_derive);
of each such D (`read_derived`, i1600) `derived_for(D, O)`, O its operation (v_a5, v_a6), `states_reason(D, O, R)` of each
reason it states (v_m4), and `derived_unparsed(D, Why)` of one with no parse (v_derived_unparsed); the bound check's facts of model_bound (v_pb1-v_pb4);
`adapter_problem(Code, S, Why)` of adapter_cli_check's v_a1-v_a4,
`contract_op(C, O)` and `op_holds(C, O, Q)` of what each operation of an adapter contract holds (adapter_annotate;
v_a5, v_a6 against `requester`). In any context: `cites_record(I, R)` of each
`record/...` or `.shop/records/` path an item's `source:` names, with `new_item(I)` for an item numbered from
RECORDS_POLICY (the records policy, v_r1; an older item's citation is history, w_r1).
"""
import re

import adapter_annotate
import adapter_cli
import adapter_cli_check
import domain_model
import domain_model_aggregates
import domain_model_check
import model_bound
import model_domain_lines
import model_graphs
import spec_interface_words
import spec_packs
import spec_relation_phrases
import spec_term_drift
import spec_vocabulary
from backlog_items import RECORDS_POLICY
from model_parse import as_list, frontmatter
from plumbing import layout
from plumbing.frontmatter import module_of

FACTS = {"v_t18": "elementless", "v_t19": "unresolved", "v_t20": "named_twice", "v_t22": "misfit",
         spec_relation_phrases.CODE: "unnamed_relation", spec_term_drift.UNNAMED: "unnamed_object",
         spec_term_drift.LOCATION: "location_definition", spec_term_drift.UNSEEN: "unseen_id_form",
         spec_term_drift.UNREVISED: "unrevised_term"}


def uses(form):
    """(category, word) of each kind, actor, verb and attribute a logical form names."""
    from spec_lf_core import Atom, Box, Form, Ref
    out, todo = set(), [form]
    while todo:
        x = todo.pop()
        if isinstance(x, Ref):
            out.add(("kind", x.kind))
            if x.origin == "constant" and x.value:
                out.add(("actor", x.value))
        elif isinstance(x, Atom):
            if x.pred == "event":
                out.add(("event", x.args[1]))
            elif x.pred == "request":     # a request names its operation's verb (spec_lf_request)
                out.add(("event", x.args[2]))
            elif x.pred == "state":
                out.add(("event", x.args[0]))
            elif x.pred == "attr":
                out.add(("attribute", x.args[1]))
            todo += list(x.args)
        elif isinstance(x, (Box, Form)):
            todo += [getattr(x, f) for f in x.__dataclass_fields__]
        elif isinstance(x, (tuple, list)):
            todo += list(x)
    return out


class DomainReading:
    """The part of Model that reads the domain model, the vocabulary and the records policy."""

    def read_domain(self):
        if not domain_model.exists(self.root):
            return
        for code, subject, why in domain_model_check.problems(domain_model.load(self.root),
                                                                spec_packs.declared(self.root)):
            self.fact("row_twice" if code == "v_t10" else "model_problem", subject, why)
        for name, *args in model_domain_lines.model_facts(domain_model.load(self.root)):     # v_m2-v_m7
            self.fact(name, *args)
        for name, *args in model_bound.model_facts(domain_model.load(self.root)):     # the bound check (v_pb1-v_pb4)
            self.fact(name, *args)
        for name, *args in model_graphs.model_facts(domain_model.load(self.root)):     # graph declarations (i1260)
            self.fact(name, *args)
        for name, *args in domain_model_aggregates.model_facts(domain_model.load(self.root)):     # i1598
            self.fact(name, *args)
        for name, *args in model_graphs.binding_facts(self.root):     # the graph adapter contract's (i1413)
            self.fact(name, *args)
        for code, term, why in (spec_vocabulary.problems(self.root) + spec_relation_phrases.problems(self.root)
                                + spec_term_drift.problems(self.root)):     # i1682
            if code == "v_t21":
                self.fact("retired_import", self.context, term)
            else:
                self.fact(FACTS[code], term, why)
        # the CLI contract both ways, when spec/adapters/cli.toml exists (v_a1-v_a4)
        for code, subject, why in adapter_cli_check.problems(self.root, domain_model.load(self.root)):
            self.fact("adapter_problem", code, subject, why)
        for rel in adapter_annotate.contracts(self.root):     # what each operation holds (v_a5, v_a6)
            for ident, held in adapter_annotate.held(adapter_cli.read(self.root)).items():
                self.fact("contract_op", str(rel), ident)
                for q in held:
                    self.fact("op_holds", str(rel), ident, self.requirement_id(q))

    def requirement_id(self, short):
        """`<capability>#r<n>` as the facts name a requirement: its capability's `id:` before `#r<n>`; a derived
        requirement's name as it is."""
        name, _, n = short.partition("#")
        if not n:
            return short
        ids = self.__dict__.setdefault("_capability_ids", {})
        if name not in ids:
            path = layout.located(self.root).capability(name)
            ids[name] = frontmatter(path.read_text())[0].get("id") if path.is_file() else None
        return "%s#%s" % (ids[name] or name, n)

    def _layer_of(self):
        if getattr(self, "_layers", None) is None:
            self._layers = {e.where: e.layer for e in spec_vocabulary.entries(self.root)}
        return self._layers

    def domain_line(self, path, ident, text):
        """foreign_term(Q, W, Why) of a parsed requirement of a capability with a `module:` (v_m1), and the facts of
        its requests, refusals and sets against the model (model_domain_lines: v_m2-v_m7)."""
        if not domain_model.exists(self.root):
            return
        import spec_grammar4
        import spec_language
        import spec_lf
        parsed = spec_language.parse(self.root, text)
        if parsed.tree is None:
            return
        vocab = spec_grammar4.load(self.root)[0]
        form = spec_lf.form(vocab, parsed.tree)
        self._reader(vocab)
        derived =self._derived()
        for d in derived.get(spec_lf.show(form), ()) if derived else ():     # v_restates_derived
            self.fact("says_derived", ident, d)
        for name, *args in self._lines.facts(ident, form):
            self.fact(name, *args)
        data = frontmatter(path.read_text())[0]
        own = spec_interface_words.spelled(domain_model.load(self.root))     # the context's own words (i1837)
        for word in spec_interface_words.used(uses(form), own):     # w_interface_word, w_pages_interface_words (i1803)
            self.fact("interface_word", ident, word)
        if data.get("specifies") == spec_interface_words.PAGES:
            self.fact("specifies_pages", ident.partition("#")[0])
        module = module_of(data)
        port = str(module) in model_bound.ported(domain_model.load(self.root)) if module else False
        for name, *args in model_bound.line_facts(self._lines, ident, form, port):     # v_pb1-v_pb4
            self.fact(name, *args)
        if not module:
            return
        readable, layer_of = set(spec_vocabulary.layers_of(self.root, str(module))), self._layer_of()
        terms = self.lexicon_terms()
        for cat, word in sorted(uses(form)):
            layers = {layer_of.get(t.where) for t in terms if t.category == cat and t.term == word}
            if layers and None not in layers and not layers & readable:
                self.fact("foreign_term", ident, word, "%s is a word of %s, which the module %s does not read" % (
                    word, ", ".join(sorted(layers)), module))

    def _reader(self, vocab):
        """The reader of a line's facts against the model (model_domain_lines), made once."""
        if getattr(self, "_lines", None) is None:
            import spec_lexicon
            self._lines = model_domain_lines.Lines(domain_model.load(self.root), spec_lexicon.read(self.root),
                                                   vocab.verbs)
        return self._lines

    def read_derived(self):
        """derived_for, states_reason and derived_unparsed of each requirement an aggregate or a query gives (i1600, i1884);
        none once the grammar is found missing (model_spec's `parsed`)."""
        if self._grammar is not None or not domain_model.exists(self.root) \
                or not domain_model.load(self.root).derives:
            return
        import spec_derive
        import spec_grammar4
        for derived, form, why in spec_derive.forms(self.root):
            self.fact("derived_for", derived.name, derived.operation)
            if form is None:
                self.fact("derived_unparsed", derived.name, "%s: %s" % (derived.text, why.strip().splitlines()[0]))
                continue
            for name, *args in self._reader(spec_grammar4.load(self.root)[0]).facts(derived.name, form):
                if name == "states_reason":
                    self.fact(name, *args)

    def _derived(self):
        """The derived requirements of every aggregate and query by their logical form (spec_derive), read once."""
        if getattr(self, "_by_form", None) is None:
            import spec_derive
            self._by_form = spec_derive.by_form(self.root) if domain_model.load(self.root).derives else {}
        return self._by_form

    def lexicon_terms(self):
        if getattr(self, "_terms", None) is None:
            import spec_lexicon
            self._terms = spec_lexicon.read(self.root).terms
        return self._terms

    def read_sources(self):
        """cites_record(I, R) and new_item(I) of the items of `.shop/backlog/` (the records policy)."""
        for path in sorted(layout.located(self.root).backlog.glob("*.md")):
            found = re.fullmatch(r"[ib]([1-9]\d*)", path.stem)
            if not found:
                continue
            data, _ = frontmatter(path.read_text())
            ident = data.get("id") or path.stem
            cited = [s for s in as_list(data.get("source")) if re.match(r"(?:record/|\.shop/records/)", str(s))]
            for ref in cited:
                self.fact("cites_record", ident, str(ref))
            if cited and int(found.group(1)) >= RECORDS_POLICY:
                self.fact("new_item", ident)
