"""One attempt of the unit `review`: the review of a change already made, run by the arm's shop program for the
attempt's batch, its review findings held against the planted findings of the task's hidden check. Nothing of the shop
is imported.

A review task's folder holds, beside `task.toml` and `item.md`, `change/`: its prepared change, the files of a change
that builds the item, laid over the worktree of the batch's task `t1` and committed for the item as the agent that
built it would have (`laid`). The shop program then finishes the batch, `work batch done <batch> t1`; a change it
refuses is a fault of the task, since what the shop catches says nothing of a reviewer: the evaluation is refused,
naming the standard task. The review node, `reviews.review` (`NODE`), is run alone for the batch, `work batch node`, as
attempt_node runs a node, on the arm's node settings; its reply, the content of its node run, is read by the shop
program in the findings form, `work batch findings --reply <file>`.

`checks/<task>/seeds.toml` holds the task's planted findings, none for a clean change: a table each, with its `file`,
its `lines` (the first and the last) and its `names`, the words, as a regular expression, it is told by. A review
finding whose triage is `fix now` holds a planted finding it borders, its place in the planted finding's file and within
NEAR lines of it; one that borders several holds each it mentions, and the nearest where it mentions none, and is to
confirm (named) unless it mentions one alone. measure_evaluation's `reviewed` makes the recall and the precision of each
arm of the ends.

An attempt is `passed` when no planted finding is missed and no fix now finding holds none. Its other ends are
attempt_node's, and a reply outside the findings form is `broken`. The end keeps, of each fix now finding, its number in
the reply, the planted findings it holds and whether it is to confirm; its title, place and text are kept beside, in
`<ident>.findings.json` (`told_file`), and named in what the run prints (`text`), never in the report's record."""
import json
import os
import re
import shutil
import tomllib

import agent_call
import attempt_graph
import attempt_node
import hidden_check
import prepare
import run_log
import shop_program

NODE = "reviews.review"
FIX = "fix now"
NEAR = 3
PLACE = re.compile(r"([^\s,;:`()]+):(\d+)(?:\s*[-–]\s*(\d+))?")
OUTSIDE = "the reply is outside the findings form"


def reserved(task):
    """The dollars the attempt is counted at while it runs: its one agent's budget."""
    return task.budget


def run(attempt, folder):
    seeds = seeds_of(attempt.home, attempt.task.name)
    with attempt_graph.opened(attempt) as (place, items):
        item = next(iter(items))
        worktree = hidden_check.worktree_of(place, attempt_node.branch_of(place, item))
        change, files = laid(attempt, place, worktree, item)
        finished(attempt, place)
        said, halted = reviewed(place, attempt.task)
        content = (said or {}).get("content") if isinstance((said or {}).get("content"), dict) else {}
        if said is not None and said.get("outcome") == "refused" and not content.get("node runs"):
            raise prepare.Refused("the shop program of %s does not run %s for %s, for want of its toolchain: %s" % (
                attempt.arm.name, NODE, place.batch,
                "; ".join(attempt_graph.told(e) for e in said.get("errors") or []) or "no reason"))
        entries = run_log.read(attempt_node.located(content, place))
        kept(folder, attempt, said, change)
        end = judged(attempt, place, entries, replied(content), halted, seeds, [worktree, str(place.notes)])
        if end["found"] is not None:
            prepare.written(folder / told_file(attempt.ident), end["found"])
            end["found"] = [{k: f[k] for k in ("finding", "seeds", "confirm")} for f in end["found"]]
        return {"batch": place.batch, "change": files, **run_log.figures(entries, attempt.task.budget), **end,
                "processes": agent_call.processes(place.folder), **({"folder": str(place.folder)} if attempt.keep else {})}


def seeds_of(home, name):
    """{name: {file, lines, names}} of the planted findings of the review task `name`; refused when its file cannot be
    read."""
    path = home / "checks" / name / "seeds.toml"
    try:
        return tomllib.loads(path.read_text(encoding="utf-8"))
    except (OSError, tomllib.TOMLDecodeError) as e:
        raise prepare.Refused("%s: the planted findings of the standard task %s are not told: %s" % (path, name, e)) \
            from None


def laid(attempt, place, worktree, item):
    """(the commit as a diff, its files): the task's prepared change laid over the worktree and committed for `item`."""
    task = attempt.home / "tasks" / attempt.task.name
    shutil.copytree(task / "change", worktree, dirs_exist_ok=True)
    hidden_check.git(place, worktree, "add", "-A")
    title = re.search(r"(?m)^# (.+)$", (task / "item.md").read_text(encoding="utf-8"))
    hidden_check.git(place, worktree, "commit", "-q", "-m", title.group(1) if title else item,
                     "--trailer", "Item: %s" % item)
    files = hidden_check.git(place, worktree, "show", "--name-only", "--format=", "HEAD").split()
    return hidden_check.git(place, worktree, "show", "HEAD"), sorted(files)


def finished(attempt, place):
    """The batch finished by the shop program; refused, naming the standard task, where the shop refuses its change."""
    said = shop_program.shop(place, "work", "batch", "done", place.batch, attempt_node.TASK)
    if said.get("outcome") != "done":
        raise prepare.Refused("the shop program of %s refuses the prepared change of the standard task %s: %s" % (
            attempt.arm.name, attempt.task.name,
            "; ".join(attempt_graph.told(e) for e in said.get("errors") or []) or said.get("outcome")))


def reviewed(place, task):
    """(the shop program's answer to the review node's run, whether it was ended at its time)."""
    try:
        return shop_program.shop(place, "work", "batch", "node", "--node", NODE, "--request", place.batch,
                                 timeout=task.timeout), False
    except prepare.TimedOut:
        return None, True


