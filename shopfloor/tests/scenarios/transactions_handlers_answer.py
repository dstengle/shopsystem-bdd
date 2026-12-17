"""Handlers of features/transactions.feature's answer and delivery (transactions r3-r8, i1688; decision 0219), `local`s
tried before transactions_handlers', taking only a step of a scenario of their groups (`mine`). The operations are
unexposed, so the When asks the port itself, transactions_port, in the test's process over the file mailbox of the
scenario's repository: a transaction opened for the slice `s1` and brought to the status a Given gives it (`is
`accepted``; `is not `open`` `accepted`; `is not `accepted`` left `open`) by the messages the adapter keeps, then
answered or delivered as the When says, with the reason `REASON` or the resolution `RESOLUTION` a Given brings in.
The Thens read the transaction the port gave back, the thread kept, read again, or the refusal and what it names."""
import sys
from pathlib import Path

from plumbing.shop_refused import Refused

T = sys.modules[next(n for n, m in list(sys.modules.items())
                     if n.startswith("shop_handlers_") and getattr(m, "__file__", "").endswith("/transactions_handlers.py"))]
W = sys.modules["shop_work_queue_world"]
GROUPS = {"g%d" % n for n in range(3, 9)}
REASON = "the use case is held by another bounded context"
RESOLUTION = "notes#r1-r3 at 1.4.0"
NOT = {"open": "accepted", "accepted": "open"}


def mine(step):
    found = sys.modules["vocab"].vocab4.requested.scenario(step.request.node)
    return found is not None and Path(found.feature.filename).stem == "transactions" and bool(GROUPS & set(found.tags))


def world(step):
    return step.context.setdefault("transaction answer", {"status": "open", "given": set()})


def given(step):
    """The status a Given gives the transaction, and a reason or a resolution brought in."""
    if not mine(step):
        return False
    w = world(step)
    if "the status of the transaction" in step.text:
        status = step.text.rsplit("`", 2)[-2]
        w["status"] = NOT[status] if " is not " in step.text else status
    elif step.text.startswith(("a reason", "a resolution")):
        w["given"].add(step.text.split()[1])
    return None


def _brought(step, port, mailbox, status):
    """A transaction opened and brought to `status` by the messages its thread keeps."""
    opened = port.open_transaction(step.repo, T.ASKER, "s1", T.USE_CASE, T.CONTEXT)
    if status in ("accepted", "countered", "delivered"):
        mailbox.reply(step.repo, opened["id"], {"type": "response", "answer": "accepted" if status == "delivered"
                                                else status, "reason": REASON if status == "countered" else None})
    if status == "delivered":
        mailbox.reply(step.repo, opened["id"], {"type": "result", "resolution": RESOLUTION})
    return port.read_state(step.repo, opened["id"])


def requests(step):
    """The context service answers or delivers the transaction, as the When says."""
    if not mine(step):
        return False
    w, text = world(step), step.text
    W.init(step.repo)
    port, mailbox = T.scripts("transactions_port"), T.scripts("transactions_mailbox")
    w["before"] = before = _brought(step, port, mailbox, w["status"])
    w["refused"] = w["ended"] = None
    try:
        if " delivers " in text:
            w["ended"] = port.deliver(step.repo, before["id"], RESOLUTION if "resolution" in w["given"] else None)
        else:
            status = text.rsplit("`", 2)[-2] if "`" in text else "accepted"
            reason = REASON if "reason" in w["given"] and "without a reason" not in text else None
            w["ended"] = port.answer(step.repo, before["id"], status, reason)
    except Refused as why:
        w["refused"] = why
    w["kept"] = mailbox.read(step.repo, before["id"])
    return None


def then(step):
    """The transaction set, kept and given back, or the refusal and what it names (see the module)."""
    if not mine(step) or "before" not in world(step):
        return False
    w, text = world(step), step.text
    ended, kept, refused, before = w["ended"], w["kept"], w["refused"], w["before"]
    if "sets the status of the transaction" in text:
        want = text.rsplit("`", 2)[-2]
        assert refused is None and ended["status"] == kept["status"] == want, (refused, ended, kept)
    elif "the reason r1" in text and refused is not None:      # the reason a counter lacks: named, none kept
        assert "reason" in refused.names and "reason" in str(refused) and kept["reason"] is None, (refused, kept)
    elif "reason" in text:
        assert refused is None and ended["reason"] == kept["reason"] == REASON, (refused, ended, kept)
    elif "resolution" in text:
        assert refused is None and ended["resolution"] == kept["resolution"] == RESOLUTION, (refused, ended, kept)
    elif " completes " in text:      # this request, which the step's text re-keyed spells None
        assert refused is None and ended == kept and ended["id"] == before["id"], (refused, ended, kept)
    elif " refuses " in text:
        assert refused is not None and kept == before, (refused, kept, before)
    elif "names the status of the transaction" in text:
        assert refused is not None and "status:%s" % before["status"] in refused.names, refused
        assert before["status"] in str(refused), refused
    elif "names the transaction" in text:
        assert refused is not None and "transaction:%s" % before["id"] in refused.names, refused
        assert before["id"] in str(refused), refused
    else:
        return False
    return None


for _template in ("GivenK", "GivenK_A", "GivenDoes", "GivenDoesNot"):
    W.local(_template)(given)
W.local("WhenRequests")(requests)
for _template in ("ThenDoes", "ThenPrints", "ThenK_A", "ThenExitsOk"):
    W.local(_template)(then)
sys.modules["vocab"].handler("WhenRequests", "transactions.answer")(requests)     # claims `features vocab --check` sees
sys.modules["vocab"].handler("WhenRequests", "transactions.deliver")(requests)
