"""The adapter of the port accessibility: axe-core, run by axe-playwright-python on the page chromium_drawings opens.
requirements.txt pins the package, which holds axe-core itself."""
from accessibility import Finding, NoChecker, NotRun
from chromium_drawings import opened, said
from drawings import NotReachable

PACKAGE = "axe-playwright-python"
CERTAIN = {"violations": True, "incomplete": False}     # axe-core's lists of what it found: is it sure of it?


class AxeChecker:
    pack = "axe-core"

    def ready(self):
        self._axe()
        with opened("about:blank"):     # it raises NoBrowser where there is none
            pass

    def findings(self, address, rules):
        axe = self._axe()
        from playwright.sync_api import Error
        with opened(address) as (page, response):
            if response is not None and not response.ok:    # another page is served in place of the one asked for
                raise NotReachable("it answers with the status %d" % response.status)
            if not rules:
                return ()
            try:
                found = axe.run(page, options={"runOnly": {"type": "rule", "values": list(rules)},
                                               "resultTypes": list(CERTAIN)}).response
            except Error as error:
                raise NotRun(said(error)) from error
        return tuple(Finding(rule["id"], "%s: %s" % (rule["help"], _where(node["target"])), certain)
                     for kind, certain in CERTAIN.items() for rule in found[kind] for node in rule["nodes"])

    def _axe(self):
        try:
            from axe_playwright_python.sync_playwright import Axe
        except ImportError as error:
            raise NoChecker(self.pack, PACKAGE, str(error)) from error
        return Axe()


def _where(target):
    """The selector of an element, that of each frame and each shadow host it is in before it."""
    return " ".join(" ".join(part) if isinstance(part, list) else part for part in target)
