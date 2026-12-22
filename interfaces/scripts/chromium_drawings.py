"""A page as the real browser draws it: Playwright for Python with the headless Chromium shell. requirements.txt pins the
package and says how the browser is installed."""
import contextlib

from drawings import NoBrowser, NotLoaded, NotReachable

BROWSER = "chromium"
PACKAGE = "playwright"
LIBRARY = "error while loading shared libraries"
WITHIN = 30_000     # the milliseconds an address is given to answer and its page to load, and then to draw its data
BLANK = "about:blank"       # what a new page is at until an address answers
BUSY = "[aria-busy=true]"   # what a page marks the part of it that waits for its data with


@contextlib.contextmanager
def opened(address):
    """(the Playwright page of the address as the browser draws it, the response it came in), the browser closed after.
    A page that asks for its data once it is open is given with the data drawn: it asks for nothing more, and no part of
    it is busy."""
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
                response = page.goto(address, timeout=WITHIN, wait_until="networkidle")
                page.wait_for_selector(BUSY, state="detached", timeout=WITHIN)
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
