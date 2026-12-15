"""Handlers of batches' lines of a review finding a later review confirms (r316, r317, i1379, i1358 D25), each taking
only a step of a scenario of its groups (`mine`), first in its key's chain.

The Givens are kept; the When builds batches_world's batch and its two reviews through the batch's own commands: the
first (`work batch review`, `brief`, the reviewer's reply saved at its findings file, `reviewed`) raises `f1`, a `fix
now` finding on the batch's in-batch item, a commit on the item's branch cites it (`Finding: f1`), so it is
corrected, and the second, the scenario's review, answers `- f1: fixed` under `## Earlier findings`. The conclusion's
When (r316) leaves the second review's reply at its findings file and concludes it with `work batch reviewed --json`;
the monitor's (r317) concludes it with `work batch reviewed`; each then runs `work batch status --json`. The Thens read
`f1`, the scenario's review finding, in the read form's `review findings`."""
import json
import sys

T, F, B = (sys.modules[n] for n in ("shop_batches_world", "shop_world_four", "shop_backlog_world"))
four = F.four
BOTH = ("backlog", "batches")
GROUPS = {"g316", "g317"}
GIVENS = (("GivenK", "review"), ("GivenK", "batch"), ("GivenK", "review finding"), ("GivenDoes", "has"),
          ("GivenDoes", "confirm"), ("GivenDoes", "conclude"))
RAISED = ("## Verdict\n\nThe reviewer's verdict.\n\n## Findings\n\n### Important fix now: the reviewer's finding\n"
          "- item: %s\n- where: src/%s.txt\nWhat the reviewer found.\n")
CONFIRMED = "## Verdict\n\nThe reviewer's verdict.\n\n## Findings\n\nNone.\n\n## Earlier findings\n\n- f1: fixed\n"


def mine(step):
    found = sys.modules["vocab"].vocab4.requested.scenario(step.request.node)
    return found is not None and found.feature.filename.endswith("/batches.feature") and bool(GROUPS & set(found.tags))


def first(template, term):
    """`four`, the handler put first in its key's chain."""
    def mark(fn):
        four(template, term, *BOTH)(fn)
        chain = F.CHAINS[(template, term)]
        chain.insert(0, chain.pop())
        return fn
    return mark


def world(step):
    return step.context.setdefault("confirmed", {})


def given(step):
    """`a review r1`, `the review r1 confirms the review finding r2`, `the batches service concludes the review r1`:
    the review, the finding it confirms and the request open, made at the When."""
    if not mine(step):
        return False


for _key in GIVENS:
    first(*_key)(given)


def _run(step, command, *args):
    done = T.run_batch(step, command, *args)
    assert done.returncode == 0, (command, done.stdout, done.stderr)
    return done


def _review(step, n, reply):
    """The batch submitted, its review's brief written and the reviewer's reply saved at its findings file."""
    _run(step, "review", n)
    brief = step.repo / _run(step, "brief", n).stdout.strip().splitlines()[-1]
    path = next(line[len("Findings file: "):] for line in brief.read_text(encoding="utf-8").splitlines()
                if line.startswith("Findings file: "))
    (step.repo / path).write_text(reply, encoding="utf-8")


def _corrected(step, n, item):
    """A commit on the item's task branch citing the item and `f1`, as its implementer makes it."""
    tree = T.outside(step) / "correct"
    T.git(step, "worktree", "add", "-q", str(tree), "%s-%s" % (n, item))
    T.git(step, "commit", "-q", "--allow-empty", "-m", "correct the finding", "--trailer", "Item: %s" % item,
          "--trailer", "Finding: f1", cwd=tree)
    T.git(step, "worktree", "remove", "--force", str(tree))


def _confirming(step):
    """The batch, `f1` raised by its first review and corrected, and its second review's reply confirming it."""
    step.context.setdefault("given", {})
    T.prepare(step)
    T.ensure_batch(step)
    n, item = T.batch_name(step, next(iter(step.context["given"]["batch"]))), B.ident(T.OWN_IN)
    _review(step, n, RAISED % (item, item))
    _run(step, "reviewed", n)
    _corrected(step, n, item)
    _review(step, n, CONFIRMED)
    return n


@first("WhenHappens", "complete")
def concludes(step):
    """`the reviews service completes the request to conclude the review r1`: `work batch reviewed --json`, which
    concludes the second review, then the batch's review findings as `work batch status --json` reads them."""
    if not mine(step):
        return False
    n = _confirming(step)
    assert json.loads(_run(step, "reviewed", n, "--json").stdout)["outcome"] == "done", step.text
    world(step)["findings"] = json.loads(_run(step, "status", "--json", n).stdout)["content"]["batch"]["review findings"]


@first("WhenRuns", "`work batch status`")
def monitors(step):
    """`the person monitors the batch b1`: the second review concluded, `work batch status --json batch-1`."""
    if not mine(step):
        return False
    n = _confirming(step)
    _run(step, "reviewed", n)
    world(step)["findings"] = json.loads(_run(step, "status", "--json", n).stdout)["content"]["batch"]["review findings"]


def _f1(step):
    found = {f.get("finding", f.get("id")): f for f in world(step).get("findings", ())}
    assert "f1" in found, (step.text, found)
    return found["f1"]


@first("ThenDoes", "set")
def sets_status(step):
    """`the batches service sets the status of the review finding r2 to `fixed``: the read form's `review findings`
    gives `f1` the status."""
    if not mine(step):
        return False
    found = _f1(step)
    assert found["status"] == step.values[-1].strip("`"), (step.text, found)
    assert found["cites"] == [B.ident(T.OWN_IN)], (step.text, found)


@first("ThenK_A", "review finding")
def has_status(step):
    """`the status of the review finding r2 is `fixed``: the read form's `f1` has the status."""
    if not mine(step):
        return False
    found = _f1(step)
    assert found["status"] == step.values[-1].strip("`"), (step.text, found)


@first("ThenPrints", "`work`")
def returns(step):
    """`the batches service returns the review finding r2`: the read form holds `f1`."""
    if not mine(step):
        return False
    _f1(step)
