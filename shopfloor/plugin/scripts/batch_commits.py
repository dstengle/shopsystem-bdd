"""The checks of a task's own commits, those on its branch after the commit that keeps its item applied
(batch_tasks' `lines_commit`), which `work batch done` and `work batch review` share: a commit that cites no item
(`uncited`, D10; `unmergeable`, done's, r346), the paths under `.shop/` one changes (`under_shop`, D4), and a kept change that touches a feature
(`touching_feature`, batches r379, r378, b889): a task's `features/` are written only by the specification service's apply,
at opening and at an amend, and the batch's are rebuilt from the base at submit, so a hand edit of one would be
lost."""
import re

import backlog_items
from batch_git import git
from plumbing import layout

REWRITTEN = "the features written again by the generator of"     # the subject of batch_features' change, after its batch
NOT_REWRITTEN = ("--invert-grep", "--grep=^batch-[0-9]*: %s " % REWRITTEN)     # git log's words that leave it out


def uncited(root, since, branch, names, own=False):
    """`<short sha> "<subject>"` of each commit on `branch` after `since` with no `Item: <item>` line for one of the
    item names `names` (D10); `own`, only the branch's own commits, on its first-parent line, not one a merge brought
    in from another branch (batches r342)."""
    out = git(root, "log", *(["--first-parent"] if own else []),
              "--format=%h%x00%s%x00%(trailers:key=Item,valueonly,separator=%x2c)%x00%B%x1e",
              "%s..%s" % (since, branch)).stdout
    found = []
    for entry in filter(str.strip, out.split("\x1e")):
        sha, subject, cited, body = entry.strip("\n").split("\x00")
        if not set(names) & {c.strip() for c in cited.split(",")}:
            unread = re.search(r"(?m)^Item: ", body) and not cited.strip()
            found.append('%s "%s"%s' % (sha, subject, " (its Item: line is not in the message's last paragraph, "
                                        "and git reads trailers from the last paragraph only)" if unread else ""))
    return found


def unmergeable(root, since, branch, names, batch):
    """The commits `work batch done` refuses (batches r346): each of the branch's own commits, on its first-parent
    line, that cites none of `names`, never one merged in from another task's branch, and any commit, its own or
    merged in, that cites a parked item of `batch` (plan 4 rulings, Q2), but an amendment (its `Applied:` trailer) that
    cites one of `names` beside it: it applied that item's lines again, as `work batch amend` does on the branch of a
    dependent of the amended item, and holds nothing of the parked one's work (r569, i1842)."""
    own = uncited(root, since, branch, names, own=True)
    parked = {t.item for t in batch.tasks if backlog_items.find(root, t.item).status != "in-batch"} - set(names)
    out = git(root, "log", "--format=%h%x00%s%x00%(trailers:key=Item,valueonly,separator=%x2c)%x00"
              "%(trailers:key=Applied,valueonly,separator=%x2c)%x1e",
              "%s..%s" % (since, branch)).stdout
    for entry in filter(str.strip, out.split("\x1e")):
        sha, subject, cited, applied = entry.strip("\n").split("\x00")
        cited = {c.strip() for c in cited.split(",")}
        if applied.strip() and cited & set(names):
            continue
        if parked & cited and not any(o.startswith(sha) for o in own):
            own.append('%s "%s"' % (sha, subject))
    return own


def under_shop(root, since, branch):
    """The paths under `.shop/backlog/` or `.shop/batches/` a commit on `branch` after `since` changes (D4)."""
    lay = layout.located(root)
    shop = (lay.relative(lay.backlog), lay.relative(lay.batches))
    out = git(root, "log", "--format=", "--name-only", "%s..%s" % (since, branch), "--", *shop).stdout
    return sorted(set(filter(None, out.splitlines())))


def touching_feature(root, since, branch, batch):
    """`<short sha> "<subject>"` of each of the branch's own commits after `since`, on its first-parent line, that
    touches a path under `features/`, other than an amend's (`<batch>: the requirement lines of ... amended`,
    batch_amend), whose apply writes them (batches r379). A merge is judged by its resolution, the paths it changes from
    every parent (its combined diff), never by the feature changes it brings in from another task's branch (r378)."""
    lay = layout.located(root)
    features = lay.relative(lay.features).rstrip("/") + "/"
    out = git(root, "log", "--first-parent", "--cc", "--name-only", "--relative", "--format=%x1e%h%x00%s",
              "%s..%s" % (since, branch)).stdout
    amended = "%s: the requirement lines of " % batch
    found = []
    for entry in filter(str.strip, out.split("\x1e")):
        head, _, names = entry.partition("\n")
        sha, _, subject = head.partition("\0")
        if subject.startswith(amended) and subject.endswith(" amended"):
            continue
        if subject.startswith("%s: %s " % (batch, REWRITTEN)):     # the batches service's own, no task's (r530)
            continue
        if any(name.startswith(features) for name in names.splitlines()):
            found.append('%s "%s"' % (sha, subject))
    return found
