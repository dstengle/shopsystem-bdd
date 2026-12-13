"""The plugin's first screen (b1100): the README's opening, before its first `## ` section (no heading of its own, as
test_readme_pitch fixes the headings), says the pain before the mechanism, who the plugin is for, what a first
session ends with and the platforms it runs on, and reaches the install lines and `/tutorial`; plugin.json describes
the plugin in plain words, with keywords a user searches for, its repository and its homepage."""
import json

from plumbing import plugin_home

REPOSITORY = "https://github.com/dstengle/shopfloor"
FIRST_SECTION = "## A requirement and its scenario"
INSTALL = ("/plugin marketplace add dstengle/shopfloor", "/plugin install shopfloor@shopfloor")
INSIDER = ("shopsystem", "ears", "grammatical-framework", "GF", "controlled language", "harness")


def opening():
    text = plugin_home.README.read_text(encoding="utf-8")
    at = text.find("\n" + FIRST_SECTION + "\n")
    assert at > 0, "the README has no section %s" % FIRST_SECTION
    return text[:at]


def manifest():
    return json.loads((plugin_home.HOME / ".claude-plugin" / "plugin.json").read_text(encoding="utf-8"))


def test_the_opening_says_the_pain_before_the_mechanism():
    text = opening()
    assert "drift" in text and "guess" in text, "the opening does not say the pain: specs drift, Claude guesses"
    assert text.find("guess") < text.find("Gherkin"), "the pain comes after the mechanism"


def test_the_opening_says_who_the_plugin_is_for():
    assert "It is for " in opening()


def test_the_opening_says_what_a_first_session_ends_with():
    text = opening()
    assert "first session ends with" in text
    assert "passing" in text and "merged" in text


def test_the_opening_names_the_platforms():
    text = opening()
    assert "Linux x86_64" in text and "macOS on Apple silicon" in text and "devcontainer" in text


def test_the_opening_reaches_the_install_lines_and_the_tutorial():
    text = opening()
    assert [line for line in INSTALL if line not in text] == []
    assert "`/tutorial`" in text


def test_the_manifest_has_its_repository_and_homepage():
    data = manifest()
    assert data.get("repository") == REPOSITORY
    assert data.get("homepage") == REPOSITORY


def test_the_manifest_speaks_in_a_user_s_words():
    data = manifest()
    words = " ".join([data["description"]] + data["keywords"])
    assert [w for w in INSIDER if w.lower() in words.lower()] == []
    assert "requirements" in data["description"] and "Gherkin" in data["description"]
    assert len(data["description"]) <= 200, "the description is longer than a line a user reads"
    assert "claude-code" in data["keywords"]
