"""reviews' fix submitted again that conflicts with a later item's change already in the batch (r22, b72), each
handler taking only a step of g22's scenario (`mine`), first in its key's chain: over batches_world's batch, the
earlier task's item (`i1`, the fix's) and the later one's (`i2`, its task's workspace holding the fix), the kept change
k1 a commit on the later item's branch adding `src/shared.txt`, `work batch review` run once (the proposed change p1,
whose pushed head is asserted to hold k1) and the plan put back to `building` with its pull request; then the review
r1 recorded at that head with a `fix now` finding on the earlier item, the fix f1 a commit on the earlier item's branch
adding `src/shared.txt` otherwise, citing that item and the finding, and the later item's branch merging the earlier
one, the conflict settled in its merge commit citing its own item and the finding. The When (batches_handlers_more's)
submits the batch a second time; the Thens read it: done and `in-review`, the plan's pull request the first's and
none other created, and the fix's commit among the pushed head's."""
import subprocess
import sys
from pathlib import Path

import batch_findings
from plumbing import shop_files

W, B, T, F = (sys.modules[n] for n in ("shop_work_queue_world", "shop_backlog_world", "shop_batches_world",
                                       "shop_world_four"))
four, parts = F.four, F.parts
SHARED = "src/shared.txt"


def mine(step):
    found = sys.modules["vocab"].vocab4.requested.scenario(step.request.node)
    return found is not None and Path(found.feature.filename).stem == "reviews" and "g22" in found.tags


def first(template, term):
    def mark(fn):
        four(template, term, "batches")(lambda step: fn(step) if mine(step) else False)
        chain = F.CHAINS[(template, term)]
        chain.insert(0, chain.pop())
        return fn
    return mark


def _kinds(step):
    return [k for k, _ in parts(step)]


@first("GivenDoes", "has")
def has_given(step):
    """`the batch b1 has the review r1` (recorded by `settled`, after the first submit, not by batches_handlers_finding)
    and `the batch b1 has the proposed change p1` (made by the first submit, so the batch is not made in review)."""
    kinds = _kinds(step)
    if kinds == ["batch", "review"]:
        step.context["settled"] = {}
    elif kinds != ["batch", "pull request"]:
        return False


@first("GivenDoes", "exist")
def review_exists(step):
    """`the review r1 exists`: `settled` records it."""
    if _kinds(step) != ["review"]:
        return False


@first("GivenDoes", "cite")
def fix_cites(step):
    """`the fix f1 cites the item i1`: the fix is a commit on that item's branch."""
    if _kinds(step) != ["fix", "item"]:
        return False
    step.context["settled"]["fix_item"] = parts(step)[1][1]


@first("GivenDoes", "conflict")
def conflicts(step):
    """`the kept change k1 conflicts with the fix f1`: both add `src/shared.txt`, each with its own text."""
    if _kinds(step) != ["commit", "fix"]:
        return False
    step.context["settled"]["kept"] = parts(step)[0][1]


@first("GivenDoes", "holds")
def holds_given(step):
    """`the proposed change p1 holds the kept change k1` (asserted of the first submit) and `the workspace w1 holds the
    fix f1` (the workspace's task's item, whose branch merges the fix's)."""
    kinds = _kinds(step)
    if kinds == ["worktree", "fix"]:
        task = step.context["git_branches"][parts(step)[0][1]]["task"]
        step.context["settled"]["holder"] = step.context["given"]["task"][task]["item"]
    elif kinds != ["pull request", "commit"]:
        return False


def _branch(step, name, item):
    return "%s-%s" % (T.batch_name(step, name), B.ident(item))


def _commit(step, branch, text, message):
    """`text` written to `src/shared.txt` on `branch`, committed with `message`; its sha."""
    tree = T.outside(step) / ("tree-settled-%s" % branch)
    T.git(step, "worktree", "add", "-q", str(tree), branch)
    at = tree / W.prefix(step.repo)
    (at / SHARED).parent.mkdir(parents=True, exist_ok=True)
    (at / SHARED).write_text(text)
    T.git(step, "add", "-A", cwd=tree)
    T.git(step, "commit", "-q", "-m", message, cwd=tree)
    sha = T.git(step, "rev-parse", "HEAD", cwd=tree).strip()
    T.git(step, "worktree", "remove", "--force", str(tree))
    return sha


