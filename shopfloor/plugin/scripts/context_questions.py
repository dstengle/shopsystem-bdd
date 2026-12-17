"""The questions port of a context run (context-runs r48-r51, i1720; decision 0220): the technical design of a
transaction shown to the person in a conversation. Its first adapter keeps each message as messaging keeps a thread,
in the shop's file mailboxes under product_questions' `QUESTIONS`, as product_questions does for a slice.

`tell_about_transaction`: the design-decision told to the person without waiting, a `tell` message in the thread
`<transaction>-told`, one more each time the transaction is designed (`<n>-tell.json`). `ask_about_transaction`: a
design-decision that names an external dependency the bounded context does not hold (context_dependencies) put to
the person as a question, `<transaction>-<n>/0001-question.json`, one not yet answered asked no second time, the run
waiting for their `answer` message, read again after each wait (the caller's `wait`, else a sleep of context_run's
`POLL`). The answer is kept as a judgement design-decision (decision_write, committed) that answers the designer's,
naming the upstream use cases the designer's names so the run finds them from it; its path is returned."""
import json
import time

import context_ports
import decision_write
import product_questions
import transactions_mailbox

ASKS = ("The design of the use case %s that the transaction %s asks of the bounded context, kept as the "
        "design-decision %s, adds the external dependencies %s, which the bounded context does not hold yet. Each is "
        "reached through an adapter so it can be switched. Say whether it takes them, or how it is designed otherwise: "
        "the run of the transaction goes on with your answer.")
TELLS = ("The design of the use case %s that the transaction %s asks of the bounded context is kept as the "
         "design-decision %s. The run of the transaction goes on with it.")


def told(root, transaction, decision):
    """The thread of the transaction's design told to the person, a `tell` message added naming `decision`."""
    ident = transaction["id"]
    thread = transactions_mailbox.mailboxes(root) / product_questions.QUESTIONS / ("%s-told" % ident)
    thread.mkdir(parents=True, exist_ok=True)
    message = {"type": "tell", "transaction": ident, "use_case": transaction.get("use_case"),
               "design_decision": str(decision), "tells": TELLS % (transaction.get("use_case"), ident, decision)}
    with (thread / ("%04d-tell.json" % (1 + len(list(thread.glob("*.json")))))).open("x", encoding="utf-8") as out:
        out.write(json.dumps(message, indent=2, sort_keys=True) + "\n")
    return thread


def tell_about_transaction(root, transaction, decision):
    """The person told of the design-decision `decision` of the transaction, without waiting for an answer."""
    told(root, transaction, decision)


def asked(root, transaction, decision, unheld):
    """The thread of the question about the transaction's design: one not yet answered, else a new one, sent."""
    ident = transaction["id"]
    held = product_questions.threads(root, ident)
    waiting = [held[n] for n in sorted(held) if product_questions.answer(held[n]) is None]
    if waiting:
        return waiting[-1]
    thread = transactions_mailbox.mailboxes(root) / product_questions.QUESTIONS / ("%s-%d" % (ident, 1 + max(
        held or [0])))
    thread.mkdir(parents=True, exist_ok=True)
    question = {"type": "question", "transaction": ident, "use_case": transaction.get("use_case"),
                "design_decision": str(decision), "external_dependencies": list(unheld),
                "asks": ASKS % (transaction.get("use_case"), ident, decision, ", ".join(unheld))}
    with (thread / "0001-question.json").open("x", encoding="utf-8") as out:
        out.write(json.dumps(question, indent=2, sort_keys=True) + "\n")
    return thread


def ask_about_transaction(root, transaction, decision, unheld, wait=None):
    """The design-decision that keeps the person's answer about the design-decision `decision`, which names the
    external dependencies `unheld`: asked, then read again after each wait until answered."""
    import context_run  # its wait between two reads; it imports this module's port
    thread = asked(root, transaction, decision, unheld)
    while (said := product_questions.answer(thread)) is None:
        (wait or time.sleep)(context_run.POLL)
    said = said.strip()
    if said.startswith("@"):        # the answer's own text, never the file `work decision` reads for @<file>
        said = "The person answered: %s" % said
    ident, path = transaction["id"], context_ports.decision_file(root, decision)
    needs = sorted({"upstream use case `%s` of `%s`" % (n["use_case"], n["context"])
                    for n in (context_ports.find(root, transaction, decision) if path else [])})
    wording = "%s\n\nIt answers the design-decision %s, which names the external dependencies %s.%s" % (
        said, decision, ", ".join("external dependency `%s`" % n for n in unheld),
        " The design it answers needs %s." % ", ".join(needs) if needs else "")
    title = "The design of the transaction %s as the person answers it" % ident
    return decision_write.write(root, title, summary="The technical design of the transaction %s, whose design-decision "
                                "%s names an external dependency the bounded context does not hold, as the person "
                                "answered it in a conversation." % (ident, decision), tier="judgement",
                                wording=wording, slug="%s-%s" % (decision_write.slug_of(title),
                                                                 thread.name.rpartition("-")[2]))
