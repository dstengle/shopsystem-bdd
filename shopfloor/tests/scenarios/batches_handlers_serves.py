"""The transaction an item serves at the opening of a batch (batches r498, r499, i1691; decision 0219). `a transaction
t1`, `the status of the transaction t1 is `accepted`` and `the item i1 serves the transaction t1` are kept as the
scenario says them; just before `work batch start` runs (batches_world's `ON_START`), each transaction is opened in the
file mailbox of the scenario's repository (transactions_mailbox) and answered to the status given, and each item that
serves one is written again with `serves: <its id>`. `the item i1 serves no transaction` writes no field. An item that
serves a transaction is spoken of (batches_handlers_go_ahead's `spoken`): it is given no go-ahead of its own."""
import importlib
import re
import sys

from plumbing import plugin_home

F = sys.modules["shop_world_four"]
four = F.four
B, T = sys.modules["shop_backlog_world"], sys.modules["shop_batches_world"]
ANSWER = {"accepted": {"type": "response", "answer": "accepted"}, "countered": {"type": "response", "answer": "countered"},
          "delivered": {"type": "result", "resolution": "done"}, "withdrawn": {"type": "notice", "withdrawn": True}}


def world(step):
    return step.context.setdefault("served", {"transactions": {}, "serves": {}})


@four("GivenK", "transaction", "batches")
def given_transaction(step):
    """`a transaction t1`: a transaction, `open` until a Given says its status."""
    world(step)["transactions"].setdefault(step.names[0], "open")


@four("GivenK_A", "transaction", "batches")
def given_status(step):
    """`the status of the transaction t1 is `accepted``."""
    if step.attribute != "status":
        return False
    world(step)["transactions"][step.names[0]] = B.bare(step.values[0])


@four("GivenDoes", "serve", "batches")
def given_serves(step):
    """`the item i1 serves the transaction t1`, or `... serves no transaction`."""
    found = re.match(r"^the item (i\d+) serves (?:the transaction (t\d+)|no transaction)$", step.text)
    if not found:
        return False
    if found.group(2):
        world(step)["serves"][found.group(1)] = found.group(2)


def opened(step):
    """Each transaction opened and answered to its status; each item that serves one written with its id."""
    w = world(step)
    if not w["transactions"] and not w["serves"]:
        return
    mailbox = scripts("transactions_mailbox")
    ids = {}
    for name, status in w["transactions"].items():
        ids[name] = mailbox.open(step.repo, "example.org", "s1", "backlog.idea", "bounded-context/example.org/notes")["id"]
        if status in ANSWER:
            mailbox.reply(step.repo, ids[name], ANSWER[status])
    for item, transaction in w["serves"].items():
        B.write_item(step, item, serves=ids.get(transaction, transaction))


def scripts(name):
    """The plugin's module `name`, imported when a step runs."""
    if str(plugin_home.SCRIPTS) not in sys.path:
        sys.path.insert(0, str(plugin_home.SCRIPTS))
    return importlib.import_module(name)


if opened not in T.ON_START:
    T.ON_START.insert(0, opened)
