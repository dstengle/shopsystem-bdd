"""The routing decisions of batches.run's lines of an open question on a task (i1815, batches r536, r538, r540, r542, r544,
r548-r551) or on a review finding (i1820, r537, r539, r541, r543, r545, r557, r558), and of a settler that settles
none (i1834, r563-r565; i1842, r571-r573), registered with batch_route_build's `decides`. A build, a repair or a
correction refused with an open question has it settled by a settler while its task, a finding's the task of the item
it cites, has no answer (r548, r549, r557), and its item parked with the question once the task has one, so that no task goes round without end
(r550, r551, r558). A question settled is kept on the item with its answer (r544, r545), then the task is repaired
(r536) or the finding corrected (r537) with the answer; one not settled parks the item with the question, naming the
prior change (r538, r539), the `answer for the person to give` reason (r540, r541) or the `uncommitted change in a
dependent workspace` reason (r563, r571) the settler refused with, or, of a settler that failed (r542, r543), ended
with no outcome (r564, r572) or refused with no reason (r565, r573), the two last said by the graph's run in its place
(langgraph_reply's `given_reason`), with the question alone. A task the settler's amendment reopened is finished again once the
amended item's own task is (r560), or the amended item is parked (r569), and no other it waits for is still being built
(batch_waiting).

A task has an answer where its item's notes hold the line this module writes there (`NOTE`), which names the batch and
the task: an item that is parked and built again in a later batch has a task with no answer yet. The question a node
run of settlers.settle was about is the one its request holds, given to the route as `--open-question` (`Run.asked`),
and it was on a review finding where the request holds one (`--finding`, `Run.finding`)."""
import functools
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


def _notes(run):
    return (backlog_items.find(run.root, run.task.item).sections.get("Notes") or "").splitlines()


def answered(run):
    """Whether the task of the node run has an answer: its item's notes hold one settled on it in this batch."""
    return any(x.startswith(SETTLED % (run.batch.name, run.task.task)) for x in _notes(run))


def said(run, name):
    """The thing `name` the settler's reply gives, else the report it wrote, in one line."""
    found = next((n.split(":", 1)[1] for n in run.names if n.startswith("%s:" % name)), None)
    if found is None:
        try:
            found = json.loads(run.text).get("report")
        except (ValueError, AttributeError):
            found = run.text
    return line(found or "none given")


def on(finding):
    """The decision held only for a node run about a review finding, or, `finding` false, only for one that is not: the
    lines of both leave the one graph node settlers.settle."""
    def mark(fn):
        @functools.wraps(fn)
        def held(run):
            return fn(run) if bool(run.finding) == finding else None
        return held
    return mark


def _settle(run):
    if answered(run):
        return None
    about = {"review_finding": run.finding} if run.finding else {}
    return [request("settlers.settle", batch=run.batch.name, task=run.task.task, item=run.task.item,
                    branch=run.task.branch, open_question=question(run),
                    batch_brief=str(batch_driver.path(run.root, run.batch.name)), **about)]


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


@decides("implementers.correct", "refused", "batches#r557", "settlers.settle", reason=ASKED, precondition=True)
def settle_uncorrected(run):
    """r557: the open question a finding's correction is refused with is settled, the task of the item the finding
    cites having no answer yet."""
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


@decides("implementers.correct", "refused", "batches#r558", "batches.park", reason=ASKED, precondition=True)
def park_uncorrected(run):
    """r558: the item a finding cites, whose task has an answer and whose finding's correction is refused with an open
    question, is parked with it."""
    return _park(run, question(run)) if answered(run) else None


def _keep(run):
    """The question settled and its answer kept on the item as the task's, in one commit of the item, once: two findings
    of one item may each have a question settled, and each is kept."""
    kept = NOTE % (run.batch.name, run.task.task, line(run.asked), said(run, "answer"))
    with batch_git.locked(run.root):
        if kept in _notes(run):
            return
        item = backlog_items.find(run.root, run.task.item)
        backlog_note.with_note(item, kept)
        backlog_items.commit(run.root, item, "work batch route: %s %s, the open question of %s settled" % (
            run.batch.name, run.task.task, backlog_items.label(item)))


@decides("settlers.settle", "done", "batches#r544", None)
@on(finding=False)
def keep_settled(run):
    """r544: the open question settled is kept on the item with its answer, the task's from then on, in one commit of
    the item; no next request of its own. Registered before r536, so that it is kept before the task is repaired."""
    _keep(run)


@decides("settlers.settle", "done", "batches#r545", None, precondition=True)
@on(finding=True)
def keep_settled_finding(run):
    """r545: one settled on a review finding is kept likewise on the item the finding cites, before it is corrected."""
    _keep(run)


