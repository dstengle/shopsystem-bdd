"""The worlds of the language service's general lines (parsing, b369), rows design_model_check_worlds' TABLE takes last:
a requirement that conforms to the language reference (the base world's r1), one that violates a reading rule (R2's
"the" with no antecedent, the rule named as the language reference names it) and one that uses a construct the
context's construct catalogue has no entry of (the plugin's catalogue written into the context with the entry of
`rc-object` left out), and one whose subject is a word no term has (b1143), whose refusal names the word and the
vocabulary-entry form, and one that says the K of X after a K of X of a row of the cardinality one (b230), and one whose trigger names the option `--json` twice in its list of options
(`codes-list`, b246). Each world but the base one is codified2_world's, its r1 the line here."""
import importlib.util
import re
import sys
from pathlib import Path

from plumbing import plugin_home


def _sibling(name, module):
    if module not in sys.modules:
        spec = importlib.util.spec_from_file_location(module, Path(__file__).with_name(name))
        sys.modules[module] = loaded = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(loaded)
    return sys.modules[module]


H = _sibling("design_model_check_handlers.py", "shop_design_model_check_handlers")
C2 = _sibling("codified2_world.py", "shop_codified2_world")
CATALOGUE = plugin_home.GRAMMAR / "constructs.md"
UNCATALOGUED = "rc-object"
UNKNOWN = "visitor"     # a word no term has, the subject of r1 (b1143)
ENTRY = "- **%s** (<part of speech>) →" % UNKNOWN
AGAIN = ("While a worktree of a session holds a file, when the session writes the file, `work` shall print the "
         "worktree of the session.")     # `of-relation-again` (b230): the row `worktree | of | session | one`
REPEATED = "--json"     # the option r1's trigger names twice (b246)
REPEATING = ("When the person runs `work backlog` with the `%s` and `%s` options, `work` shall exit successfully."
             % (REPEATED, REPEATED))


def line(text):
    return lambda step: C2.context(step.repo, H.PATH, [text])


def uncatalogued(step):
    """r1 a line of a relative clause on a verb's frame (`rc-object`), and a construct catalogue with no entry of it."""
    C2.context(step.repo, H.PATH, [C2.LINES["relative"][0]])
    text = re.sub(r"^## %s\n.*?(?=^## )" % re.escape(UNCATALOGUED), "", CATALOGUE.read_text(),
                  flags=re.MULTILINE | re.DOTALL)
    assert "## %s\n" % UNCATALOGUED not in text
    H.write(step.repo, "grammar/constructs.md", text)


ROWS = [
    (("requirement conform language reference",), lambda step: None, {}),
    (("requirement violate reading rule",), line(C2.LINES["antecedentless"][0]), {"r2": "R2"}),
    (("construct has no catalogue entry", "requirement use construct"), uncatalogued, {"c1": UNCATALOGUED}),
    (("no term has word", "requirement has subject", "subject has word"),
     line("When the %s ends a stage, `work` shall write a file." % UNKNOWN),
     {"w1": UNKNOWN, "the vocabulary-entry form": ENTRY}),
    (("requirement use `of-relation-again`",), line(AGAIN), {}),
    (("requirement use `codes-list`", "trigger repeat option"), line(REPEATING), {"o1": REPEATED},
     ("requirement has trigger",)),
]
