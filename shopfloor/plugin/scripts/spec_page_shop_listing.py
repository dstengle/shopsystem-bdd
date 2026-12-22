"""The shop listing, `shop work listing shop` (capability pages, i1867): `entries(shop, phrase)` gives a line for each
artifact of the shop, of whatever kind, with its name, its kind and its title. With a search phrase it is the search of
the pages (spec_page_search.matched) answered in the terminal: the artifacts the phrase matches, the nearest to it first
and those equally near in the order of the page of the search, each with the words around the first place in its text
where a word of the phrase stands, or `no matches`. A file that cannot be read is said, as in the other listings."""
import re

import spec_record_files
from plumbing import shop_files
from spec_code_files import FILE
from spec_page_names import order
from spec_page_search import KINDS, NONE, WORDS, artifacts, matched, retired
from spec_page_search_words import around, holding, words_of

BESIDE = 10     # the words a passage gives on either side of the one found


def body(artifact):
    """The words of an artifact beside its name and its title: its text without its fields and the heading it begins with;
    of a Python file, the whole."""
    if artifact.kind == FILE:
        return artifact.text
    return re.sub(r"\A\s*#+ .*", "", shop_files.frontmatter(artifact.text)[1])


def passage(artifact, near, words):
    """The words around the first place in the artifact's body where one of `words` stands. Where none does, "" when its
    name and title alone hold them, else the words around the first in its fields that they lack."""
    found = around(words, BESIDE)(body(artifact))
    if found or near != WORDS:
        return found
    called = "%s\n%s" % (artifact.name, artifact.title)
    return around([word for word in words if not holding([word])(called)], BESIDE)(artifact.text)


def entry(artifact, said=""):
    """The line of an artifact, with the passage `said`."""
    line = "%s  %s  %s" % (artifact.name, artifact.kind, artifact.shown)
    return "%s  |  %s" % (line, said) if said else line


def unread(shop):
    """The line of each file of the shop that cannot be read."""
    out = []
    for name in [*(name for _, name in shop.files()), *spec_record_files.files(shop)]:
        try:
            shop.find(name)
        except shop_files.Refused:
            out.append("%s  -  (its file cannot be read)" % name)
    return out


def entries(shop, phrase=None):
    """The lines of the shop listing: of every artifact by its kind, what is retired last in it, or of those that
    `phrase` matches, the nearest first; one of no words leaves none out."""
    words = words_of(phrase or "")
    if not words:
        every = sorted(artifacts(shop), key=lambda a: (order(a, KINDS)[0], bool(retired(a)), order(a, KINDS)[1]))
        return [entry(artifact) for artifact in every] + unread(shop)
    first, every, closeness = matched(shop, phrase, words)
    found = {artifact.name: artifact for artifact in first + every}.values()      # each once, in the order of the page
    lines = [entry(artifact, passage(artifact, closeness[artifact.name], words))
             for artifact in sorted(found, key=lambda a: closeness[a.name])]
    return (lines or [NONE]) + unread(shop)
