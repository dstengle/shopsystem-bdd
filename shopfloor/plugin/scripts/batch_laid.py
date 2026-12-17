"""The laid lines' scenarios run by `work batch start` before the lay is committed (b488, batches r97): an item one
of whose requirements retires no requirement id and has a scenario that already passes on the lay goes back to
`shaped`, naming the scenario, since a strict expected failure that passes would fail every task's tests until the
item is built. A requirement a graph declaration holds (its group's `graph:` line, batches r502, i1708) is not: the
graph is compiled from its member lines, through nodes already built, so the lay is its build; its id is taken out of
its capability's `unbuilt:` in the lay's commit (`built`) and the opening names it, the item kept.

`[batch] tests` (batch_tasks' `run_tests`) is run in the batch's worktree, non-strict, every test file but the
scenario tests of the laid capabilities left out (batch_reach's `laid`), and the pytest plugin `work_items` keeps only
the unbuilt scenarios of the laid ids (`$SHOPSYSTEM_LAID`) and writes each that passes to `$SHOPSYSTEM_LAID_REPORT`.
A line that retires an id is not checked: a reworded line's scenario may pass already.

A run that exits other than 0 (or 5, pytest's no test collected) and reports no scenario stopped before any scenario
(an import error, a missing conftest): its laid scenarios neither succeed nor break, so the item is kept, and the
opening names each of them (batches r231, b507: `unrun`), read from the tree's features by their @r<n> tags."""
import contextlib
import re
import tempfile
from pathlib import Path

import backlog_items
import backlog_lines
import backlog_retires
import batch_reach
import batch_serial
import batch_tasks
import batch_timings
from plumbing import layout

LAID, REPORT = "SHOPSYSTEM_LAID", "SHOPSYSTEM_LAID_REPORT"      # work_items'


def fresh(item):
    """The item's requirement ids `<capability>#r<n>` that retire no id: those no `retires:` pair of any block names
    (a line of another capability's block paired as `<cap>#r<n>`, b882), none of a block with a `retired:` line and
    no pairs to tell them by."""
    blocks = backlog_lines.read(item, item.rel)
    retiring = backlog_retires.retiring(blocks)
    found = []
    for block in blocks:
        if block.retired and not block.retires:
            continue
        found += ["%s#%s" % (block.capability, r) for g in block.groups for r, _ in g.requirements
                  if "%s#%s" % (block.capability, r) not in retiring]
    return found


def passed(root, tree, ids, batch=None):
    """([(its ids, its title)] of each unbuilt scenario of `ids` that passes in `tree`, how the run stopped before
    any scenario or None); the run serial for a few ids (batch_serial, b1195) and kept as a test run of `batch`."""
    parallelism = batch_serial.laid(ids)
    with tempfile.TemporaryDirectory() as scratch, contextlib.ExitStack() as stack:
        if batch:
            stack.enter_context(batch_timings.timed(root, batch, "laid"))["parallelism"] = parallelism
        report = Path(scratch) / "passed"
        unreached = batch_reach.laid(tree, {i.split("#")[0] for i in ids})
        command, done = batch_tasks.run_tests(root, tree, strict=False, unreached=unreached, extra=dict(
            batch_serial.env(parallelism), **{LAID: "\n".join(ids), REPORT: str(report)}))
        lines = report.read_text(encoding="utf-8").splitlines() if report.is_file() else []
    stopped = None
    if not lines and done.returncode not in (0, 5):
        said = [line.strip() for line in (done.stdout + done.stderr).splitlines() if line.strip()]
        why = ([line for line in said if line.startswith("E ")] or said[-1:])[:1]      # pytest's error line first
        stopped = "`%s` exited %d%s" % (command, done.returncode, ": %s" % why[0] if why else "")
    return [(set(found.split(", ")), title) for found, title in (line.split("\t", 1) for line in lines)], stopped


