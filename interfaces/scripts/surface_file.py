"""A surface as it is kept: the TOML file `surfaces/<name>.toml` of the context folder.

    context = "<the bounded context, by its name in shop.toml>"
    purpose = "<one sentence>"

    [[states]]
    kind = "filled"                        # filled, empty or refused
    shows = ["batch", "batch.status"]      # objects, and attributes as <object>.<attribute>
    offers = ["pages.open"]                # operations, as <service>.<operation>

    [[states]]
    kind = "refused"
    concerns = "pages.open"                # the operation that was refused
    applies = false                        # said not to apply, with its reason: it shows and offers nothing
    reason = "<why>"
"""
import re
import tomllib
from dataclasses import dataclass
from pathlib import Path

KINDS = ("filled", "empty", "refused")
NAME = re.compile(r"[a-z0-9]+(-[a-z0-9]+)*")
KEYS = {"context": str, "purpose": str, "states": list}
STATE_KEYS = {"kind": str, "shows": list, "offers": list, "concerns": str, "applies": bool, "reason": str}


class NoSurface(Exception):
    """No surface of the name is kept."""


class Malformed(Exception):
    """The file kept is not of the surface form."""


@dataclass(frozen=True)
class State:
    kind: str
    shows: tuple = ()
    offers: tuple = ()
    concerns: str | None = None
    applies: bool = True
    reason: str = ""


@dataclass(frozen=True)
class Surface:
    name: str
    context: str
    purpose: str
    states: tuple


def read(root, name):
    """The surface `name` of the context folder `root`."""
    path = Path(root) / "surfaces" / (name + ".toml")
    if not NAME.fullmatch(name) or not path.is_file():
        raise NoSurface(name)
    try:
        table = tomllib.loads(path.read_text(encoding="utf-8"))
    except ValueError as error:     # no TOML, or no UTF-8
        raise Malformed(str(error)) from error
    _held(table, KEYS, "the surface")
    for key in ("context", "purpose"):
        if not table.get(key, "").strip():
            raise Malformed("the surface has no %s" % key)
    return Surface(name, table["context"], table["purpose"], tuple(_state(s) for s in table.get("states", [])))


def _state(table):
    if not isinstance(table, dict):
        raise Malformed("each of states is a table")
    _held(table, STATE_KEYS, "a surface state")
    if table.get("kind") not in KINDS:
        raise Malformed("the kind of a surface state is one of %s" % ", ".join(KINDS))
    for key in ("shows", "offers"):
        if not all(isinstance(v, str) for v in table.get(key, [])):
            raise Malformed("%s is a list of names" % key)
    return State(table["kind"], tuple(table.get("shows", [])), tuple(table.get("offers", [])), table.get("concerns"),
                 table.get("applies", True), table.get("reason", "").strip())


def _held(table, keys, what):
    for key, value in table.items():
        if key not in keys:
            raise Malformed("%s has no key %s" % (what, key))
        if not isinstance(value, keys[key]):
            raise Malformed("%s of %s is not a %s" % (key, what, keys[key].__name__))
