"""The default adapters of a context run's ports for building against its upstreams before they deliver and
integrating against them after (context-runs r29-r39, i1693; decision 0219), which context_ports gives context_run.

`stub`: the upstream port of a transaction the context needs stubbed by a test double drawn from the contract the
upstream accepted: the transaction's state as the transactions port reads it, which the items' scenarios build
against in place of the upstream until it delivers.

`integrate`: once every upstream is delivered, the scenarios of the requirement ids of each item that serves the
transaction run against the context as it stands (`shop features test`, each capability's scenario test with
`-m r<n> or ...`), passing as the outcome it says, not its exit, which is 0 when they fail (decision 0156); refused
naming the first item whose scenarios fail (`item:<name>`), the transaction else, and naming the transaction alone
where a run could not run (broken), which is no defect of an item.

`report`: the defect the integration found in a delivered item written against it, as `measure defect` writes one
(measure_defect). `remedy`: the plugin agent the graph adapter contract binds to shapers.remedy writes and readies a
new item that fixes the defect, ending its reply with `items: <item>, ...`; each written serving the transaction the
delivered item serves, which is left as it is."""
import subprocess
import sys

import backlog_items
import context_ports
import outcome_read
import shop_writes
import transactions_port
from plumbing import layout, plugin_home
from plumbing.shop_refused import Refused

REMEDY, REPORT = context_ports.REMEDY, "measurement.report"
TEST_TIMEOUT = 3600


def stub(root, upstream):
    """The test double of the upstream port of the transaction `upstream`: its accepted contract as read."""
    return {"transaction": upstream, "contract": transactions_port.read_state(root, upstream)}


def _scenarios(root, item):
    """{scenario test: [r<n>]} of the requirement ids of the item's lines, each a test the context holds."""
    lay, out = layout.located(root), {}
    for ident in context_ports.ids(item):
        capability, rid = ident.split("#")
        test = lay.scenario_test(capability)
        if test.is_file():
            out.setdefault(lay.relative(test), []).append(rid)
    return out


def passes(root, ident, test, rids, run=None):
    """Whether the scenarios `rids` of `test` pass, read off the outcome `shop features test` says, since it exits 0
    when they fail (decision 0156); refused naming the transaction alone where the run could not run (broken). A slice's
    check runs its scenarios so too (product_check)."""
    run = run or subprocess.run
    done = run([sys.executable, str(plugin_home.script("shop")), "features", "test", "--root", str(root), "-q", test,
                "-m", " or ".join(rids)], capture_output=True, text=True, cwd=str(root), timeout=TEST_TIMEOUT)
    word = outcome_read.said(done)
    if word not in ("passed", "failed"):
        why = outcome_read.why(done) or "no outcome"
        raise Refused("{names}: its integration could not run: %s (%s)" % (test, why),
                      reason="integration could not run", names=["transaction:%s" % ident])
    return word == "passed"


def integrate(root, transaction, run=None):
    """The transaction once the scenarios of every item that serves it pass (see the module); refused naming the first
    item whose scenarios fail, then the transaction; refused naming the transaction alone where a run could not run."""
    run = run or subprocess.run
    ident = transaction["id"]
    for item in [i for i in backlog_items.items(root) if i.serves == ident]:
        failing = [t for t, rids in _scenarios(root, item).items() if not passes(root, ident, t, rids, run)]
        if failing:
            raise Refused("{names}: its integration fails: %s" % ", ".join(failing), reason="integration failed",
                          names=["item:%s" % item.name, "transaction:%s" % ident])
    return transaction


def report(root, item, says):
    """The defect `says` of the delivered item `item` written and committed; refused as `measure defect` refuses."""
    import measure_defect
    try:
        return measure_defect.record(str(root), item, says)
    except Refused as why:
        raise Refused("{names}: %s failed: %s" % (REPORT, why), reason="%s failed" % REPORT,
                      names=["item:%s" % item]) from why


def remedy(root, item, run=None):
    """[each item] a shaper writes and readies to fix the defect of the delivered item `item`, each then written
    serving the transaction it serves; failed naming the item where the shaper names none or one that is not there."""
    try:
        serves = backlog_items.find(root, item).serves
        said = context_ports.dispatched(root, REMEDY, serves, (
            "Write, shape and ready the item that fixes the defect the integration of the transaction %s found in the "
            "delivered item %s, serving the same transaction and leaving %s as it is. End your reply with the line "
            "`items: <item>, ...`.") % (serves, item, item), run)
        names = [x.strip() for x in said.split(",") if x.strip()]
        with shop_writes.held(root):
            for new in [backlog_items.find(root, name) for name in names]:
                if new.serves != serves:
                    new.serves = serves
                    backlog_items.commit(root, new, "context run: %s serves %s" % (new.name, serves))
    except Refused as why:
        raise Refused("{names}: %s failed: %s" % (REMEDY, why), reason="%s failed" % REMEDY,
                      names=["item:%s" % item]) from why
    return names