TAG = re.compile(r"(?<![\w@])@(r[1-9]\d*)(?![\w-])")
SCENARIO = re.compile(r"^\s*Scenario(?: Outline)?:\s*(.*?)\s*$")


def titles(tree, ids):
    """The title of each scenario of the features of `tree` tagged with one of the ids `<capability>#r<n>`."""
    features, found = layout.located(tree).features, []
    for capability in sorted({i.split("#")[0] for i in ids}):
        path, tags = features / ("%s.feature" % capability), set()
        for line in path.read_text(encoding="utf-8").splitlines() if path.is_file() else ():
            if line.strip().startswith("@"):
                tags |= {"%s#%s" % (capability, t) for t in TAG.findall(line)}
            elif SCENARIO.match(line):
                found += [SCENARIO.match(line).group(1)] if tags & set(ids) else []
                tags = set()
    return found


def unrun(item, tree, stopped, ids):
    """What the opening says of a kept item whose laid scenarios' run stopped before any scenario."""
    names = ", ".join('"%s"' % t for t in titles(tree, ids)) or ", ".join(ids)
    return "%s: its laid scenarios could not be run, so they neither passed nor failed (%s): %s" % (
        item, stopped, names)


def members(tree, ids):
    """Those of `ids` (`<capability>#r<n>`) whose group in the laid worktree `tree` has a `graph:` line: the members
    of a graph declaration."""
    import spec_read
    found, lay = set(), layout.located(tree)
    for capability in sorted({i.split("#")[0] for i in ids}):
        path = lay.capability(capability)
        if path.is_file():
            found |= {"%s#%s" % (capability, q.id) for g in spec_read.capability(path).groups if g.graphs
                      for q in g.requirements}
    return found & set(ids)


def built(tree, ids):
    """Each of `ids` taken out of its capability's `unbuilt:` in `tree`; the paths changed, relative to `tree`."""
    import spec_unbuilt
    lay, changed = layout.located(tree), []
    for capability in sorted({i.split("#")[0] for i in ids}):
        path = lay.capability(capability)
        text = path.read_text(encoding="utf-8")
        made = spec_unbuilt.without_unbuilt(text, [i.split("#")[1] for i in ids if i.split("#")[0] == capability])
        if made != text:
            path.write_text(made, encoding="utf-8")
            changed.append(lay.relative(path))
    return changed


def passing(root, tree, picked, notes=None, batch=None, taken=None):
    """(item, reasons) of each picked item a requirement of which, retiring none, has a scenario that passes in the
    laid worktree `tree`, each reason naming the requirement and the scenario, its run kept as a test run of `batch`;
    when the run stopped before any scenario, what to say of it (`unrun`) added to the list `notes`. A requirement of
    a graph declaration (`members`) is no reason (batches r502, i1708): the graph compiled from its lines is built by
    the lay, so, with the list `taken`, it is added there and named in `notes` as built by the lay."""
    ids = {item.name: fresh(item) for item in picked}
    wanted = sorted({i for found in ids.values() for i in found})
    if not wanted:
        return []
    scenarios, stopped = passed(root, tree, wanted, batch)
    if stopped and notes is not None:
        notes += [unrun(backlog_items.label(item), tree, stopped, ids[item.name]) for item in picked if ids[item.name]]
    graphed = members(tree, wanted) if taken is not None else set()
    found = []
    for item in picked:
        hits = [(rid, title) for rids, title in scenarios for rid in ids[item.name] if rid in rids]
        reasons = ['%s: its scenario "%s" passes on the lay, before the item is built' % (rid, title)
                   for rid, title in hits if rid not in graphed]
        for rid, title in hits:
            if rid in graphed and rid not in taken:
                taken.append(rid)
                said = '%s: %s is built by the lay: a line of a graph declaration, its scenario "%s" passes on the lay'
                notes += [said % (backlog_items.label(item), rid, title)] if notes is not None else []
        if reasons:
            found.append((item, list(dict.fromkeys(reasons))))
    return found
