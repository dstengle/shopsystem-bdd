"""The questions kept on disk: a question the work of a run asks in a conversation is a file `questions/<n>.json` of
the context's folder, numbered in the order asked, holding the conversation it is asked in, its text, its status
(`waiting`, `answered` or `withdrawn`) and every answer to it, each with the participant who gave it, the date it was
given (UTC, ISO 8601) and its text. The run whose node asked it holds it: `questions.txt` in the run's folder names
each question the run holds, one a line. A conversation needs input (`needs-input`) while it holds a question that is
`waiting`, and otherwise takes turns (`taking-turns`): its state is read from its questions, never kept apart."""
import json
from datetime import datetime, timezone
from pathlib import Path

import conversation_store as store

FOLDER = "questions"
HELD = "questions.txt"
STATUSES = ("waiting", "answered", "withdrawn")


class Unknown(Exception):
    """No question is kept with the id given."""


def _home(root):
    return Path(root) / FOLDER


def _file(root, question):
    path = _home(root) / ("%s.json" % question)
    if not str(question).isdigit() or not path.is_file():
        raise Unknown("no question %s is kept in %s" % (question, _home(root)))
    return path


def _read(root, question):
    return json.loads(_file(root, question).read_text())


def _write(root, question, kept):
    (_home(root) / ("%s.json" % question)).write_text(json.dumps(kept, indent=1) + "\n")


def ids(root):
    home = _home(root)
    return sorted(int(p.stem) for p in home.glob("*.json") if p.stem.isdigit()) if home.is_dir() else []


def ask(root, conversation, text, run=None):
    """Keep the question `text`, `waiting`, in the conversation, and in the run `run` (a run's folder) when given;
    its id."""
    store.subject(root, conversation)
    _home(root).mkdir(parents=True, exist_ok=True)
    while True:
        question = str((ids(root) or [0])[-1] + 1)
        try:
            with (_home(root) / ("%s.json" % question)).open("x") as made:
                made.write(json.dumps({"conversation": str(conversation), "text": " ".join(text.split()),
                                       "status": "waiting", "answers": []}, indent=1) + "\n")
            break
        except FileExistsError:
            continue
    if run is not None:
        with (Path(run) / HELD).open("a") as held_:
            held_.write(question + "\n")
    return question


def text(root, question):
    return _read(root, question)["text"]


def conversation(root, question):
    return _read(root, question)["conversation"]


def status(root, question):
    return _read(root, question)["status"]


def set_status(root, question, value):
    if value not in STATUSES:
        raise ValueError("a question's status is waiting, answered or withdrawn, not %r" % value)
    kept = _read(root, question)
    kept["status"] = value
    _write(root, question, kept)


def answers(root, question):
    """Every answer to the question, each a dict of its participant, date and text, in the order given."""
    return list(_read(root, question)["answers"])


def keep_answer(root, question, participant, said, date=None):
    """Keep the answer `said` to the question by `participant`, given at `date` (now by default); the answer."""
    kept = _read(root, question)
    date = date or datetime.now(timezone.utc).isoformat(timespec="seconds")
    answer = {"participant": str(participant), "date": date, "text": said}
    kept["answers"].append(answer)
    _write(root, question, kept)
    return answer


def held(run):
    """The id of every question the run holds, in the order asked."""
    path = Path(run) / HELD
    return [line.strip() for line in path.read_text().splitlines() if line.strip()] if path.is_file() else []


def of_conversation(root, conversation_):
    """The id of every question asked in the conversation, oldest first."""
    return [str(n) for n in ids(root) if _read(root, n)["conversation"] == str(conversation_)]


def waiting(root, conversation_):
    """The id of every question of the conversation that waits on its answer."""
    return [q for q in of_conversation(root, conversation_) if status(root, q) == "waiting"]


def state(root, conversation_):
    """`needs-input` while the conversation holds a question that is `waiting`, else `taking-turns`."""
    return "needs-input" if waiting(root, conversation_) else "taking-turns"


def answer(root, conversation_, participant, said):
    """What `participant` wrote in the conversation answers every question of it that waits: the answer is kept to
    each, with the participant and its date, and each is `answered`. The (question, answer) of each."""
    given = []
    for question in waiting(root, conversation_):
        given.append((question, keep_answer(root, question, participant, said)))
        set_status(root, question, "answered")
    return given


def withdraw(root, question):
    """The asker takes the question back: a question that waits is `withdrawn`; its status."""
    if status(root, question) == "waiting":
        set_status(root, question, "withdrawn")
    return status(root, question)


def shown(root, conversation_):
    """The line a mail client shows under a conversation's subject: its state and each question that waits, or ''
    when no question was asked in it."""
    if not of_conversation(root, conversation_):
        return ""
    waits = ["Question %s: %s" % (q, text(root, q)) for q in waiting(root, conversation_)]
    return "\n".join([state(root, conversation_)] + waits)
