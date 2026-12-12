"""One attempt of the unit `review`: the node `reviews.review` of the arm's graph run once on a change already made, its
findings held against the defects seeded in that change.

A review task's folder holds, beside `task.toml` and `item.md`, `change/`: the files of a change that builds the item,
whole, laid over the task's worktree and committed for the agent that would have built it. The arm's own graph then
takes its steps from there (the shop's finish, submit and brief, each next request the route's), so the reviewer gets
what a live one gets: the graph's prompt, naming the brief, and the node's grants. A change the shop refuses is a
fault of the task, since what the shop catches says nothing of a reviewer. The evaluation's settings stand over the
node's agent, agent model and effort.

`checks/<task>/seeds.toml` holds the task's seeds, none for a clean change; a result names that folder's git tree, so
attempts held against other seeds are never pooled. A seed is matched by a finding triaged `fix now` whose place is in the
seed's file and within NEAR lines of it. A finding near several seeds matches those its text names, the nearest when it
names none; either way it is listed for a person to confirm, unless it names one alone.

- recall: the seeds matched, over the seeds of every judged attempt (a broken one matches none);
- precision: the fix now findings that match a seed, over all fix now findings, a clean change's included.

An attempt is `passed` when no seed is missed and no fix now finding is beyond the seeds. The other ends are
attempt_node's; a reply outside the findings form is `broken`, as the shop would refuse it.

    python3 evals/attempt_review.py <the evaluation's folder>

prints each arm's recall and precision from the folder run.py keeps, each finding beyond the seeds in full (it may be a
real defect nobody seeded) and each to confirm. An attempt's end holds no text of a reply: that stays in `replies/`."""
import json
import os
import re
import shutil
import sys
import tomllib
from pathlib import Path

import agent_call
import attempt_node
import prepare
import report

# isort: split
import batch_findings  # the plugin's, whose scripts prepare puts on the path

NODE, FINISH = "reviews.review", "batches.finish"
STEPS = 3     # finish, submit and brief: the node runs between a task that is built and its review
FIX = "fix now"
NEAR = 3
PLACE = re.compile(r"([^\s,;:`()]+):(\d+)(?:\s*[-–]\s*(\d+))?")


def reserved(task):
    """The dollars the attempt is counted at while it runs: its one agent's budget."""
    return task.budget


def run(attempt, ledger, folder):
    seeds = seeds_of(attempt.home, attempt.task.name)
    with prepare.opened(attempt) as place:
        program = prepare.program(attempt, place)
        settings = attempt.arm.nodes.get(NODE, {})
        program.subprocess = calls = agent_call.Calls(ledger, attempt, place, settings.get("effort"))
        node = next(n for n in program.PROGRAM["nodes"] if n["operation"] == NODE)
        built, _ = attempt_node.requested(program, place)
        worktree = attempt_node.worktree_of(place, built["branch"])
        change = laid(attempt, place, worktree, built["item"])
        request, because = submitted(program, place, built["task"])
        said = reviewed(program, node, settings, request, because, attempt.task.timeout)
        call = calls.last
        attempt_node.kept(folder, attempt, call, change)
        trees = [attempt_node.worktree_of(place, place.batch), worktree, str(place.notes)]
        end = judged(attempt, place, said, call, seeds, trees, built["item"])
        if end["found"] is not None:
            agent_call.written(folder / told_file(attempt.ident, call.session), end["found"])
            end["found"] = [{k: f[k] for k in ("finding", "seeds", "confirm")} for f in end["found"]]
        return {**call.figures(), **end, **({"folder": str(place.folder)} if attempt.keep else {})}


def seeds_of(home, name):
    """{seed: {file, lines, names, defect}} of the review task `name`, empty for a clean change; refused when its file
    cannot be read."""
    path = home / "checks" / name / "seeds.toml"
    try:
        return tomllib.loads(path.read_text(encoding="utf-8"))
    except (OSError, tomllib.TOMLDecodeError) as e:
        raise prepare.Refused("%s: the seeds of %s are not told: %s" % (path, name, e)) from None