def _review(step, name, item, head):
    """The batch's review 1 at `head`, its one finding f1 a `fix now` finding on `item`, committed on the base."""
    n = T.batch_name(step, name)
    plan = step.repo / T.plan_rel(step, name)
    finding = batch_findings.Finding(fid="f1", grade="Important", triage="fix now", title="the finding r1", item=item,
                                     where=SHARED, body="What the review found.")
    review = batch_findings.Review(
        number=1, batch=n, ident="review/%s/%s/review-1" % (shop_files.context_path(step.repo), n),
        pull_request=step.context["first_url"], head=head, range="%s..%s" % (W.field(plan, "forked_from"), head),
        result="fix-now", verdict="A fix is due.", findings=[finding])
    (step.repo / batch_findings.rel_of(step.repo, n, 1)).write_text(batch_findings.render(review))
    T.git(step, "add", "-A")
    T.git(step, "commit", "-q", "-m", "%s: review 1 -> building" % n)


def _pushed(step, name):
    pushed = T.git(step, "ls-remote", "origin", "refs/heads/%s" % T.batch_name(step, name)).split()
    assert pushed, "the batch's branch was not pushed"
    return pushed[0]


def settled(step, name):
    """T.AFTER_BATCH: k1 on the later item's branch, the batch submitted once and put back to `building`, the review
    recorded, the fix on the earlier item's branch and the later branch merging it, the conflict settled."""
    if not mine(step):
        return
    given = step.context["settled"]
    fixed = B.ident(given["fix_item"])
    later, earlier = _branch(step, name, given["holder"]), _branch(step, name, given["fix_item"])
    holder = B.ident(given["holder"])
    kept = _commit(step, later, "%s\n" % holder, "%s adds the shared file\n\nItem: %s" % (holder, holder))
    done = step.run("work", "batch", "review", T.batch_name(step, name), env=T.env(step), timeout=120)
    assert done.returncode == 0, (done.stdout, done.stderr)
    head = _pushed(step, name)
    assert kept in T.git(step, "rev-list", head).split(), (head, kept)
    step.context["first_url"] = T.plan_field(step, name, "pull_request")
    plan = step.repo / T.plan_rel(step, name)
    plan.write_text(plan.read_text().replace("\nstatus: in-review\n", "\nstatus: building\n"))
    W.init(step.repo)
    _review(step, name, fixed, head)
    step.context["fix"] = _commit(step, earlier, "%s\n" % fixed, "%s's fix of the shared file\n\nItem: %s\nFinding: f1"
                                  % (fixed, fixed))
    tree = T.outside(step) / ("tree-settles-%s" % later)
    T.git(step, "worktree", "add", "-q", str(tree), later)
    subprocess.run(["git", "-c", "rerere.enabled=false", "merge", "-q", "--no-commit", earlier], cwd=tree,
                   capture_output=True)     # it conflicts; no resolution recorded for the batch's merge to reuse
    left = T.git(step, "diff", "--name-only", "--diff-filter=U", cwd=tree).split()
    T.git(step, "checkout", "--ours", "--", *left, cwd=tree)
    at = tree / W.prefix(step.repo)
    (at / SHARED).write_text("%s\n%s\n" % (fixed, holder))
    T.git(step, "add", "-A", cwd=tree)
    T.git(step, "commit", "-q", "-m", "%s settles %s's fix\n\nItem: %s\nFinding: f1" % (holder, fixed, holder),
          cwd=tree)
    T.git(step, "worktree", "remove", "--force", str(tree))


T.AFTER_BATCH.append(settled)


def _done(step):
    done = step.context["result"]
    assert done.returncode == 0, (step.text, done.stdout, done.stderr)


@first("ThenDoes", "write")
@first("ThenDoes", "keep")
def keeps(step):
    """`the batches service keeps the proposed change p2`: the second submit done, its batch `in-review`."""
    if parts(step)[1][0] != "pull request":
        return False
    _done(step)
    assert T.plan_field(step, "b1", "status") == "in-review", step.text


@first("ThenDoes", "has")
def has(step):
    """`the batch b1 has the proposed change p2`: the pull request the first submit created, no other."""
    if _kinds(step) != ["batch", "pull request"]:
        return False
    _done(step)
    created = [c for c in T.gh_calls(step) if c[:2] == ["pr", "create"]]
    assert len(created) == 1 and T.plan_field(step, "b1", "pull_request") == step.context["first_url"], (
        step.text, created)


@first("ThenDoes", "holds")
def holds(step):
    """`the proposed change p2 holds the fix f1`: the fix's commit among the pushed head's, and the shared file there
    as the later item's branch settled it."""
    if _kinds(step) != ["pull request", "fix"]:
        return False
    _done(step)
    head = _pushed(step, "b1")
    assert step.context["fix"] in T.git(step, "rev-list", head).split(), (step.text, head)
    path = "%s%s" % (T.git(step, "rev-parse", "--show-prefix").strip(), SHARED)
    assert T.git(step, "show", "%s:%s" % (head, path)).splitlines() == [
        B.ident(step.context["settled"]["fix_item"]), B.ident(step.context["settled"]["holder"])], step.text
