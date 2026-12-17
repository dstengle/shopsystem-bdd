"""The mailboxes of the participants, over the file adapter: a participant's mailbox is the folder
`mailboxes/<participant>/` in the context's folder. It holds `conversations.txt`, the id of each conversation the
mailbox holds, one a line, whose messages are kept as conversations are (conversation_store, a folder a conversation
and a file a message); `notices.txt`, a line `<conversation> <message number>` for each message the participant is
notified of, in the order written, which whatever watches the mailbox reads; and, for a participant whose agent works
in a repository of its own (the shop), `repository.txt`, that repository's folder."""
from pathlib import Path

import conversation_store as store

FOLDER = "mailboxes"
HELD = "conversations.txt"
NOTICES = "notices.txt"
REPOSITORY = "repository.txt"


def mailbox(root, participant):
    """The folder of the participant's mailbox."""
    name = str(participant)
    if not name or name != name.strip() or "/" in name or name in (".", ".."):
        raise ValueError("a participant's name is one word with no slash, not %r" % name)
    return Path(root) / FOLDER / name


def _lines(path):
    return [line.strip() for line in path.read_text().splitlines() if line.strip()] if path.is_file() else []


def held(root, participant):
    """The id of every conversation the participant's mailbox holds, in the order first held."""
    return _lines(mailbox(root, participant) / HELD)


def notices(root, participant):
    """The (conversation, message number) of every message the participant was notified of, in the order written."""
    return [(n, int(number)) for n, number in (line.split() for line in _lines(mailbox(root, participant) / NOTICES))]


def hold(root, participant, conversation):
    """Keep the conversation in the participant's mailbox, unless the mailbox holds it already."""
    box = mailbox(root, participant)
    box.mkdir(parents=True, exist_ok=True)
    if str(conversation) not in held(root, participant):
        with (box / HELD).open("a") as kept:
            kept.write("%s\n" % conversation)
    return box


def deliver(root, conversation):
    """The conversation's last message was written: keep the conversation in the mailbox of every participant it is
    with and notify each of the message. The participants notified."""
    number = len(store.messages(root, conversation))
    names = store.participants(root, conversation)
    for name in names:
        box = hold(root, name, conversation)
        with (box / NOTICES).open("a") as kept:
            kept.write("%s %d\n" % (conversation, number))
    return names


def register(root, participant, repository):
    """Keep `repository` as the folder the participant's agent works in."""
    box = mailbox(root, participant)
    box.mkdir(parents=True, exist_ok=True)
    (box / REPOSITORY).write_text(str(Path(repository).resolve()) + "\n")


def repository(root, participant):
    """The folder the participant's agent works in, or None when it has none."""
    kept = _lines(mailbox(root, participant) / REPOSITORY)
    return Path(kept[0]) if kept else None
