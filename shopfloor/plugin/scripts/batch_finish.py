"""The checks `work batch done` makes of a task's change, every one run before the finish is refused (i1464, batches
r440): `held` runs them, those given `beside` at the same time as the others, the tests only once none of those refused
(r508-r510, i1734), and raises the one refusal of those that failed, each with its reason, its names and its output (shop_refused's `RefusedAll`). Here the checks over the
task's commits: its own kept change citing no item (r347), a layout path a kept change adds to a Python file (r278) and
a Python file it leaves over the size limit (r300), each where the settings hold its code rule, and an id still in
`unbuilt:`. The others are their own modules': batch_kept, batch_changelog, backlog_chore, batch_lint, batch_audit."""
from concurrent.futures import ThreadPoolExecutor

import spec_unbuilt
import tools_layout
import tools_size
from batch_commits import unmergeable
from plumbing.shop_files import Refused
from plumbing.shop_refused import RefusedAll

LAID = "Python file adding a layout path"     # r278
OVER, UNCITED = "Python file exceeding the size limit", "kept change citing no item"     # r300, r347


def held(checks, beside=(), then=(), along=()):
    """Every check of `checks` run in turn and each of `beside` at the same time as them; only once none of those
    refused, each of `then` in turn (the tests, i1734: a cheap check's refusal runs none of them). Each of `along` runs
    beside the whole of it. One refusal is raised as it is, several as one refusal holding each, in that order."""
    found = []

    def tried(check):
        try:
            check()
        except Refused as why:
            found.append(why)
    with ThreadPoolExecutor(max_workers=max(len(beside) + len(along), 1)) as pool:
        running = [pool.submit(check) for check in beside]
        alongside = [pool.submit(check) for check in along]
        for check in checks:
            tried(check)
        for run in running:
            tried(run.result)
        for check in then if not found else ():
            tried(check)
        for run in alongside:
            tried(run.result)
    if len(found) > 1:
        raise RefusedAll(found)
    if found:
        raise found[0]


def cited(root, since, task, citable, batch, said):
    """Refused when a commit on the task's branch cites no item it may cite (r346, r347)."""
    bare = unmergeable(root, since, task.branch, citable, batch)
    if bare:
        raise Refused("%s: %s: a commit on %s cites no item (an `Item: %s` line): %s" % (
            said, UNCITED, task.branch, task.item, "; ".join(bare)),
            reason=UNCITED, names=["kept change:%s" % bare[0].split()[0]])


def laid(tree, since, branch, said):
    """Refused when a kept change adds a layout path to a Python file (r278)."""
    found = tools_layout.adding(tree, since)
    if found:
        raise Refused("%s: %s: a kept change on %s adds a layout path to a Python file, which takes its paths "
                      "from plumbing/layout: %s" % (said, LAID, branch, "; ".join(
                          "%s:%d: layout path %s" % one for one in found)),
                      reason=LAID, names=["layout path:%s" % found[0][2], "Python file:%s" % found[0][0]])


def sized(tree, since, branch, said):
    """Refused when a kept change leaves a Python file over the size limit (r300)."""
    over = tools_size.exceeding(tree, since)
    if over:
        raise Refused("%s: %s: a kept change on %s leaves a Python file over %d lines: %s" % (
            said, OVER, branch, tools_size.DEFAULT_LIMIT, "; ".join("%s %d" % one for one in over)),
            reason=OVER, names=["Python file:%s" % over[0][0]])


def built(tree, ids, said):
    """Refused when an id of the item is still in its capability's `unbuilt:`."""
    left = spec_unbuilt.unbuilt(tree)
    unbuilt = [i for i in ids if i.split("#")[1] in left.get(i.split("#")[0], ())]
    if unbuilt:
        raise Refused("%s: still in unbuilt: %s" % (said, ", ".join(unbuilt)))
