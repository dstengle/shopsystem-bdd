"""look.py, the helper of reviewing-an-interface, says each field a person can fill with a selector `type` takes, the
status of the page shown, and what it cut (i1588). A stand-in browser of a few pages is asked the same calls as
playwright's page; the browser itself runs in the skill's docker image, not here."""
import re
from contextlib import contextmanager
from types import SimpleNamespace

import pytest
from test_skill_reviewing_an_interface import look

BASE = "http://127.0.0.1:1"


class Element:
    """A stand-in for playwright's locator of one element."""

    def __init__(self, tag, text="", label="", visible=True, editable=True, **attributes):
        self.tag, self.text, self.label = tag, text, label
        self.visible, self.editable, self.attributes = visible, editable, attributes

    def inner_text(self):
        return self.text

    def get_attribute(self, name):
        return self.attributes.get(name)

    def is_visible(self):
        return self.visible

    def is_editable(self):
        return self.editable

    def evaluate(self, _script):
        return self.label

    def matches(self, selector):
        if selector.startswith("#") or selector.startswith("id="):
            return self.attributes.get("id") == selector.removeprefix("#").removeprefix("id=")
        tag, name = re.fullmatch(r"([a-z]*)(?:\[name=([\w-]+)\])?", selector).groups()
        return self.tag == tag and name in (None, self.attributes.get("name"))


class Found:
    """A stand-in for playwright's locator of every element a selector matches."""

    def __init__(self, elements):
        self.elements = elements

    def all(self):
        return self.elements

    def count(self):
        return len(self.elements)

    def inner_text(self):
        return self.elements[0].text


class TimeoutError(Exception):  # noqa: A001 - named as playwright's, which look.py knows by its name
    """A stand-in for playwright's TimeoutError."""


class Browser:
    """A stand-in for playwright's page: its pages by path, each a status and its elements. A key starts the
    navigation to the page /pressed (or none, when that page is not there), which ends only when it is waited for."""

    def __init__(self, pages):
        self.pages, self.url, self.pictures, self.leading = pages, "about:blank", [], None
        self.keyboard = SimpleNamespace(press=self.press)

    def open(self, path):
        self.url = BASE + path

    def press(self, _key):
        self.leading = "/pressed" if "/pressed" in self.pages else None

    @contextmanager
    def expect_navigation(self, timeout):
        assert timeout > 0
        yield
        if self.leading is None:
            raise TimeoutError("no navigation in %d ms" % timeout)
        self.open(self.leading)
        self.leading = None

    def shown(self):
        return self.pages[self.url[len(BASE):].partition("#")[0]]

    def goto(self, url):
        """As playwright's: no response when only the #place of the open page changes."""
        same = "#" in url and url.partition("#")[0] == self.url.partition("#")[0]
        self.url = url
        return None if same else SimpleNamespace(status=self.shown()[0])

    def get_by_role(self, _role, name):
        return SimpleNamespace(first=SimpleNamespace(click=lambda **_options: self.open(name)))

    def locator(self, selector):
        elements = self.shown()[1]
        if selector.startswith("[contenteditable]"):
            return Found([one for one in elements if "contenteditable" in one.attributes])
        return Found([one for one in elements if one.matches(selector)])

    def evaluate(self, script):
        return self.shown()[0] if "responseStatus" in script else 900

    def title(self):
        return "A title"

    def screenshot(self, path, full_page):
        self.pictures.append((path, full_page))

    def wait_for_load_state(self):
        pass

    def wait_for_timeout(self, _milliseconds):
        pass


def page_of(*elements, status=200, text="Hello"):
    return status, [Element("body", text), *elements]


def looked(capsys, pages, *actions):
    """What one look at the pages prints, line by line."""
    look().take(Browser(pages), BASE, "a.png", actions, [])
    return capsys.readouterr().out.splitlines()


def section(capsys, heading, *elements):
    """The lines under the heading of a look at a page of those elements, up to the next heading."""
    lines = looked(capsys, {"/": page_of(*elements)}, "goto:/")
    under = lines[lines.index(heading) + 1:]
    return under[:next((at for at, line in enumerate(under) if line.isupper()), len(under))]


def fields(capsys, *elements):
    """The lines of the fields of a page of those elements."""
    return section(capsys, "FIELDS", *elements)


@pytest.mark.parametrize("element, line", [
    (Element("input", id="q", name="query", label="Search"), "type:#q= label 'Search' name 'query'"),
    (Element("input", name="q", placeholder="Find"), "type:input[name=q]= placeholder 'Find' name 'q'"),
    (Element("textarea", label="Note"), "type:textarea= label 'Note'"),
    (Element("input", id="a b", name="user[mail]"), "type:input= name 'user[mail]'"),
    (Element("input"), "type:input= no name, label or placeholder"),
])
def test_a_field_is_printed_with_its_selector_and_what_names_it(capsys, element, line):
    assert fields(capsys, element) == [line]


def test_fields_alike_are_told_apart_by_their_number(capsys):
    alike = [Element("input", name="q", label=label) for label in ("First", "Second")]
    assert fields(capsys, *alike) == ["type::nth-match(input, 1)= label 'First' name 'q'",
                                      "type::nth-match(input, 2)= label 'Second' name 'q'"]


