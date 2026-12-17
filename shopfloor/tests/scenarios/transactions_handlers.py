"""Handlers of features/transactions.feature (transactions r1, r2, i1689; decision 0219), each taking only a step of a
scenario of the transactions capability (`mine`). Its operations are unexposed (no command requests them), so the When
asks the port itself, transactions_port, in the test's process, over its first adapter, the file mailbox of the
scenario's repository: `the product service opens the transaction t1` opens one for the slice the Givens bring in (its
id, else `s1`), with the asker `example.org`, the use case name `backlog.idea` and the bounded context
`bounded-context/example.org/notes`; `... reads the state of the transaction t1` reads the state of one opened just
before. The Thens read the transaction the port gave back, and the thread the adapter keeps of it, read again."""
import importlib
import sys

from plumbing import plugin_home

W = sys.modules["shop_work_queue_world"]
ASKER, USE_CASE, CONTEXT = "example.org", "backlog.idea", "bounded-context/example.org/notes"


def scripts(name):
    """The plugin's module `name`, imported when a step runs, so an audit by an earlier plugin loads this file."""
    if str(plugin_home.SCRIPTS) not in sys.path:
        sys.path.insert(0, str(plugin_home.SCRIPTS))
    return importlib.import_module(name)


def mine(step):
    return sys.modules["vocab"].vocab4.requested.capability(step.request.node) == "transactions"


def world(step):
    return step.context.setdefault("transactions", {"kinds": {}, "for": {}})


def given(step):
    """`a transaction t1`, `a slice s1` kept as kinds; `the transaction t1 is for the slice s1` as the slice of t1."""
    if not mine(step):
        return False
    w = world(step)
    if step.template.startswith("GivenK"):
        w["kinds"][step.names[0]] = step.kind
    elif len(step.names) == 2:
        w["for"][step.names[0]] = step.names[1]
    return None


def requests(step):
    """The product service opens the transaction t1, or reads the state of the transaction t1 opened just before."""
    if not mine(step):
        return False
    w = world(step)
    name = step.names[-1]
    W.init(step.repo)
    transactions_port = scripts("transactions_port")
    opened = transactions_port.open_transaction(step.repo, ASKER, w["for"].get(name, "s1"), USE_CASE, CONTEXT)
    w["opened"] = opened
    if "read" in step.text:
        w["read"] = transactions_port.read_state(step.repo, opened["id"])
    return None


def then(step):
    """`the status of the transaction t1 is `open``: of the transaction opened and of its thread read again; `the
    transactions service keeps the transaction t1`: the thread the adapter keeps, for the slice with what was asked;
    `... completes this request`: the open gave the transaction back; `... returns the transaction t1`: the state read
    is the transaction opened, its status `open`."""
    if not mine(step) or "opened" not in world(step):
        return False
    w = world(step)
    opened = w["opened"]
    transactions_mailbox = scripts("transactions_mailbox")
    if "status of" in step.text:
        want = step.text.rsplit("`", 2)[-2]
        assert opened["status"] == want, opened
        assert transactions_mailbox.read(step.repo, opened["id"])["status"] == want, opened
    elif "keeps" in step.text:
        kept = transactions_mailbox.read(step.repo, opened["id"])
        assert kept is not None and (kept["asker"], kept["slice"], kept["use_case"], kept["context"]) == (
            ASKER, w["for"].get(step.names[-1], "s1"), USE_CASE, CONTEXT), kept
    elif "completes" in step.text:
        assert opened["id"] and opened["status"] == "open", opened
    elif "returns" in step.text:
        assert w["read"] == transactions_mailbox.read(step.repo, opened["id"]) and w["read"]["id"] == opened["id"], (
            w["read"], opened)
        assert w["read"]["status"] == "open", w["read"]
    else:
        return False
    return None


for _template in ("GivenK", "GivenK_A", "GivenDoes"):
    W.local(_template)(given)
W.local("WhenRequests")(requests)
for _template in ("ThenDoes", "ThenPrints", "ThenK_A", "ThenExitsOk"):
    W.local(_template)(then)
sys.modules["vocab"].handler("WhenRequests", "transactions.open")(requests)     # claims `features vocab --check` sees
sys.modules["vocab"].handler("WhenRequests", "transactions.read state")(requests)
sys.modules["vocab"].handler("ThenK_A", "transaction")(then)
