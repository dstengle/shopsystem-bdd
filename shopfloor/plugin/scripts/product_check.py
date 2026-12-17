"""The check of a slice end to end through its entry use case (product r136-r141, i1697; decision 0219), the default
adapters product_run gives its check, its defect's report and its item's remedy.

`check`: once the bounded context that holds a slice's entry use case delivers the transaction opened for the slice,
the scenarios of the requirement ids its resolution names (`<capability>#r<n> ... at <version>`) run in that bounded
context's folder (`shop features test`, each capability's scenario test with `-m r<n> or ...`, read off the outcome it
says: context_integration's `passes`); the ids of each item there that serves the transaction run as that item's, and
the first item whose scenarios fail is named (`item:<name>`); the slice is named alone where the run could not run, the
context folder is not found, or ids no item serves fail, which is no defect of an item. The context folder is the one
of the shop's context folders (plumbing/shop_layout's `contexts`, of the product's shop folder) whose index gives the
bounded context's id.

`report` and `remedy`: the defect the check found written against the item in that bounded context and a new item that
remedies it, serving the same transaction, written and readied there, as a context run's integration has them
(context_integration's `report` and `remedy`)."""
import backlog_items
import context_integration
import context_ports
import product_slice
import product_store
from plumbing import layout, shop_files, shop_layout
from plumbing.shop_refused import Refused


def _slice_refused(ident, why, reason):
    return Refused("{names}: its check could not run: %s" % why, reason=reason, names=["slice:%s" % ident])


def folder(root, context):
    """The context folder of the bounded context `context` in the shop of `root`; else None."""
    shop = product_store.shop_of(root) or root
    for found in shop_layout.contexts(shop):
        try:
            if "bounded-context/%s" % shop_files.context_path(found) == context:
                return found
        except Refused:
            continue
    return None


def entry_folder(root, ident):
    """The context folder of the bounded context that holds the slice `ident`'s entry use case; refused naming the
    slice where the shop holds none."""
    context = product_slice.held(product_store.read(root), ident)["context"]
    found = folder(root, context)
    if found is None:
        raise _slice_refused(ident, "no context folder of the shop is the bounded context %s" % context,
                             "bounded context not found")
    return found


def _named(resolution):
    """[`<capability>#r<n>`] the resolution `<ids> at <version>` names."""
    return [x for x in str(resolution or "").split(" at ", 1)[0].split() if "#r" in x]


def _tests(where, rids):
    """{scenario test: [r<n>]} of the ids `rids`, each a test the context holds."""
    lay, out = layout.located(where), {}
    for ident in rids:
        capability, rid = ident.split("#", 1)
        test = lay.scenario_test(capability)
        if test.is_file():
            out.setdefault(lay.relative(test), []).append(rid)
    return out


def _failing(where, ident, rids, run):
    try:
        return [t for t, ids in _tests(where, rids).items() if not context_integration.passes(where, ident, t, ids, run)]
    except Refused as why:
        raise _slice_refused(ident, why, "check could not run") from why


def check(root, ident, transaction, run=None):
    """The slice `ident` once the scenarios its delivered `transaction`'s resolution names pass in the bounded context
    that holds its entry use case; refused naming the first item whose scenarios fail, else the slice (see above)."""
    where, named = entry_folder(root, ident), _named(transaction.get("resolution"))
    left = list(named)
    for item in [i for i in backlog_items.items(where) if i.serves == transaction["id"]]:
        mine = [x for x in context_ports.ids(item) if x in named]
        left = [x for x in left if x not in mine]
        failing = _failing(where, ident, mine, run)
        if failing:
            raise Refused("{names}: its check fails: %s" % ", ".join(failing), reason="check failed",
                          names=["item:%s" % item.name, "slice:%s" % ident])
    failing = _failing(where, ident, left, run)
    if failing:
        raise Refused("{names}: its check fails: %s" % ", ".join(failing), reason="check failed",
                      names=["slice:%s" % ident])
    return ident


def report(root, ident, item, says):
    """The defect `says` of the item `item` written in the bounded context that holds the slice `ident`."""
    return context_integration.report(entry_folder(root, ident), item, says)


def remedy(root, ident, item, run=None):
    """[each item] written and readied to remedy the item `item` in the bounded context that holds the slice `ident`."""
    return context_integration.remedy(entry_folder(root, ident), item, run)
