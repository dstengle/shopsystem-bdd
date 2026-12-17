"""The questions port of a slice run (product r162, r163, i1695; decisions 0219, 0220): the behaviour of the entry use
case of an involved slice put to the person as a question in a conversation, the run waiting for their answer, which
is kept as a design-decision. Its first adapter keeps each question as messaging keeps a thread (messaging decision
0001), a folder in the shop's file mailboxes (transactions_mailbox's `mailboxes`) under `QUESTIONS`,
`<mailboxes>/questions/<slice>-<n>/<m>-<type>.json`: the question `0001-question.json`, which messaging's questions
service shows the person in a conversation, and their answer a later `answer` message, its text `answer`. A slice that
already has a question not yet answered is not asked again: the run waits for that one's answer. The answer read, the
run keeps it as a judgement design-decision (decision_write, committed) and returns its path. A wait between two reads
is product_run's (`poll`), the caller's `wait` else `time.sleep`."""
import json
import time
from pathlib import Path

import decision_write
import transactions_mailbox

QUESTIONS = "questions"
ASKS = ("How should the use case %s behave for the actor of the job %s? It is the entry use case of the slice %s, "
        "which the bounded context %s holds: say what it does, and the run of the slice goes on with your answer.")


def threads(root, ident):
    """{n: the thread's folder} of each question asked about the slice `ident`."""
    folder = transactions_mailbox.mailboxes(root) / QUESTIONS
    found = folder.glob("%s-*/0001-question.json" % ident) if folder.is_dir() else ()
    return {int(p.parent.name.rpartition("-")[2]): p.parent for p in found
            if p.parent.name.rpartition("-")[2].isdigit()}


def _messages(thread):
    return [json.loads(p.read_text(encoding="utf-8")) for p in sorted(Path(thread).glob("*.json"))]


def answer(thread):
    """The person's answer in the question's thread, else None."""
    return next((m.get("answer") for m in _messages(thread) if m.get("type") == "answer" and m.get("answer")), None)


def asked(root, ident, entry):
    """The thread of the question about the slice `ident`: one not yet answered, else a new one, its question sent."""
    held = threads(root, ident)
    waiting = [held[n] for n in sorted(held) if answer(held[n]) is None]
    if waiting:
        return waiting[-1]
    thread = transactions_mailbox.mailboxes(root) / QUESTIONS / ("%s-%d" % (ident, 1 + max(held or [0])))
    thread.mkdir(parents=True, exist_ok=True)
    question = {"type": "question", "slice": ident, "job": entry.get("job"), "use_case": entry.get("use_case"),
                "context": entry.get("context"),
                "asks": ASKS % (entry.get("use_case"), entry.get("job"), ident, entry.get("context"))}
    with (thread / "0001-question.json").open("x", encoding="utf-8") as out:
        out.write(json.dumps(question, indent=2, sort_keys=True) + "\n")
    return thread


def ask_about_slice(root, ident, entry, wait=None):
    """The design-decision that keeps the person's answer about the behaviour of the entry use case of the slice
    `ident`, whose product entry is `entry`: asked, then read again after each wait until answered."""
    import product_run      # its wait between two reads; it imports this module
    thread = asked(root, ident, entry)
    while (said := answer(thread)) is None:
        (wait or time.sleep)(product_run.poll())
    said = said.strip()
    if said.startswith("@"):        # the answer's own text, never the file `work decision` reads for @<file>
        said = "The person answered: %s" % said
    title = "The use case %s behaves as the person says, for the slice %s" % (entry.get("use_case"), ident)
    return decision_write.write(root, title, summary="The behaviour of %s, the entry use case of the slice %s, as the "
                                "person answered it in a conversation." % (entry.get("use_case"), ident),
                                tier="judgement", wording=said, slug="%s-%s" % (decision_write.slug_of(title),
                                                                               thread.name.rpartition("-")[2]))
