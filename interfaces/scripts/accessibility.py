"""The port the channels service has the rules of an accessibility rule pack run behind: `findings(address, rules)` gives
each Finding of the rules, named by their ids in the pack `pack`, on the page served at the address as a browser draws
it and in each frame of the page, with `not_run_in(*path)` for a frame it cannot run them in; it raises NoChecker,
NotRun, or, as the port drawings does, NoBrowser, NotReachable or NotLoaded. `ready()` raises NoChecker or NoBrowser
where there is no checker to run, whatever page there is. Its adapter is axe_checker."""
from dataclasses import dataclass
from typing import Protocol


class NoChecker(Exception):
    """There is no accessibility checker: its name, the package that installs it, and what was found instead."""

    def __init__(self, checker, package, why):
        super().__init__(why)
        self.checker, self.package = checker, package


class NotRun(Exception):
    """The checker could not run the rules on the page, as when its pack has no rule of an id."""


@dataclass(frozen=True)
class Finding:
    rule: str           # the id of the standing rule; "" is each of them, in a frame none was run in
    what: str           # what does not hold, and where on the page, or in the frame
    definite: bool      # False: the checker is uncertain
    frame: str = ""     # the frame of the page it is in, by its path; "" is the page itself


def not_run_in(*path):
    """The finding of a frame the checker cannot run in, what holds in it not known: `path` is the selector of each frame
    that holds it, outermost first, then its own."""
    return Finding("", "the accessibility checker cannot run in it", False, " ".join(path))


class AccessibilityChecker(Protocol):
    pack: str

    def ready(self) -> None: ...

    def findings(self, address: str, rules: tuple) -> tuple: ...
