"""The port the surfaces service reads a domain model behind: `read(context)` gives the DomainModel of the bounded
context of that name, or raises Unreadable with why. Its adapter is shop_models."""
from dataclasses import dataclass
from typing import Protocol


class Unreadable(Exception):
    """The domain model of a bounded context cannot be read."""


@dataclass(frozen=True)
class DomainModel:
    objects: frozenset          # names
    attributes: frozenset       # <object>.<attribute>
    operations: frozenset       # <service>.<operation>
    refusable: frozenset        # the operations that have a refusal


class DomainModels(Protocol):
    def read(self, context: str) -> DomainModel: ...