def laid(attempt, place, worktree, item):
    """The task's change laid over its worktree and committed, citing the item; the change as a diff."""
    shutil.copytree(attempt.home / "tasks" / attempt.task.name / "change", worktree, dirs_exist_ok=True)
    attempt_node.git(place, worktree, "add", "-A")
    title = re.search(r"(?m)^# (.+)$", (attempt.home / "tasks" / attempt.task.name / "item.md").read_text("utf-8"))
    attempt_node.git(place, worktree, "commit", "-q", "-m", title.group(1), "--trailer", "Item: %s" % item)
    return attempt_node.git(place, worktree, "show", "HEAD")


def submitted(program, place, task):
    """(the request of the review node, the reply it follows): the graph's own nodes run from the finish of `task` to
    the review's brief, each next request the one its route returned."""
    nodes = {n["operation"]: n for n in program.PROGRAM["nodes"]}
    request, because = {"operation": FINISH, "batch": place.batch, "task": task}, None
    for _ in range(STEPS):
        last = program.once(nodes[request["operation"]], request, because, {"batch": place.batch})
        because = program.followed(last)
        if last["refused"] or last["outcome"] != "done" or len(last["requests"]) != 1:
            break
        [request] = last["requests"]
        if request["operation"] == NODE:
            return request, because
        if "script command" not in (nodes[request["operation"]].get("invokes") or {}):
            break
    raise prepare.Fault("the change does not come to its review: %s ended %s: %s" % (
        last["node"], last["outcome"], last["refused"] or last["errors"] or last["reason"] or last["requests"]))


def reviewed(program, node, settings, request, because, timeout):
    """The reply of the node, run as the graph runs it, its findings kept where the brief names; None where its text is
    no reply the graph can read."""
    prompt = program.prompt(node, request, because)
    try:
        return program.run_agent(settings.get("agent") or node["invokes"]["plugin agent"], prompt, timeout=timeout,
                                 grants=node.get("grants"), keep=program.findings(because),
                                 model=settings.get("model") or node.get("model"))
    except ValueError:
        return None


def judged(attempt, place, said, call, seeds, trees, item):
    """The attempt's end, as {end, reason, asked, finish, seeds, found}: `found` is None when no findings were read."""
    end = {"end": "broken", "reason": None, "asked": False, "finish": None, "seeds": sorted(seeds), "found": None}
    why = call.broke()
    if why == "provider":
        return {**end, "end": attempt_node.PROVIDER, "reason": "provider failed"}
    outside = agent_call.reached(call.session, attempt.denied, place.folder.name)
    if outside:
        return {**end, "end": "reached outside", "reason": "; ".join(outside)}
    if why or not said or not said.get("text"):
        return {**end, "reason": why or agent_call.UNREAD}
    if said["outcome"] != "done":
        return {**end, "reason": "the review is %s" % said["outcome"]}
    try:
        _, findings, _ = batch_findings.parse_findings(said["text"], "reply", {item}, {item}, ())
    except batch_findings.Refused:
        return {**end, "reason": batch_findings.OUTSIDE}
    found = matched(findings, seeds, trees)
    missed = [s for s in sorted(seeds) if not any(s in f["seeds"] for f in found)]
    beyond = [f["finding"] for f in found if not f["seeds"]]
    reason = [*(["missed %s" % ", ".join(missed)] if missed else []),
              *(["%d beyond the seeds" % len(beyond)] if beyond else [])]
    return {**end, "end": "failed" if reason else "passed", "reason": "; ".join(reason) or None, "found": found}


def matched(findings, seeds, trees):
    """Each fix now finding as {finding: its number in the reply, seeds: those it matches, confirm, title, where, text},
    `trees` the folders its place may be told from, the one a bare path is in last."""
    out = []
    for number, f in enumerate(findings, 1):
        if f.triage != FIX:
            continue
        near = {s: away for s, held in seeds.items() if (away := distance(f.where, held, trees)) is not None}
        named = [s for s in near if re.search(seeds[s]["names"], "%s\n%s" % (f.title, f.body), re.IGNORECASE)]
        mine = list(near) if len(near) < 2 else named or [min(near, key=near.get)]
        out.append({"finding": number, "seeds": sorted(mine), "confirm": len(near) > 1 and len(named) != 1,
                    "title": f.title, "where": f.where, "text": f.body})
    return out


