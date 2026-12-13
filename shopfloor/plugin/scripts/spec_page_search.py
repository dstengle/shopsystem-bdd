"""The search of the shop's pages (capability pages, i1558): `opened(root, phrase)` gives the page of a search, a link for
each artifact the search phrase matches with its kind and its title, and `missing(name, why)` the page in place of an
artifact name that identifies nothing, which offers the name as a search and the way back to the front page.

A phrase matches an artifact whose name, title and text hold between them each of its words, whole, in any order and
whether in capitals or not. The artifact the phrase is the name of comes first, then those whose name and title alone
hold its words, then the others. A phrase of no words gives the search box alone."""
import html
import re
from dataclasses import dataclass, field

from spec_page_names import order
from spec_page_shell import address, anchor, box_of, shell
from spec_pages import Shop

NONE = "no matches"
STYLE = "\n.found{list-style:none;padding:0}.found li{margin:.4rem 0}"


@dataclass
class Search:
    phrase: str
    words: list = field(default_factory=list)
    found: list = field(default_factory=list)       # the artifacts it matches, in the order the page gives them
    html: str = ""

    def as_dict(self):
        return {"kind": "search", "search_box": box_of(self.phrase), "no_matches": bool(self.words) and not self.found,
                "results": [{"for": a.name, "kind": a.kind, "title": a.title} for a in self.found]}


@dataclass
class Missing:
    """What is given in place of the page of the artifact name `name`, which is refused."""
    name: str
    html: str

    def as_dict(self):
        return {"search_box": box_of(self.name), "links": [{"for": "front page"}]}


def words_of(phrase):
    """The words of a search phrase, each once, without the punctuation around it: an artifact name is one word."""
    stripped = (re.sub(r"^\W+|\W+$", "", word) for word in phrase.casefold().split())
    return list(dict.fromkeys(filter(None, stripped)))


def holding(words):
    """Whether a text holds each of `words`, as a function of the text."""
    forms = [(word, re.compile(r"(?<!\w)%s(?!\w)" % re.escape(word))) for word in words]

    def holds(text):
        text = text.casefold()
        return all(word in text and form.search(text) for word, form in forms)
    return holds


def artifacts(shop):
    """Each artifact of the shop, its Python files after the others."""
    yield from shop.every()
    yield from filter(None, map(shop.readable, shop.code.files()))


def matched(shop, phrase, words):
    """The artifacts of the shop that the search phrase matches, in the order of its page."""
    named, holds, ranked = shop.readable(phrase), holding(words), []
    for artifact in artifacts(shop):
        called = "%s\n%s" % (artifact.name, artifact.title)
        if named and artifact.name == named.name:
            ranked.append((0, artifact))
        elif holds(called):
            ranked.append((1, artifact))
        elif holds("%s\n%s" % (called, artifact.text)):
            ranked.append((2, artifact))
    return [artifact for _, artifact in sorted(ranked, key=lambda r: (r[0], order(r[1])))]


def opened(root, phrase, names=None):
    """The page of a search for `phrase` in the shop of `root`; `names`, its `reading` kept from one page to the next
    (spec_page_html)."""
    made = Search(phrase, words_of(phrase))
    if made.words:
        made.found = matched(names.shop() if names else Shop(root), phrase, made.words)
    out = ["<header><h1>Search</h1></header>\n<main>"]
    if made.found:
        out.append("<p>%d found</p>\n<ul class=\"found\">" % len(made.found))
        out += ['<li><span class="kind">%s</span> %s%s</li>' % (
            html.escape(a.kind), anchor(a.name, a.name), " " + html.escape(a.title) if a.title != a.name else "")
            for a in made.found]
        out.append("</ul>")
    elif made.words:
        out.append("<p>%s</p>" % NONE)
    made.html = shell("Search: %s" % phrase if made.words else "Search", "\n".join([*out, "</main>"]), STYLE, phrase)
    return made


def missing(name, why):
    """What is offered in place of the page of `name`, refused as `why` says."""
    return Missing(name, shell("No page", '<p>%s</p>\n<p>Search for it above, or go to <a href="%s">the front page</a>.'
                                          "</p>" % (html.escape(str(why)), address("")), holds=name))
