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
    if (element.id) return (asked.includes(name) ? "" : name) + "#" + CSS.escape(element.id);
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
                frames = [put for frame in page.frames[1:] if (put := _put_in(frame, script, Error))]
                found = page.evaluate("options => axe.run(options)", {
                    "runOnly": {"type": "rule", "values": list({*rules, FRAME_TESTED})}, "resultTypes": list(CERTAIN)})
            except Error as error:
                raise NotRun(said(error)) from error
        nodes = [(rule, node["target"], certain) for kind, certain in CERTAIN.items() for rule in found[kind]
                 for node in rule["nodes"]]
        no_answer = [tuple(_where([part]) for part in target) for rule, target, _ in nodes if rule["id"] == FRAME_TESTED]
        return (*(Finding(rule["id"], "%s: %s" % (rule["help"], _where(target[-1:])), certain, _where(target[:-1]))
                  for rule, target, certain in nodes if rule["id"] in rules),
                *(not_run_in(*path) for path in _not_run_in(frames, no_answer)))

    def _script(self):
        try:
            from axe_playwright_python.sync_playwright import Axe
        except ImportError as error:
            raise NoChecker(self.pack, PACKAGE, str(error)) from error
        return Axe().axe_script


def _put_in(frame, script, error):
    """axe-core put in a frame, one it cannot be put in left without it: (the frame's path, does axe-core ask it?), None
    for a frame the page has taken away."""
    try:
        element = frame.frame_element()
        asked, path = element.evaluate("element => element.localName") in ASKED, _path(frame)
    except error:
        return None
    try:
        if asked and _loaded(frame, element):
            frame.evaluate(script)
            frame.evaluate(ANY_ORIGIN)
    except error:
        pass        # axe-core says that the frame gave no answer
    return path, asked


def _not_run_in(frames, no_answer):
    """The path of each frame no rule was run in, once: one that gave no answer, one axe-core does not ask, and each
    frame inside one of these, which axe-core does not reach."""
    closed = {*no_answer, *(path for path, asked in frames if not asked)}
    inside = (path for path, _ in frames if any(path[:end] in closed for end in range(1, len(path) + 1)))
    return dict.fromkeys((*no_answer, *inside))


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
