"""The check the upstream makes of a request's lines (the GF conversion's design §13, §13.4; requests r38): `work
outcome accepted` and a counter-proposal parse in the upstream's own requirement grammar, grammar 4 (spec_language),
and a refusal names the line, the refusal and `model parse`'s hint. An upstream whose `spec/index.md` or a capability
file does not say `language: codified-2` is refused, naming `migrate upgrade`. `root` is the upstream's repository,
where the check runs."""

import spec_read
from plumbing import layout
from plumbing.shop_files import Refused


def uncodified(root):
    """The upstream's first spec file without `language: codified-2`, as a path from its root, or None."""
    lay = layout.located(root)
    for path in [lay.index, *sorted(lay.capabilities.glob("*.md"))]:
        if not spec_read.codified(path, (spec_read.MARKER4,)):
            return path.relative_to(root).as_posix()
    return None


def check(root, lines):
    """Refuse the first line the upstream would not read; return None when every line passes."""
    old = uncodified(root)
    if old:
        raise Refused("the upstream's %s is not codified: run `shop migrate upgrade`" % old)
    import request_terms
    import spec_gf
    import spec_language
    for number, line in enumerate(lines, 1):
        if request_terms.is_proposal(line):     # a term proposal is checked against its form, not parsed (b42)
            request_terms.check(line, "work outcome")
            continue
        try:
            parsed = spec_language.parse(root, line)
        except (ImportError, spec_gf.GrammarError) as err:
            raise Refused("the upstream's requirement grammar could not be built (%s); run `%s`"
                          % (err, spec_gf.tools_grammar.install_command())) from err
        if parsed.tree is not None:
            continue
        why = "line %d does not parse in the upstream's requirement grammar: %s\n  %s" % (number, line, parsed.refusal)
        if not parsed.trees:
            hint = spec_language.hint(root, line, follow=False)
            why += "\n  parsed up to: %s\n  nearest words: %s" % (hint["prefix"], ", ".join(hint["near"]) or "(none)")
        raise Refused(why)
