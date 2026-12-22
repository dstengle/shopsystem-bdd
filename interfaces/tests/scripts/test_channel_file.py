"""channel_file: a file that is not of the channel form is not checked, and says what is wrong."""
import pytest
from channels_world import CHANNEL, World
from rules_world import Rules, run_rules

HEAD = 'purpose = "The notes, in a browser."\n'
PAGES = HEAD + '[[pages]]\nname = "notes"\n'
PLACE = PAGES + '[[pages.places]]\nname = "list"\nsurface = "note-list"\n'


@pytest.fixture
def rules(tmp_path):
    return Rules(World(tmp_path))


@pytest.mark.parametrize("text, why", [
    ("purpose = ", "Invalid value"),
    ("", "the channel has no purpose"),
    (HEAD + 'title = "Notes"\n', "the channel has no key title"),
    (HEAD + 'pages = "notes"\n', "pages of the channel is not a list"),
    (HEAD + 'pages = ["notes"]\n', "each page is a table"),
    (HEAD + "[[pages]]\n", "a page has no name"),
    (PAGES, "the page `notes` has no places"),
    (PLACE + '[[pages]]\nname = "notes"\n[[pages.places]]\nname = "list"\nsurface = "s"\n',
     "the page `notes` is said twice"),
    (PAGES + '[[pages.places]]\nname = "list"\n', "the place `list` has no surface"),
    (PLACE + 'role = "main"\n', "the place `list` has no key role"),
])
def test_a_file_of_another_form_is_not_checked(rules, text, why):
    rules.world.write("channels", CHANNEL, text)
    done = run_rules(rules.world.root, rules.checker)
    assert (done.returncode, done.stdout) == (2, "")
    assert "the channel `%s` is not of the channel form" % CHANNEL in done.stderr and why in done.stderr
    assert rules.checker.asked == []


def test_a_name_that_leaves_the_folder_is_no_channel(rules):
    rules.world.write("channels", CHANNEL, rules.world.channel_text())
    done = run_rules(rules.world.root, rules.checker, "../channels/" + CHANNEL)
    assert done.returncode == 2 and "does not exist" in done.stderr
