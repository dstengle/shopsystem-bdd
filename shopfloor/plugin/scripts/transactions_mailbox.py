"""The transactions port's first adapter (transactions r1, r2, i1689; decisions 0162, 0219): each transaction kept as
messaging keeps a thread, a folder in the file mailbox of the bounded context it asks, each message a file of it in the
order sent, `<mailboxes>/<bounded context>/<transaction>/<n>-<type>.json`. The mailboxes are the shop's, beside its
product file: at the shop folder's top level when its shop file lists the context folder, else the context's own
(product_store's `shop_of`), so that the shops of one repository reach each other through them alone. A message is
written once and never changed; none is committed. A transaction's state is read off its messages in order: the
request that opens it `open`, a response `accepted` or `countered` (its `answer`, a counter's `reason`), a result `delivered` with its
`resolution`, a notice `withdrawn` (`STATUS_OF`)."""
import json
from pathlib import Path

import product_store
from plumbing import layout

FIRST = "0001-request.json"
STATUS_OF = {"request": lambda m: "open", "response": lambda m: m.get("answer"),
             "result": lambda m: "delivered", "notice": lambda m: "withdrawn" if m.get("withdrawn") else None}
TYPES = tuple(STATUS_OF)


def mailboxes(root):
    """The folder of the shop's file mailboxes."""
    shop = product_store.shop_of(root)
    return layout.default(shop).mailboxes if shop is not None else layout.located(root).mailboxes


def mailbox(root, context):
    """The file mailbox of the bounded context `context`, its id's parts a folder each."""
    return mailboxes(root).joinpath(*[p for p in str(context).split("/") if p not in ("", ".", "..")])


def threads(root):
    """{transaction id: its thread's folder} of every transaction kept."""
    folder = mailboxes(root)
    return {p.parent.name: p.parent for p in sorted(folder.rglob(FIRST))} if folder.is_dir() else {}


def _messages(thread):
    return [json.loads(p.read_text(encoding="utf-8")) for p in sorted(Path(thread).glob("*.json"))]


def _send(thread, message):
    """`message` written as the next message of the thread, never over one sent."""
    thread.mkdir(parents=True, exist_ok=True)
    n = len(list(thread.glob("*.json"))) + 1
    path = thread / ("%04d-%s.json" % (n, message["type"]))
    with path.open("x", encoding="utf-8") as out:
        out.write(json.dumps(message, indent=2, sort_keys=True) + "\n")
    return path


def open(root, asker, slice_id, use_case, context):      # the port's operation, by its name
    """A transaction for the slice `slice_id` asking `use_case` of `context`, its id `<slice>-<n>` with the next n:
    its thread opened in the mailbox of `context` by the request, from `asker`. Its state, `open`."""
    held = threads(root)
    n = 1 + max([int(i.rpartition("-")[2]) for i in held if i.rpartition("-")[0] == slice_id
                 and i.rpartition("-")[2].isdigit()] or [0])
    ident = "%s-%d" % (slice_id, n)
    _send(mailbox(root, context) / ident, {"type": "request", "transaction": ident, "from": asker, "to": context,
                                           "slice": slice_id, "use_case": use_case})
    return read(root, ident)


def reply(root, ident, message):
    """`message` ({type, ...}, a type of `TYPES`) sent in the thread of the transaction `ident`, as the asked side
    answers, delivers or the asker withdraws it; the transaction's state after it."""
    if message.get("type") not in TYPES[1:] or ident not in threads(root):
        raise ValueError("no %s of the transaction %s" % (message.get("type"), ident))
    _send(threads(root)[ident], {**message, "transaction": ident})
    return read(root, ident)


def read(root, ident):
    """The transaction `ident` as its thread holds it, {id, status, asker, slice, use_case, context, reason,
    resolution}, its reason a counter's, else None."""
    thread = threads(root).get(ident)
    if thread is None:
        return None
    messages = _messages(thread)
    first = messages[0]
    found = {"id": ident, "status": "open", "asker": first.get("from"), "slice": first.get("slice"),
             "use_case": first.get("use_case"), "context": first.get("to"), "reason": None, "resolution": None}
    for message in messages[1:]:
        status = STATUS_OF.get(message.get("type"), lambda m: None)(message)
        if status:
            found["status"] = status
        if message.get("type") == "response" and message.get("reason"):
            found["reason"] = message.get("reason")
        if message.get("type") == "result":
            found["resolution"] = message.get("resolution")
    return found
