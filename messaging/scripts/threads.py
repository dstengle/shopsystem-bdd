#!/usr/bin/env python3
"""threads: the CLI adapter of the threads service (spec/adapters/cli.toml), which finds a thread again across every
mailbox. The threads a participant is in are every conversation kept with the participant (conversation_store) and
every one the participant's mailbox holds (mailboxes), a transaction's conversation among them. Each command requests
one operation: `threads list --participant P` prints `listing of <participant>`, then `<id> <subject>` for each of
its threads; `threads search --participant P [--subject S] [--correspondent C] [--phrase F]` prints `<id> <subject>`
for each of its threads that has the subject, is with the correspondent and holds a message that contains the phrase
(case aside), each given; `threads read --participant P --conversation C` prints `<id> <subject>` and then each
message under its author. Nothing is changed by a list, a search or a read: a thread a listing left out is still kept,
and found by search. The threads are read under the context's folder (`--root`, the current folder by default). A
refusal exits 1 and says why on stderr."""
import argparse
import sys

import conversation_store as store
import mailboxes


def shown(root, conversation):
    return "%s %s" % (conversation, store.subject(root, conversation))


def threads(root, participant):
    """The id of every conversation the participant is in, oldest first."""
    held = set(mailboxes.held(root, participant))
    return [n for n, _ in store.listed(root) if n in held or participant in store.participants(root, n)]


def found(root, conversation, args):
    if args.subject is not None and store.subject(root, conversation) != args.subject.strip():
        return False
    if args.correspondent is not None and args.correspondent not in store.participants(root, conversation):
        return False
    phrase = (args.phrase or "").casefold()
    return args.phrase is None or any(phrase in text.casefold() for _, text in store.messages(root, conversation))


def listing(args):
    return ["listing of " + args.participant] + [shown(args.root, n) for n in threads(args.root, args.participant)]


def searching(args):
    return [shown(args.root, n) for n in threads(args.root, args.participant) if found(args.root, n, args)]


def reading(args):
    lines = [shown(args.root, args.conversation)]
    for author, text in store.messages(args.root, args.conversation):
        lines += ["", author + ":", text]
    return lines


RUN = {"list": listing, "search": searching, "read": reading}


def parser():
    top = argparse.ArgumentParser(prog="threads", description=__doc__.splitlines()[0])
    top.add_argument("--root", default=".", help="the context's folder the conversations and mailboxes are kept in")
    sub = top.add_subparsers(dest="command", required=True)
    listed = sub.add_parser("list", help="list the threads a participant is in, by subject")
    listed.add_argument("--participant", required=True)
    searched = sub.add_parser("search", help="search the threads a participant is in by subject, correspondent or "
                                             "a phrase of their messages")
    searched.add_argument("--participant", required=True)
    searched.add_argument("--subject")
    searched.add_argument("--correspondent")
    searched.add_argument("--phrase")
    read = sub.add_parser("read", help="show a thread whole")
    read.add_argument("--participant", required=True)
    read.add_argument("--conversation", required=True)
    return top


def main(argv=None):
    args = parser().parse_args(argv)
    try:
        for line in RUN[args.command](args):
            print(line)
    except (store.Unknown, ValueError) as error:
        print("threads %s: %s" % (args.command, error), file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
