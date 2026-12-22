"""`work backlog` (capability backlog r6-r8, r17): every item of the backlog in one table a state, in rank order,
with what each item waits on (an idea with no shaping note its grooming, r44), and the same as one JSON object
(workflow simplification plan 2, D7-D9).

The score is (value + urgency) / size, low = small = 1, medium = 2, high = large = 3 (D7). Within a state items go by
score from high to low, an item from outside (of another bounded context or the product, backlog_provenance's
`OUTSIDE`) first on a tie, then the item added first; any other item missing a rating has no score and ranks after the
rated. One from outside not fully rated ranks just ahead of the state's best other item, so that every other item
follows it (items r243) while a rated item of any provenance keeps its place by score. An item is blocked by each dependency on an item that is not
`delivered`, a missing one included (D9). Reading only direct dependencies, the view never walks a cycle written by
hand."""
import json

import backlog_items
import backlog_links
import backlog_origin
import backlog_provenance
import backlog_upcoming
import batch_plan

WEIGHT = {"low-value": 1, "medium-value": 2, "high-value": 3, "low-urgency": 1, "medium-urgency": 2,
          "high-urgency": 3, "small": 1, "medium": 2, "large": 3}
STATE_ORDER = ("in-batch", "needs-input", "ready", "shaped", "refined", "idea", "delivered", "refused", "withdrawn")
COLUMNS = ("rank", "item", "title", "provenance", "value", "urgency", "size", "score", "waiting on")


def score(item):
    if None in (item.value, item.urgency, item.size):
        return None
    return (WEIGHT[item.value] + WEIGHT[item.urgency]) / WEIGHT[item.size]


def blockers(item, by_name):
    """(name, status or `missing`) of each item `item` depends on that is not `delivered`."""
    out = []
    for name in item.depends_on:
        status = by_name[name].status if name in by_name else "missing"
        if status != "delivered":
            out.append((name, status))
    return out


def ordered(items):
    """[(state, items in rank order)] in STATE_ORDER, a state with no items left out (D7, D8); `items`, every item."""
    known = backlog_provenance.known(items)
    return [(state, sorted(its, key=rank_key(its, known))) for state in STATE_ORDER
            for its in [[i for i in items if i.status == state]] if its]


def rank_key(its, known):
    """The sort key of one state's items, `known` the provenance of each by its name: rated items by score, one from
    outside first on a tie; an unrated one from outside just ahead of the best other item (items r243); the other
    unrated after the rated, by when they were added."""
    outside = {i.name for i in its if known[i.name] in backlog_provenance.OUTSIDE}
    top = max((score(i) for i in its if i.name not in outside and score(i) is not None), default=None)

    def key(item):
        found = score(item)
        if found is None and item.name in outside:
            return (0, -top, 1, backlog_items.number(item.name)) if top is not None else \
                (1, 0, 1, backlog_items.number(item.name))
        if found is None:
            return (2, 0, 2, backlog_items.number(item.name))
        return (0, -found, 0 if item.name in outside else 2, backlog_items.number(item.name))
    return key


def first_line(item):
    question = item.question if item.status == "needs-input" else None
    return question.strip().splitlines()[0] if question and question.strip() else None


def progress(root, item):
    """{"name", "status", "tasks_done", "tasks"} of the batch an `in-batch` item is in, or None (plan 4, D26)."""
    batch = batch_plan.of_item(root, item.name) if item.status == "in-batch" else None
    if batch is None:
        return None
    return {"name": batch.name, "status": batch.status, "tasks_done": sum(t.status == "done" for t in batch.tasks),
            "tasks": len(batch.tasks)}


def waiting_on(item, by_name, root=None):
    said = ["blocked by %s (%s)" % (backlog_items.label(by_name[n]) if n in by_name else n, s)
            for n, s in blockers(item, by_name)]
    question = first_line(item)
    found = progress(root, item) if root is not None else None
    said += ["in %(name)s (%(status)s): %(tasks_done)d of %(tasks)d tasks done" % found] if found else []
    ungroomed = item.status == "idea" and not backlog_items.shaping_note(item)     # r44
    said += ["no shaping note: refine it with shop work refine --note"] if ungroomed else []     # i1631
    return said + (["question: %s" % question] if question else [])


