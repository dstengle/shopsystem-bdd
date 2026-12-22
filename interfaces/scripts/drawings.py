"""The port the channels service has a page drawn behind: `draw(address)` gives the drawing of the page served at the
address, its accessibility tree as a Node, or raises NoBrowser, NotReachable or NotLoaded. Its adapter is
chromium_drawings.

A role is an ARIA role (`link`, `heading`, `main`), the whole page's is `document`, and a run of text is of the role
`text`, its name the text."""
from dataclasses import dataclass
from typing import Protocol


class NoBrowser(Exception):
    """There is no browser to draw with: its name, the package that installs it, and what was found instead."""

    def __init__(self, browser, package, why):
        super().__init__(why)
        self.browser, self.package = browser, package


class NotReachable(Exception):
    """The address does not answer."""


class NotLoaded(Exception):
    """The address answers, and its page does not finish loading within the time given."""


@dataclass(frozen=True)
class Node:
    role: str
    name: str = ""
    children: tuple = ()

    def below(self):
        """Each node under this one, itself left out."""
        waiting = list(self.children)
        while waiting:
            node = waiting.pop()
            yield node
            waiting.extend(node.children)


class Drawings(Protocol):
    def draw(self, address: str) -> Node: ...
