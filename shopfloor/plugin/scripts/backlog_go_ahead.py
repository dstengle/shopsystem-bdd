"""`work go-ahead <item>` and `work withdraw go-ahead <item>` (backlog.give go-ahead and backlog.withdraw go-ahead,
i1632; items r150, r151; decision 0213): the person's own go-ahead for an item to be built, its file then saying
`go_ahead: granted`, or `go_ahead: withheld` once it is withdrawn, one commit of that file. `work batch start` builds a
ready item with its go-ahead, or one that serves a transaction its bounded context has accepted (batch_go_ahead). A
go-ahead given starts the warming of what the next pick checks, detached, as a merge does (batch_warm, i1814).

`work withdraw` takes the item it withdraws as its first word (`work withdraw <item> --reason <text>`, backlog_cli's);
`go-ahead` there is the subcommand that withdraws an item's go-ahead (`_WithdrawParser`), as `work answer` takes
`report` (backlog_review)."""
import argparse
import sys
from pathlib import Path

import shop_writes
from backlog_items import commit, find, label


def set_go_ahead(root, name, go_ahead):
    """The item `name` with its go-ahead `go_ahead` (`granted` or `withheld`), committed when it changes."""
    with shop_writes.held(root):
        item = find(root, name)
        if item.go_ahead == go_ahead:
            return item
        item.go_ahead = go_ahead
        verb = "work go-ahead" if go_ahead == "granted" else "work withdraw go-ahead"
        commit(root, item, "%s: %s %s" % (verb, label(item), go_ahead))
    if go_ahead == "granted":
        import batch_warm
        batch_warm.start(Path(root).resolve())      # never waited on
    return item


class _WithdrawParser(argparse.ArgumentParser):
    """`work withdraw`, whose subcommand `go-ahead` is optional: any other first word is the item of `work withdraw
    <item> --reason <text>`, parsed by the item's form (`item_form`)."""

    def parse_known_args(self, args=None, namespace=None):
        args = list(sys.argv[1:] if args is None else args)
        if not args or args[0] not in ("go-ahead", "-h", "--help"):
            return self.item_form.parse_known_args(args, namespace)
        return super().parse_known_args(args, namespace)


def add_parsers(sub):
    """`work go-ahead <item>`, and `work withdraw` with its item's form and its subcommand `go-ahead`."""
    sub.add_parser("go-ahead", help="give an item its own go-ahead to be built").add_argument(
        "item", help="the item, i<n>")
    w = sub.add_parser("withdraw", help="move an item i<n> to withdrawn; `work withdraw go-ahead`: take back the "
                                        "go-ahead of an item")
    w.__class__ = _WithdrawParser
    w.usage = ("shop work withdraw [-h] name --reason REASON\n       shop work withdraw go-ahead [-h] item")
    w.add_argument("--reason", help="why, written under the item's ## Withdrawn")
    w.item_form = form = argparse.ArgumentParser(prog="shop work withdraw")
    form.add_argument("name")
    form.add_argument("--reason", required=True, help="why, written under the item's ## Withdrawn")
    form.add_argument("--json", action="store_true", help="print the response as one JSON object")
    form.set_defaults(own_json=False, parser=form, withdrawing=None)
    w.add_subparsers(dest="withdrawing", parser_class=argparse.ArgumentParser).add_parser(
        "go-ahead", help="take back the go-ahead of an item").add_argument("item", help="the item, i<n>")


def cmd_go_ahead(args):
    item = set_go_ahead(args.root, args.item, "granted")
    print("%s has the go-ahead" % label(item))
    return 0


def cmd_withdraw(args):
    """`work withdraw go-ahead <item>`, else `work withdraw <item> --reason <text>`."""
    if getattr(args, "withdrawing", None) == "go-ahead":
        item = set_go_ahead(args.root, args.item, "withheld")
        print("%s has its go-ahead withheld" % label(item))
        return 0
    import backlog_cli
    return backlog_cli.withdraw(args)


COMMANDS = {"go-ahead": cmd_go_ahead, "withdraw": cmd_withdraw}
