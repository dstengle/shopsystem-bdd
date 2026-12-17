#!/usr/bin/env python3
"""notices: the CLI adapter of the notices service (spec/adapters/cli.toml). Each command requests one operation:
`notices subscribe --participant P --milestone M` keeps a subscription of the participant to the milestone and prints
it, `<id> participant=<participant> milestone=<milestone>`; `notices announce --milestone M [--key K]` keeps a notice
of the milestone in the mailbox of every participant that follows it, save one whose mailbox holds a notice with the
key already, and prints each notice kept, `<id> participant=<participant> milestone=<milestone> [key=<key>]`. They are
kept under the context's folder (`--root`, the current folder by default) as notice_store says. A refusal exits 1 and
says why on stderr."""
import argparse
import sys

import notice_store as kept


def shown(id_, fields):
    return " ".join([id_] + ["%s=%s" % item for item in fields.items()])


def subscribing(args):
    id_ = kept.subscribe(args.root, args.participant, args.milestone)
    return [shown(id_, kept.subscription(args.root, id_))]


def announcing(args):
    return [shown(id_, kept.notice(args.root, id_)) for id_ in kept.announce(args.root, args.milestone, args.key)]


RUN = {"subscribe": subscribing, "announce": announcing}


def parser():
    top = argparse.ArgumentParser(prog="notices", description=__doc__.splitlines()[0])
    top.add_argument("--root", default=".", help="the context's folder the subscriptions and notices are kept in")
    sub = top.add_subparsers(dest="command", required=True)
    subscribed = sub.add_parser("subscribe", help="subscribe a participant to a milestone")
    subscribed.add_argument("--participant", required=True)
    subscribed.add_argument("--milestone", required=True)
    announced = sub.add_parser("announce", help="announce a milestone to every participant that follows it, once "
                                                "for a key")
    announced.add_argument("--milestone", required=True)
    announced.add_argument("--key")
    return top


def main(argv=None):
    args = parser().parse_args(argv)
    try:
        for line in RUN[args.command](args):
            print(line)
    except ValueError as error:
        print("notices %s: %s" % (args.command, error), file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
