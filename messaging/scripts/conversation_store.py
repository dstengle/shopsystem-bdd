"""The conversations kept on disk: a folder a conversation under `conversations/` in the context's folder, named by
the conversation's id, holding `subject.txt` and a file a message, `<nnn>-<author>.txt`, numbered in the order
written, so a conversation reads as plain text without the program. The author is `person` or `agent`, or in a
transaction's conversation the type of the transaction message (transaction_store). The ids of the
conversations `unread` are kept one a line in `unread.txt` beside them; every other conversation is `read`. Those
an answer is on its way to (their progress `answering`) are kept likewise in `answering.txt`, every other one `idle`,
and the reason the agent program failed on a conversation's last message, a line `<id> <reason>`, in `failed.txt`. The folders the person
files conversations in are kept one a line, in the order made, in `folders.txt`, and the folder each conversation is
in, a line `<id> <folder>`, in `filed.txt`; a conversation with no line there is in no folder, in the inbox. The
participants a conversation is with, a line `<id> <participant> ...`, are kept in `with.txt`, and the git branch its
work is done on, a line `<id> <branch>`, in `branches.txt`."""
from pathlib import Path

FOLDER = "conversations"
SUBJECT = "subject.txt"
UNREAD = "unread.txt"
ANSWERING = "answering.txt"
FAILED = "failed.txt"
FOLDERS = "folders.txt"
FILED = "filed.txt"
WITH = "with.txt"
BRANCHES = "branches.txt"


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


def last(root, conversation):
    """The (author, text) of the message written last in the conversation, or None when it holds none."""
    kept = messages(root, conversation)
    return kept[-1] if kept else None


def _unread(root):
    path = _home(root) / UNREAD
    return path.read_text().split() if path.is_file() else []


def status(root, conversation):
    """`unread` when an answer was kept in the conversation since the person last opened it, else `read`."""
    _folder(root, conversation)
    return "unread" if str(conversation) in _unread(root) else "read"


def set_status(root, conversation, value):
    """Set the conversation's status to `read` or `unread`."""
    if value not in ("read", "unread"):
        raise ValueError("a conversation's status is read or unread, not %r" % value)
    _folder(root, conversation)
    unread = [n for n in _unread(root) if n != str(conversation)] + ([str(conversation)] if value == "unread" else [])
    (_home(root) / UNREAD).write_text("".join(n + "\n" for n in unread))


def _lines(root, name):
    """The (id, text) of each line of the file `name` beside the conversations."""
    path = _home(root) / name
    kept = path.read_text().splitlines() if path.is_file() else []
    return [tuple((line.split(" ", 1) + [""])[:2]) for line in kept if line.strip()]


def _keep_line(root, name, conversation, text):
    """Keep `text` as the conversation's line of the file `name`, or none when `text` is None."""
    kept = [(n, t) for n, t in _lines(root, name) if n != str(conversation)]
    kept += [(str(conversation), text)] if text is not None else []
    _home(root).mkdir(parents=True, exist_ok=True)
    (_home(root) / name).write_text("".join("%s %s\n" % line for line in kept))


def progress(root, conversation):
    """`answering` while an agent writes the answer to the conversation's last message, else `idle`."""
    _folder(root, conversation)
    return "answering" if any(n == str(conversation) for n, _ in _lines(root, ANSWERING)) else "idle"


def set_progress(root, conversation, value):
    """Set the conversation's progress to `answering` (an answer is on its way, any failure before it forgotten) or
    `idle`."""
    if value not in ("answering", "idle"):
        raise ValueError("a conversation's progress is answering or idle, not %r" % value)
    _folder(root, conversation)
    _keep_line(root, ANSWERING, conversation, "" if value == "answering" else None)
    if value == "answering":
        _keep_line(root, FAILED, conversation, None)


def fail(root, conversation, reason):
    """The agent program failed on the conversation's last message: no answer is on its way, and `reason` names it."""
    _keep_line(root, FAILED, conversation, " ".join(reason.split()))
    set_progress(root, conversation, "idle")


def failure(root, conversation):
    """The reason the agent program failed on the conversation's last message, or None."""
    return next((text for n, text in _lines(root, FAILED) if n == str(conversation)), None)


class NoFolder(ValueError):
    """A conversation is filed with no folder's name."""


def folders(root):
    """The name of every folder made, in the order made, kept one a line in `folders.txt`."""
    path = _home(root) / FOLDERS
    return [line.strip() for line in path.read_text().splitlines() if line.strip()] if path.is_file() else []


def make(root, name):
    """Make the folder `name`, unless it is made already."""
    name = " ".join(str(name or "").split())
    if not name:
        raise NoFolder("a folder needs a name")
    if name not in folders(root):
        _home(root).mkdir(parents=True, exist_ok=True)
        (_home(root) / FOLDERS).write_text("".join(n + "\n" for n in folders(root) + [name]))
    return name


def file(root, conversation, name):
    """Keep the conversation in the folder `name`, made by filing into it, and in no other folder; its folder."""
    _folder(root, conversation)
    if not " ".join(str(name or "").split()):
        raise NoFolder("filing a conversation needs a folder: name the folder to file it in")
    name = make(root, name)
    _keep_line(root, FILED, conversation, name)
    return name


def folder(root, conversation):
    """The folder the conversation is in, or None when it is in no folder (in the inbox)."""
    _folder(root, conversation)
    return next((name for n, name in _lines(root, FILED) if n == str(conversation)), None)


def in_folder(root, name):
    """The (id, subject) of every conversation in the folder `name`, or with None of every one in no folder, oldest
    first."""
    filed = dict(_lines(root, FILED))
    return [(n, s) for n, s in listed(root) if filed.get(n) == name]


def participants(root, conversation):
    """The name of every participant the conversation is with, in the order given."""
    _folder(root, conversation)
    return next((text.split() for n, text in _lines(root, WITH) if n == str(conversation)), [])


def set_participants(root, conversation, names):
    """Keep the conversation with the participants `names`, each a name with no space."""
    _folder(root, conversation)
    _keep_line(root, WITH, conversation, " ".join(str(name) for name in names) or None)


def branch(root, conversation):
    """The git branch the conversation's work is done on, or None."""
    _folder(root, conversation)
    return next((text for n, text in _lines(root, BRANCHES) if n == str(conversation)), None)


def set_branch(root, conversation, name):
    _folder(root, conversation)
    _keep_line(root, BRANCHES, conversation, name)


def transcript(root, conversation):
    """The whole conversation as text: its subject, then each message under its author."""
    parts = ["Subject: " + subject(root, conversation)]
    parts += ["%s:\n%s" % (author, text) for author, text in messages(root, conversation)]
    return "\n\n".join(parts) + "\n"
