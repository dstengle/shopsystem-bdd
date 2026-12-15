"""The flow (capability epics, b1210, decision 0185): being in a started epic is the person's go-ahead, so `work epic
flow` names, for each epic that is `started` in the person's rank order, each of its items that is `idea`, `refined`,
`shaped` or `ready` with its next step (a flow step): `refine item`, `shape item`, `ready item` or `batch item`, and
`ask the person` with the question of an idea a question is on, those listed first, together (i1631, decision 0213).
An item in no started epic, a draft or a closed one's among them, is not in the flow. `work epic follow-up "<title>"
--from b<n>`: a follow-up a session notes while delivering an item (a bug, a review finding, a needed follow-up)
written as an idea that moves forward the product feature the item moves forward (decision 0213), which joins the
epic that holds the item when one does and it is not closed; each change is committed alone."""
import json

import backlog_items
import backlog_moves
import epic
from backlog_view import cell
from epic_roadmap import by_rank, by_value

STEPS = {"idea": "refine item", "refined": "shape item", "shaped": "ready item", "ready": "batch item"}
ASK = "ask the person"     # an idea with a question on it: the person's answer is what it waits on (epics r44)


def step_of(item):
    """The flow step of an item of the flow: an idea with a question on it waits on the person (r44), one with none
    is refined (r46), a refined item shaped (r43), then readied and batched."""
    if item.status == "idea" and (item.question or "").strip():
        return ASK
    return STEPS[item.status]


def flow(root):
    """[(each started epic, [(item, its flow step)])] in rank order: each item of the epic that is idea, refined,
    shaped or ready, each after the items of the epic it depends on and otherwise by value, the highest first; the
    ideas to ask the person about all first, together, so that the person answers them at once (r45)."""
    out = []
    for found in sorted((e for e in epic.epics(root) if e.status == "started"), key=by_rank):
        items = epic.ordered([backlog_items.find(root, n) for n in found.items], by_value)
        rows = [(i, step_of(i)) for i in items if i.status in STEPS]
        out.append((found, [r for r in rows if r[1] == ASK] + [r for r in rows if r[1] != ASK]))
    return out


def said(item, step):
    """The step as a row says it: with the question to ask the person (r44)."""
    return "%s: %s" % (step, " ".join(item.question.split())) if step == ASK else step


def shown(steps):
    """The lines of `work epic flow`: each started epic with its rank, then a row of each item with its flow step."""
    out = []
    for found, rows in steps:
        rank = "rank %d" % found.rank if found.rank is not None else "unranked"
        out += ["## %s (%s)" % (epic.label(found), rank), ""]
        if rows:
            out += ["| id | status | step | title |", "|---|---|---|---|"]
            out += ["| %s | %s | %s | %s |" % (i.name, i.status, cell(said(i, step)), cell(i.title))
                    for i, step in rows]
        else:
            out += ["No item of %s has a step left before its batch." % found.name]
        out += [""]
    return out or ["No epic is started: an item flows only once the person starts its epic."]


def as_dict(steps):
    return {"epics": [{"id": e.name, "title": e.title, "rank": e.rank,
                       "steps": [{"id": i.name, "status": i.status, "title": i.title, "instruction": step,
                                  "question": " ".join(i.question.split()) if step == ASK else None}
                                 for i, step in rows]} for e, rows in steps]}


def follow_up(root, title, source):
    """(the follow-up written as an idea, the epic it joined or None): the item it follows up named in its note, and
    the product feature that item moves forward moved forward by the follow-up too (epics r42, i1632)."""
    followed = backlog_items.find(root, source)
    holder = epic.holding(root, source)
    item = backlog_moves.idea(root, title, note="A follow-up of %s." % source, feature=followed.feature)
    if holder is None or holder.status == "closed":
        return item, None
    return item, epic.join(root, item.name, holder.name)


def cmd_flow(args):
    steps = flow(args.root)
    print(json.dumps(as_dict(steps)) if args.json else "\n".join(shown(steps)))
    return 0


def cmd_follow_up(args):
    item, joined = follow_up(args.root, args.title, args.item)
    said = "%s idea, a follow-up of %s" % (backlog_items.label(item), args.item)
    print(said + (", joins %s" % epic.label(joined) if joined else ", in no epic"))
    return 0
