"""The step bindings of features/mail-client.feature on a conversation started with the shop, bound into
test_mail_client.py; the world is mail_client_world's. ctrl+s asks for the subject of a new conversation with the shop,
and the conversation started is kept in the shop's mailbox."""
from pytest_bdd import parsers, then, when

from mail_client_world import drive, kept, keys, store, typed

SHOP = "shop"


def mailboxes():
    import mailboxes as service
    return service


@when(parsers.parse("the person starts a conversation {c} in the mail client {m} with the subject {s} and the shop"))
def start_with_the_shop(world, c, m, s):
    kept(world)
    subject = world["subjects"][s]
    drive(world, keys("ctrl+s"), typed(subject), keys("enter"))
    for conversation, kept_subject in store().listed(world["dir"]):
        if conversation not in world["ids"].values() and kept_subject == subject:
            world["ids"][c] = conversation


@then(parsers.parse("the shop has the mailbox {b}"))
def shop_has_mailbox(world, b):
    assert mailboxes().mailbox(world["dir"], SHOP).is_dir(), world["screen"]["status"]
    world.setdefault("mailboxes", {})[b] = SHOP


@then(parsers.parse("the mailbox {b} holds the conversation {c}"))
def mailbox_holds(world, b, c):
    assert world["ids"][c] in mailboxes().held(world["dir"], world["mailboxes"][b])
    assert store().participants(world["dir"], world["ids"][c]) == [SHOP]
