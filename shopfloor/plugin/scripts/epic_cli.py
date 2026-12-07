"""The epics' commands of `work` (capability epics, b1208): `work epic open`, `start`, `join`, `remove`, `close`,
`rank`, `show`, `roadmap`, `note`, `flow`, `follow-up` and `clusters`, their parsers and dispatch, so that scripts/work stays small. A refusal is
epic's `Refused`, which the CLI adapter says (adapter_cli_respond)."""
import json

import epic
import epic_clusters
import epic_flow
import epic_note
import epic_roadmap
from backlog_view import cell


def add_parsers(sub):
    p = sub.add_parser("epic", help="the epics the person states: a goal with a finish, the quotes it rests on and "
                                    "its items, .shop/epics/<n>.md")
    cmds = p.add_subparsers(dest="epic_cmd", required=True)
    s = cmds.add_parser("open", help="open a draft epic with its title, its goal in the person's words and its quotes")
    s.add_argument("title", nargs="?", help="the epic's title, one line")
    s.add_argument("--goal", help="what the epic is to bring about, in the person's words")
    s.add_argument("--quote", action="append", default=[], help="a quote quote-<n> the epic rests on (repeatable)")
    s = cmds.add_parser("start", help="give a draft epic the person's go-ahead: it becomes started")
    s.add_argument("epic", help="the epic, epic-<n>")
    s = cmds.add_parser("join", help="put an item that is in no epic into an epic that is not closed")
    s.add_argument("item", help="the item, b<n>")
    s.add_argument("--to", dest="epic", required=True, help="the epic, epic-<n>")
    s = cmds.add_parser("remove", help="take an item back out of the epic that holds it")
    s.add_argument("item", help="the item, b<n>")
    s.add_argument("--from", dest="epic", required=True, help="the epic, epic-<n>")
    s = cmds.add_parser("close", help="close an epic whose goal is met or given up")
    s.add_argument("epic", help="the epic, epic-<n>")
    s = cmds.add_parser("rank", help="give an epic that is not closed its place among the epics that are not closed, "
                                     "1 the first; the epics at and after that place move one place on")
    s.add_argument("epic", help="the epic, epic-<n>")
    s.add_argument("rank", help="its place, a number from 1")
    s = cmds.add_parser("show", help="an epic: its title, goal, quotes and items with their statuses in dependency "
                                     "order")
    s.add_argument("epic", help="the epic, epic-<n>")
    s.add_argument("--json", action="store_true", help="print one JSON object instead of lines")
    s = cmds.add_parser("roadmap", help="the roadmap: each epic that is not closed in rank order with its items, each "
                                        "after the items it depends on and else by value, then the items in no epic")
    s.add_argument("--json", action="store_true", help="print one JSON object instead of lines")
    s = cmds.add_parser("note", help="the release note: the items delivered since the newest release tag, each under "
                                     "the epic that holds it with the epic's status, then those in no epic")
    s.add_argument("--since", help="the release tag or commit to draft from (default: the newest release tag)")
    s.add_argument("--json", action="store_true", help="print one JSON object instead of lines")
    s = cmds.add_parser("flow", help="the flow: each started epic in rank order with each of its items that is idea, "
                                     "shaped or ready and its next step, taken without asking")
    s.add_argument("--json", action="store_true", help="print one JSON object instead of lines")
    s = cmds.add_parser("follow-up", help="write a follow-up of an item as an idea; it joins the epic that holds the "
                                          "item")
    s.add_argument("title", help="the follow-up's title, one line")
    s.add_argument("--from", dest="item", required=True, help="the item it follows up, b<n>")
    s = cmds.add_parser("clusters", help="the ideas in no epic grouped by their dependencies, each with its "
                                         "capability: candidate epics to propose to the person")
    s.add_argument("--json", action="store_true", help="print one JSON object instead of lines")


def shown(found, items):
    """The lines of `work epic show`: the epic, its status, its goal, its quotes and a table of its items."""
    out = ["%s (%s)" % (epic.label(found), found.status), "", "Goal: %s" % found.goal, "",
           "Quotes: %s" % (", ".join(found.quotes) or "none"), ""]
    if not items:
        return out + ["No item is in %s." % found.name]
    out += ["Items, each after the items it depends on:", "", "| id | status | title |", "|---|---|---|"]
    return out + ["| %s | %s | %s |" % (i.name, i.status, cell(i.title)) for i in items]


def as_dict(found, items):
    return {"id": found.name, "title": found.title, "status": found.status, "goal": found.goal,
            "quotes": found.quotes, "items": [{"id": i.name, "status": i.status, "title": i.title} for i in items]}


def cmd_epic(args):
    root, which = args.root, args.epic_cmd
    if which == "roadmap":
        return epic_roadmap.cmd_roadmap(args)
    if which == "note":
        return epic_note.cmd_note(args)
    if which == "flow":
        return epic_flow.cmd_flow(args)
    if which == "follow-up":
        return epic_flow.cmd_follow_up(args)
    if which == "clusters":
        return epic_clusters.cmd_clusters(args)
    if which == "show":
        found, items = epic.show(root, args.epic)
        print(json.dumps(as_dict(found, items)) if args.json else "\n".join(shown(found, items)))
        return 0
    if which == "open":
        found = epic.open_epic(root, args.title, args.goal, args.quote)
        print("%s opened, draft" % epic.label(found))
    elif which == "rank":
        found = epic.rank(root, args.epic, args.rank)
        print("%s ranked %d" % (epic.label(found), found.rank))
    elif which in ("start", "close"):
        found = getattr(epic, which)(root, args.epic)
        print("%s %s" % (epic.label(found), found.status))
    else:
        found = getattr(epic, which)(root, args.item, args.epic)
        print("%s %s %s" % (args.item, "joins" if which == "join" else "removed from", epic.label(found)))
    return 0


COMMANDS = {"epic": cmd_epic}
