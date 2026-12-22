"""`work batch done`'s refusals of a task's kept changes by what they write in the specification (batches r379, r524):
a kept change that touches a feature (batch_commits' `touching_feature`, b889) and one that joins a requirement to an
operation (`joining`, i1362), each naming the kept change and its reason. A capability's `graph:` lines, like its
features, are written only by the specification service's apply of an item, from the graph pairs of the item's block:
a pair written by hand into a capability is lost the next time the item is laid. The task's own apply commits, at opening and at an amend (`<batch>: the requirement lines of ...`), are its apply's."""
from batch_commits import touching_feature
from batch_git import git
from plumbing import layout
from plumbing.shop_files import Refused

TOUCHING, JOINING = "kept change touching a feature", "kept change joining a requirement"     # r379, r524


def joining(root, since, branch, batch):
    """`<short sha> "<subject>"` of each of the branch's own commits after `since`, on its first-parent line, whose change
    writes a `graph:` line in a capability file, other than an amend's apply. A merge is judged by its resolution, the
    lines it holds that no parent does, never by those it brings in from another task's branch, whose apply wrote them
    (as batch_commits' `touching_feature`)."""
    lay = layout.located(root)
    out = git(root, "log", "--first-parent", "--cc", "--format=%x1e%h%x00%s", "-p", "-U0", "--no-color", "%s..%s" % (since, branch), "--",
              lay.relative(lay.capabilities)).stdout
    amended = "%s: the requirement lines of " % batch
    found = []
    for entry in filter(str.strip, out.split("\x1e")):
        head, _, diff = entry.partition("\n")
        sha, _, subject = head.partition("\0")
        if subject.startswith(amended) and subject.endswith(" amended"):
            continue
        if any(line.startswith(("+graph:", "++graph:")) for line in diff.splitlines()):
            found.append('%s "%s"' % (sha, subject))
    return found


def refuse(root, since, branch, batch, said):
    """Refused, `said` the command and the task's label, when a kept change on `branch` after `since` touches a
    feature or joins a requirement, naming the first such and the reason."""
    touching = touching_feature(root, since, branch, batch)
    if touching:
        raise Refused("%s: %s: a kept change on %s touches a feature, which only the specification service's apply "
                      "writes (the batch's are rebuilt from the base at submit): %s" % (
                          said, TOUCHING, branch, "; ".join(touching)),
                      reason=TOUCHING, names=["kept change:%s" % touching[0].split()[0]])
    joined = joining(root, since, branch, batch)
    if joined:
        raise Refused("%s: %s: a kept change on %s writes a `graph:` line under a requirement of a capability, which "
                      "only the specification service's apply writes from the item's graph pairs; write the graph "
                      "pair on the item with shop work line --graph: %s" % (
                          said, JOINING, branch, "; ".join(joined)),
                      reason=JOINING, names=["kept change:%s" % joined[0].split()[0]])
