"""`work names` (capability conversation r4; workflow simplification plan 8, D8): one table of every item and every
batch with its name beside its id, items then batches by number, a batch named by the labels of its tasks' items; and
the SessionStart hook's `work names --hook` (items r80, r82, r83, r144-r146, i1616): the table of the items shaped,
ready or needing input, at most the names limit of them in the backlog's rank order, of the batches not merged or
abandoned and of the context requests not delivered, refused or withdrawn, each with its title (items r114, b17),
under one line telling the session to name things by their names, and a line naming the names listing for the open
items not listed (the ideas, the items in a batch, those past the limit); silent when there is nothing to name and never failing a session's start (design goal 10). Standard
library only."""
import shlex

import backlog_items
import batch_plan
import conversation_mentions
import conversation_requests
from backlog_view import cell, ordered
from plumbing import layout, plugin_home, shop_layout
from plumbing.shop_files import Refused

HOOK_LINE = ("The names of this repository's items, batches and requests: tell the person each by its name beside its id "
             '(b3 "Fix the parser"), never by its id alone.')
EMPTY = "there is no item in .shop/backlog/ and no batch in .shop/batches/"
NAMES_LIMIT = 50        # the items a starting session is told of by name (items r144, r145)
NAMED_ITEM = ("shaped", "ready", "needs-input")     # the items the hook's table can list (items r144-r146)
CLOSED_ITEM = ("delivered", "refused", "withdrawn")
CLOSED_BATCH = ("merged", "abandoned")


def names_listing():
    """What prints the names listing, the plugin's `shop` by its own scripts path, which resolves in any repository."""
    return "python3 %s work names" % shlex.quote(str(plugin_home.script("shop")))


def _batch_rows(by_name, batches):
    out = []
    for batch in batches:
        names = [backlog_items.label(by_name[t.item]) if t.item in by_name else "%s (missing)" % t.item
                 for t in batch.tasks]
        out.append((batch.name, ", ".join(names), batch.status))
    return out


def rows(root):
    """(id, name, status) of every item and then every batch (D8)."""
    items = backlog_items.items(root)
    by_name = {i.name: i for i in items}
    return [(i.name, i.title, i.status) for i in items] + _batch_rows(by_name, batch_plan.batches(root))


def open_rows(root):
    """(rows, past): (id, name, status) of the items shaped, ready or needing input, the first NAMES_LIMIT of them in
    the backlog's rank order, then of every batch not merged or abandoned, then of every context request not
    delivered, refused or withdrawn (items r114); and the number of open items not listed, the ideas, the items in a
    batch and those past the limit (items r144-r146)."""
    items = backlog_items.items(root)
    by_name = {i.name: i for i in items}
    ranked = [i for _, its in ordered([i for i in items if i.status in NAMED_ITEM]) for i in its]
    batches = [b for b in batch_plan.batches(root) if b.status not in CLOSED_BATCH]
    found = [(i.name, i.title, i.status) for i in ranked[:NAMES_LIMIT]] + _batch_rows(by_name, batches)
    found += conversation_requests.open_rows(root)
    unlisted = len([i for i in items if i.status not in CLOSED_ITEM]) - min(len(ranked), NAMES_LIMIT)
    return found, unlisted


def _table(found):
    return "\n".join(["| id | name | status |", "|---|---|---|"] +
                     ["| %s | %s | %s |" % tuple(cell(c) for c in row) for row in found])


def table(root):
    """The table of rows(root), each cell escaped; EMPTY when there is no row."""
    found = rows(root)
    return _table(found) if found else EMPTY


def hook_text(cwd):
    """What the SessionStart hook prints of the context folder the session works in, else of the top level of the cwd's
    repository (i1895): HOOK_LINE, the table of open_rows and, with items past the names limit, a line naming the names
    listing for them; nothing when there is nothing to name or no `.shop/`, `work names: <why>` for a refusal; at a
    shop folder whose shop file names a record context, that context's (b1020). Never raises."""
    try:
        root = conversation_mentions.works_in(cwd)
        root = shop_layout.recorded(root) if root is not None else None     # a shop folder: its record context's
        if root is None or not layout.located(root).shop.is_dir():
            return ""
        found, past = open_rows(root)
        if not found and not past:
            return ""
        more = ["%d more items (ideas, items in a batch and shaped or ready items past the first %d) are not listed; "
                "`%s` prints every item and batch." % (past, NAMES_LIMIT, names_listing())] if past else []
        return "\n".join([HOOK_LINE] + ([_table(found)] if found else []) + more)
    except Refused as why:
        return "work names: %s" % why
    except Exception:  # noqa: BLE001  (a hook never fails a session's start: D8)
        return ""
