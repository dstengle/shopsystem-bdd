"""The worlds of design-model-check's scenarios in grammar 4 (b152, b240 phase 23), picked by the facts its Givens
kept (design_model_check_handlers_facts): each world of the table is the one a condition of the codified-1 Givens built
(design_model_check_handlers_conditions, _packs, _forms, codified2_world), its instance named by the scenario's first
of the kind, and what the output names each other instance by (`ALIASES`: an instance said as another was).

A row's facts must all be among the scenario's; the first row that matches builds the world, so a row comes before
any row whose facts are a part of its own. A row's fourth element, when it has one, names the facts its world holds
besides those it needs (b880); a scenario fact the matched row leaves unread, neither of these nor of `HELD` (what
every world holds), fails it through scenario_unread. A scenario whose facts no row has fails, naming them; a row of
`nothing` is the base world's."""
import importlib.util
import sys
from pathlib import Path


def _sibling(name, module):
    if module not in sys.modules:
        spec = importlib.util.spec_from_file_location(module, Path(__file__).with_name(name))
        sys.modules[module] = loaded = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(loaded)
    return sys.modules[module]


H = _sibling("design_model_check_handlers.py", "shop_design_model_check_handlers")
C = _sibling("design_model_check_handlers_conditions.py", "shop_design_model_check_handlers_conditions")
P = _sibling("design_model_check_handlers_packs.py", "shop_design_model_check_handlers_packs")
F = _sibling("design_model_check_handlers_forms.py", "shop_design_model_check_handlers_forms")
C2 = _sibling("codified2_world.py", "shop_codified2_world")
CACHE = _sibling("design_model_check_handlers_cache.py", "shop_design_model_check_handlers_cache")
ORDER = _sibling("design_model_check_worlds_order.py", "shop_design_model_check_worlds_order")     # b275
MEMBER = _sibling("design_model_check_worlds_member.py", "shop_design_model_check_worlds_member")     # b274, b297
NEGATED = _sibling("design_model_check_worlds_negated.py", "shop_design_model_check_worlds_negated")     # b232
PARSING = _sibling("design_model_check_worlds_parsing.py", "shop_design_model_check_worlds_parsing")     # b369
CATALOGUE = _sibling("design_model_check_worlds_catalogue.py", "shop_design_model_check_worlds_catalogue")     # b370
VALUE = _sibling("design_model_check_worlds_value.py", "shop_design_model_check_worlds_value")     # b418
FRAMES = _sibling("design_model_check_worlds_frames.py", "shop_design_model_check_worlds_frames")     # b420
ITEM = _sibling("design_model_check_worlds_item.py", "shop_design_model_check_worlds_item")     # b452
ELEMENT = _sibling("design_model_check_worlds_element.py", "shop_design_model_check_worlds_element")     # b544
RESPONSE = _sibling("design_model_check_worlds_response.py", "shop_design_model_check_worlds_response")     # b543
CHAIN = _sibling("design_model_check_worlds_chain.py", "shop_design_model_check_worlds_chain")     # b545
REDEFINES = _sibling("design_model_check_worlds_redefines.py", "shop_design_model_check_worlds_redefines")     # b847
CARDINALITY = _sibling("design_model_check_worlds_cardinality.py", "shop_design_model_check_worlds_cardinality")     # b187
ZERO = _sibling("design_model_check_worlds_zero.py", "shop_design_model_check_worlds_zero")     # b192
PRECEDENCE = _sibling("design_model_check_worlds_precedence.py", "shop_design_model_check_worlds_precedence")     # i1298
INVARIANT = _sibling("design_model_check_worlds_invariant.py", "shop_design_model_check_worlds_invariant")     # b542
WITHIN = _sibling("design_model_check_worlds_within.py", "shop_design_model_check_worlds_within")     # i1635
UNREAD = _sibling("scenario_unread.py", "shop_scenario_unread")     # b880


class As:
    """The step as a codified-1 condition's Given saw it: `the <kind> <name> is <word>`."""

    def __init__(self, step, name, word):
        self._step, self.names, self.text = step, [name], "the thing %s is %s" % (name, word)

    def __getattr__(self, attr):
        return getattr(self._step, attr)


