"""The step bindings of features/mail-client.feature on folders, filing a conversation in a folder and listing the
conversations of a folder or of the inbox, bound into test_mail_client.py; the world is mail_client_world's. A folder
is opened from the folders beside the conversations list (the inbox first), a conversation from the list it opens,
and ctrl+f files the conversation shown in the folder typed."""
from pytest_bdd import given, parsers, then, when

from mail_client_world import drive, keep_last_messages, keep_progress, kept, keys, store, typed

INBOX = "Inbox"


@given(parsers.parse("a folder {f}"))
def a_folder(world, f):
    world["folders"][f] = "Folder " + f


@given(parsers.parse("the folder {f} holds the conversation {c}"))
def holds_already(world, f, c):
    world["filed"][c] = f


@given(parsers.parse("the folder {f} holds no conversation"))
def holds_none(world, f):
    assert f not in world["filed"].values()
    world["empty"].add(f)


@given(parsers.parse("no folder holds the conversation {c}"))
def in_no_folder(world, c):
    assert c not in world["filed"]


def folder_opened(world, name):
    """Open the folder `name`, or the inbox with None, from the folders beside the conversations list."""
    names = [None] + store().folders(world["dir"])
    return keys("ctrl+l", "left", *(["up"] * len(names)), *(["down"] * names.index(name)), "enter")


def opened_in_folder(world, c):
    """Open the folder the conversation c is in, then c from the conversations it lists."""
    conversation = world["ids"][c]
    name = store().folder(world["dir"], conversation)
    ids = [n for n, _ in store().in_folder(world["dir"], name)]
    return [folder_opened(world, name),
            keys("ctrl+l", *(["up"] * len(ids)), *(["down"] * ids.index(conversation)), "enter")]


def filed(world, c, name):
    kept(world)
    world["was"] = {k: store().folder(world["dir"], world["ids"][k]) for k in world["conversations"]}
    drive(world, *opened_in_folder(world, c), keys("ctrl+f"), typed(name), keys("enter"))


@when(parsers.parse("the person files the conversation {c} in the mail client {m} with the folder {f}"))
def file_with_folder(world, c, m, f):
    filed(world, c, world["folders"][f])


@when(parsers.parse("the person files the conversation {c} in the mail client {m} without a folder"))
def file_without_folder(world, c, m):
    filed(world, c, "")


def listed(world, name):
    """List the conversations of the folder `name`, or of the inbox with None, with a decoy conversation kept
    elsewhere, in the inbox or in another folder, that the list must leave out."""
    kept(world)
    keep_last_messages(world)
    keep_progress(world)
    world["decoy"] = "A conversation elsewhere"
    decoy = store().start(world["dir"], world["decoy"])[0]
    if name is None:
        store().file(world["dir"], decoy, "Elsewhere")
    drive(world, folder_opened(world, name))
    world["returned"] = world["screen"]["listed"]


@when(parsers.parse("the person lists the conversations in the mail client {m} with the folder {f}"))
def list_folder(world, m, f):
    listed(world, world["folders"][f])


@when(parsers.parse("the person lists the conversations in the mail client {m} without a folder"))
def list_inbox(world, m):
    listed(world, None)


@then(parsers.parse("the folder {f} holds the conversation {c}"))
def holds(world, f, c):
    name = world["folders"][f]
    assert store().folder(world["dir"], world["ids"][c]) == name, world["screen"]["status"]
    assert "%s %s" % (world["ids"][c], name) in (world["dir"] / store().FOLDER / store().FILED).read_text()
    assert world["screen"]["folders"][0] == INBOX and name in world["screen"]["folders"]
    others = [k for k in world["conversations"] if k != c]
    assert all(store().folder(world["dir"], world["ids"][k]) == world["was"][k] for k in others)


@then("the mail client service names the folder")
def names_folder(world):
    assert "folder" in world["screen"]["status"]


@then("the mail client service does not return a conversation")
def returns_none(world):
    assert world["screen"]["rows"] == [] and world["returned"] == []
