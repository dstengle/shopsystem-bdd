"""The registry of a channel's standing rules as it is kept: the TOML file `rules/<channel>.toml` of the context folder.

    [[packs]]                              # the rules taken from a rule pack, each by its id in the pack
    name = "axe-core"
    rules = ["document-title", "image-alt"]

    [[rules]]                              # a rule from a remark of the person's
    id = "one-way-back"
    holds = "<what holds of every page>"
    quote = "quote-12"

    [[waivers]]                            # one rule let off one page
    rule = "image-alt"
    page = "work"
    reason = "<why>"                       # a waiver with none is a fault the check gives, not one of the form
"""
import tomllib
from dataclasses import dataclass
from pathlib import Path

from table_form import Malformed, held, named

KEYS = {"packs": list, "rules": list, "waivers": list}
PACK_KEYS = {"name": str, "rules": list}
RULE_KEYS = {"id": str, "holds": str, "quote": str}
WAIVER_KEYS = {"rule": str, "page": str, "reason": str}


class NoRegistry(Exception):
    """The channel has no registry: the path it would be kept at, from the context folder."""


@dataclass(frozen=True)
class Remarked:
    """A standing rule from a remark of the person's."""
    name: str
    holds: str
    quote: str


@dataclass(frozen=True)
class Waiver:
    rule: str
    page: str
    reason: str = ""

    def waives(self, page, finding):
        return (self.page, self.rule) == (page, finding.rule)


@dataclass(frozen=True)
class Registry:
    packs: dict         # {rule pack name: the ids of its rules the registry holds}
    remarked: tuple     # each Remarked
    waivers: tuple


def read(root, channel):
    """The registry of the channel `channel`, one that exists, of the context folder `root`."""
    kept = "rules/%s.toml" % channel
    path = Path(root) / kept
    if not path.is_file():
        raise NoRegistry(kept)
    try:
        table = tomllib.loads(path.read_text(encoding="utf-8"))
    except ValueError as error:     # no TOML, or no UTF-8
        raise Malformed(str(error)) from error
    held(table, KEYS, "the registry")
    packs = named(table.get("packs", []), "name", "rule pack", _pack)
    remarked = named(table.get("rules", []), "id", "standing rule", _remarked)
    ids = [rule for rules in packs.values() for rule in rules] + list(remarked)
    if not ids:
        raise Malformed("the registry holds no standing rule")
    for rule in ids:
        if ids.count(rule) > 1:
            raise Malformed("the standing rule `%s` is said twice" % rule)
    return Registry(packs, tuple(remarked.values()), tuple(map(_waiver, table.get("waivers", []))))


def _pack(table, what):
    held(table, PACK_KEYS, what)
    rules = table.get("rules", [])
    if not rules or not all(isinstance(rule, str) and rule.strip() for rule in rules):
        raise Malformed("the rules of %s are not a list of ids" % what)
    return tuple(rules)


def _remarked(table, what):
    held(table, RULE_KEYS, what, ("holds", "quote"))
    return Remarked(table["id"], table["holds"], table["quote"])


def _waiver(table):
    if not isinstance(table, dict):
        raise Malformed("each waiver is a table")
    held(table, WAIVER_KEYS, "a waiver", ("rule", "page"))
    return Waiver(table["rule"], table["page"], table.get("reason", "").strip())
