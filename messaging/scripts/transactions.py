#!/usr/bin/env python3
"""transactions: the CLI adapter of the transactions service (spec/adapters/cli.toml). Each command requests one
operation: `transactions open --work W --recipient R [--key K]`, `transactions accept --transaction T`, `transactions
counter --transaction T --message M`, `transactions deliver --transaction T --message M`, `transactions withdraw
--transaction T`, `transactions cancel --work W` and `transactions list --work W`. Each prints the transactions it
returns or changed, a line each, `<id> <state> work=<work> recipient=<recipient> [key=<key>]
conversation=<conversation>`. The transactions are kept under the context's folder (`--root`, the current folder by
default) as transaction_store says. A refusal exits 1 and names what is missing, or the transaction, on stderr."""
import argparse
import sys

import transaction_store as kept


def shown(root, transaction):
    fields = kept.fields(root, transaction)
    named = ["%s=%s" % (name, fields[name]) for name in ("work", "recipient", "key", "conversation") if name in fields]
    return " ".join([transaction, fields["state"]] + named)


def opening(args):
    return [kept.open_(args.root, args.work, args.recipient, args.key)]


def stepped(step, *names):
    def run(args):
        step(args.root, args.transaction, *(getattr(args, name) for name in names))
        return [args.transaction]
    return run


def cancelling(args):
    return kept.cancel(args.root, args.work)


def listing(args):
    return kept.serving(args.root, args.work)


RUN = {"open": opening, "accept": stepped(kept.accept), "counter": stepped(kept.counter, "message"),
       "deliver": stepped(kept.deliver, "message"), "withdraw": stepped(kept.withdraw), "cancel": cancelling,
       "list": listing}


def parser():
    top = argparse.ArgumentParser(prog="transactions", description=__doc__.splitlines()[0])
    top.add_argument("--root", default=".", help="the context's folder the transactions are kept in")
    sub = top.add_subparsers(dest="command", required=True)
    opened = sub.add_parser("open", help="open a transaction for a work with a recipient, once for a key")
    opened.add_argument("--work", required=True)
    opened.add_argument("--recipient")
    opened.add_argument("--key")
    sub.add_parser("accept", help="accept a transaction open or countered").add_argument("--transaction",
                                                                                       required=True)
    for name, help_ in (("counter", "counter an open transaction with a message"),
                        ("deliver", "deliver an accepted transaction with a message")):
        step = sub.add_parser(name, help=help_)
        step.add_argument("--transaction", required=True)
        step.add_argument("--message", required=True)
    sub.add_parser("withdraw", help="withdraw a transaction not delivered").add_argument("--transaction",
                                                                                       required=True)
    sub.add_parser("cancel", help="cancel a work: withdraw every transaction that serves it").add_argument(
        "--work", required=True)
    sub.add_parser("list", help="list the transactions of a work with their states").add_argument(
        "--work", required=True)
    return top


def main(argv=None):
    args = parser().parse_args(argv)
    try:
        for transaction in RUN[args.command](args):
            print(shown(args.root, transaction))
    except (kept.Refused, kept.Unknown, ValueError) as error:
        print("transactions %s: %s" % (args.command, error), file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
