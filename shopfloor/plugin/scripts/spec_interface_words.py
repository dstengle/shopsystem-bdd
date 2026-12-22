"""The interface words a requirement line uses (checking r258-r260, i1803, decision 0229): the words of the interface
word list, `grammar/interface-words.toml`, that name a part of an interface (`parts`) or an act on one (`acts`), which
a line leaves to the channel that owns the interface.

A line is read by the words its logical form names (model_domain's `uses`), not by its text: a part is looked for in
its nouns and attributes, alone or in a longer noun (`front page`), an act in its verbs. So the verb of "the person
links an item" and the name of the pages service are no interface word. A word the context's own domain model declares
is a word of its domain and left out (`spelled`, i1837): a part that is the name of an object or an attribute, an act
that is the name of an operation. A word only an imported pack brings is no element of the model and stays.
model_domain gives model.lp each as `interface_word(Q, W)`, and `specifies_pages(C)` of a capability that specifies the pages service, whose lines are
given as one count (`w_pages_interface_words`) and any other's by name (`w_interface_word`). Warnings: neither fails a
check."""
import tomllib
from functools import cache

from plumbing import plugin_home

LIST = plugin_home.GRAMMAR / "interface-words.toml"
PAGES = "service pages"      # the `specifies:` of a capability that specifies the pages service


@cache
def words():
    """(the parts, the acts) of the interface word list, each a tuple."""
    data = tomllib.loads(LIST.read_text(encoding="utf-8"))
    return tuple(data["parts"]), tuple(data["acts"])


def _in(word, term):
    """True when `term` is `word` or holds it as whole words."""
    return " %s " % word in " %s " % " ".join(term.lower().split())


def spelled(model):
    """The interface words that spell an element of the domain model `model` (domain_model.Model), a frozenset."""
    parts, acts = words()
    nouns = set(model.objects) | {a.name for o in model.objects.values() for a in o.attributes}
    return frozenset(nouns.intersection(parts) | {op.name for op in model.operations()}.intersection(acts))


def used(named, own=frozenset()):
    """The interface words, sorted, among the (category, word) pairs a logical form names, less those of `own`."""
    parts, acts = words()
    looked = {"kind": parts, "attribute": parts, "event": acts}
    return sorted({word for category, term in named for word in looked.get(category, ())
                   if word not in own and _in(word, term)})
