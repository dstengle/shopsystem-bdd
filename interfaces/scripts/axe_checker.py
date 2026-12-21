"""The adapter of the port accessibility: axe-core, held by axe-playwright-python, which requirements.txt pins, on the page
chromium_drawings opens. axe-core is put in each frame of the page; the one of the page itself then runs the rules, asks
that of each frame for what it found, and says by its rule `frame-tested` which frames gave no answer."""
from accessibility import Finding, NoChecker, NotRun, not_run_in
from chromium_drawings import opened, said
from drawings import NotReachable

PACKAGE = "axe-playwright-python"
CERTAIN = {"violations": True, "incomplete": False}     # axe-core's lists of what it found: is it sure of it?
FRAME_TESTED = "frame-tested"
ANY_ORIGIN = "axe.configure({allowedOrigins: ['<unsafe_all_origins>']})"    # else a frame of another origin is not asked
BLANK = ("", "about:blank")
# An element that holds a frame axe-core asks nothing of, by its selector; null is one it asks.
NOT_ASKED = """element => {
    const name = element.localName, from = name === "object" ? "data" : "src";
    if (name === "iframe" || name === "frame") return null;
    return element.id ? name + "#" + CSS.escape(element.id) : `${name}[${from}="${element.getAttribute(from)}"]`;
}"""


class AxeChecker:
    pack = "axe-core"

    def ready(self):
        self._script()
        with opened("about:blank"):     # it raises NoBrowser where there is none
            pass

    def findings(self, address, rules):
        script = self._script()
        from playwright.sync_api import Error
        with opened(address) as (page, response):
            if response is not None and not response.ok:    # another page is served in place of the one asked for
                raise NotReachable("it answers with the status %d" % response.status)
            if not rules:
                return ()
            try:
                page.evaluate(script)
                page.evaluate(ANY_ORIGIN)
                not_asked = [selector for frame in page.frames[1:] if (selector := _put_in(frame, script, Error))]
                found = page.evaluate("options => axe.run(options)", {
                    "runOnly": {"type": "rule", "values": list({*rules, FRAME_TESTED})}, "resultTypes": list(CERTAIN)})
            except Error as error:
                raise NotRun(said(error)) from error
        nodes = [(rule, node["target"], certain) for kind, certain in CERTAIN.items() for rule in found[kind]
                 for node in rule["nodes"]]
        return (*(Finding(rule["id"], "%s: %s" % (rule["help"], _where(target[-1:])), certain, _where(target[:-1]))
                  for rule, target, certain in nodes if rule["id"] in rules),
                *(not_run_in(_where(target)) for rule, target, _ in nodes if rule["id"] == FRAME_TESTED),
                *map(not_run_in, not_asked))

    def _script(self):
        try:
            from axe_playwright_python.sync_playwright import Axe
        except ImportError as error:
            raise NoChecker(self.pack, PACKAGE, str(error)) from error
        return Axe().axe_script


def _put_in(frame, script, error):
    """axe-core put in a frame, one it cannot be put in left without it; the selector of one axe-core does not ask."""
    try:
        element = frame.frame_element()
        not_asked = element.evaluate(NOT_ASKED)
        if not_asked:
            return not_asked
        if _loaded(frame, element):
            frame.evaluate(script)
            frame.evaluate(ANY_ORIGIN)
    except error:
        pass        # axe-core says that the frame gave no answer, unless the page has taken it away
    return None


def _loaded(frame, element):
    """Does the frame hold the document it is to? Not where its address does not answer, nor a lazy one out of view."""
    if frame.url in BLANK:
        return element.get_attribute("srcdoc") is None and (element.get_attribute("src") or "") in BLANK
    return not frame.url.startswith("chrome-error:")


def _where(target):
    """The selector of an element, that of each frame and each shadow host it is in before it."""
    return " ".join(" ".join(part) if isinstance(part, list) else part for part in target)
