"""The reports reviewed (items r97-r102, b1093): `work list reports`, `work answer report`, `work decline report`,
`work take in` and `work take in to`. A report is an issue of the plugin's repository reached through the issue host
port of the request exchange (request_gh, decision 0175), as backlog_reports links it.

The reports listed are the open ones that no item refers to: neither the report's record (its marks, backlog_reports)
nor any item's `reports:` names an item (r97). An answer is an entry on the report, which stays open (r98); a decline
is an entry holding the reason, and the report closed (r99), as a duplicate naming its original (r100). A report taken
in becomes a new item, `idea`, titled as the report (r101), or a shaping note of an item that is open (r102); either
way item and report are linked as `work link report` links them. A report is never closed with no entry saying why."""
import argparse
import sys

import request_gh
from backlog_items import Refused, commit, find, items, label
from backlog_report_news import referred
from backlog_reports import link, plugin_repo, reference
from plumbing import shop_files

ANSWERED = "<!-- shop: answered -->"
DECLINED = "<!-- shop: declined -->"
DUPLICATE = "<!-- shop: duplicate %s -->"
CLOSED = "CLOSED"


def unreferred(root):
    """[(URL, title)] of the open reports of the plugin's repository that no item refers to (r97)."""
    command = "work list reports"
    named = {url for item in items(root) for url in item.reports}
    return [(url, title) for url, title, comments in request_gh.listed_with_comments(root, plugin_repo(command),
                                                                                       command)
            if url not in named and not referred(comments)]


def _open(root, url, command):
    if request_gh.titled(root, url, command)[2] == CLOSED:
        raise Refused("%s: the report %s is closed" % (command, url))


def _text(text, what, command):
    if not (text or "").strip():
        raise Refused("%s: the %s is empty" % (command, what))
    return text.strip()


def answer(root, report, text):
    """An entry holding the answer on the open report, which stays open (r98)."""
    command = "work answer report"
    url, text = reference(report, command), _text(text, "answer", command)
    shop_files.refuse_task_branch(root)
    _open(root, url, command)
    request_gh.comment(root, url, "%s\n\n%s" % (text, ANSWERED), command)
    return url


def decline(root, report, reason, original=None):
    """An entry holding the reason on the open report, then the report closed (r99); declined as a duplicate, the
    entry names the original report (r100)."""
    command = "work decline report"
    url, reason = reference(report, command), _text(reason, "reason", command)
    first = reference(original, command) if original else None
    if first == url:
        raise Refused("%s: the report %s cannot duplicate itself" % (command, url))
    shop_files.refuse_task_branch(root)
    _open(root, url, command)
    said = [reason] + (["Duplicate of %s" % first, DUPLICATE % first] if first else [DECLINED])
    request_gh.comment(root, url, "\n\n".join(said), command)
    request_gh.close(root, url, command, reason="not planned")
    return url, first


def take_in(root, report):
    """A new item, `idea`, titled as the report, the report its origin (r227), and item and report linked (r101)."""
    import backlog_moves
    command = "work take in"
    url = reference(report, command)
    shop_files.refuse_task_branch(root)
    title = " ".join(request_gh.titled(root, url, command)[0].split()) or "The report %s" % url
    item = backlog_moves.idea(root, title, note="Taken in from the report %s." % url, origin=url)
    return link(root, item.name, url)


def take_in_to(root, report, name, note):
    """The report taken in to the item `name` as a shaping note under its ## Notes, and item and report linked
    (r102), whatever the item's status; an item that does not exist refused, naming it."""
    from backlog_moves import text_line
    from backlog_note import with_note
    command = "work take in to"
    url, note = reference(report, command), _text(note, "shaping note", command)
    item = find(root, name)
    shop_files.refuse_task_branch(root)
    with_note(item, text_line(note, "shaping note"))
    commit(root, item, "work take in to: %s, a shaping note from %s" % (label(item), url))
    return link(root, name, url)


