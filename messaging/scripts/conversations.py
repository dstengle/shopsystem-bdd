#!/usr/bin/env python3
"""conversations: the CLI adapter of the conversations service (spec/adapters/cli.toml). Each command requests one
operation: `conversations start --subject S`, `conversations write --conversation C --message M`, `conversations
list`, `conversations open --conversation C`. The conversations are kept under the context's folder (`--root`, the
current folder by default) as conversation_store says; a message written is answered by the agent (agent.py), given
the whole conversation. A message written while the conversation holds a question that waits (question_store)
answers the question instead, kept with who wrote it and when, and no turn is taken: no answer, no run. The one who
writes is named by the environment's MESSAGING_PARTICIPANT, `person` by default. A refusal exits 1 and names what is
missing on stderr."""
import argparse
import os
import sys

import agent
import conversation_store as store
import question_store as questions

PARTICIPANT = "MESSAGING_PARTICIPANT"


def refuse(command, reason):
    print("conversations %s: %s" % (command, reason), file=sys.stderr)
    return 1


def shown(conversation, subject):
    return "%s %s" % (conversation, subject)


def start(args):
    if not (args.subject or "").strip():
        return refuse("start", "a conversation needs a subject: give --subject")
    print(shown(*store.start(args.root, args.subject)))
    return 0


def write(args):
    participant = os.environ.get(PARTICIPANT) or "person"
    if questions.waiting(args.root, args.conversation):
        store.add(args.root, args.conversation, participant, args.message)
        for question, answer in questions.answer(args.root, args.conversation, participant, args.message):
            print("Answer to question %s by %s at %s:\n%s" % (question, answer["participant"], answer["date"],
                                                            answer["text"]))
        return 0
    store.add(args.root, args.conversation, participant, args.message)
    answer = agent.answer(store.transcript(args.root, args.conversation))
    store.add(args.root, args.conversation, "agent", answer)
    print(answer)
    return 0


def listing(args):
    for conversation, subject in store.listed(args.root):
        print(shown(conversation, subject))
    return 0


def opening(args):
    print(shown(args.conversation, store.subject(args.root, args.conversation)))
    for author, text in store.messages(args.root, args.conversation):
        print("\n%s:\n%s" % (author, text))
    return 0


def parser():
    top = argparse.ArgumentParser(prog="conversations", description=__doc__.splitlines()[0])
    top.add_argument("--root", default=".", help="the context's folder the conversations are kept in")
    sub = top.add_subparsers(dest="command", required=True)
    sub.add_parser("start", help="start a conversation").add_argument("--subject")
    written = sub.add_parser("write", help="write a message in a conversation and keep the agent's answer")
    written.add_argument("--conversation", required=True)
    written.add_argument("--message", required=True)
    sub.add_parser("list", help="list the conversations by subject")
    sub.add_parser("open", help="show a conversation whole").add_argument("--conversation", required=True)
    return top


def main(argv=None):
    args = parser().parse_args(argv)
    run = {"start": start, "write": write, "list": listing, "open": opening}[args.command]
    try:
        return run(args)
    except store.Unknown as error:
        return refuse(args.command, str(error))
    except agent.AgentError as error:
        print("conversations %s: %s" % (args.command, error), file=sys.stderr)
        return 1


if __name__ == "__main__":
    sys.exit(main())
