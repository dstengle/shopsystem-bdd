"""look.py <base> <png> <action>...: one look at an interface in a browser, by the skill reviewing-an-interface.

Does the actions in order, each call from a fresh browser, then prints where it is with the status of the page shown,
the page's visible text, its numbered links, each field a person can fill and the controls type does not fill (select,
checkbox, radio), says what of these it cut, and saves a
picture of the window to <png>. It runs in the skill's docker image, which holds the browser. The actions:

  goto:</path>               open the path under <base>
  click:<link text>          click the first link of that text
  nth:<n>                    click the link of that number, as the last look printed it
  type:<selector>=<text>     fill the field, its selector as the last look printed it; an = inside the selector's
                             [...] is the selector's own
  press:<key>                press the key (Enter, Tab, ...), then wait for the page it leads to, if any
  back                       go back one page
  scroll:<px>                scroll down by so many pixels
  size:<width>x<height>      size the window (1280x900 until then)
  full                       picture the whole page, not the window alone
"""
import re
import sys

TIMEOUT = 5000          # ms a click waits for its link
LEADS = 2000            # ms a key is given to start a navigation to another page
SETTLE = 150            # ms the page is given after a key or a scroll
TEXT_LIMIT = 6000       # characters of the page's text printed
LINK_LIMIT = 150        # links printed
NAME_LIMIT = 80         # characters of a link's text printed
ERROR_LIMIT = 5         # console errors printed
TYPED = re.compile(r"((?:\[[^\]]*\]|[^\[=])+)=(.*)", re.DOTALL)
PLAIN = re.compile(r"[A-Za-z_][A-Za-z0-9_-]*")  # an id or a name a selector takes unquoted
FIELDS = ("input", "textarea", "[contenteditable]:not([contenteditable=false])")
NOT_FILLED = {"hidden", "submit", "button", "image", "reset", "checkbox", "radio", "file"}  # the inputs no text fills
CHOSEN = ("checkbox", "radio")  # the inputs a person sets, listed with select as controls type does not fill
STATUS = "performance.getEntriesByType('navigation')[0]?.responseStatus"  # of the document shown, however reached
LABELS = "e => Array.from(e.labels || []).map(label => label.innerText).join(' ')"


def type_into(page, value):
    """Fill the field of `<selector>=<text>`, split at the first = outside the selector's brackets."""
    found = TYPED.fullmatch(value)
    if not found:
        sys.exit("look.py: type:%s is not type:<selector>=<text>" % value)
    page.fill(found.group(1), found.group(2))


def press(page, value):
    """Press the key and wait for the page it leads to, so the look is of that page; a key that opens no page (Tab,
    a key a script takes) is given LEADS ms to start one."""
    try:
        with page.expect_navigation(timeout=LEADS):
            page.keyboard.press(value)
    except Exception as error:  # playwright's TimeoutError, known by its name: playwright is only in the image
        if type(error).__name__ != "TimeoutError":
            raise
    page.wait_for_timeout(SETTLE)


def resize(page, value):
    width, height = value.split("x")
    page.set_viewport_size({"width": int(width), "height": int(height)})


def scroll(page, value):
    page.mouse.wheel(0, int(value))
    page.wait_for_timeout(SETTLE)


ACTIONS = {
    "click": lambda page, value: page.get_by_role("link", name=value).first.click(timeout=TIMEOUT),
    "nth": lambda page, value: page.locator("a").nth(int(value)).click(timeout=TIMEOUT),
    "type": type_into,
    "press": press,
    "back": lambda page, value: page.go_back(),
    "scroll": scroll,
    "size": resize,
}


def act(page, base, name, value):
    """Do one action on the page."""
    if name == "goto":
        page.goto(base + value)
    elif name in ACTIONS:
        ACTIONS[name](page, value)
    else:
        sys.exit("look.py: no action %s; its actions are goto, %s and full" % (name, ", ".join(ACTIONS)))


def first_of(shown, whole, what):
    """How much of a thing is printed, said where it is cut."""
    return "the first %d of %d %s" % (shown, whole, what)


def selector_of(page, kind, number, field):
    """A selector that `type` takes and that finds this field alone: the field of that number among its kind."""
    ident, name = field.get_attribute("id") or "", field.get_attribute("name") or ""
    tries = ["#" + ident] if PLAIN.fullmatch(ident) else []
    if PLAIN.fullmatch(name) and kind.isalpha():
        tries.append("%s[name=%s]" % (kind, name))
    for selector in [*tries, kind]:
        if page.locator(selector).count() == 1:
            return selector
    return ":nth-match(%s, %d)" % (kind, number)


