"""handoff: what a run started on a conversation reads of it first, within the conversation's budget of tokens. A
handoff holds the conversation's first message, every key outcome of the conversation, the partial work of every
interrupted turn and the latest turns, taken newest first while the budget holds them; every other message it
references by its number, read on demand (runs.read). A turn is a message of the conversation and the work done to
answer it: `interrupted` when its run was lost before an answer followed it, its partial work then what the lost run's
checkpoints on the branch kept of it, else `ended`. A text is counted as a token for every four characters begun.

When the first message, the key outcomes and the partial work alone would overflow the budget, each is clipped to an
equal share of it, the whole message still read on demand. The budget of a conversation is 16000 tokens unless set,
between 1000 and 64000; it is kept in `budgets.txt` beside the conversations, a line `<conversation> <tokens>`, and its
key outcomes in `outcomes.txt`, a line `<conversation> <text>` each, never in the conversation's own folder."""
from dataclasses import dataclass, field
from pathlib import Path

import checkpoints
import conversation_store as store

BUDGET, LEAST, MOST = 16000, 1000, 64000
BUDGETS, OUTCOMES = "budgets.txt", "outcomes.txt"


@dataclass
class Turn:
    number: int
    author: str
    text: str
    status: str = "ended"


@dataclass
class Handoff:
    """A handoff of `conversation`: its first message, its latest turns (oldest first), the partial work of its
    interrupted turn, its key outcomes and the numbers of the messages it references."""
    conversation: str
    budget: int
    first: Turn = None
    turns: list = field(default_factory=list)
    partial: list = field(default_factory=list)
    outcomes: list = field(default_factory=list)
    references: list = field(default_factory=list)

    def texts(self):
        return ([self.first.text] if self.first else []) + [t.text for t in self.turns] + self.partial + self.outcomes

    def tokens(self):
        return sum(tokens(text) for text in self.texts())


def tokens(text):
    return (len(text or "") + 3) // 4


def _clip(text, most):
    return text if tokens(text) <= most else text[:max(most, 0) * 4]


def _lines(root, name):
    path = Path(root) / store.FOLDER / name
    lines = path.read_text().splitlines() if path.is_file() else []
    return [tuple(line.split(" ", 1)) for line in lines if " " in line]


def _write(root, name, lines):
    (Path(root) / store.FOLDER / name).write_text("".join("%s %s\n" % line for line in lines))


def budget(root, conversation):
    """The number of tokens a handoff of the conversation may hold."""
    store.subject(root, conversation)
    return next((int(n) for c, n in _lines(root, BUDGETS) if c == str(conversation)), BUDGET)


def set_budget(root, conversation, number):
    """Set the conversation's budget to `number` tokens, between 1000 and 64000."""
    store.subject(root, conversation)
    if not LEAST <= int(number) <= MOST:
        raise ValueError("a budget is between %d and %d tokens, not %s" % (LEAST, MOST, number))
    kept = [(c, n) for c, n in _lines(root, BUDGETS) if c != str(conversation)] + [(str(conversation), int(number))]
    _write(root, BUDGETS, kept)


def outcomes(root, conversation):
    """Every key outcome of the conversation, in the order kept."""
    store.subject(root, conversation)
    return [text for c, text in _lines(root, OUTCOMES) if c == str(conversation)]


def add_outcome(root, conversation, text):
    """Keep `text` as a key outcome of the conversation, an outcome the rest of its work stands on."""
    store.subject(root, conversation)
    _write(root, OUTCOMES, _lines(root, OUTCOMES) + [(str(conversation), " ".join(str(text).split()))])


def _answered(run, number):
    """Whether the run's log holds its answer to the message numbered `number` or a later one: it was not lost on it."""
    import runs     # runs starts a run with a handoff, so it is read here, once both are loaded
    return Path(run).is_dir() and any("response" in r and r.get("message", 0) >= number for r in runs.responses(run))


def _turns(root, conversation, lost, repository):
    """Every turn of the conversation, and the partial work of each interrupted one, in the order of the turns: the
    last message, when a lost run was on it and no answer of the agent's follows it; and an earlier person's message no
    answer of the agent's follows, on which a run marked partial work in a checkpoint and was lost before answering."""
    kept = [Turn(n, author, text) for n, (author, text) in enumerate(store.messages(root, conversation), start=1)]
    branch = store.branch(root, conversation)
    repository = Path(lost).parent.parent if repository is None and lost is not None else repository
    marked = [c for c in checkpoints.on(repository, branch) if c.work] if repository is not None and branch else []
    marked = [c for c in marked if not _answered(c.run, c.message)]
    partial = []
    for turn in kept:
        if turn.author == "agent" or (turn.number < len(kept) and kept[turn.number].author == "agent"):
            continue
        last = turn.number == len(kept)
        works = [c.work for c in marked if c.message == turn.number and (not last or c.run == str(lost))]
        if (last and lost is not None) or works:
            turn.status = "interrupted"
            partial += works
    return kept, partial


def of(root, conversation, lost=None, repository=None):
    """The handoff of the conversation, `lost` the folder of the lost run whose turn was interrupted, if any, and
    `repository` the one its runs run in (the lost run's by default), whose checkpoints hold each partial work."""
    turns, partial = _turns(root, conversation, lost, repository)
    found = Handoff(str(conversation), budget(root, conversation), outcomes=outcomes(root, conversation),
                    partial=partial)
    if not turns:
        return found
    found.first = Turn(turns[0].number, turns[0].author, turns[0].text, turns[0].status)
    musts = found.texts()
    if sum(tokens(text) for text in musts) > found.budget:
        share = found.budget // len(musts)
        found.first.text = _clip(found.first.text, share)
        found.partial = [_clip(text, share) for text in found.partial]
        found.outcomes = [_clip(text, share) for text in found.outcomes]
    left = found.budget - found.tokens()
    for turn in reversed(turns[1:]):
        if tokens(turn.text) > left:
            if not found.turns and left > 0:
                found.turns.insert(0, Turn(turn.number, turn.author, _clip(turn.text, left), turn.status))
            break
        found.turns.insert(0, turn)
        left -= tokens(turn.text)
    held = {t.number for t in [found.first] + found.turns if t.text == turns[t.number - 1].text}
    found.references = [t.number for t in turns if t.number not in held]
    return found
