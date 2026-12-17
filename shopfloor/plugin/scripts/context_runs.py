"""The context runs of a bounded context (context-runs r40, r41, i1705): each transaction the context receives held by
one context run, `running` from its receiving until its run ends, `ended` after, kept as `<transaction>.json` in
the folder `context-runs` of the context's scratch folder, never committed. `kept` is the status of the context run that
holds a transaction (None: none holds it), `keep` writes it, and `held` holds a transaction for its run: refused,
naming the transaction, while a context run that holds it is `running`, so that a transaction the mailbox watcher
receives again is not run twice."""
import json
from contextlib import contextmanager

from plumbing import layout
from plumbing.shop_refused import Refused

RUNNING, ENDED = "running", "ended"
FOLDER = "context-runs"


def _path(root, transaction):
    return layout.located(root).scratch / FOLDER / ("%s.json" % transaction)


def kept(root, transaction):
    """The status of the context run that holds the transaction `transaction`, None where none holds it."""
    path = _path(root, transaction)
    return json.loads(path.read_text(encoding="utf-8")).get("status") if path.is_file() else None


def keep(root, transaction, status):
    """The context run that holds the transaction `transaction` kept with the status `status`."""
    path = _path(root, transaction)
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps({"transaction": transaction, "status": status}) + "\n", encoding="utf-8")


@contextmanager
def held(root, transaction):
    """The transaction `transaction` held by a context run `running` while the block runs, `ended` however it ends;
    refused, naming the transaction, while a context run that holds it is `running` (r41)."""
    if kept(root, transaction) == RUNNING:
        raise Refused("{names} is received while its context run is running", reason="transaction running",
                      names=["transaction:%s" % transaction])
    keep(root, transaction, RUNNING)
    try:
        yield
    finally:
        keep(root, transaction, ENDED)
