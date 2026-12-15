"""items' refined item (r153-r156, r165; i1631, decision 0213): `work refine` run on the item the step names, with a
note unless the step says it is without one, and `work send-back` with the world's question unless the step gives
none; the Thens of the question kept on the item sent back: under its `## Question`, the item an `idea` again, the
run's commit holding it."""
import re
import sys

F = sys.modules["shop_world_four"]
four, parts = F.four, F.parts
B, W = sys.modules["shop_backlog_world"], sys.modules["shop_work_queue_world"]

BOTH = ("backlog", "batches")
NOTE = "the person's context, written into the notes"


def _item(step):
    return re.search(r"\bthe item (i\d+)", step.text).group(1)


def _given(step, option):
    """Whether the When gives the option (`with a note`), as its options or its command's own words say."""
    given = [o for o, _ in (getattr(step, "options", None) or [])] + (step.term or "").split()
    return "`%s`" % option in given or "%s`" % option in given


@four("WhenRuns", "`work refine --note`", *BOTH)
@four("WhenRuns", "`work refine`", *BOTH)
def work_refine(step):
    note = ("--note", NOTE) if _given(step, "--note") else ()
    B.run_work(step, "refine", B.ident(_item(step)), *note)


@four("WhenRuns", "`work send-back --question`", *BOTH)
@four("WhenRuns", "`work send-back`", *BOTH)
def work_send_back(step):
    asked = _given(step, "--question")
    B.run_work(step, "send-back", B.ident(_item(step)), *(("--question", B.QUESTION) if asked else ()))
    if asked:
        step.context["sent_back"] = _item(step)


def _kept(step, item):
    done = step.context["result"]
    assert done.returncode == 0, (step.text, done.stdout, done.stderr)
    text = B.item_file(step, item).read_text()
    assert "\n## Question\n\n%s\n" % B.QUESTION in text, (step.text, text)
    assert W.field(B.item_file(step, item), "status") == "idea", step.text


@four("ThenDoes", "on", *BOTH)
def question_on(step):
    """`the question q1 is on the item i1`: the item the run sent back holds the question."""
    (k1, _), (k2, item) = parts(step)
    if (k1, k2) != ("question", "item") or "sent_back" not in step.context:
        return False
    _kept(step, item)


@four("ThenDoes", "write", *BOTH)
@four("ThenDoes", "keep", *BOTH)
def keeps_question(step):
    """The run kept the question: on the item it sent back, in its commit."""
    if parts(step)[1][0] != "question" or "sent_back" not in step.context:
        return False
    _kept(step, step.context["sent_back"])
    B.in_commits(step, B.item_rel(step.context, step.context["sent_back"]))
