"""The fix loop of a batch's pull request review (capability pr-review r6; workflow simplification plan 5, D11, D14):
a fix-now finding is fixed by commits on its item's branch, in its task's worktree, each citing `Item: b<j>` and
`Finding: f<m>`. `work batch review` checks them before it merges (`check`): every commit after the last review
cites an open finding of its item, or, while the batch's last whole-suite run is kept failed (batch_rerun, under the
batch's name), an in-batch item, the fix of the task the failure belongs to (b703, reviews r14); and every open
finding has a commit. An amendment `work batch amend` applied is such a commit, but no correction of the finding
(`corrections`, i1820) until the finding's correction completes (`completed`), which may leave no commit of its own: it
lays the lines a correction is still to build. `work batch resume` gives each open
finding's task its worktree back (`trees`) and prints where to fix it (`said`)."""
import backlog_items
import batch_corrections
import batch_findings
import batch_rerun
import batch_watched
from batch_commits import NOT_REWRITTEN
from batch_git import git, is_tree, tree_for, tree_path
from plumbing.shop_files import Refused


def cited_findings(root, since, branch):
    """(short sha, subject, finding ids) of each non-merge commit on `branch` after `since`, oldest first, but the
    features a finish wrote again, which fix no finding (b893)."""
    out = git(root, "log", "--reverse", "--no-merges", *NOT_REWRITTEN, "--format=%h%x00%s%x00"
              "%(trailers:key=Finding,valueonly,separator=%x2c)%x1e", "%s..%s" % (since, branch)).stdout
    found = []
    for entry in filter(str.strip, out.split("\x1e")):
        sha, subject, cited = entry.strip("\n").split("\x00")
        found.append((sha, subject, {c.strip() for c in cited.replace(" ", ",").split(",") if c.strip()}))
    return found


def _item_fixes(root, since, branch, items):
    """The short shas of the non-merge commits on `branch` after `since` whose `Item:` trailers cite one of `items`."""
    out = git(root, "log", "--no-merges", "--format=%h%x09%(trailers:key=Item,valueonly,separator=%x2c)",
              "%s..%s" % (since, branch)).stdout
    rows = (line.split("\t", 1) for line in out.splitlines() if "\t" in line)
    return {sha for sha, cited in rows if items & {c.strip() for c in cited.split(",")}}


def _last_head(root, batch):
    done = batch_findings.reviews(root, batch.name)
    return done[-1].head if done else None


def completed(root, batch, finding):
    """The correction of `finding` (its id) kept as completed since the last review (batch_corrections, i1820)."""
    batch_corrections.complete(root, batch.name, finding, _last_head(root, batch))


def _branch(batch, finding):
    return next((t.branch for t in batch.tasks if t.item == finding.item), None)


def for_finding(root, batch):
    """{f<m>: [`<short sha> "<subject>"`, ...]}: the commits on each open finding's item branch after the last review
    that cite it."""
    since = _last_head(root, batch)
    found = {}
    for finding in batch_findings.open_findings(root, batch.name):
        branch = _branch(batch, finding)
        found[finding.fid] = ["%s %s" % (sha, batch_findings.quoted(subject)) for sha, subject, cited in cited_findings(root, since, branch)
                              if finding.fid in cited] if since and branch else []
    return found


def _amendments(root, since, branch):
    """The short shas of the commits on `branch` after `since` that `work batch amend` made, by their `Applied:` (or,
    before b874, `Laid:`) trailer."""
    out = git(root, "log", "--format=%h%x09%(trailers:key=Applied,valueonly,separator=%x2c)"
              "%(trailers:key=Laid,valueonly,separator=%x2c)", "%s..%s" % (since, branch)).stdout
    return {sha for sha, _, applied in (line.partition("\t") for line in out.splitlines()) if applied.strip()}


def corrections(root, batch):
    """The commits that correct each open finding: `for_finding`, without the amendments while the finding's correction
    has not completed."""
    since, found = _last_head(root, batch), for_finding(root, batch)
    completed = batch_corrections.completed(root, batch.name, since)
    for finding in batch_findings.open_findings(root, batch.name):
        if found[finding.fid] and finding.fid not in completed:
            amended = _amendments(root, since, _branch(batch, finding))
            found[finding.fid] = [c for c in found[finding.fid] if c.split()[0] not in amended]
    return found


def _label(root, name):
    return backlog_items.label(backlog_items.find(root, name))


def check(root, batch, mine, command):
    """Refused unless every commit on an in-batch item's branch after the last review cites an open finding (or, while
    the batch's last whole-suite run is kept failed, an in-batch item), and
    every open finding has a commit on its item's branch citing it (D11). A commit may cite another in-batch item's
    open finding, so that a branch may merge another's fix to resolve a conflict (plan 5 rulings, Q1). `mine` is
    [(task, item)] of the in-batch items."""
    since = _last_head(root, batch)
    if since is None:
        return
    still = batch_findings.open_findings(root, batch.name)
    allowed = {f.fid for f in still}
    named = ", ".join("%s (%s)" % (f.fid, f.item) for f in sorted(still, key=lambda f: int(f.fid[1:])))
    # a refused submit's fix cites its item (b703), one of a context check's test too (i1840)
    broken = bool(batch_rerun.kept(root, batch.name) or batch_watched.kept(root, batch))
    items = {item.name for _, item in mine}
    for task, item in mine:
        fixes = _item_fixes(root, since, task.branch, items) if broken else set()
        for sha, subject, cited in cited_findings(root, since, task.branch):
            if not cited & allowed and sha not in fixes:
                raise Refused('%s: %s: %s "%s" on %s cites no open finding (a Finding: f<m> line)%s' % (
                    command, batch.name, sha, subject, task.branch,
                    "; the open findings are %s" % named if named else
                    "; no finding is open: take the commit off %s" % task.branch))
    found = for_finding(root, batch)
    for finding in still:
        if not found.get(finding.fid):
            branch = _branch(batch, finding)
            raise Refused("%s: %s: %s %s (%s) has no commit citing it; fix it on %s with Finding: %s, or park %s" % (
                command, batch.name, finding.fid, _label(root, finding.item), finding.triage, branch, finding.fid,
                finding.item))


def trees(root, batch):
    """[(finding, task, worktree)] of each open finding, its task's worktree made again on its branch when it is lost
    (D14); the task's status is left as it is."""
    out = []
    for finding in batch_findings.open_findings(root, batch.name):
        task = next((t for t in batch.tasks if t.item == finding.item), None)
        if task is None:
            continue
        tree = tree_path(root, "%s-%s" % (batch.name, task.task))
        if not is_tree(tree, task.branch):
            tree_for(root, tree, task.branch, "work batch resume")
        out.append((finding, task, tree))
    return out


def said(root, batch, found):
    """One line for each open finding: where and how to fix it (D14)."""
    return ["%s %s %s %s: %s: fix in %s on %s with Item: %s and Finding: %s; then shop work batch review %s" % (
        f.fid, f.grade, _label(root, f.item), f.where or "-", f.title, tree, task.branch, f.item, f.fid, batch.name)
        for f, task, tree in found]
