"""The adapter of the port drawings: Playwright for Python with the headless Chromium shell, the page's accessibility tree
read from the browser itself (Accessibility.getFullAXTree). requirements.txt pins the package and says how the browser
is installed."""
import contextlib

from drawings import NoBrowser, Node, NotLoaded, NotReachable

BROWSER = "chromium"
PACKAGE = "playwright"
ROLES = {"RootWebArea": "document", "StaticText": "text", "image": "img"}     # Chromium's names for the port's
LEFT_OUT = "InlineTextBox"      # each line a run of text is laid out in: its text again
LIBRARY = "error while loading shared libraries"
WITHIN = 30_000     # the milliseconds an address is given to answer and its page to finish loading
BLANK = "about:blank"       # what a new page is at until an address answers


class ChromiumDrawings:
    def draw(self, address):
        with opened(address) as (page, _):
            return tree(page.context.new_cdp_session(page).send("Accessibility.getFullAXTree")["nodes"])


@contextlib.contextmanager
def opened(address):
    """(the Playwright page of the address as the browser draws it, the response it came in), the browser closed after."""
    try:
        from playwright.sync_api import Error, sync_playwright
        from playwright.sync_api import TimeoutError as TimedOut
    except ImportError as error:
        raise NoBrowser(BROWSER, PACKAGE, str(error)) from error
    with sync_playwright() as playwright:
        try:
            browser = playwright.chromium.launch()
        except Error as error:
            raise NoBrowser(BROWSER, PACKAGE, said(error)) from error
        try:
            page = browser.new_page()
            try:
                response = page.goto(address, timeout=WITHIN)
            except Error as error:
                answered = isinstance(error, TimedOut) and page.url != BLANK
                raise (NotLoaded if answered else NotReachable)(said(error)) from error
            yield page, response
        finally:
            browser.close()


def said(error):
    """The one line of a Playwright error that says what is wrong: a library that is missing, else its first."""
    lines = error.message.splitlines()
    return next((line.strip() for line in lines if LIBRARY in line), lines[0] if lines else "")


def tree(nodes):
    """The Node of the page from the browser's flat list, a node the browser ignores replaced by those under it."""
    by_id = {node["nodeId"]: node for node in nodes}

    def drawn(node):
        under = tuple(found for child in node.get("childIds", ()) if child in by_id for found in drawn(by_id[child]))
        role = node.get("role", {}).get("value", "")
        if role == LEFT_OUT:
            return ()
        if node.get("ignored"):
            return under
        name = " ".join(str(node.get("name", {}).get("value", "")).split())
        return (Node(ROLES.get(role, role), name, under),)

    return drawn(nodes[0])[0]
