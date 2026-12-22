"""A task's refused finishes in a row (batches r289, r290, i1330): the driver repairs a task whose `work batch done` is
refused at most twice in a row for one reason, and parks its item at the third, naming the reason, so that a refusal
the task's repairs cannot reach ends in a question, not in round after round of repairs.

A refusal's reason is its first line, the tests command it ran left out (a focused run adds the kept ids to it, so the
same failure would read as another reason), with the tests its run failed (batch_rerun's kept ids), sorted. The count is kept with
the reason in the git dir, `<git common dir>/shopsystem-bdd/refused/<the context's place>/<key>` (batch_git's `place`,
i1870), never committed: a refusal with the same reason as the one kept counts one more, a refusal
with another reason starts the count again at one, and a finish done forgets it. `work batch done`
itself keeps it (`finishing`, batches r291, r292, i1340), so any driver reads the count."""
import json
import re
from contextlib import contextmanager

import batch_rerun
from batch_git import common_dir, place
from plumbing.shop_files import Refused

PARK_AT = 3         # the refusals in a row for one reason at which the task's item is parked
RAN = re.compile(r"the tests `[^`]*` failed in ")     # batch_tasks.tests_pass's refusal, the words it ran in it


def reason(refusal, failed=()):
    """The reason of the refusal `refusal` (or its text) of a run that failed the tests `failed`: one line; of a refusal
    of several checks (shop_refused's `RefusedAll`), the first line of each, so a repair of one of them is another
    reason."""
    def first(text):
        line = next((line.strip() for line in str(text).splitlines() if line.strip()), "")
        return RAN.sub("the tests failed in ", line).rstrip(":")
    said = "; ".join(first(one) for one in getattr(refusal, "parts", None) or [refusal])
    return said + ("; failed: %s" % ", ".join(sorted(failed)) if failed else "")


def where(root, key):
    return common_dir(root) / "shopsystem-bdd" / "refused" / place(root) / key


def kept(root, key):
    """{"reason", "count"} of the task `key`'s refused finishes in a row kept, the count 0 and no reason if none."""
    path = where(root, key)
    try:
        found = json.loads(path.read_text()) if path.is_file() else {}
    except ValueError:
        found = {}
    return {"reason": found.get("reason"), "count": found.get("count", 0)}


def count(root, key, why):
    """The task `key`'s refused finishes in a row, this one, whose reason is `why`, among them; kept."""
    path = where(root, key)
    found = kept(root, key)
    n = found["count"] + 1 if found["reason"] == why else 1
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps({"reason": why, "count": n}))
    return n


@contextmanager
def finishing(root, key):
    """`work batch done` of the task `key`: a refusal of it counted with its reason before it is raised again (r291),
    and the count forgotten once the finish is done (r292)."""
    try:
        yield
    except Refused as why:
        count(root, key, reason(why, batch_rerun.kept(root, key)))
        raise
    forget(root, key)


def submit_key(batch):
    """The key a batch's refused submits in a row are kept under: `<batch>-submit`, beside its tasks' `<batch>-t<k>`."""
    return "%s-submit" % batch


@contextmanager
def submitting(root, batch):
    """`work batch review` of the batch `batch`: a refusal of it counted with its reason before it is raised again
    (batches r511), the reason with the tests its run failed (batch_rerun keeps them under the batch's name), and the
    count forgotten once the submit is done, so a refusal with another reason or a submit done starts it again."""
    try:
        yield
    except Refused as why:
        count(root, submit_key(batch), reason(why, batch_rerun.kept(root, batch)))
        raise
    forget(root, submit_key(batch))


def conclude_key(batch):
    """The key a batch's refused concludes in a row are kept under: `<batch>-conclude` (batches r381)."""
    return "%s-conclude" % batch


@contextmanager
def concluding(root, batch):
    """`work batch reviewed` of the batch `batch`: a refusal of it counted before it is raised again (batches r381),
    its reason the refusal's reason code (`reply outside the findings form`, review-guarantees r19-r21), else its first
    line, so that two replies outside the form count as one reason; the count forgotten once the conclude is done
    (r382). batch_route_conclude reads it (r451, r452)."""
    try:
        yield
    except Refused as why:
        count(root, conclude_key(batch), why.reason or reason(why))
        raise
    forget(root, conclude_key(batch))


def forget(root, key):
    """The task `key`'s refused finishes forgotten: its finish done, or its item parked."""
    where(root, key).unlink(missing_ok=True)


def question(task, n, why, command="work batch done"):
    """The question its item is parked with: the reason its finish (or, `command` `work batch review`, its batch's
    submit) was refused `n` times in a row."""
    return "%s refused %s %d times in a row for one reason, which its repairs did not reach: %s" % (
        command, task, n, why)