def first(step, kind, default):
    return step.context.get("kinds", {}).get(kind, [default])[0]


def old(fn, kind, default, word):
    """A builder: the old condition `word` given to the first instance of `kind` (`default` when none was given)."""
    return lambda step: fn(As(step, first(step, kind, default), word))


def request(word):
    """A builder: the old condition `word` of the request, its file first named as `work request` names it."""
    def build(step):
        name = first(step, "request", "r1")
        kind, rel = step.context["nodes"][name]
        path = step.repo / rel
        text = path.read_text().replace("/%s\n" % name, "/q1\n", 1)
        path.unlink()
        step.context["nodes"][name] = (kind, ".shop/requests/q1.md")
        H.write(step.repo, ".shop/requests/q1.md", text)
        C.request(As(step, name, word))
        H.says(step, name, "q1")
    return build


def requirement(word):
    return old(C.requirement, "requirement", "r1", word)


def term(word):
    return old(C.term, "term", "t1", word)


def capability(word):
    return old(C.capability, "capability", "c1", word)


def frameless_verb(step):
    """The verb v1, a glossary entry of its own with no frame."""
    name = first(step, "verb", "v1")
    H.base(step.repo, step.context)
    index = step.repo / "spec" / "index.md"
    index.write_text(index.read_text() + "- **%s** (noun): a thing.\n" % name)
    C.term(As(step, name, "frameless"))


def sectionless(step):
    """A capability file with no `## Behaviour` section."""
    name = first(step, "capability", "c1")
    C.capability(As(step, name, "unnumbered"))
    path = step.repo / "spec" / "capabilities" / ("%s.md" % name)
    path.write_text(path.read_text().replace("- **When** asked", "- [r1] **When** asked").replace(
        "## Behaviour\n", "## Lines\n"))
    H.says(step, name, "%s.md" % name)


def line(*texts):
    """A builder: the smallest codified-2 world whose r1 (r2 ...) is `texts`."""
    return lambda step: C2.context(step.repo, H.PATH, list(texts))


def importing(step):
    """The context imports the CLI pack and its own pack p1, which defines t1 and t2, not a term a Given says it does
    not have."""
    H.base(step.repo, step.context)
    terms = [t for t in step.context.get("pack_terms") or step.context.get("kinds", {}).get("term", ["t1"])
             if t not in step.context.get("outside", ())]
    P.pack(step.repo, first(step, "pack", "p1"), *terms)
    P.imports(step.repo, "cli", first(step, "pack", "p1"))


def current_index(step):
    H.given_index(As(step, "d1", "current"))


def unmigrated(step):
    """A `records/` directory at the root, which the final layout has not."""
    H.write(step.repo, "records/old.md", "# old\n")


def clingoless(word):
    def build(step):
        step.context["interpreter"] = word
    return build


def stale_catalogue(step):
    F.given_catalogue(As(step, "r2", "stale"))
    F.stale_catalogue(step)


def stale_index(step):
    H.given_index(As(step, "d2", "stale"))
    C.stale(step)


def unattributed(step):
    F.given_unattributed(step)
    H.says(step, "t1", "--about")


def served(step):
    """The capability c1, sound: one requirement and its scenario."""
    name = first(step, "capability", "c1")
    H.write(step.repo, "spec/capabilities/%s.md" % name, H.cap(name, ["- [r1] **When** asked, `thing` shall answer."]))
    H.write(step.repo, "features/%s.feature" % name, H.feature(name, "@r1"))


def nothing(step):
    pass


