"""An in-batch item amended (batches r81-r83, b460), over the world batches_world.py builds: the item's lines laid on
`batch-<n>` and its task's branch as `work batch start` laid them, then changed on main before the When as `work
line` changes them (each line reworded, or every line taken out when a Given says the item no longer holds its
requirement), committed, and `work batch amend` run; the Thens read the batch's or the task's branch."""
import re
import sys

import backlog_items
import backlog_lines

W, B, T, F = (sys.modules[n] for n in ("shop_work_queue_world", "shop_backlog_world", "shop_batches_world",
                                       "shop_world_four"))
four, parts = F.four, F.parts
BOTH = ("backlog", "batches")


@four("GivenDoes", "holds", *BOTH)
def holds_requirement(step):
    """The item holds the requirement: one of its lines, which the world gives it when it builds the batch."""
    (k1, n1), (k2, n2) = parts(step)
    if (k1, k2) != ("item", "requirement"):
        return False
    step.context.setdefault("proposed", {})[n2] = n1


@four("GivenDoesNot", "holds", *BOTH)
def holds_no_requirement(step):
    """The item no longer holds the requirement the batch's workspace holds: its lines taken out before the When."""
    (k1, n1), (k2, n2) = parts(step)
    if (k1, k2) != ("item", "requirement"):
        return False
    step.context.setdefault("proposed", {})[n2] = n1
    step.context.setdefault("dropping", set()).add(n1)


def _change(step, name):
    """The item's lines changed on main and committed: every line taken out (its ids kept under `dropped` for the
    Thens), or each reworded to the world's other passing line (the new texts kept under `amended`)."""
    rel = B.item_rel(step.context, name)
    item = backlog_items.find(step.repo, B.ident(name))
    blocks = backlog_lines.read(item, item.name)
    if name in step.context.get("dropping", ()):
        ids = [i.split("#")[1] for i in backlog_lines.ids(blocks)]
        for requirement, owner in step.context.get("proposed", {}).items():
            if owner == name:
                step.context.setdefault("dropped", {})[requirement] = ids
        item.sections.pop(backlog_lines.SECTION)
    else:
        text = item.sections[backlog_lines.SECTION]
        failing = name in step.context.get("unready", ())     # an amend that does not meet the bar (r96)
        for _, line in [r for b in blocks for g in b.groups for r in g.requirements]:
            other = T.R().FAILING if failing else T.SECOND if line != T.SECOND else T.R().PASSING
            text = text.replace(line, other)
        item.sections[backlog_lines.SECTION] = text
        step.context["amended"] = [(b.capability, r, t) for b in backlog_lines.read(item, item.name)
                                   for g in b.groups for r, t in g.requirements]
    (step.repo / rel).write_text(backlog_items.render(item))
    W.git(step.repo, "add", "--", rel)
    W.git(step.repo, "commit", "-q", "-m", "work line: %s changed" % item.name)


@four("WhenRuns", "`work batch amend`", *BOTH)
def amend(step):
    findings = step.context.get("given", {}).get("review finding", {})
    name = [n for n in step.names if n not in findings][-1]
    T.prepare(step)
    T.ensure_batch(step)
    if T.status_of(step, name) == "in-batch":
        _change(step, name)
    finding = [f["fid"] for n, f in step.context["given"].get("review finding", {}).items()
               if n in step.names and "fid" in f]      # the review finding the amend fixes (r125, b600)
    T.run_batch(step, "amend", B.ident(name), *(["--finding", finding[0]] if finding else []))


@four("ThenDoes", "has", *BOTH)
def task_has_workspace(step):
    """The task has the workspace: the run exited 0, and the workspace is the task's branch (of an item reworded, or of
    one that no longer holds its requirement)."""
    (k1, n1), (k2, n2) = parts(step)
    if (k1, k2) != ("task", "worktree") or not {"amended", "dropped"} & set(step.context):
        return False
    assert step.context["result"].returncode == 0, (step.text, step.context["result"].stderr)
    step.context.setdefault("workspace_of", {})[n2] = n1


@four("ThenDoes", "holds", *BOTH)
def workspace_holds(step):
    """The workspace (the batch's branch, or the task's the step before named) holds the item's reworded line under its
    id in the capability, and lists the id as unbuilt."""
    (k1, n1), (k2, _) = parts(step)
    if (k1, k2) != ("worktree", "requirement") or "amended" not in step.context:
        return False
    done = step.context["result"]
    assert done.returncode == 0, (step.text, done.stdout, done.stderr)
    batch = T.batch_name(step, next(iter(step.context["given"]["batch"])))
    task = step.context.get("workspace_of", {}).get(n1)
    branch = T.task_row(step, task)[1] if task else batch
    for capability, rid, text in step.context["amended"]:
        spec = T.git(step, "show", "%s:spec/capabilities/%s.md" % (branch, capability))
        assert re.search(r"(?m)^### \[%s\] .*\n%s$" % (rid, re.escape(text)), spec), (step.text, branch, rid, spec)
        unbuilt = re.search(r"(?m)^unbuilt: \[(.*)\]$", spec).group(1)
        assert rid in [i.strip() for i in unbuilt.split(",")], (step.text, branch, unbuilt)


@four("ThenDoes", "apply", *BOTH)
def applies(step):
    """`the batches service applies the item i1 to the specification s1`: the amend exited 0; the specification is
    read by the `has` Then after it."""
    if "amended" not in step.context or "result" not in step.context:
        return False
    assert step.context["result"].returncode == 0, (step.text, step.context["result"].stderr)


@four("ThenDoes", "has", *BOTH)
def workspace_has_specification(step):
    """`the workspace w1 has the specification s1`: the task's branch (the workspace an earlier Then named the task's)
    holds each reworded line under its id, unbuilt, and its commit since the batch's base cites the item, the batch's
    branch none."""
    (k1, n1), (k2, _) = parts(step)
    if (k1, k2) != ("worktree", "specification") or "amended" not in step.context:
        return False
    batch = T.batch_name(step, next(iter(step.context["given"]["batch"])))
    branch = T.task_row(step, step.context["workspace_of"][n1])[1]
    for capability, rid, text in step.context["amended"]:
        spec = T.git(step, "show", "%s:spec/capabilities/%s.md" % (branch, capability))
        unbuilt = re.search(r"(?m)^unbuilt: \[(.*)\]$", spec).group(1)
        assert re.search(r"(?m)^### \[%s\] .*\n%s$" % (rid, re.escape(text)), spec) and rid in [i.strip() for i in unbuilt.split(",")], (step.text, spec)
    assert T.git(step, "log", "--format=%s", "%s..%s" % (T.plan_field(step, "b1", "forked_from"), batch)) == "", \
        (step.text, "the batch's branch changed")
