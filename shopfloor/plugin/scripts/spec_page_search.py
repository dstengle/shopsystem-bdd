"""The search of the shop's pages (capability pages, i1558, i1571): `opened(root, phrase)` gives the page of a search, a
link for each artifact the search phrase matches with its kind and its title, and `missing(name, why)` the page in place
of an artifact name that identifies nothing, which offers the name as a search and the way back to the front page.

A phrase matches an artifact whose name, title and text hold between them each of its words, in any order, in one of the
word's forms (spec_page_search_words). What the phrase names stands first, above the others: the artifact it is the name
of, also with its words joined by hyphens (`graph runner`), then those it is the title of. All that is found, what the
phrase names again among it, stands under a heading for each kind (KINDS) with how many of it there are, the first SHOWN
of a kind shown and the rest folded; within a kind what is live before what is retired, which is marked, a superseded or
rejected design-decision after those accepted, marked with its status, as retired (i1572); then those whose name and
title alone hold the words before the others. A phrase of no words gives the search box alone. `matched` finds them, for
the terminal's `shop work listing shop` too (spec_page_shop_listing, i1867)."""
import html
from dataclasses import dataclass, field
from itertools import groupby

import spec_record_files
from spec_code_files import FILE
from spec_page_names import order
from spec_page_search_words import holding, words_of
from spec_page_shell import HOME, WORKS, address, anchor, box_of, shell
from spec_pages import Shop

NONE = "no matches"
SHOWN = 20      # how many of a kind are shown, the rest folded
HEADINGS = {"capability": "Capabilities", "requirement": "Requirements", "item": "Items", "epic": "Epics",
            "batch": "Batches", "design-decision": "Design-decisions", "directive": "Directives", "quote": "Quotes",
            "review": "Reviews", "handoff": "Handoffs", "record": "Records", "measurement": "Measurements",
            FILE: "Python files"}
KINDS = tuple(HEADINGS)     # in the order of the page: what the shop does now, then its history, then its code
WHOLE_NAME, WHOLE_TITLE, NAME_AND_TITLE, WORDS = range(4)       # the closeness of an artifact to a phrase, the nearest first
WITHDRAWN = ("superseded", "rejected")      # the statuses of a design-decision no longer in force


@dataclass
class Search:
    phrase: str
    words: list = field(default_factory=list)
    found: list = field(default_factory=list)       # the artifacts it matches, each once, in the order the page gives them
    html: str = ""

    def as_dict(self):
        return {"kind": "search", "home": HOME, "work": WORKS, "search_box": box_of(self.phrase),
                "no_matches": bool(self.words) and not self.found,
                "results": [{"for": a.name, "kind": a.kind, "title": a.shown} for a in self.found]}


@dataclass
class Missing:
    """What is given in place of the page of the artifact name `name`, which is refused."""
    name: str
    html: str

    def as_dict(self):
        return {"home": HOME, "search_box": box_of(self.name), "links": [HOME]}


def artifacts(shop):
    """Each artifact of the shop, its records (i1867) and its Python files after the others."""
    yield from shop.every()
    yield from filter(None, map(shop.readable, spec_record_files.files(shop)))
    yield from filter(None, map(shop.readable, shop.code.files()))


def retired(artifact):
    """What marks the artifact as no longer in force, or "": "retired" for a requirement by its progress or any other by
    its status, and its status for a design-decision superseded or rejected (WITHDRAWN)."""
    if "retired" in (artifact.status, artifact.fields.get("progress")):
        return "retired"
    return artifact.status if artifact.kind == "design-decision" and artifact.status in WITHDRAWN else ""


def named(shop, phrase):
    """The artifact the search phrase is the name of, as it is written or with its words joined by hyphens, or None."""
    joined = "-".join(phrase.casefold().split())
    return next(filter(None, map(shop.readable, (phrase, joined, "design-decision/" + joined))), None)


def matched(shop, phrase, words):
    """(the artifacts the search phrase is the name or the title of, every artifact it matches, {an artifact's name: how
    near it comes to the phrase, one of WHOLE_NAME to WORDS}), the artifacts each in the order of its page."""
    own, title, holds = named(shop, phrase), " ".join(phrase.casefold().split()), holding(words)
    first, every, closeness = [], [], {}
    for artifact in artifacts(shop):
        called = "%s\n%s" % (artifact.name, artifact.title)
        if own is not None and artifact.name == own.name:
            near = WHOLE_NAME
        elif " ".join(artifact.title.casefold().split()) == title:
            near = WHOLE_TITLE
        elif holds(called):
            near = NAME_AND_TITLE
        elif holds("%s\n%s" % (called, artifact.text)):
            near = WORDS
        else:
            continue
        closeness[artifact.name] = near
        kind, name = order(artifact, KINDS)
        gone, is_first = bool(retired(artifact)), near <= WHOLE_TITLE
        every.append(((kind, gone, 0 if is_first else near, name), artifact))
        if is_first:
            first.append(((near, gone, kind, name), artifact))
    return (*([artifact for _, artifact in sorted(found, key=lambda f: f[0])] for found in (first, every)), closeness)


def listed(found):
    """The HTML list of the artifacts `found`, each a link with its kind and its title, marked when it is retired,
    superseded or rejected."""
    lines = ['<li><span class="kind">%s</span> %s%s%s</li>' % (
        html.escape(a.kind), anchor(a.name, a.name), " " + html.escape(a.shown) if a.shown != a.name else "",
        ' <span class="status">%s</span>' % retired(a) if retired(a) else "") for a in found]
    return "\n".join(['<ul class="found">', *lines, "</ul>"])


def section(kind, found):
    """The HTML of what was found of one kind: how many, the first of them, and the rest folded."""
    out = ["<section><h2>%s (%d)</h2>" % (HEADINGS[kind], len(found)), listed(found[:SHOWN])]
    if found[SHOWN:]:
        out.append("<details><summary>%d more</summary>\n%s\n</details>" % (len(found) - SHOWN, listed(found[SHOWN:])))
    return "\n".join([*out, "</section>"])


def opened(root, phrase, names=None):
    """The page of a search for `phrase` in the shop of `root`; `names`, its `reading` kept from one page to the next
    (spec_page_html)."""
    made, first, every = Search(phrase, words_of(phrase)), [], []
    shop = names.shop() if names else Shop(root)
    if made.words:
        first, every, _ = matched(shop, phrase, made.words)
        made.found = list({artifact.name: artifact for artifact in first + every}.values())
    out = ["<header><h1>Search</h1></header>\n<main>"]
    if every:
        out.append("<p>%d found</p>" % len(every))
        out += [listed(first)] if first else []
        out += [section(kind, list(found)) for kind, found in groupby(every, key=lambda a: a.kind)]
    elif made.words:
        out.append("<p>%s</p>" % NONE)
    made.html = shell("Search: %s" % phrase if made.words else "Search", "\n".join([*out, "</main>"]), phrase, shop)
    return made


def missing(name, why, shop=None):
    """What is offered in place of the page of `name` in the `shop`, refused as `why` says."""
    return Missing(name, shell("No page", '<p>%s</p>\n<p>Search for it above, or go to <a href="%s">the front page</a>.'
                                          "</p>" % (html.escape(str(why)), address("")), holds=name, shop=shop))
