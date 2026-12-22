"""Why a page is not drawn by a browser, each way an exception: chromium_drawings raises them, and rules_command says them."""


class NoBrowser(Exception):
    """There is no browser to draw with: its name, the package that installs it, and what was found instead."""

    def __init__(self, browser, package, why):
        super().__init__(why)
        self.browser, self.package = browser, package


class NotReachable(Exception):
    """The address does not answer."""


class NotLoaded(Exception):
    """The address answers, and its page does not finish loading within the time given."""
