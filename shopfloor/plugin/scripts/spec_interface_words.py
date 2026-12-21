"""The interface words a requirement line uses (checking r255-r257, i1803, decision 0229): the words of the interface
word list, `grammar/interface-words.toml`, that name a part of an interface (`parts`) or an act on one (`acts`), which
a line leaves to the channel that owns the interface.

A line is read by the words its logical form names (model_domain's `uses`), not by its text: a part is looked for in
its nouns and attributes, alone or in a longer noun (`front page`), an act in its verbs. So the verb of "the person
links an item" and the name of the pages service are no interface word. model_domain gives model.lp each as
`interface_word(Q, W)`, and `specifies_pages(C)` of a capability that specifies the pages service, whose lines are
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


def used(named):
    """The interface words, sorted, among the (category, word) pairs a logical form names."""
    parts, acts = words()
    looked = {"kind": parts, "attribute": parts, "event": acts}
    return sorted({word for category, term in named for word in looked.get(category, ()) if _in(word, term)})