def test_a_field_nobody_can_fill_is_left_out_and_still_counted(capsys):
    kept = fields(capsys, Element("input", type="hidden"), Element("input", type="checkbox"),
                  Element("input", visible=False), Element("input", editable=False), Element("input", label="Last"))
    assert kept == ["type::nth-match(input, 5)= label 'Last'"]


@pytest.mark.parametrize("element, line", [
    (Element("input", name="q", **{"aria-labelledby": "h s"}), "type:input[name=q]= label 'Find a page' name 'q'"),
    (Element("input", label="Plain", **{"aria-labelledby": "h", "aria-label": "Said"}), "type:input= label 'Find'"),
    (Element("input", label="Plain", **{"aria-labelledby": "gone", "aria-label": "Said"}), "type:input= label 'Said'"),
    (Element("input", label="Plain", **{"aria-labelledby": "gone"}), "type:input= label 'Plain'"),
])
def test_a_label_is_read_from_aria_labelledby_first(capsys, element, line):
    heading, said = Element("h2", "Find", id="h"), Element("span", "a page", id="s")
    assert fields(capsys, heading, said, element) == [line]


def test_the_controls_type_does_not_fill_are_listed_apart(capsys):
    controls = [Element("select", id="country", label="Country"), Element("input", type="checkbox", name="keep"),
                Element("input", type="RADIO", label="Large"), Element("input", type="hidden", name="token"),
                Element("select", visible=False)]
    assert fields(capsys, *controls) == []
    assert section(capsys, "NOT TYPED", *controls) == [
        "select #country label 'Country'", "checkbox input[name=keep] name 'keep'",
        "radio :nth-match(input, 2) label 'Large'"]


def test_no_list_of_controls_where_there_are_none(capsys):
    assert "NOT TYPED" not in looked(capsys, {"/": page_of(Element("input"))}, "goto:/")


@pytest.mark.parametrize("pages, at", [
    ({"/": page_of(), "/pressed": page_of(status=500)}, "/pressed"),
    ({"/": page_of()}, "/"),
])
def test_a_key_is_looked_at_on_the_page_it_leads_to(capsys, pages, at):
    assert looked(capsys, pages, "goto:/", "press:Enter")[0].startswith("AT %s%s |" % (BASE, at))


def test_every_selector_printed_is_one_type_takes(capsys):
    module = look()
    elements = [Element("input", id="q"), Element("input", name="a"), Element("input"), Element("textarea"),
                Element("div", contenteditable="true"), Element("div", contenteditable="")]
    for line in fields(capsys, *elements):
        action = line.partition(" no name")[0].partition(" name ")[0]
        filled = []
        page = SimpleNamespace(fill=lambda selector, text, filled=filled: filled.append((selector, text)))
        module.act(page, BASE, "type", action.removeprefix("type:") + "notes")
        assert filled == [(action.removeprefix("type:")[:-1], "notes")], line


@pytest.mark.parametrize("actions, status", [
    (("goto:/",), "200"),
    (("goto:/", "click:/dead"), "404"),
    (("goto:/", "press:Enter"), "500"),
    (("goto:/dead", "click:/"), "200"),
    (("goto:/dead", "goto:/dead#changed"), "404"),
])
def test_the_status_is_of_the_page_shown(capsys, actions, status):
    pages = {"/": page_of(), "/dead": page_of(status=404), "/pressed": page_of(status=500)}
    assert "| status %s |" % status in looked(capsys, pages, *actions)[0]


def test_a_page_with_no_answer_has_no_status(capsys):
    assert "| status none |" in looked(capsys, {"/": page_of(status=0)}, "goto:/")[0]


def test_a_goto_to_another_place_of_the_open_page_is_looked_at(capsys):
    assert looked(capsys, {"/": page_of()}, "goto:/", "goto:/#changed")[0].startswith("AT %s/#changed |" % BASE)


def test_text_and_links_cut_off_are_said_so_with_how_many_there_are(capsys):
    module = look()
    links = [Element("a", "x" * (module.NAME_LIMIT + 1), href="/n")] * (module.LINK_LIMIT + 2)
    lines = looked(capsys, {"/": page_of(*links, text="t" * (module.TEXT_LIMIT + 3))}, "goto:/")
    assert "t" * module.TEXT_LIMIT in lines
    assert "TEXT CUT: the first 6000 of 6003 characters" in lines
    assert "LINKS CUT: the first 150 of 152 links" in lines
    assert "0 %r /n (its text cut: the first 80 of 81 characters)" % ("x" * 80) in lines


def test_nothing_is_said_cut_when_all_is_printed(capsys):
    printed = "\n".join(looked(capsys, {"/": page_of(Element("a", "Home", href="/"))}, "goto:/"))
    assert "0 'Home' /" in printed and "cut" not in printed.lower()


def test_full_pictures_the_whole_page():
    page = Browser({"/": page_of()})
    look().take(page, BASE, "a.png", ["goto:/", "full"], [])
    assert page.pictures == [("a.png", True)]
