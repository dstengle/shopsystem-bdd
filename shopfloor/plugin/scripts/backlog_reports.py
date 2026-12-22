"""`work link report` and `work unlink` (items r84-r88, b1094): an item linked to a report and the link taken back out
of both. A report is an issue of the plugin's repository, reached through the issue host port of the request
exchange (request_gh, `$SHOPSYSTEM_WORK_GH`; decision 0175): the item names it by its URL under `reports:`
(backlog_items), and the report's record names the item by a comment on its issue whose mark says `linked` or
`unlinked` and the item's id, the last such comment of the item saying which holds (`refers`). An item that does
not exist is refused, naming it, before the issue is read (r85). A quote or a design-decision an item is linked to or
unlinked from is backlog_links' own, an item's origin backlog_origin's. `work link request` names the job-thread of a
request kept with none (request_moves.link_thread, context-requests r63)."""
import json
import re

import backlog_links
import backlog_origin
import request_gh
from backlog_header import ISSUE
from backlog_items import Refused, commit, find, label
from plumbing import plugin_home, shop_files

MARK = re.compile(r"<!-- shop: (linked|unlinked) (item/\S+) -->")
SAID = {"linked": "Linked to the backlog item %s.", "unlinked": "Unlinked from the backlog item %s."}


def plugin_repo(command):
    """`<owner>/<name>` of the plugin's repository on GitHub, its manifest's `repository`."""
    try:
        url = json.loads(plugin_home.MANIFEST.read_text(encoding="utf-8")).get("repository") or ""
    except (OSError, ValueError):
        url = ""
    found = re.search(r"github\.com/([\w.-]+/[\w.-]+?)(?:\.git)?/?$", url)
    if not found:
        raise Refused("%s: the plugin's manifest names no GitHub repository" % command)
    return found.group(1)


def reference(text, command):
    """The issue URL of the report `text`: an issue URL as it is, an issue number (`12`, `#12`) of the plugin's
    repository; anything else refused, naming it."""
    text = text.strip()
    if re.fullmatch(ISSUE, text):
        return text
    number = re.fullmatch(r"#?([1-9]\d*)", text)
    if number:
        return "https://github.com/%s/issues/%s" % (plugin_repo(command), number.group(1))
    raise Refused("%s: the report %r is neither an issue URL (https://github.com/<owner>/<name>/issues/<n>) nor an "
                  "issue number of the plugin's repository" % (command, text))


def refers(comments, ident):
    """Whether the report's record names the item `ident`: its last comment that marks the item says `linked`."""
    said = [m.group(1) for _, body in comments for m in MARK.finditer(body) if m.group(2) == ident]
    return bool(said) and said[-1] == "linked"


def _post(root, item, url, step, command):
    body = "%s\n\n<!-- shop: %s %s -->" % (SAID[step] % label(item), step, item.ident)
    request_gh.comment(root, url, body, command)


def comments(root, url, command):
    """The comments of the report's issue; a report the issue host has no issue of refused, naming it (r199). Any other
    failure of the host is its own refusal."""
    try:
        return request_gh.view(root, url, command)[1]
    except Refused as why:
        if "Could not resolve to a" not in str(why):     # gh's "to an issue", or "to a Repository"
            raise
        raise Refused("%s: there is no report %s" % (command, url)) from None


def link(root, name, report):
    """The item and the report each naming the other (r84); an item (r85) or a report (r199) that does not exist
    refused. A side that names the other already is left as it is."""
    command = "work link report"
    item = find(root, name)
    url = reference(report, command)
    shop_files.refuse_task_branch(root)
    if not refers(comments(root, url, command), item.ident):
        _post(root, item, url, "linked", command)
    if url not in item.reports:
        item.reports = item.reports + (url,)
        commit(root, item, "work link report: %s to %s" % (label(item), url))
    return item, url


def unlink(root, name, report):
    """The link taken out of both: the report's record no longer names the item (r87), the item no longer names the
    report (r88). A side that does not name the other is left as it is."""
    command = "work unlink"
    item = find(root, name)
    url = reference(report, command)
    shop_files.refuse_task_branch(root)
    if refers(request_gh.view(root, url, command)[1], item.ident):
        _post(root, item, url, "unlinked", command)
    if url in item.reports:
        item.reports = tuple(r for r in item.reports if r != url)
        commit(root, item, "work unlink: %s from %s" % (label(item), url))
    return item, url


def add_parsers(sub):
    p = sub.add_parser("link", help="link a backlog item with something outside it")
    what = p.add_subparsers(dest="link", required=True)
    q = what.add_parser("report", help="link an item to a report (an issue of the plugin's repository): the item "
                        "names the report and the report's issue names the item")
    q.add_argument("--item", required=True, help="the item, b<n>")
    q.add_argument("--report", required=True, help="the report: its issue's URL, or its number on the plugin's "
                   "repository")
    q = what.add_parser("request", help="name the job-thread a request kept with none is part of (its part_of)")
    q.add_argument("request", help="the request, q<n>")
    q.add_argument("--thread", required=True, help="the job-thread, job-thread/<name>")
    backlog_links.add_parsers(what)
    backlog_origin.add_parser(what)
    p = sub.add_parser("unlink", help="take the link between an item and a report out of both, or the item's link to a "
                       "quote or a design-decision out of the item")
    p.add_argument("--item", required=True, help="the item, b<n>")
    one = p.add_mutually_exclusive_group(required=True)
    one.add_argument("--report", help="the report: its issue's URL, or its number on the plugin's repository")
    one.add_argument("--quote", help="the quote, quote-<n>")
    one.add_argument("--decision", help="the design-decision: its short name, its number or its id")


def cmd_link(args):
    if args.link in backlog_links.FIELDS:
        return backlog_links.cmd_link(args)
    if args.link == "origin":
        return backlog_origin.cmd_link(args)
    if args.link == "request":      # `work link request` (context-requests r63, i1662)
        import request_moves
        request_moves.link_thread(args.root, args.request, args.thread)
        print("%s is part of %s" % (args.request, args.thread.strip()))
        return 0
    item, url = link(args.root, args.item, args.report)
    print("%s refers to the report %s" % (label(item), url))
    return 0


def cmd_unlink(args):
    kind = next((k for k in backlog_links.FIELDS if getattr(args, k) is not None), None)
    if kind is not None:
        return backlog_links.cmd_unlink(args, kind)
    item, url = unlink(args.root, args.item, args.report)
    print("%s no longer refers to the report %s" % (label(item), url))
    return 0


COMMANDS = {"link": cmd_link, "unlink": cmd_unlink}