class _AnswerParser(argparse.ArgumentParser):
    """`work answer`, whose subcommand `report` is optional: any other first word is the item of `work answer b<n>
    TEXT`, parsed by the item's form (`item_form`)."""

    def parse_known_args(self, args=None, namespace=None):
        args = list(sys.argv[1:] if args is None else args)
        if not args or args[0] not in ("report", "-h", "--help"):
            return self.item_form.parse_known_args(args, namespace)
        return super().parse_known_args(args, namespace)


def _report_option(p, required=True):
    p.add_argument("--report", required=required, help="the report: its issue's URL, or its number on the plugin's "
                   "repository")


def add_parsers(sub, listing):
    """`work answer` (an item's question, or `report`), `work list reports` under `work list` (the parser
    `listing`), `work decline report` and `work take in` (or `in to`)."""
    p = sub.add_parser("answer", help="answer the question of an item b<n> that is needs-input; `work answer report`: "
                       "answer a report, which stays open")
    p.__class__ = _AnswerParser
    p.usage = ("shop work answer [-h] name answer\n       shop work answer report [-h] --report REPORT --answer "
               "ANSWER")
    p.item_form = form = argparse.ArgumentParser(prog="shop work answer")
    form.add_argument("name", help="the item, b<n>")
    form.add_argument("answer")
    form.add_argument("--json", action="store_true", help="print the response as one JSON object")
    form.set_defaults(own_json=False, parser=form, answering=None)
    q = p.add_subparsers(dest="answering", parser_class=argparse.ArgumentParser).add_parser(
        "report", help="answer a report (an issue of the plugin's repository): an entry holding the answer; it stays "
        "open")
    _report_option(q)
    q.add_argument("--answer", required=True, help="the answer, in the reporter's terms")
    listing.add_subparsers(dest="listing").add_parser("reports", help="each open report of the plugin's repository "
                                                      "that no item refers to")
    p = sub.add_parser("decline", help="decline something brought to the backlog")
    q = p.add_subparsers(dest="decline", required=True).add_parser(
        "report", help="decline a report (an issue of the plugin's repository): an entry holding the reason on it, "
        "then it is closed")
    _report_option(q)
    q.add_argument("--reason", required=True, help="why it is declined, in the reporter's terms")
    q.add_argument("--original", help="the report it duplicates: its issue's URL or number")
    p = sub.add_parser("take", help="take a report into the backlog")
    q = p.add_subparsers(dest="take", required=True).add_parser(
        "in", help="take a report in as a new item; `work take in to`: to an item, with a shaping note; item and "
        "report then refer to each other")
    _report_option(q, required=False)     # argparse would ask it of `in` beside `in to`'s own: cmd_take asks it
    q.set_defaults(item=None, shaping_note=None)
    q = q.add_subparsers(dest="taking").add_parser("to", help="take a report in to an item with a shaping note")
    _report_option(q)
    q.add_argument("--item", required=True, help="the item, b<n>")
    q.add_argument("--shaping-note", dest="shaping_note", required=True, help="the line written under the item's "
                   "## Notes")


def list_reports(args):
    found = unreferred(args.root)
    for url, title in found:
        print("%s %s" % (url, title))
    if not found:
        print("no open report that no item refers to")
    return 0


def answer_report(args):
    print("the report %s is answered and stays open" % answer(args.root, args.report, args.answer))
    return 0


def cmd_decline(args):
    url, first = decline(args.root, args.report, args.reason, args.original)
    print("the report %s is declined%s and closed" % (url, " as a duplicate of %s" % first if first else ""))
    return 0


def cmd_take(args):
    if not args.report:
        raise Refused("work take in: give --report, the report taken in")
    item, url = take_in_to(args.root, args.report, args.item, args.shaping_note) if args.taking else \
        take_in(args.root, args.report)
    print("%s refers to the report %s" % (label(item), url))
    return 0


COMMANDS = {"decline": cmd_decline, "take": cmd_take}
