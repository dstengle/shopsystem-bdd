#!/usr/bin/env python3
"""questions: the CLI adapter of the questions service (spec/adapters/cli.toml). Each command requests one operation:
`questions ask --conversation C --question Q` keeps the question Q, `waiting`, in the conversation C, which then
needs input, and prints its id and text; `questions withdraw --question N` withdraws the question N while it waits,
and prints its id and status. A question is asked by a node of a run: the run's folder is named by the environment's
MESSAGING_RUN, set by the run's host, and the run holds the question. The questions are kept under the context's
folder (`--root`, the current folder by default) as question_store says. A refusal exits 1 and names what is missing
on stderr."""
import argparse
import os
import sys

import conversation_store
import question_store as store

RUN = "MESSAGING_RUN"


def refuse(command, reason):
    print("questions %s: %s" % (command, reason), file=sys.stderr)
    return 1


def asking(args):
    if not (args.question or "").strip():
        return refuse("ask", "a question needs its text: give --question")
    question = store.ask(args.root, args.conversation, args.question, run=os.environ.get(RUN) or None)
    print("%s %s" % (question, store.text(args.root, question)))
    return 0


def withdrawing(args):
    print("%s %s" % (args.question, store.withdraw(args.root, args.question)))
    return 0


def parser():
    top = argparse.ArgumentParser(prog="questions", description=__doc__.splitlines()[0])
    top.add_argument("--root", default=".", help="the context's folder the questions are kept in")
    sub = top.add_subparsers(dest="command", required=True)
    asked = sub.add_parser("ask", help="ask a question in a conversation and keep it waiting on its answer")
    asked.add_argument("--conversation", required=True)
    asked.add_argument("--question", required=True)
    sub.add_parser("withdraw", help="withdraw a question that waits").add_argument("--question", required=True)
    return top


def main(argv=None):
    args = parser().parse_args(argv)
    try:
        return {"ask": asking, "withdraw": withdrawing}[args.command](args)
    except (conversation_store.Unknown, store.Unknown) as error:
        return refuse(args.command, str(error))


if __name__ == "__main__":
    sys.exit(main())