HELD = ()     # the facts every world holds, read by all (b880)
NONCONFORMING = "When a session ends a stage, `work` shall banana the stage."
AMBIGUOUS = "every session that follows a stage and the stage"     # the words r1 of "ambiguous" reads two ways
AT_MOST = "While at most one stage is `done`, when the person runs `work start`, `work` shall print a file."
AT_LEAST = "While at least three stages are `done`, when the person runs `work start`, `work` shall not print a file."
UNDONE = "While every stage is not `done`, when the person runs `work start`, `work` shall exit successfully."
TABLE = WITHIN.ROWS + INVARIANT.ROWS + PRECEDENCE.ROWS + ZERO.ROWS + CARDINALITY.ROWS + REDEFINES.ROWS + CHAIN.ROWS + RESPONSE.ROWS + ELEMENT.ROWS + ITEM.ROWS + CATALOGUE.ROWS + ORDER.ROWS + [
    # the base world: nothing violates a rule, and it has facts
    (("no thing violate rule",), nothing, {}),
    (("this bounded context has fact",), nothing, {}, ("this bounded context not has fact",)),
    # model check: a rule's code
    (("capability violate `v15a`",), capability("unnumbered"), {}),
    (("capability violate `v15b`",), capability("renumbered"), {}),
    (("capability violate `v15c`",), capability("reusing"), {}),
    (("requirement group violate `v15l`",), old(C.group, "requirement group", "r1", "compound"), {}),
    (("requirement group violate `v15n`",), old(C.group, "requirement group", "r1", "repeating"), {}),
    (("requirement group violate `v15m`",), old(C.group, "requirement group", "r1", "unexampled"), {}),
    (("requirement group violate `v_s3`",), old(C.requirement, "requirement group", "r1", "untested"), {}),
    (("scenario violate `v_s2`",), old(C.scenario, "scenario", "s1", "overtagged"), {}),
    (("request violate `v17`",), request("unanchored"), {}),
    (("request violate `v3`",), request("misresolved"), {}),
    (("requirement violate `v_t1`",), requirement("avoiding"), {}),
    (("requirement violate `v_p1`",), requirement("unparsed"), {}),
    (("requirement violate `w_example`",), requirement("exemplified"), {}),
    (("term violate `v_t2`",), term("duplicated"), {}),
    (("term violate `v_t3`",), term("selfavoiding"), {}),
    (("term violate `v_t12`",), term("relational"), {}),
    (("term violate `v_t13`",), term("misframed"), {}),
    (("term violate `v_t14`",), term("aspectless"), {}),
    (("term violate `v_t15`",), term("overlapping"), {}),
    (("term violate `v_t16`",), term("unmarked"), {}),
    (("pack violate `v_t17`",), lambda step: P.bounded_context(step, "misimporting"), {}),
    (("observation violate `w_uncited_obs`",), nothing, {}),
    (("capability violate `w_unserved_cap`",), served, {}, ("this bounded context has no job",)),
    # model check: a file not of its form
    (("request not conform request form",), request("misformed"), {}),
    (("capability not conform capability id form",), capability("misnamed"), {}),
    (("capability has no section",), sectionless, {}),
    (("feature not conform feature form",), old(C.misfiled, "feature", "f1", "misfiled"), {}),
    (("design-decision has no id",), old(C.headless, "design-decision", "d1", "headless"), {}),
    (("design-decision has no section",), old(C.headless, "design-decision", "d1", "headless"), {}),
    (("term not conform entry form",), term("malformed"), {}),
    (("this bounded context not conform final layout",), unmigrated, {}),
    (("scenario refer requirement id",), old(C.scenario, "scenario", "s1", "misreferring"), {},
     ("capability not holds requirement id", "scenario has capability")),
    (("interpreter not import `clingo`",), clingoless("clingoless"), {}),
    (("interpreter import `clingo`", "this interpreter not import `clingo`"), clingoless("clingoless"), {}),
    # model check: the entries of a verb
    (("verb has no frame",), frameless_verb, {}),
    (("term has no part of speech",), term("unlabelled"), {}),
    (("term has frame", "frame has preposition"), term("prepositional"), {}),
    (("term has frame",), term("multiframed"), {}),
    (("term is `attribute`", "term has sense"), term("attributed"), {}),     # b538: one attribute word, two kinds
    (("term has sense",), term("polysemous"), {}),
    (("term redefine pack",), term("redefining"), {}),
    (("this bounded context import pack",), importing, {}, ("pack has term", "pack not has term")),
    # model decisions, model rules, work record
    (("decisions index not holds index entry",), stale_index, {}, ("design-decision has index entry",)),
    (("no decisions index lack index entry",), current_index, {}),
    (("rule catalogue not holds catalogue entry",), stale_catalogue, {}, ("rule has catalogue entry",)),
    (("text not conform node id form",), unattributed, {}),
    (("requirement not conform language reference",), line(NONCONFORMING), {}),
] + MEMBER.ROWS + NEGATED.ROWS + FRAMES.ROWS + [
    # model parse: the constructs
    (("capability has requirement", "requirement use `only`", "requirement allow act"), capability("restricting"),
     {}, ("requirement oblige act",)),
    (("capability has requirement", "requirement use `only`", "requirement use `holds-relation`"),
     capability("holding"), {}, ("requirement has translation",)),
    (("capability has requirement", "requirement use `count`", "requirement use `holds-relation`"),
     capability("capping"), {}, ("requirement has translation",)),
    (("requirement has logical form", "requirement conform language reference"), nothing, {}),
    (("this corpus holds logical form",), nothing, {}, ("requirement has logical form",)),
    (("requirement has logical form",), requirement("ambiguous"), {"a1": AMBIGUOUS}),
    (("run on fragment",), requirement("unfinished"), {"f1": "thing#r1"}),
    (("count contradict count", "precondition holds count", "requirement forbid act"), line(AT_MOST, AT_LEAST), {},
     ("capability has requirement", "requirement has precondition", "requirement oblige act")),     # b233
    (("count contradict count",), capability("overcounted"), {}, ("capability holds count",)),
    # model parse: the caches
    (("parse cache holds parse",), CACHE.held, {}, ("requirement has parse",)),
    (("compiled grammar exist",), CACHE.compiled, {},
     ("no parse cache holds parse", "requirement has compiled grammar", "requirement has parse")),
    (("no parse cache holds parse",), CACHE.unheld, {}, ("requirement has parse",)),
    # model logic and model explain
    (("`spec` not unify code",), capability("unpairable"), {"r5": "r1"}),
    (("specification service not unify code",), capability("unpairable"), {"r5": "r1"},
     ("capability has requirement", "requirement forbid act", "requirement oblige act", "requirement use code")),
    (("precondition use `every`", "precondition use `not-condition`"), line(UNDONE), {},
     ("capability has requirement", "requirement has precondition", "requirement has translation")),     # b310
    (("requirement use `every`",), capability("exhaustive"), {},
     ("capability has requirement", "requirement forbid act", "requirement has trigger", "requirement oblige act")),
    (("capability has requirement", "requirement override requirement"), capability("overriding"), {}),
    (("requirement override requirement",), requirement("overridden"), {"r3": "r2"}),
    (("universal condition forbid act",), capability("contravening"), {},
     ("capability has requirement", "requirement oblige act")),
    (("requirement permit act",), capability("forbidding"), {},
     ("capability has requirement", "requirement forbid act")),
    (("requirement add no consequence",), requirement("restating"), {}, ("requirement has consequence",)),
    (("requirement use refusal",), requirement("refusing"), {}),
    (("capability is `codified-2`",), capability("recodified"), {}),
    (("capability is `codified-1`",), capability("old"), {"c1": "thing"}),
    (("capability has no language",), capability("languageless"), {"c1": "thing"}),     # i1665
    (("capability has requirement", "requirement conform language reference"), capability("recodified"), {},
     ("requirement has translation",)),
    (("capability has requirement", "requirement has no translation"), capability("unread"), {"r1": "shelf#r1"}),
    (("no capability holds requirement id",), old(C.requirement, "requirement id", "r1", "nonexistent"), {}),
] + VALUE.ROWS + PARSING.ROWS


def build(step):
    """The world of the first row whose facts the scenario's Givens all said, and its aliases said; a fact the row
    leaves unread (neither its facts, those it `reads` besides, nor one every world holds) fails the scenario (b880)."""
    facts = set(step.context.get("facts", ()))
    for row in TABLE:
        needed, builder, aliases = row[:3]
        if facts.issuperset(needed):
            left = facts - set(needed) - set(row[3] if len(row) > 3 else ()) - set(HELD)
            if left:
                UNREAD.unread(step, "the facts %s (its world reads %s)" % (sorted(left), sorted(needed)))
            builder(step)
            for name, said in aliases.items():
                H.says(step, name, step.context.get("says", {}).get(said, said))
            return
    raise AssertionError("no world of design-model-check has the facts %s" % sorted(facts))
