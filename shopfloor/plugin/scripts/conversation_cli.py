"""The conversation's commands of `work` (capability conversation; workflow simplification plan 8): `work quote`,
`work show quote-<n>` and `work names`, their parsers and dispatch, so that scripts/work stays small. A quote is
named by its label, `quote-1 "<its words>"` (design goal 10). The directives' commands (b20), `work directive`,
`directives`, `promote`, `drop` and `work show directive-<n>`, are directive_cli's, and `work handoff` (b1191) handoff_cli's, added here."""
import json
import sys

import conversation_display
import conversation_names
import conversation_prompt
import conversation_quote
import directive_cli
import handoff_cli
from plumbing import layout, shop_layout
from plumbing.shop_files import Refused
from plumbing.transcripts import Refused as ReadRefused

is_quote = conversation_quote.is_quote
is_directive = directive_cli.is_directive


def add_parsers(sub):
    """The conversation's subcommands, beside `work`'s own."""
    p = sub.add_parser("quote", help="copy the person's message holding these words, with the two messages before and "
                                     "after it, into .shop/quotes/<n>.md, and commit it")
    p.add_argument("words", nargs="?", help="the person's words, as they wrote them")
    p.add_argument("--session", help="the session whose transcript holds them (default: the one the hook kept)")
    p.add_argument("--transcript", help="the transcript file itself")
    p.add_argument("--hook", action="store_true", help="the UserPromptSubmit hook: keep the session and transcript "
                                                       "its stdin gives for work quote, printing nothing")
    p = sub.add_parser("names", help="every item and batch with its name beside its id, one table")
    p.add_argument("--hook", action="store_true", help="the SessionStart hook: the table under one line, nothing when "
                                                       "there is nothing to name, never failing")
    p = sub.add_parser("display", help="a message given back with the title of each item and the items of each batch "
                                       "it mentions beside its id")
    p.add_argument("--message", help="the message, as the session would display it")
    p.add_argument("--hook", action="store_true", help="the MessageDisplay hook: the stdin JSON's delta given back as "
                                                       "displayContent, nothing when unchanged, never failing")
    directive_cli.add_parsers(sub)
    handoff_cli.add_parsers(sub)


def refused(command, why):
    print("work %s: %s" % (command, why), file=sys.stderr)
    return 1


def quote(args):
    if args.hook and args.words is not None:
        return refused("quote", "--hook takes no words")
    if args.hook:
        conversation_prompt.keep(layout.context_folder(), sys.stdin.read())
        return 0
    try:
        root = shop_layout.recorded(args.root)     # at a shop folder, its record context's (quotes r5)
        found = conversation_quote.write(root, args.words, args.session, args.transcript)
    except (Refused, ReadRefused) as why:
        return refused("quote", why)
    print(conversation_quote.label(found))
    return 0


def show(args):
    if directive_cli.is_directive(args.target):
        return directive_cli.show(args, show_quote)
    return show_quote(args)


def show_quote(args):
    """`work show quote-<n>`: the quote's label, its session and date, then each message it cites, the cited one
    marked (D7); with --json one object `{"quote": {...}}`."""
    try:
        found = conversation_quote.find(args.root, args.target)
    except Refused as why:
        return refused("show", why)
    if args.json:
        print(json.dumps(conversation_quote.as_json(found)))
        return 0
    print(conversation_quote.label(found))
    print("  session: %s" % found.session)
    print("  date: %s" % found.date)
    for m in found.messages:
        cited = ", cited" if m.ident == found.message else ""
        print("\n%s, %s%s:\n%s" % (conversation_quote.WHO[m.who], m.at.isoformat(), cited, m.text))
    return 0


def names(args):
    if args.hook:
        text = conversation_names.hook_text(layout.context_folder())
        if text:
            print(text)
        return 0
    print(conversation_names.table(args.root))
    return 0


def display(args):
    """`work display --message <text>` prints the message displayed; `--hook` answers the MessageDisplay hook."""
    if args.hook:
        text = conversation_display.hook_text(layout.context_folder(), sys.stdin.read())
        if text:
            print(text)
        return 0
    if args.message is None:
        return refused("display", "give the message with --message")
    try:
        print(conversation_display.display(shop_layout.recorded(args.root), args.message))
    except Refused as why:
        return refused("display", why)
    return 0


COMMANDS = {"quote": quote, "names": names, "display": display, **directive_cli.COMMANDS, **handoff_cli.COMMANDS}
