"""The routing decisions of batches.run's lines of an open question on a task (i1815, batches r536, r538, r540, r542, r544,
r548-r551; i1834, r563-r565), registered with batch_route_build's `decides`. A build or a repair refused with an open question has it
settled by a settler while its task has no answer (r548, r549), and its item parked with the question once the task
has one, so that no task goes round without end (r550, r551). A question settled is kept on the item with its answer
(r544), then the task is repaired with the answer (r536); one not settled parks the item with the question, naming the
prior change (r538), the `answer for the person to give` reason (r540) or the `uncommitted change in a dependent
workspace` reason (r563) the settler refused with, or, of a settler that failed (r542), ended with no outcome (r564) or
refused with no reason (r565), the two last said by the graph's run in its place (langgraph_reply's `given_reason`),
with the question alone. A task the settler's amendment reopened is finished again once the amended item's own task is
(r560, batch_waiting).

A task has an answer where its item's notes hold the line this module writes there (`NOTE`), which names the batch and
the task: an item that is parked and built again in a later batch has a task with no answer yet. The question a node
run of settlers.settle was about is the one its request holds, given to the route as `--open-question` (`Run.asked`)."""
import json

import backlog_items
import backlog_note
import batch_driver
import batch_git
import batch_waiting
import langgraph_reply
from batch_route_build import decides, question, repair, request

ASKED = "open question"
CHANGE, PERSON = "prior change", "answer for the person to give"     # the reasons a settler refuses with
LOOSE = "uncommitted change in a dependent workspace"     # one too, as `work batch amend` was refused with it
ENDLESS, UNREASONED = langgraph_reply.ENDLESS, langgraph_reply.UNREASONED     # those the run gives in its place
SETTLED = "settled on %s %s: "
NOTE = SETTLED + 'asked "%s"; answered "%s"'


def line(text):
    """`text` as the one line an item's note and its question are."""
    return " ".join(str(text).split())


def answered(run):
    """Whether the task of the node run has an answer: its item's notes hold one settled on it in this batch."""
    notes = backlog_items.find(run.root, run.task.item).sections.get("Notes") or ""
    return any(x.startswith(SETTLED % (run.batch.name, run.task.task)) for x in notes.splitlines())


def said(run, name):
    """The thing `name` the settler's reply gives, else the report it wrote, in one line."""
    found = next((n.split(":", 1)[1] for n in run.names if n.startswith("%s:" % name)), None)
    if found is None:
        try:
            found = json.loads(run.text).get("report")
        except (ValueError, AttributeError):
            found = run.text
    return line(found or "none given")


def _settle(run):
    if answered(run):
        return None
    return [request("settlers.settle", batch=run.batch.name, task=run.task.task, item=run.task.item,
                    branch=run.task.branch, open_question=question(run),
                    batch_brief=str(batch_driver.path(run.root, run.batch.name)))]


def _park(run, asked, why=None):
    asked = line(asked)
    return [request("batches.park", batch=run.batch.name, item=run.task.item,
                    question="%s (%s)" % (asked, why) if why else asked)]


@decides("implementers.build", "refused", "batches#r548", "settlers.settle", reason=ASKED, precondition=True)
def settle_unbuilt(run):
    """r548: the open question a task's build is refused with is settled, the task having no answer yet."""
    return _settle(run)


@decides("implementers.repair", "refused", "batches#r549", "settlers.settle", reason=ASKED, precondition=True)
def settle_unrepaired(run):
    """r549: the open question a task's repair is refused with is settled, the task having no answer yet."""
    return _settle(run)


@decides("implementers.build", "refused", "batches#r550", "batches.park", reason=ASKED, precondition=True)
def park_unbuilt(run):
    """r550: the item of a task that has an answer and whose build is refused with an open question is parked with it."""
    return _park(run, question(run)) if answered(run) else None


@decides("implementers.repair", "refused", "batches#r551", "batches.park", reason=ASKED, precondition=True)
def park_unrepaired(run):
    """r551: the item of a task that has an answer and whose repair is refused with an open question is parked with
    it."""
    return _park(run, question(run)) if answered(run) else None


@decides("settlers.settle", "done", "batches#r544", None)
def keep_settled(run):
    """r544: the open question settled is kept on the item with its answer, the task's from then on, in one commit of
    the item; no next request of its own. Registered before r536, so that it is kept before the task is repaired."""
    with batch_git.locked(run.root):
        if answered(run):
            return
        item = backlog_items.find(run.root, run.task.item)
        backlog_note.with_note(item, NOTE % (run.batch.name, run.task.task, line(run.asked), said(run, "answer")))
        backlog_items.commit(run.root, item, "work batch route: %s %s, the open question of %s settled" % (
            run.batch.name, run.task.task, backlog_items.label(item)))


@decides("settlers.settle", "done", "batches#r536", "implementers.repair")
def repair_settled(run):
    """r536: the task whose open question is settled is repaired in its own workspace with the answer, given the
    question too, as its next agent is a fresh one."""
    return [repair(run, run.task, file=[], branch=run.task.branch, kept_change=run.kept_change(run.task.branch),
                   answer=said(run, "answer"), open_question=run.asked)]


@decides("batches.finish", "done", "batches#r560", "batches.finish", precondition=True)
def finish_reopened(run):
    """r560: each task an amendment reopened, which waits for the item whose task is finished, is finished again."""
    return [request("batches.finish", batch=run.batch.name, task=t.task, item=t.item)
            for t in batch_waiting.ready(run.root, run.batch, run.task.item)] or None


@decides("settlers.settle", "refused", "batches#r538", "batches.park", reason=CHANGE)
def park_waiting(run):
    """r538: an item whose task's question needs a change outside it first is parked with the question, naming that
    change."""
    return _park(run, run.asked, "%s: %s" % (CHANGE, said(run, CHANGE)))


@decides("settlers.settle", "refused", "batches#r540", "batches.park", reason=PERSON)
def park_for_the_person(run):
    """r540: an item whose task's question is the person's to answer is parked with the question, naming that reason."""
    return _park(run, run.asked, PERSON)


@decides("settlers.settle", "refused", "batches#r563", "batches.park", reason=LOOSE)
def park_unamended(run):
    """r563: an item whose amendment is refused, as the workspace of an item depending on it holds an uncommitted
    change, is parked with the question, naming that reason."""
    return _park(run, run.asked, LOOSE)


@decides("settlers.settle", "refused", "batches#r564", "batches.park", reason=ENDLESS)
def park_unended(run):
    """r564: an item whose task's question goes to a settler that ends with no outcome is parked with the question."""
    return _park(run, run.asked)


@decides("settlers.settle", "refused", "batches#r565", "batches.park", reason=UNREASONED)
def park_unreasoned(run):
    """r565: an item whose task's question the settler refuses with no reason is parked with the question."""
    return _park(run, run.asked)


@decides("settlers.settle", "failed", "batches#r542", "batches.park")
def park_unsettled(run):
    """r542: an item whose task's question the settler failed to settle is parked with the question."""
    return _park(run, run.asked)
