"""The transactions kept on disk: work one context puts to another, a folder a transaction under `transactions/` in
the context's folder, named by the transaction's id, holding `transaction.txt`, a line `<name> <value>` for its work,
its recipient, its key when it has one, its state and its conversation. The conversation is kept as any other
(conversation_store): it is the view of the transaction the mail client opens, its subject naming the work, and each
transaction message a message of it whose author is the message's type (`opening`, `acceptance`, `counter-offer`,
`delivery` or `withdrawal`), so the conversation reads as the transaction's steps. The recipient's mailbox (mailboxes)
holds the transaction, a line its id in `transactions.txt`, and its conversation, and the recipient is notified of
every transaction message."""
from pathlib import Path

import conversation_store as store
import mailboxes

FOLDER = "transactions"
FIELDS = "transaction.txt"
HELD = "transactions.txt"
STATES = ("open", "accepted", "countered", "delivered", "withdrawn")
TYPES = {"opening": "open", "acceptance": "accepted", "counter-offer": "countered", "delivery": "delivered",
         "withdrawal": "withdrawn"}     # the state each type of transaction message sets


class Unknown(Exception):
    """No transaction is kept with the id given."""


class Refused(Exception):
    """A step the transaction's state does not allow, or an open with no recipient."""


def _home(root):
    return Path(root) / FOLDER


def _folder(root, transaction):
    folder = _home(root) / str(transaction)
    if not str(transaction).isdigit() or not (folder / FIELDS).is_file():
        raise Unknown("no transaction %s is kept in %s" % (transaction, _home(root)))
    return folder


def ids(root):
    """The id of every transaction kept, oldest first."""
    home = _home(root)
    if not home.is_dir():
        return []
    return [str(n) for n in sorted(int(p.name) for p in home.iterdir() if p.name.isdigit() and (p / FIELDS).is_file())]


def fields(root, transaction):
    """The transaction's work, recipient, key (when it has one), state and conversation, by name."""
    text = (_folder(root, transaction) / FIELDS).read_text()
    return dict(tuple((line.split(" ", 1) + [""])[:2]) for line in text.splitlines() if line.strip())


def _keep(root, transaction, kept):
    (_home(root) / str(transaction) / FIELDS).write_text("".join("%s %s\n" % item for item in kept.items()))


def state(root, transaction):
    return fields(root, transaction)["state"]


def keyed(root, key):
    """The transaction that has the key, or None."""
    return next((n for n in ids(root) if fields(root, n).get("key") == key), None) if key else None


def held(root, recipient):
    """The id of every transaction the recipient's mailbox holds, in the order kept there."""
    path = mailboxes.mailbox(root, recipient) / HELD
    return [line.strip() for line in path.read_text().splitlines() if line.strip()] if path.is_file() else []


def _step(root, transaction, kind, text):
    """Keep a transaction message of the type `kind` in the transaction's conversation, notify the recipient of it and
    set the state the type sets."""
    kept = fields(root, transaction)
    store.add(root, kept["conversation"], kind, text)
    mailboxes.deliver(root, kept["conversation"])
    kept["state"] = TYPES[kind]
    _keep(root, transaction, kept)


def open_(root, work, recipient, key=None):
    """Open a transaction for `work` with `recipient`, or, when a transaction has `key` already, return it and open
    none; the transaction's id."""
    if not " ".join(str(recipient or "").split()):
        raise Refused("a transaction needs a recipient: give --recipient")
    if not " ".join(str(work or "").split()):
        raise Refused("a transaction needs the work it serves: give --work")
    found = keyed(root, key)
    if found is not None:
        return found
    known = ids(root)
    transaction = str(int(known[-1]) + 1 if known else 1)
    if len(recipient.split()) != 1:
        raise ValueError("a recipient's name is one word with no slash, not %r" % recipient)
    box = mailboxes.mailbox(root, recipient)        # a recipient is named as a mailbox is
    conversation, _ = store.start(root, "Transaction %s for %s" % (transaction, work))
    store.set_participants(root, conversation, [recipient])
    (_home(root) / transaction).mkdir(parents=True)
    kept = {"work": work, "recipient": recipient, **({"key": key} if key else {}), "state": "open",
            "conversation": conversation}
    _keep(root, transaction, kept)
    _step(root, transaction, "opening", "Opened for the work %s with the recipient %s." % (work, recipient))
    box.mkdir(parents=True, exist_ok=True)
    with (box / HELD).open("a") as lines:
        lines.write("%s\n" % transaction)
    return transaction


def accept(root, transaction):
    if state(root, transaction) not in ("open", "countered"):
        raise Refused("transaction %s is %s: only one open or countered is accepted"
                      % (transaction, state(root, transaction)))
    _step(root, transaction, "acceptance", "Accepted.")


def counter(root, transaction, message):
    if state(root, transaction) != "open":
        raise Refused("transaction %s is %s: only one open is countered" % (transaction, state(root, transaction)))
    _step(root, transaction, "counter-offer", message)


def deliver(root, transaction, message):
    if state(root, transaction) != "accepted":
        raise Refused("transaction %s is %s: only one accepted is delivered" % (transaction, state(root, transaction)))
    _step(root, transaction, "delivery", message)


def withdraw(root, transaction):
    if state(root, transaction) == "delivered":
        raise Refused("transaction %s is delivered: one delivered is not withdrawn" % transaction)
    _step(root, transaction, "withdrawal", "Withdrawn.")


def serving(root, work):
    """The id of every transaction that serves `work`, oldest first."""
    return [n for n in ids(root) if fields(root, n)["work"] == work]


def cancel(root, work):
    """The work is cancelled: withdraw every transaction that serves it and is neither delivered nor withdrawn; their
    ids."""
    withdrawn = [n for n in serving(root, work) if state(root, n) not in ("delivered", "withdrawn")]
    for transaction in withdrawn:
        withdraw(root, transaction)
    return withdrawn


def of_conversation(root, conversation):
    """The transaction whose conversation is `conversation`, or None when it is no transaction's."""
    return next((n for n in ids(root) if fields(root, n)["conversation"] == str(conversation)), None)
