"""The run of a slice (product r125-r133, i1689; decision 0219), product.run's graph in the product's shop, which marking
a slice starts (r135): a transaction opened through the transactions port for the slice, asking its entry use case of
the bounded context that holds it, from the product (r125); its state read once it is opened (r126) and read again,
after a wait, while it is `open` or `accepted` (r127, r128), as a node awaiting a reply is kept warm (decision 0162);
once it is `delivered` the slice closed with it (r129), which ends the run done (r130); a `countered` or `withdrawn`
one ends the run refused, the slice left open, naming the slice and the transaction's status (r132, r133).
`close` is product.close slice: the slice `closed`, keeping the transaction's resolution, committed (r131).

The wait between two reads is the environment's `SHOPSYSTEM_TRANSACTION_POLL`, in seconds, else a minute (`poll`).
The port, the wait and where each node run is said are the caller's to give, the transactions port, `time.sleep` and
print by default."""
import os
import time

import product_slice
import product_store
import transactions_port
from plumbing.shop_refused import Refused
from product_use_case import change

POLL = "SHOPSYSTEM_TRANSACTION_POLL"
DEFAULT_POLL = 60.0
WAITING = ("open", "accepted")
ENDING = ("countered", "withdrawn")


def poll():
    """The seconds the run waits between two reads of its transaction's state."""
    try:
        return max(float(os.environ.get(POLL, DEFAULT_POLL)), 0.0)
    except ValueError:
        return DEFAULT_POLL


def run(root, ident, port=transactions_port, wait=time.sleep, said=print):
    """The slice `ident` run to its end: the delivered transaction it was closed with, else refused (see above)."""
    product = product_store.read(root)
    entry = product_slice.held(product, ident)
    transaction = port.open_transaction(root, product.get("id") or "", ident, entry["use_case"], entry["context"])
    said("the transaction %s is open: %s asked of %s for the slice %s" % (
        transaction["id"], entry["use_case"], entry["context"], ident))
    while True:
        transaction = port.read_state(root, transaction["id"])
        status = transaction["status"]
        if status == "delivered":
            close(root, ident, transaction)
            said("the slice %s is closed: its transaction %s is delivered" % (ident, transaction["id"]))
            return transaction
        if status in ENDING or status not in WAITING:
            raise Refused("{names}: the slice ends its run open, its transaction %s %s" % (transaction["id"], status),
                          reason="transaction %s" % status, names=["slice:%s" % ident, "status:%s" % status])
        said("the transaction %s is %s: its state is read again" % (transaction["id"], status))
        wait(poll())


def close(root, ident, transaction):
    """The slice `ident` closed with the delivered `transaction`, kept and committed; the product."""
    change(root, "spec mark slice: %s closed with the transaction %s" % (ident, transaction["id"]),
           product_slice.close_slice, ident, transaction)
    return product_store.read(root)
