#!/usr/bin/env python3
"""answering: the process that writes the agent's answer to a conversation, apart from the mail client, so an answer
still on its way when the person quits the mail client is kept when it lands. It gives the agent (agent.py) the whole
conversation, or, for a conversation with the shop, starts a run on it (runs) whose shop agent answers it; its answer is kept after the last message, the conversation marked `unread` until a mail client shows
it, and its progress set `idle`. When the agent program fails, the conversation's progress is set `idle` and the
reason, naming the agent program, kept with it (conversation_store)."""
import argparse
import subprocess
import sys
from pathlib import Path

import agent
import conversation_store as store
import mailboxes
import runs


def answer(root, conversation):
    """Ask for the answer to the conversation and keep it, or keep why the agent program failed: for a conversation
    with the shop whose repository is kept, a run started on it answers through the shop agent (runs)."""
    try:
        if runs.SHOP in store.participants(root, conversation) and mailboxes.repository(root, runs.SHOP):
            started = runs.start(root, conversation)
            if started.answered is None:
                runs.answer(started.run)
            runs.finish(started.run)
        else:
            store.add(root, conversation, "agent", agent.answer(store.transcript(root, conversation)))
    except (agent.AgentError, runs.Refused) as error:
        store.fail(root, conversation, str(error))
        return 1
    store.set_status(root, conversation, "unread")
    store.set_progress(root, conversation, "idle")
    return 0


def started(root, conversation):
    """Start the answer to the conversation in a process of its own, which outlives the one that starts it."""
    line = [sys.executable, str(Path(__file__).resolve()), "--root", str(root), "--conversation", str(conversation)]
    return subprocess.Popen(line, stdin=subprocess.DEVNULL, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL,
                            start_new_session=True)


def main(argv=None):
    top = argparse.ArgumentParser(prog="answering", description=__doc__.splitlines()[0])
    top.add_argument("--root", default=".", help="the context's folder the conversations are kept in")
    top.add_argument("--conversation", required=True, help="the conversation to answer")
    args = top.parse_args(argv)
    return answer(args.root, args.conversation)


if __name__ == "__main__":
    sys.exit(main())
