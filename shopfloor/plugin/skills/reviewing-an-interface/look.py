"""look.py <base> <png> <action>...: one look at an interface in a browser, by the skill reviewing-an-interface.

Does the actions in order, each call from a fresh browser, then prints where it is, the page's visible text and its
numbered links, and saves a picture of the window to <png>. It runs in the skill's docker image, which holds the
browser. The actions:

  goto:</path>               open the path under <base>
  click:<link text>          click the first link of that text
  nth:<n>                    click the link of that number, as the last look printed it
  type:<selector>=<text>     fill the field; an = inside the selector's [...] is the selector's own
  press:<key>                press the key (Enter, Tab, ...)
  back                       go back one page
  scroll:<px>                scroll down by so many pixels
  size:<width>x<height>      size the window (1280x900 until then)
  full                       picture the whole page, not the window alone
"""
import re
import sys

TIMEOUT = 5000          # ms a click waits for its link
TEXT_LIMIT = 6000       # characters of the page's text printed
LINK_LIMIT = 150        # links printed
TYPED = re.compile(r"((?:\[[^\]]*\]|[^\[=])+)=(.*)", re.DOTALL)


def type_into(page, value):
    """Fill the field of `<selector>=<text>`, split at the first = outside the selector's brackets."""
    found = TYPED.fullmatch(value)
    if not found:
        sys.exit("look.py: type:%s is not type:<selector>=<text>" % value)
    page.fill(found.group(1), found.group(2))


def resize(page, value):
    width, height = value.split("x")
    page.set_viewport_size({"width": int(width), "height": int(height)})


def scroll(page, value):
    page.mouse.wheel(0, int(value))
    page.wait_for_timeout(150)


ACTIONS = {
    "click": lambda page, value: page.get_by_role("link", name=value).first.click(timeout=TIMEOUT),
    "nth": lambda page, value: page.locator("a").nth(int(value)).click(timeout=TIMEOUT),
    "type": type_into,
    "press": lambda page, value: page.keyboard.press(value),
    "back": lambda page, value: page.go_back(),
    "scroll": scroll,
    "size": resize,
}


def act(page, base, name, value):
    """Do one action on the page; a page opened by goto gives its HTTP status, any other action None."""
    if name == "goto":
        return page.goto(base + value).status
    if name not in ACTIONS:
        sys.exit("look.py: no action %s; its actions are goto, %s and full" % (name, ", ".join(ACTIONS)))
    ACTIONS[name](page, value)
    return None


def report(page, status, errors):
    """Print where the page is, its text, its numbered links and the errors of its console."""
    height = page.evaluate("document.documentElement.scrollHeight")
    print("AT", page.url, "| status", status, "| title", page.title(), "| page height", height)
    print(page.locator("body").inner_text()[:TEXT_LIMIT])
    print("LINKS")
    for number, link in enumerate(page.locator("a").all()[:LINK_LIMIT]):
        print(number, repr(link.inner_text()[:80]), link.get_attribute("href"))
    if errors:
        print("CONSOLE ERRORS", errors[:5])


def main(base, png, actions):
    from playwright.sync_api import sync_playwright     # only the docker image holds it
    status, whole, errors = None, False, []
    with sync_playwright() as playwright:
        page = playwright.chromium.launch().new_page(viewport={"width": 1280, "height": 900})
        page.on("console", lambda said: errors.append(said.text) if said.type == "error" else None)
        for action in actions:
            name, _, value = action.partition(":")
            if name == "full":
                whole = True
            else:
                status = act(page, base, name, value) or status
        page.wait_for_load_state()
        page.screenshot(path=png, full_page=whole)
        report(page, status, errors)


if __name__ == "__main__":
    if len(sys.argv) < 4:
        sys.exit(__doc__)
    main(sys.argv[1], sys.argv[2], sys.argv[3:])