def row_json(item, by_name, rank, known, root=None):
    out = dict(backlog_items.as_dict(item), provenance=known[item.name])
    out.update(score=score(item), rank=rank,
               blocked_by=[{"id": n, "status": s} for n, s in blockers(item, by_name)])
    found = progress(root, item) if root is not None else None
    out.update({"batch": found} if found else {})
    return out


def rank_of(item, items):
    """The item's rank in its state's table."""
    return next(n for state, its in ordered(items) if state == item.status
                for n, i in enumerate(its, 1) if i.name == item.name)


def cell(text):
    return (text or "-").replace("|", "\\|")


def tables(root):
    items = backlog_items.items(root)
    if not items:
        return "the backlog is empty\n"
    by_name, holding, known = {i.name: i for i in items}, backlog_upcoming.epic_of(root), backlog_provenance.known(items)
    # a capability or epic column once an item has one (items r125, r174)
    extra = {"capability": lambda i: i.capability, "epic": lambda i: getattr(holding.get(i.name), "name", None)}
    extra = {k: f for k, f in extra.items() if any(f(i) for i in items)}
    columns = COLUMNS[:3] + tuple(extra) + COLUMNS[3:]
    out = []
    for state, its in ordered(items):
        lines = ["## %s (%d)" % (state, len(its)), "", "| %s |" % " | ".join(columns),
                 "|" + "---|" * len(columns)]
        for n, item in enumerate(its, 1):
            found = score(item)
            cells = [str(n), item.name, item.title, *(f(item) for f in extra.values()), known[item.name],
                     item.value, item.urgency, item.size, "%.2f" % found if found is not None else None,
                     "; ".join(waiting_on(item, by_name, root))]
            lines.append("| %s |" % " | ".join(map(cell, cells)))
        out.append("\n".join(lines) + "\n")
    upcoming = backlog_upcoming.text(root, [i for _, its in ordered(items) for i in its])
    return "\n".join(out + ([upcoming] if upcoming else []))


def as_json(root):
    items = backlog_items.items(root)
    by_name, holding, known = {i.name: i for i in items}, backlog_upcoming.epic_of(root), backlog_provenance.known(items)
    rows = [row_json(item, by_name, n, known, root) for _, its in ordered(items) for n, item in enumerate(its, 1)]
    for row in rows:     # the epic that holds the item (items r174)
        row.update({"epic": holding[row["id"]].name} if row["id"] in holding else {})
    upcoming = backlog_upcoming.as_json(root, [i for _, its in ordered(items) for i in its])
    return {"items": rows, **({"upcoming": upcoming} if upcoming else {})}     # once an epic holds an item (r174)


def show(args):
    """`work show b<n>`: the item, its label first, its provenance (backlog_provenance), its origin with the chain
    back (backlog_origin) and every link of it by type (backlog_links); with --json one object `{"item": {...}}`, its
    links under `links` and, once it has an origin, the chain under `chain`."""
    item, items = backlog_items.find(args.root, args.target), backlog_items.items(args.root)
    links = backlog_links.by_type(args.root, item, items)
    chain, known = backlog_origin.chain(args.root, item, items), backlog_provenance.known(items)
    if args.json:
        row = row_json(item, {i.name: i for i in items}, rank_of(item, items), known, args.root)
        row.update({"chain": chain} if chain else {})
        print(json.dumps({"item": dict(row, links={k.replace(" ", "_"): v for k, v in links.items()})}))
        return 0
    print(backlog_items.label(item))
    for key in ("status", "provenance", *backlog_items.RATINGS, "capability"):     # its capability: items r126
        print("  %s: %s" % (key, (known[item.name] if key == "provenance" else getattr(item, key)) or "-"))
    # its origin and the chain back (items r229-r231), then every link, by type (items r206-r209, r245)
    print("\n".join(backlog_origin.shown(chain, items) + backlog_links.shown(links, items)))
    for key in backlog_items.DESCRIBED:     # its plain title and its benefit, once described (items r149)
        if getattr(item, key):
            print("  %s: %s" % (key.replace("_", " "), getattr(item, key)))
    for heading, text in item.sections.items():
        print("\n## %s\n\n%s" % (heading, text))
    return 0
