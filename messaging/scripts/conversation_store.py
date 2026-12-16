"""The conversations kept on disk: a folder a conversation under `conversations/` in the context's folder, named by
the conversation's id, holding `subject.txt` and a file a message, `<nnn>-<author>.txt`, numbered in the order
written, so a conversation reads as plain text without the program. The author is `person` or `agent`."""
from pathlib import Path

FOLDER = "conversations"
SUBJECT = "subject.txt"


class Unknown(Exception):
    """No conversation is kept with the id given."""


def _home(root):
    return Path(root) / FOLDER


def _folder(root, conversation):
    folder = _home(root) / str(conversation)
    if not str(conversation).isdigit() or not (folder / SUBJECT).is_file():
        raise Unknown("no conversation %s is kept in %s" % (conversation, _home(root)))
    return folder


def _ids(root):
    home = _home(root)
    if not home.is_dir():
        return []
    return sorted(int(p.name) for p in home.iterdir() if p.name.isdigit() and (p / SUBJECT).is_file())


def start(root, subject):
    """Keep a new conversation with `subject`; its (id, subject)."""
    ids = _ids(root)
    conversation = str(ids[-1] + 1 if ids else 1)
    folder = _home(root) / conversation
    folder.mkdir(parents=True)
    (folder / SUBJECT).write_text(subject.strip() + "\n")
    return conversation, subject.strip()


def subject(root, conversation):
    return (_folder(root, conversation) / SUBJECT).read_text().strip()


def messages(root, conversation):
    """The (author, text) of every message of the conversation, in the order written."""
    files = [p for p in _folder(root, conversation).iterdir() if p.suffix == ".txt" and p.stem.split("-")[0].isdigit()]
    files.sort(key=lambda p: int(p.stem.split("-")[0]))
    return [(p.stem.split("-", 1)[1], p.read_text().rstrip("\n")) for p in files]


def add(root, conversation, author, text):
    """Keep `text` by `author` as the conversation's next message."""
    folder = _folder(root, conversation)
    count = len(messages(root, conversation))
    (folder / ("%03d-%s.txt" % (count + 1, author))).write_text(text.rstrip("\n") + "\n")


def listed(root):
    """The (id, subject) of every conversation kept, oldest first."""
    return [(str(n), subject(root, n)) for n in _ids(root)]


def transcript(root, conversation):
    """The whole conversation as text: its subject, then each message under its author."""
    parts = ["Subject: " + subject(root, conversation)]
    parts += ["%s:\n%s" % (author, text) for author, text in messages(root, conversation)]
    return "\n\n".join(parts) + "\n"