def label_of(page, field):
    """The field's label as a screen reader takes it: the text of the elements aria-labelledby names, else its
    aria-label, else the text of its <label>s."""
    named = (field.get_attribute("aria-labelledby") or "").split()
    by = " ".join(one.inner_text().strip() for ident in named for one in page.locator("id=" + ident).all())
    return by.strip() or (field.get_attribute("aria-label") or "").strip() or field.evaluate(LABELS)


def named_by(page, field):
    """What names the field: its label, placeholder and name, those it has."""
    said = (("label", label_of(page, field)), ("placeholder", field.get_attribute("placeholder")),
            ("name", field.get_attribute("name")))
    return " ".join("%s %r" % (what, text.strip()) for what, text in said if text and text.strip())


def shown(kinds, page):
    """Each element of those kinds a person can see, with its kind, its number among its kind and its type."""
    for kind in kinds:
        for number, field in enumerate(page.locator(kind).all(), 1):
            if field.is_visible():
                yield kind, number, field, (field.get_attribute("type") or "").lower()


def report_fields(page):
    """Print each field a person can fill: the `type` action that fills it, and its label, placeholder and name. Then
    the controls a person sets and type does not fill, select, checkbox and radio, each with its selector."""
    print("FIELDS")
    for kind, number, field, typed in shown(FIELDS, page):
        if typed not in NOT_FILLED and field.is_editable():
            print("type:%s=" % selector_of(page, kind, number, field),
                  named_by(page, field) or "no name, label or placeholder")
    controls = [(typed if kind == "input" else kind, kind, number, field)
                for kind, number, field, typed in shown(("select", "input"), page) if kind == "select" or typed in CHOSEN]
    if controls:
        print("NOT TYPED")
    for what, kind, number, field in controls:
        print(what, selector_of(page, kind, number, field), named_by(page, field) or "no name, label or placeholder")


def report(page, errors):
    """Print where the page is, its text, its numbered links, its fields and the errors of its console."""
    height = page.evaluate("document.documentElement.scrollHeight")
    print("AT", page.url, "| status", page.evaluate(STATUS) or "none", "| title", page.title(), "| page height", height)
    text = page.locator("body").inner_text()
    print(text[:TEXT_LIMIT])
    if len(text) > TEXT_LIMIT:
        print("TEXT CUT:", first_of(TEXT_LIMIT, len(text), "characters"))
    print("LINKS")
    links = page.locator("a").all()
    for number, link in enumerate(links[:LINK_LIMIT]):
        said = link.inner_text()
        cut = " (its text cut: %s)" % first_of(NAME_LIMIT, len(said), "characters") if len(said) > NAME_LIMIT else ""
        print("%d %r %s%s" % (number, said[:NAME_LIMIT], link.get_attribute("href"), cut))
    if len(links) > LINK_LIMIT:
        print("LINKS CUT:", first_of(LINK_LIMIT, len(links), "links"))
    report_fields(page)
    if errors:
        print("CONSOLE ERRORS", errors[:ERROR_LIMIT])
    if len(errors) > ERROR_LIMIT:
        print("CONSOLE ERRORS CUT:", first_of(ERROR_LIMIT, len(errors), "errors"))


def take(page, base, png, actions, errors):
    """One look: the actions in order on the page, then its picture and its report."""
    whole = False
    for action in actions:
        name, _, value = action.partition(":")
        if name == "full":
            whole = True
        else:
            act(page, base, name, value)
    page.wait_for_load_state()
    page.screenshot(path=png, full_page=whole)
    report(page, errors)


def main(base, png, actions):
    from playwright.sync_api import sync_playwright  # only the docker image holds it
    errors = []
    with sync_playwright() as playwright:
        page = playwright.chromium.launch().new_page(viewport={"width": 1280, "height": 900})
        page.on("console", lambda said: errors.append(said.text) if said.type == "error" else None)
        take(page, base, png, actions, errors)


if __name__ == "__main__":
    if len(sys.argv) < 4:
        sys.exit(__doc__)
    main(sys.argv[1], sys.argv[2], sys.argv[3:])
