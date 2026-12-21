"""channel_file: a file that is not of the channel form is not checked, and says what is wrong; and how a thing is found by
its role and name."""
import pytest
from channel_file import Sought
from channels_world import CHANNEL, PAGE, SURFACE, FakeDrawings, World, run
from drawings import Node

HEAD = 'purpose = "The notes, in a browser."\n'
PAGES = HEAD + '[[pages]]\nname = "notes"\n'
PLACES = PAGES + '[[pages.places]]\nname = "list"\nsurface = "note-list"\n'
PLACE = PLACES + 'role = "main"\n'
ELEMENT = PLACE + '[[pages.places.elements]]\nelement = "note"\n'


def checked(world, text):
    world.write("surfaces", SURFACE, world.surface())
    world.write("channels", CHANNEL, text)
    return run(world.root, world.drawings)


@pytest.mark.parametrize("text, why", [
    ("purpose = ", "Invalid value"),
    ("", "the channel has no purpose"),
    (HEAD + 'title = "Notes"\n', "the channel has no key title"),
    (HEAD + 'pages = "notes"\n', "pages of the channel is not a list"),
    (HEAD + 'pages = ["notes"]\n', "each page is a table"),
    (HEAD + "[[pages]]\n", "a page has no name"),
    (PAGES, "the page `notes` has no places"),
    (PLACE + '[[pages]]\nname = "notes"\n[[pages.places]]\nname = "list"\nsurface = "s"\nrole = "main"\n',
     "the page `notes` is said twice"),
    (PAGES + '[[pages.places]]\nname = "list"\nrole = "main"\n', "the place `list` has no surface"),
    (PLACES, "the place `list` has no role"),
    (ELEMENT + 'label = "note"\n', "the element `note` has no role"),
    (ELEMENT + 'role = "link"\n', "the element `note` has no label and no pattern"),
    (ELEMENT + 'role = "link"\nlabel = "a"\npattern = "a"\n', "the element `note` has both a label and a pattern"),
    (ELEMENT + 'role = "link"\npattern = "("\n', "the pattern of the element `note` is no regular expression"),
])
def test_a_file_of_another_form_is_not_checked(tmp_path, text, why):
    world = World(tmp_path)
    done = checked(world, text)
    assert (done.returncode, done.stdout) == (2, "")
    assert "the channel `%s` is not of the channel form" % CHANNEL in done.stderr and why in done.stderr
    assert world.drawings.asked == []


def test_a_name_that_leaves_the_folder_is_no_channel(tmp_path):
    world = World(tmp_path)
    world.write("channels", CHANNEL, world.channel_text())
    done = run(tmp_path, FakeDrawings(), "../channels/" + CHANNEL)
    assert done.returncode == 2 and "does not exist" in done.stderr


def test_a_place_whose_surface_does_not_exist_is_not_checked(tmp_path):
    world = World(tmp_path)
    world.write("channels", CHANNEL, world.channel_text())
    done = run(tmp_path, world.drawings)
    assert done.returncode == 2 and "the surface `%s` of the page `%s` does not exist" % (SURFACE, PAGE) in done.stderr


@pytest.mark.parametrize("sought, found", [
    (Sought("link", label="note-1"), True),
    (Sought("link", label="note"), False),
    (Sought("button", label="note-1"), False),
    (Sought("link", pattern=r"note-\d"), True),
    (Sought("link", pattern=r"note"), False),       # the whole name, never a part of it
    (Sought("button", pattern=r"note-\d"), False),
    (Sought("link"), True),
    (Sought("link", label=""), False),
])
def test_a_thing_is_found_by_its_role_and_whole_name(sought, found):
    assert sought.finds(Node("link", "note-1")) is found