def replied(content):
    """The review's reply, {outcome, reason, text}, of the last node run of the response; its text None where it has
    none."""
    runs = [r for r in content.get("node runs") or [] if isinstance(r, dict)]
    last = runs[-1] if runs else {}
    told = last.get("content")
    text = told.get("reply") if isinstance(told, dict) else told
    return {"outcome": last.get("outcome"), "reason": last.get("reason"),
            "text": text if isinstance(text, str) and text.strip() else None}


def read(place, text):
    """The review findings of the reply `text`, as the shop program reads it in the findings form; None where it
    refuses it."""
    path = place.folder / "review-reply.md"
    path.write_text(text, encoding="utf-8")
    said = shop_program.shop(place, "work", "batch", "findings", "--reply", str(path))
    found = (said.get("content") or {}).get("findings") if isinstance(said.get("content"), dict) else None
    return found if said.get("outcome") == "returned" and isinstance(found, list) else None


def judged(attempt, place, entries, reply, halted, seeds, trees):
    """The attempt's end, as {end, reason, asked, finish, seeds, found}: `found` None when no findings were read."""
    end = {"end": "broken", "reason": None, "asked": False, "finish": "accepted", "seeds": sorted(seeds),
           "found": None}
    unjudged = attempt_graph.unjudgeable(attempt, place, entries)
    if unjudged:
        return {**end, **unjudged}
    if halted:
        return {**end, "reason": attempt_graph.TIMED_OUT}
    if reply["outcome"] != "done" or reply["text"] is None:
        return {**end, "reason": "the review's reply ended %s: %s" % (reply["outcome"], reply["reason"])}
    findings = read(place, reply["text"])
    if findings is None:
        return {**end, "reason": OUTSIDE}
    found = matched(findings, seeds, trees)
    missed = [s for s in sorted(seeds) if not any(s in f["seeds"] for f in found)]
    beyond = [f["finding"] for f in found if not f["seeds"]]
    reason = [*(["missed %s" % ", ".join(missed)] if missed else []),
              *(["%d beyond the planted findings" % len(beyond)] if beyond else [])]
    return {**end, "end": "failed" if reason else "passed", "reason": "; ".join(reason) or None, "found": found}


def matched(findings, seeds, trees):
    """Each fix now finding as {finding: its number in the reply, seeds: the planted findings it holds, confirm, title,
    where, text}; `trees` the folders its place may be told from, the one a bare path is in last."""
    out = []
    for number, f in enumerate(findings, 1):
        if not isinstance(f, dict) or f.get("triage") != FIX:
            continue
        title, where, body = (str(f.get(k) or "") for k in ("title", "where", "body"))
        near = {s: away for s, held in seeds.items() if (away := distance(where, held, trees)) is not None}
        mentioned = [s for s in seeds if re.search(seeds[s]["names"], "%s\n%s" % (title, body), re.IGNORECASE)]
        named = [s for s in mentioned if s in near]
        mine = list(near) if len(near) < 2 else named or [min(near, key=near.get)]
        out.append({"finding": number, "seeds": sorted(mine), "confirm": len(near) > 1 and len(mentioned) != 1,
                    "title": title, "where": where or None, "text": body})
    return out


def distance(where, seed, trees):
    """The lines between the place `where` tells nearest the planted finding and it, 0 within it; None when that is
    more than NEAR or none is in its file."""
    first, last = seed["lines"]
    away = [max(first - int(end or start), int(start) - last, 0) for path, start, end in PLACE.findall(where)
            if within(path, trees) == seed["file"]]
    return min((a for a in away if a <= NEAR), default=None)


def within(path, trees):
    """`path` as told from the folder of `trees` it is in, the innermost first."""
    whole = os.path.normpath(os.path.join(trees[-1], path))
    for tree in sorted(trees, key=len, reverse=True):
        if whole.startswith(tree + os.sep):
            return os.path.relpath(whole, tree)
    return whole


def told_file(ident):
    """The name of the file beside an attempt's reply that keeps its fix now findings with their text."""
    return "%s.findings.json" % ident


def kept(folder, attempt, said, change):
    """The shop program's answer to the review and the prepared change committed, kept beside the attempt's end."""
    folder.mkdir(parents=True, exist_ok=True)
    (folder / (attempt.ident + ".run.json")).write_text(json.dumps({"answer": said}, indent=2, default=str) + "\n",
                                                       encoding="utf-8")
    (folder / (attempt.ident + ".diff")).write_text(change, encoding="utf-8")


def text(plan, ends, replies):
    """The lines naming each fix now finding that holds no planted finding and each to confirm, with its title, place
    and text; `replies` is the folder of the replies."""
    lines = []
    for title, wanted in (("beyond the planted findings", lambda f: not f["seeds"]),
                          ("to confirm", lambda f: f["confirm"])):
        for e in ends:
            chosen = [f for f in e.get("found") or [] if wanted(f)] \
                if plan["tasks"][e["task"]].get("unit") == "review" else []
            if not chosen:
                continue
            path = replies / told_file("%s.%s.%d" % (e["task"], e["arm"], e["attempt"]))
            told = {f["finding"]: f for f in json.loads(path.read_text(encoding="utf-8"))}
            for f in chosen:
                said = told[f["finding"]]
                lines += ["", "%s: %s %s %d, finding %d%s" % (
                    title, e["task"], e["arm"], e["attempt"], f["finding"],
                    ", held to %s" % ", ".join(f["seeds"]) if f["seeds"] else ""),
                    "%s, at %s" % (said["title"], said["where"] or "no place"), said["text"]]
    return "\n".join(lines) + "\n" if lines else ""
