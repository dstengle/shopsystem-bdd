"""reviewing-an-interface looks at an interface in a browser before each merge and has personas review it in rounds
(i1554, quote-292, quote-295), checked by reading the skill: its frontmatter names it and its description says when it
is used and when not; it is under 150 lines; its Process holds the look and the persona rounds with their rules; every
`shop work` command it names is one `--help` lists; and the docs index names shopfloor:reviewing-an-interface. Its
helper look.py is run on a stand-in page: the browser itself runs in the skill's docker image, not here."""
import importlib.util
import re

import pytest
from plumbing import plugin_home
from test_skill_descriptions import description
from test_skill_shaping_items import SKILLS, choices, process

SKILL = SKILLS / "reviewing-an-interface" / "SKILL.md"
LOOK = SKILL.with_name("look.py")
IMAGE = "mcr.microsoft.com/playwright/python:v1.49.0-noble"


def look():
    """The helper as a module: importing it needs no playwright, which only the image holds."""
    spec = importlib.util.spec_from_file_location("interface_look", LOOK)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


class Page:
    """A stand-in for playwright's page that keeps what it was asked to fill and how it was sized."""

    def __init__(self):
        self.filled, self.sizes = [], []

    def fill(self, selector, text):
        self.filled.append((selector, text))

    def set_viewport_size(self, size):
        self.sizes.append(size)


def step_holding(words):
    """The one step of the Process that holds the words."""
    found = [step for step in process(SKILL) if words in step]
    assert len(found) == 1, (words, len(found))
    return found[0]


def test_the_skill_has_its_name_and_description():
    text = SKILL.read_text()
    assert text.startswith("---\nname: reviewing-an-interface\n"), text[:60]
    said = description(SKILL)
    assert said.startswith("Use when the person asks to build, flesh out or review a page"), said
    assert "Not for a program's text output" in said, said


def test_the_skill_is_under_150_lines():
    assert len(SKILL.read_text().splitlines()) < 150


def test_the_look_is_made_before_the_merge():
    step = step_holding("**Look before the merge.**")
    for words in ("batch's worktree", "1200", "420", "read the picture", "two or three real tasks", "small product",
                  "large one", "Look notes", "shop work idea", "fix it before the merge"):
        assert words in step, words


def test_a_round_is_prepared_by_title_and_sample():
    step = step_holding("**Prepare a round.**")
    for words in ("three with nothing said", "two or three personas", "four to six tasks", "page's title",
                  "tests, a history and a delivered batch"):
        assert words in step, words


def test_a_persona_has_the_browser_alone_and_reports_by_task():
    step = step_holding("**Run the round.**")
    for words in ("fresh `shopfloor:interface-persona` agent", "no files and no code",
                  "the list of actions from \"The browser\"", "each call starts from a fresh browser",
                  "repeats the steps before it",
                  "neither what changed nor the earlier findings", "succeeded", "partly", "failed", "BLOCKS", "HURTS", "POLISH", "what to keep", "the one change"):
        assert words in step, words


def test_a_round_is_judged_and_the_rounds_stop():
    judged = step_holding("**Judge what blocks.**")
    for words in ("the interface's, the sample's or the specification's", "shop work record", "unblocks most"):
        assert words in judged, words
    stopped = step_holding("**Go again, or stop.**")
    for words in ("same tasks", "task by task", "no task is blocked", "rounds are used", "standing in for people"):
        assert words in stopped, words


def test_what_a_line_says_and_what_a_chore_holds():
    step = step_holding("**Shape the slice.**")
    for words in ("requirement line", "order, place and arrangement", "chore", "Look", "shared test helpers"):
        assert words in step, words


def test_it_gives_the_docker_commands_and_what_to_do_without():
    text = SKILL.read_text()
    run = next(line for line in text.splitlines() if line.startswith("docker run "))
    assert IMAGE in run and "--network host" in run, run
    assert "look.py" in text and "docker rm" in text
    assert "No docker: ask the person" in text and "never claim a look that was not made" in text


def test_it_gives_the_network_of_a_machine_and_of_a_container():
    browser = SKILL.read_text().partition("## The browser")[2].partition("## Process")[0]
    on_machine, in_container = [line for line in browser.splitlines() if line.startswith("docker run ")]
    assert "--network host " in on_machine, on_machine
    assert "--network container:<the output of hostname> " in in_container and IMAGE in in_container, in_container
    before_machine, between = browser.partition(on_machine)[0], browser.partition(on_machine)[2].partition(in_container)[0]
    assert "on the machine itself" in before_machine, before_machine
    assert "inside a container" in between and "/.dockerenv" in between, between


def test_it_says_what_to_do_when_docker_knows_no_container_of_that_name():
    browser = SKILL.read_text().partition("## The browser")[2].partition("## Process")[0]
    said = next(line for line in browser.splitlines() if "no such container" in line.lower())
    for words in ("--network host", "real name"):
        assert words in said, words


def test_it_says_where_a_field_s_selector_is_printed():
    browser = SKILL.read_text().partition("## The browser")[2].partition("## Process")[0]
    for words in ("each field", "the selector `type` takes", "status of the page shown", "what it cut"):
        assert words in browser, words


def test_every_command_it_names_is_one_its_script_has():
    named = set(re.findall(r"shop work ([a-z][a-z-]*)", SKILL.read_text()))
    assert named and named <= choices("work"), named


def test_the_docs_index_names_the_skill():
    assert "shopfloor:reviewing-an-interface" in (plugin_home.DOCS / "index.md").read_text()


@pytest.mark.parametrize("value, selector, text", [
    ("#q=notes", "#q", "notes"),
    ("input[name=q]=notes", "input[name=q]", "notes"),
    ("input[name=q]=a=b", "input[name=q]", "a=b"),
    ("form[id=f] input[name='q']=", "form[id=f] input[name='q']", ""),
])
def test_a_type_selector_may_hold_an_equals_sign(value, selector, text):
    page = Page()
    look().act(page, "http://127.0.0.1:1", "type", value)
    assert page.filled == [(selector, text)]


def test_a_window_is_sized_by_its_width_and_height():
    page = Page()
    look().act(page, "http://127.0.0.1:1", "size", "420x900")
    assert page.sizes == [{"width": 420, "height": 900}]


@pytest.mark.parametrize("action", ["fly:/", "type:#q"])
def test_an_action_it_cannot_do_is_refused_by_name(action):
    name, _, value = action.partition(":")
    with pytest.raises(SystemExit, match=name):
        look().act(Page(), "http://127.0.0.1:1", name, value)
