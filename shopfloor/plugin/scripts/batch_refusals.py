"""A task's refused finishes in a row (batches r289, r290, i1330): the driver repairs a task whose `work batch done` is
refused at most twice in a row for one reason, and parks its item at the third, naming the reason, so that a refusal
the task's repairs cannot reach ends in a question, not in round after round of repairs.

A refusal's reason is its first line with the tests its run failed (batch_rerun's kept ids). The count is kept with
the reason in the git dir, `<git common dir>/shopsystem-bdd/refused/<key>`, never committed: a refusal with the same
reason as the one kept counts one more, a refusal with another reason starts the count again at one, and a finish
done forgets it."""
import json

from batch_git import common_dir

PARK_AT = 3         # the refusals in a row for one reason at which the task's item is parked


def reason(refusal, failed=()):
    """The reason of the refusal `refusal` (its text) of a run that failed the tests `failed`: one line."""
    first = next((line.strip() for line in str(refusal).splitlines() if line.strip()), "")
    return first.rstrip(":") + ("; failed: %s" % ", ".join(failed) if failed else "")


def where(root, key):
    return common_dir(root) / "shopsystem-bdd" / "refused" / key


def count(root, key, why):
    """The task `key`'s refused finishes in a row, this one, whose reason is `why`, among them; kept."""
    path = where(root, key)
    try:
        kept = json.loads(path.read_text()) if path.is_file() else {}
    except ValueError:
        kept = {}
    n = kept.get("count", 0) + 1 if kept.get("reason") == why else 1
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps({"reason": why, "count": n}))
    return n


def forget(root, key):
    """The task `key`'s refused finishes forgotten: its finish done, or its item parked."""
    where(root, key).unlink(missing_ok=True)


def question(task, n, why):
    """The question its item is parked with: the reason its finish was refused `n` times in a row."""
    return "work batch done refused %s %d times in a row for one reason, which its repairs did not reach: %s" % (
        task, n, why)
