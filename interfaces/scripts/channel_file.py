"""A channel as it is kept: the TOML file `channels/<name>.toml` of the context folder.

    purpose = "<one sentence>"

    [[pages]]
    name = "work"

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
"""
import re
import tomllib
from dataclasses import dataclass
from pathlib import Path

from surface_file import NAME

KEYS = {"purpose": str, "pages": list}
PAGE_KEYS = {"name": str, "places": list}
SOUGHT_KEYS = {"role": str, "label": str, "pattern": str}
PLACE_KEYS = {"name": str, "surface": str, "elements": list, **SOUGHT_KEYS}
ELEMENT_KEYS = {"element": str, **SOUGHT_KEYS}


class NoChannel(Exception):
    """No channel of the name is kept."""


class Malformed(Exception):
    """The file kept is not of the channel form."""


@dataclass(frozen=True)
class Sought:
    """The role and accessible name a thing is found by; a name of None is any."""
    role: str
    label: str | None = None
    pattern: str | None = None

    def __str__(self):
        named = "" if self.label is None else " named `%s`" % self.label
        return "nothing of the role `%s`%s" % (
            self.role, named if self.pattern is None else " whose name is of the pattern `%s`" % self.pattern)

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


def read(root, name):
    """The channel `name` of the context folder `root`."""
    path = Path(root) / "channels" / (name + ".toml")
    if not NAME.fullmatch(name) or not path.is_file():
        raise NoChannel(name)
    try:
        table = tomllib.loads(path.read_text(encoding="utf-8"))
    except ValueError as error:     # no TOML, or no UTF-8
        raise Malformed(str(error)) from error
    _held(table, KEYS, "the channel", ("purpose",))
    return Channel(name, _named(table.get("pages", []), "name", "page", _page))


def _page(table, what):
    _held(table, PAGE_KEYS, what)
    if not table.get("places"):
        raise Malformed("%s has no places" % what)
    return tuple(_named(table["places"], "name", "place", _place).values())


def _place(table, what):
    _held(table, PLACE_KEYS, what, ("surface",))
    return Place(table["name"], table["surface"], _sought(table, what),
                 _named(table.get("elements", []), "element", "element", _element))


def _element(table, what):
    _held(table, ELEMENT_KEYS, what)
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


def _named(tables, key, kind, read_one):
    """{name: what `read_one` reads of its table}, each name said once."""
    out = {}
    for table in tables:
        if not isinstance(table, dict):
            raise Malformed("each %s is a table" % kind)
        name = table.get(key)
        if not isinstance(name, str) or not name.strip():
            raise Malformed("a %s has no %s" % (kind, key))
        if name in out:
            raise Malformed("the %s `%s` is said twice" % (kind, name))
        out[name] = read_one(table, "the %s `%s`" % (kind, name))
    return out


def _held(table, keys, what, needed=()):
    for key, value in table.items():
        if key not in keys:
            raise Malformed("%s has no key %s" % (what, key))
        if not isinstance(value, keys[key]):
            raise Malformed("%s of %s is not a %s" % (key, what, keys[key].__name__))
    for key in needed:
        if not table.get(key, "").strip():
            raise Malformed("%s has no %s" % (what, key))