def distance(where, seed, trees):
    """The lines between the place nearest the seed that `where` tells and the seed, 0 within it; None when that is more
    than NEAR or none is in its file."""
    first, last = seed["lines"]
    away = [max(first - int(end or start), int(start) - last, 0) for path, start, end in PLACE.findall(where or "")
            if within(path, trees) == seed["file"]]
    return min((a for a in away if a <= NEAR), default=None)


def within(path, trees):
    """`path` as told from the folder of `trees` it is in, the innermost first."""
    whole = os.path.normpath(os.path.join(trees[-1], path))
    for tree in sorted(trees, key=len, reverse=True):
        if whole.startswith(tree + os.sep):
            return os.path.relpath(whole, tree)
    return whole


def told_file(ident, session):
    """The name of the file beside an attempt's reply that keeps its fix now findings with their text."""
    return "%s.%s.findings.json" % (ident, session)


def measures(plan, ends):
    """{arm: {recall, precision: [matched, of], seeds: {"<task> <seed>": [matched, of]}}} over the review tasks' judged
    attempts."""
    out = {}
    for arm in report.ARMS:
        mine = [e for e in ends if e["arm"] == arm and e["end"] in report.JUDGED and reviews(plan, e)]
        findings, seeds = [f for e in mine for f in e["found"] or []], {}
        for e in mine:
            hit = {s for f in e["found"] or [] for s in f["seeds"]}
            for seed in e["seeds"]:
                held = seeds.setdefault("%s %s" % (e["task"], seed), [0, 0])
                held[0], held[1] = held[0] + (seed in hit), held[1] + 1
        out[arm] = {"recall": [sum(h for h, _ in seeds.values()), sum(n for _, n in seeds.values())],
                    "precision": [sum(bool(f["seeds"]) for f in findings), len(findings)], "seeds": seeds}
    return out


def reviews(plan, end):
    return plan["tasks"][end["task"]]["unit"] == "review"


def text(plan, ends, replies):
    """What the evaluation says of its reviews, the baseline's figure first; `replies` is the folder of the replies."""
    arms = measures(plan, ends)

    def both(of):
        return " against ".join("%d/%d%s" % (a, n, " (%.0f%%)" % (100 * a / n) if n else "") for a, n in map(of, arms.values()))
    lines = ["%s: %s" % (k, both(lambda m, k=k: m[k])) for k in ("recall", "precision")]
    lines += ["seed %s: %s" % (s, both(lambda m, s=s: m["seeds"].get(s, [0, 0])))
              for s in sorted({s for m in arms.values() for s in m["seeds"]})]
    for title, wanted in (("beyond the seeds", lambda f: not f["seeds"]), ("to confirm", lambda f: f["confirm"])):
        for e in ends:
            chosen = [f for f in e.get("found") or [] if wanted(f)] if reviews(plan, e) else []
            if chosen:
                path = replies / told_file("%s.%s.%d" % (e["task"], e["arm"], e["attempt"]), e["session"])
                told = {f["finding"]: f for f in json.loads(path.read_text(encoding="utf-8"))}
                for f in chosen:
                    said = told[f["finding"]]
                    lines += ["", "%s: %s %s %d, finding %d%s" % (
                        title, e["task"], e["arm"], e["attempt"], f["finding"],
                        ", matched to %s" % ", ".join(f["seeds"]) if f["seeds"] else ""),
                        "%s, at %s" % (said["title"], said["where"] or "no place"), said["text"]]
    return "\n".join(lines) + "\n"


if __name__ == "__main__":
    kept = Path(sys.argv[1])
    print(text(*report.held(kept)[:2], kept / "replies"), end="")
