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
ASKED = ("iframe", "frame")     # the elements that hold a frame axe-core asks for what it found; it asks no other
# The selector of an element that holds a frame, as axe-core writes it where it asks the frame and is there to write it.
SELECTOR = """(element, asked) => {
    const name = element.localName, from = name === "object" ? "data" : "src";
    if (asked.includes(name) && window.axe) {
        axe.setup(document);
        try { return axe.utils.getSelector(element); } finally { axe.teardown(); }
    }
    if (element.id) return name + "#" + CSS.escape(element.id);
    return element.hasAttribute(from) ? `${name}[${from}="${element.getAttribute(from)}"]` : name;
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
                not_asked = [path for frame in page.frames[1:] if (path := _put_in(frame, script, Error))]
                found = page.evaluate("options => axe.run(options)", {
                    "runOnly": {"type": "rule", "values": list({*rules, FRAME_TESTED})}, "resultTypes": list(CERTAIN)})
            except Error as error:
                raise NotRun(said(error)) from error
        nodes = [(rule, node["target"], certain) for kind, certain in CERTAIN.items() for rule in found[kind]
                 for node in rule["nodes"]]
        return (*(Finding(rule["id"], "%s: %s" % (rule["help"], _where(target[-1:])), certain, _where(target[:-1]))
                  for rule, target, certain in nodes if rule["id"] in rules),
                *(not_run_in(_where(target)) for rule, target, _ in nodes if rule["id"] == FRAME_TESTED),
                *(not_run_in(*path) for path in not_asked))

    def _script(self):
        try:
            from axe_playwright_python.sync_playwright import Axe
        except ImportError as error:
            raise NoChecker(self.pack, PACKAGE, str(error)) from error
        return Axe().axe_script


def _put_in(frame, script, error):
    """axe-core put in a frame, one it cannot be put in left without it; the path of one axe-core does not ask."""
    try:
        element = frame.frame_element()
        if element.evaluate("element => element.localName") not in ASKED:
            return _path(frame)
        if _loaded(frame, element):
            frame.evaluate(script)
            frame.evaluate(ANY_ORIGIN)
    except error:
        pass        # axe-core says that the frame gave no answer, unless the page has taken it away
    return None


def _path(frame):
    """The selector of each frame that holds the frame, outermost first, then its own; the page itself has none."""
    if frame.parent_frame is None:
        return ()
    return (*_path(frame.parent_frame), _where([frame.frame_element().evaluate(SELECTOR, ASKED)]))


def _loaded(frame, element):
    """Does the frame hold the document it is to? Not where its address does not answer, nor a lazy one out of view."""
    if frame.url in BLANK:
        return element.get_attribute("srcdoc") is None and (element.get_attribute("src") or "") in BLANK
    return not frame.url.startswith("chrome-error:")


def _where(target):
    """The selector of an element, that of each frame and each shadow host it is in before it."""
    return " ".join(" ".join(part) if isinstance(part, list) else part for part in target)