@decides("settlers.settle", "done", "batches#r536", "implementers.repair")
@on(finding=False)
def repair_settled(run):
    """r536: the task whose open question is settled is repaired in its own workspace with the answer, given the
    question too, as its next agent is a fresh one."""
    return [repair(run, run.task, file=[], branch=run.task.branch, kept_change=run.kept_change(run.task.branch),
                   answer=said(run, "answer"), open_question=run.asked)]


@decides("settlers.settle", "done", "batches#r537", "implementers.correct")
@on(finding=True)
def correct_settled(run):
    """r537: the review finding whose open question is settled is corrected with the answer, given the question too; its
    correction is still the one kept as under way (batch_corrections)."""
    return [request("implementers.correct", batch=run.batch.name, review_finding=run.finding, item=run.task.item,
                    branch=run.task.branch, answer=said(run, "answer"), open_question=run.asked)]


def _finishes(run, item):
    return [request("batches.finish", batch=run.batch.name, task=t.task, item=t.item)
            for t in batch_waiting.ready(run.root, run.batch, item)] or None


@decides("batches.finish", "done", "batches#r560", "batches.finish", precondition=True)
def finish_reopened(run):
    """r560: each task an amendment reopened, which waits for the item whose task is finished, is finished again."""
    return _finishes(run, run.task.item)


@decides("batches.park", "done", "batches#r569", "batches.finish", precondition=True)
def finish_unblocked(run):
    """r569: each task an amendment reopened, which waits for the item parked and for no other whose own task is still
    to finish, is finished again: no finish of the parked item's task comes."""
    return _finishes(run, run.item)


@decides("settlers.settle", "refused", "batches#r538", "batches.park", reason=CHANGE)
@on(finding=False)
def park_waiting(run):
    """r538: an item whose task's question needs a change outside it first is parked with the question, naming that
    change."""
    return _park(run, run.asked, "%s: %s" % (CHANGE, said(run, CHANGE)))


@decides("settlers.settle", "refused", "batches#r539", "batches.park", reason=CHANGE)
@on(finding=True)
def park_waiting_finding(run):
    """r539: an item whose finding's question needs a change outside it first is parked likewise."""
    return _park(run, run.asked, "%s: %s" % (CHANGE, said(run, CHANGE)))


@decides("settlers.settle", "refused", "batches#r540", "batches.park", reason=PERSON)
@on(finding=False)
def park_for_the_person(run):
    """r540: an item whose task's question is the person's to answer is parked with the question, naming that reason."""
    return _park(run, run.asked, PERSON)


@decides("settlers.settle", "refused", "batches#r541", "batches.park", reason=PERSON)
@on(finding=True)
def park_finding_for_the_person(run):
    """r541: an item whose finding's question is the person's to answer is parked likewise."""
    return _park(run, run.asked, PERSON)


@decides("settlers.settle", "refused", "batches#r563", "batches.park", reason=LOOSE)
@on(finding=False)
def park_unamended(run):
    """r563: an item whose task's question is left unsettled, as the workspace of an item depending on it holds an
    uncommitted change and its amendment is refused, is parked with the question, naming that reason."""
    return _park(run, run.asked, LOOSE)


@decides("settlers.settle", "refused", "batches#r564", "batches.park", reason=ENDLESS)
@on(finding=False)
def park_unended(run):
    """r564: an item whose task's question goes to a settler that ends with no outcome is parked with the question."""
    return _park(run, run.asked)


@decides("settlers.settle", "refused", "batches#r565", "batches.park", reason=UNREASONED)
@on(finding=False)
def park_unreasoned(run):
    """r565: an item whose task's question the settler refuses with no reason is parked with the question."""
    return _park(run, run.asked)


@decides("settlers.settle", "refused", "batches#r571", "batches.park", reason=LOOSE)
@on(finding=True)
def park_finding_unamended(run):
    """r571: an item whose finding's question is left for such an uncommitted change is parked likewise."""
    return _park(run, run.asked, LOOSE)


@decides("settlers.settle", "refused", "batches#r572", "batches.park", reason=ENDLESS)
@on(finding=True)
def park_finding_unended(run):
    """r572: an item whose finding's question goes to a settler that ends with no outcome is parked with the question."""
    return _park(run, run.asked)


@decides("settlers.settle", "refused", "batches#r573", "batches.park", reason=UNREASONED)
@on(finding=True)
def park_finding_unreasoned(run):
    """r573: an item whose finding's question the settler refuses with no reason is parked with the question."""
    return _park(run, run.asked)


@decides("settlers.settle", "failed", "batches#r542", "batches.park")
@on(finding=False)
def park_unsettled(run):
    """r542: an item whose task's question the settler failed to settle is parked with the question."""
    return _park(run, run.asked)


@decides("settlers.settle", "failed", "batches#r543", "batches.park")
@on(finding=True)
def park_unsettled_finding(run):
    """r543: an item whose finding's question the settler failed to settle is parked with the question."""
    return _park(run, run.asked)
