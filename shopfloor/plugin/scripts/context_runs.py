"""The context runs of a bounded context (context-runs r40-r45, i1705, i1716): each transaction the context receives
held by one context run, `running` from its receiving until its run ends, `ended` after, kept with the mode of the
transaction, `involved` or `delegated`, as `<transaction>.json` in the folder `context-runs` of the context's scratch
folder, never committed. `kept` is the status of the context run that holds a transaction (None: none holds it),
`keep` writes it, and `held` holds a transaction for its run: refused, naming the transaction, while a context run that
holds it is `running`, so that a transaction the mailbox watcher receives again is not run twice. `mode` is the mode of
a transaction, `delegated` where none is set, and `set_mode` sets it, as the transaction is received (r42, r43) or as
the person changes it while it runs (r44, r45), its status kept as it was."""
import json
from contextlib import contextmanager

from plumbing import layout
from plumbing.shop_refused import Refused

RUNNING, ENDED = "running", "ended"
INVOLVED, DELEGATED = "involved", "delegated"
MODES = (INVOLVED, DELEGATED)
FOLDER = "context-runs"


def _path(root, transaction):
    return layout.located(root).scratch / FOLDER / ("%s.json" % transaction)


def _record(root, transaction):
    path = _path(root, transaction)
    return json.loads(path.read_text(encoding="utf-8")) if path.is_file() else {}


def _write(root, transaction, record):
    path = _path(root, transaction)
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps({**record, "transaction": transaction}) + "\n", encoding="utf-8")


def kept(root, transaction):
    """The status of the context run that holds the transaction `transaction`, None where none holds it."""
    return _record(root, transaction).get("status")


def keep(root, transaction, status):
    """The context run that holds the transaction `transaction` kept with the status `status`, its mode as it was."""
    _write(root, transaction, {**_record(root, transaction), "status": status})


def mode(root, transaction, default=DELEGATED):
    """The mode of the transaction `transaction`, `default` (`delegated`) where none is set."""
    return _record(root, transaction).get("mode") or default


def set_mode(root, transaction, mode_):
    """The mode of the transaction `transaction` set to `mode_` (`involved` or `delegated`), its status as it was."""
    if mode_ not in MODES:
        raise Refused("{names} is no mode of a transaction (%s)" % ", ".join(MODES), reason="no mode",
                      names=["mode:%s" % mode_])
    _write(root, transaction, {**_record(root, transaction), "mode": mode_})
    return mode_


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
