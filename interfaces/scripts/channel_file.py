"""A channel as it is kept: the TOML file `channels/<name>.toml` of the context folder.

    purpose = "<one sentence>"

    [[pages]]
    name = "work"
    address = "http://127.0.0.1:8000/"     # where the page is served, for the check of the channel's standing rules; or
                                           # "$<NAME>", the environment variable that says it, where it changes

    [[pages.places]]
    name = "work"
    surface = "work-page"                  # the surface that fills the place, by its name in surfaces/
    role = "main"                          # the role the place itself is drawn as
    label = "<accessible name>"            # and its accessible name, where it has one: label or pattern

    [[pages.places.elements]]
    element = "batch"                      # what a state of the surface shows or offers, as the surface names it
    role = "link"                          # the role it is drawn as in the place
    pattern = 'batch-\\d+'                  # its accessible name: label, exact, or pattern, a regular expression of
                                           # the whole name

Its flows, under `[[flows]]`, are read by flow_file.
"""
import re
import tomllib
from dataclasses import dataclass, field
from pathlib import Path

import flow_file
from surface_file import NAME
from table_form import Malformed, held, named

KEYS = {"purpose": str, "pages": list, "flows": list}
PAGE_KEYS = {"name": str, "address": str, "places": list}
SOUGHT_KEYS = {"role": str, "label": str, "pattern": str}
PLACE_KEYS = {"name": str, "surface": str, "elements": list, **SOUGHT_KEYS}
ELEMENT_KEYS = {"element": str, **SOUGHT_KEYS}


class NoChannel(Exception):
    """No channel of the name is kept."""


@dataclass(frozen=True)
class Sought:
    """The role and accessible name a thing is found by; a name of None is any."""
    role: str
    label: str | None = None
    pattern: str | None = None

    def __str__(self):
        named_as = "" if self.label is None else " named `%s`" % self.label
        return "nothing of the role `%s`%s" % (
            self.role, named_as if self.pattern is None else " whose name is of the pattern `%s`" % self.pattern)

    def finds(self, node):
        if node.role != self.role:
            return False
        if self.pattern is not None:
            return re.fullmatch(self.pattern, node.name) is not None
        return self.label is None or node.name == self.label


@dataclass(frozen=True)
class Place:
    name: str
    surface: str
    sought: Sought
    elements: dict      # {element: the Sought it is found by}


@dataclass(frozen=True)
class Channel:
    name: str
    pages: dict         # {page name: its places}
    addresses: dict = field(default_factory=dict)       # {page name: its address as the file says it, or ""}
    flows: tuple = ()


def read(root, name, placed=True):
    """The channel `name` of the context folder `root`; `placed` says whether each of its pages must have a place."""
    path = Path(root) / "channels" / (name + ".toml")
    if not NAME.fullmatch(name) or not path.is_file():
        raise NoChannel(name)
    try:
        table = tomllib.loads(path.read_text(encoding="utf-8"))
    except ValueError as error:     # no TOML, or no UTF-8
        raise Malformed(str(error)) from error
    held(table, KEYS, "the channel", ("purpose",))
    pages = table.get("pages", [])
    places = named(pages, "name", "page", _page)
    if placed and not all(places.values()):
        raise Malformed("the page `%s` has no places" % next(page for page in places if not places[page]))
    return Channel(name, places,
                   {page["name"]: page.get("address", "").strip() for page in pages},
                   flow_file.read(table.get("flows", [])))


def _page(table, what):
    held(table, PAGE_KEYS, what)
    return tuple(named(table.get("places", []), "name", "place", _place).values())


def _place(table, what):
    held(table, PLACE_KEYS, what, ("surface",))
    return Place(table["name"], table["surface"], _sought(table, what),
                 named(table.get("elements", []), "element", "element", _element))


def _element(table, what):
    held(table, ELEMENT_KEYS, what)
    if "label" not in table and "pattern" not in table:
        raise Malformed("%s has no label and no pattern" % what)
    return _sought(table, what)


def _sought(table, what):
    if not table.get("role", "").strip():
        raise Malformed("%s has no role" % what)
    if "label" in table and "pattern" in table:
        raise Malformed("%s has both a label and a pattern" % what)
    try:
        re.compile(table.get("pattern", ""))
    except re.error as error:
        raise Malformed("the pattern of %s is no regular expression: %s" % (what, error)) from error
    return Sought(table["role"], table.get("label"), table.get("pattern"))
