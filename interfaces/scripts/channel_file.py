"""A channel as it is kept: the TOML file `channels/<name>.toml` of the context folder.

    purpose = "<one sentence>"

    [[pages]]
    name = "work"
    address = "http://127.0.0.1:8000/"     # where the page is served, for the check of the channel's standing rules; or
                                           # "$<NAME>", the environment variable that says it, where it changes

    [[pages.places]]
    name = "work"
    surface = "work-page"                  # the surface that fills the place, by its name in surfaces/

Its flows, under `[[flows]]`, are read by flow_file.
"""
import tomllib
from dataclasses import dataclass, field
from pathlib import Path

import flow_file
from surface_file import NAME
from table_form import Malformed, held, named

KEYS = {"purpose": str, "pages": list, "flows": list}
PAGE_KEYS = {"name": str, "address": str, "places": list}
PLACE_KEYS = {"name": str, "surface": str}


class NoChannel(Exception):
    """No channel of the name is kept."""


@dataclass(frozen=True)
class Place:
    name: str
    surface: str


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
    return Place(table["name"], table["surface"])
