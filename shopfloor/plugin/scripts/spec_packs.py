"""The packs of a bounded context (the CNL 4 design, call 10): files of terms a context imports.

A plugin pack is `grammar/packs/<name>.md` of the plugin, a context's own pack `spec/packs/<name>.md` (with a `source:`
naming where it was copied from); both hold term entries under `## Glossary`, in the glossary's entry form, and may
hold `## Relations` and `## Definitions`. `spec/index.md` imports packs in its frontmatter: `imports: [cli, time]`.

The layers, lowest first (`layers`): each imported pack in the order listed, then the glossary of `spec/index.md`,
then each capability's `## Terms`. A word a higher layer defines that an imported pack defines too in the same sense
(`sense`: a verb, or a word of any other part of speech; b618: the verb "file" beside the base pack's noun) carries
`Redefines: <pack>` on its entry, else it is unmarked (v_t16); an import that names no pack is v_t17. The requirement
grammar of codified-1 does not read the packs' words: `model lexicon` and these checks do, and grammar 4
(spec_rgl_vocab) reads them as its layers.
"""
import re
from pathlib import Path

import spec_frames
import spec_lexicon
import spec_modules
from plumbing import layout, plugin_home

PLUGIN = plugin_home.PACKS
IMPORTS = re.compile(r"^imports:\s*\[(?P<names>[^\]]*)\]\s*$", re.MULTILINE)


def _frontmatter(text):
    found = re.match(r"---\n(.*?)\n---\n", text, re.DOTALL)
    return found.group(1) if found else ""


def imports(root):
    """The names `spec/index.md` imports, in its order."""
    path = layout.located(root).index
    found = IMPORTS.search(_frontmatter(path.read_text())) if path.is_file() else None
    return [n.strip() for n in found.group("names").split(",") if n.strip()] if found else []


def path_of(root, name):
    """The file of the pack `name`: the context's own, else the plugin's; None when neither has it."""
    for path in (layout.located(root).packs / ("%s.md" % name), PLUGIN / ("%s.md" % name)):
        if path.is_file():
            return path
    return None


def terms(path, where):
    return [t for t in (spec_lexicon.entry(b, where) for b in spec_lexicon._bullets(path.read_text(), "Glossary"))
            if t]


def redefines(term):
    """The packs an entry's `Redefines:` names."""
    return [n.strip() for n in spec_lexicon._field(term.text, "Redefines").split(",") if n.strip()]


def sense(term):
    """The word an entry defines and whether as a verb or not, the key by which a higher layer's entry takes the place
    of a pack's (b618): ("file", "verb") of the verb "file", ("file", "noun") of the base pack's noun."""
    return term.term, "verb" if term.category == "event" else "noun"


def kinds(root):
    """The kinds the imported packs define (a noun's term), in import order: in a context with a domain model each a
    declared object for the model (b609), which domain_model reads as `pack_kinds`."""
    out = []
    for name in imports(root):
        path = path_of(root, name)
        if path is not None:
            out += [t.term for t in terms(path, path.name) if t.category == "kind" and t.term not in out]
    return out


def declared(root):
    """The kinds a domain model names without declaring them (b206): in a codified-2 context grammar 4's base kinds
    `thing` and `agent` (spec_rgl_vocab's BASE_KINDS), then the imported packs' kinds (`kinds`); each a declared
    object for the model and a kind of the lexicon (domain_model, domain_model_check, spec_vocabulary_terms); read
    once a held state (spec_held)."""
    import spec_grammar4  # here: both import this module
    import spec_held
    import spec_rgl_vocab

    def read():
        base = tuple(spec_rgl_vocab.BASE_KINDS) if spec_grammar4.marked(root) else ()
        return base + tuple(k for k in kinds(root) if k not in base)
    return spec_held.memo(root, ("spec_packs.declared",), read)


def missing(root):
    """The imported names no pack is (v_t17)."""
    return [n for n in imports(root) if path_of(root, n) is None]


def layers(root, lexicon=None):
    """Every term with its layer, lowest first: (layer, term), a pack's layer `pack <name>`, the context's the file
    that holds the entry, or in a context with a domain model `module <module>` of its vocabulary file's module."""
    root = Path(root)
    out = []
    for name in imports(root):
        path = path_of(root, name)
        if path is not None:
            where = plugin_home.relative(path) if path.is_relative_to(plugin_home.HOME) else \
                path.relative_to(root).as_posix()
            out += [("pack %s" % name, t) for t in terms(path, where)]
    lexicon = lexicon or spec_lexicon.read(root)
    if spec_modules.exists(root):     # one namespace a module (the domain contract), after the packs
        import spec_vocabulary
        module = {e.where: e.layer for e in spec_vocabulary.entries(root)}
        return out + [("module %s" % module.get(t.where, t.where), t) for t in lexicon.terms]
    return out + [(t.where, t) for t in lexicon.terms]


def unmarked(root, lexicon=None):
    """Each of the context's terms that an imported pack defines too in its sense, with the packs its entry does not name in
    `Redefines:`, as {(where, term): [pack, ...]} (v_t16)."""
    by_pack, out = {}, {}
    for layer, t in layers(root, lexicon):
        if layer.startswith("pack "):
            by_pack.setdefault(sense(t), []).append(layer[len("pack "):])
            continue
        unnamed = [p for p in by_pack.get(sense(t), []) if p not in redefines(t)]
        if unnamed:
            out[(t.where, t.term)] = unnamed
    return out


def overlapping(root, lexicon=None):
    """(term, pack, the pack's frame) of each verb of the context's that keeps the request pack's sense beside its own
    (spec_lexicon's `beside`, b847) and whose frames take in every slot the same kind as the pack's, or one under or
    over it (v_t15): no line's kinds would tell the two senses apart. An actor is a subject of its own, which only it
    fills (spec_lf_clause)."""
    lexicon = lexicon or spec_lexicon.read(root)
    if not any(spec_lexicon.beside(t) for t in lexicon.terms):
        return []
    layered = layers(root, lexicon)
    pack = {t.term: t for layer, t in layered if layer == "pack request" and t.category == "event"}
    merged = spec_lexicon.Lexicon([t for _, t in layered])
    known, under = spec_frames.names(merged, frozenset(("thing", "agent"))), spec_frames.below(merged)
    return [(t, "request", pack[t.term].frame) for layer, t in layered
            if not layer.startswith("pack ") and spec_lexicon.beside(t) and t.term in pack
            and spec_frames.overlap(spec_frames.frames(t, known), spec_frames.frames(pack[t.term], known), under,
                                    top=("thing",))]


def problems(root, lexicon=None):
    """v_t16, v_t17 and v_t15 of a verb beside a pack's (`overlapping`) as (code, subject, message)."""
    out = [("v_t17", n, "spec/index.md imports the pack %s, which neither grammar/packs/ nor spec/packs/ has" % n)
           for n in missing(root)]
    out += [("v_t15", t.term, "%s: the verb %s takes in every slot the kinds the pack %s's %s takes (Frame: %s), or "
             "kinds under or over them: give it a frame whose subject is an actor or a kind that is no %s, or "
             "another verb" % (t.where, t.term, pack, t.term, frame, frame.split()[0]))
            for t, pack, frame in overlapping(root, lexicon)]
    out += [("v_t16", term, "%s: the pack %s defines %s too; mark the entry Redefines: %s" % (
        where, ", ".join(packs), term, ", ".join(packs))) for (where, term), packs in unmarked(root, lexicon).items()]
    return sorted(out)
