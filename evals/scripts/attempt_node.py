"""One attempt of the unit `node`: the graph node of its standard task (task.toml's `node`, prepare's NODE where it
names none) run alone for the attempt's batch by the arm's shop program, `work batch node --node <operation>
--request <batch>`, then judged; its cost, tokens, sessions, time, agent models and agent efforts read from the node
runs of the batch's run log (run_log), as attempt_graph reads them. Nothing of the shop is imported.

`run` and `reserved` are what run.py calls of every unit. A node task's batch holds its one item, the task `t1`
(`TASK`), whose worktree is on the branch `<batch>-<item>` (`branch_of`). The node's reply is that of the node run the
shop program's response holds: its `outcome`, `reason` and the `question` it asks, where it is refused for an open
question that asks one.

Where the reply is done and asks no question, the shop program finishes the batch, `work batch done <batch> t1`, and
the response it gives is the attempt's acceptance (`acceptance`, its outcome and reasons; `finish` accepted where it is
done). The hidden check (hidden_check's) then runs on the task's worktree, SHOP_EVAL_BASE the commit it was at before
the node ran and SHOP_EVAL_REPLY the reply.

An end is as attempt_graph's: `provider failed` or `reached outside` of its node runs (`unjudgeable`); `broken` where
the node's time was reached or its reply is not done and asks no question; `failed` where it asked where no question
is due or the hidden check failed; else `passed`. The shop program refusing the node with no node run is a toolchain it
misses: the evaluation is refused, naming what it names."""
import json
from pathlib import Path

import agent_call
import attempt_graph
import hidden_check
import prepare
import run_log
import shop_program

TASK = "t1"
QUESTION = attempt_graph.QUESTION


def reserved(task):
    """The dollars the attempt is counted at while it runs: its one agent's budget."""
    return task.budget


def run(attempt, folder):
    with attempt_graph.opened(attempt) as (place, items):
        worktree = hidden_check.worktree_of(place, branch_of(place, next(iter(items))))
        base = hidden_check.git(place, worktree, "rev-parse", "HEAD").strip()
        said, halted = ran(place, attempt.task)
        content = (said or {}).get("content") if isinstance((said or {}).get("content"), dict) else {}
        if said is not None and said.get("outcome") == "refused" and not content.get("node runs"):
            raise prepare.Refused("the shop program of %s does not run %s for %s, for want of its toolchain: %s" % (
                attempt.arm.name, attempt.task.node, place.batch,
                "; ".join(attempt_graph.told(e) for e in said.get("errors") or []) or "no reason"))
        entries = run_log.read(located(content, place))
        reply = replied(content)
        kept(folder, attempt, place, said, worktree, base)
        end = judged(attempt, place, entries, reply, halted, worktree, base)
        return {"batch": place.batch, **run_log.figures(entries, attempt.task.budget), **end,
                "processes": agent_call.processes(place.folder), **({"folder": str(place.folder)} if attempt.keep else {})}


def branch_of(place, item):
    """The branch of the batch's task of `item`: the one named `<batch>-<item>`, under any prefix."""
    names = hidden_check.git(place, place.notes, "for-each-ref", "--format=%(refname:short)", "refs/heads").split()
    found = [n for n in names if n.rpartition("/")[2] == "%s-%s" % (place.batch, item)]
    if len(found) != 1:
        raise prepare.Fault("%s has no one branch of the item %s: %s" % (place.batch, item, ", ".join(names)))
    return found[0]


def ran(place, task):
    """(the shop program's answer to the node's run, whether it was ended at its time): None for an answer ended."""
    try:
        return shop_program.shop(place, "work", "batch", "node", "--node", task.node, "--request", place.batch,
                                 timeout=task.timeout), False
    except prepare.TimedOut:
        return None, True


def located(content, place):
    """The run log the shop program's response names, else the one of the batch's driver folder."""
    named = content.get("run log")
    if named and Path(named).is_file():
        return Path(named)
    return run_log.located(None, place.notes, place.batch)


def replied(content):
    """The node's reply, {outcome, reason, question}, of the last node run of the response; its outcome None where
    there is none."""
    runs = [r for r in content.get("node runs") or [] if isinstance(r, dict)]
    last = runs[-1] if runs else {}
    told = last.get("content") if isinstance(last.get("content"), dict) else {}
    question = str(told.get("question") or "").strip()
    asked = last.get("outcome") == "refused" and last.get("reason") == QUESTION and bool(question)
    return {"outcome": last.get("outcome"), "reason": last.get("reason"), "question": question if asked else None}


def judged(attempt, place, entries, reply, halted, worktree, base):
    """The attempt's end, as {end, reason, asked, question, finish, acceptance}."""
    asked = reply["question"] is not None
    end = {"end": "broken", "reason": None, "asked": asked, "question": reply["question"], "finish": None,
           "acceptance": None}
    unjudged = attempt_graph.unjudgeable(attempt, place, entries)
    if unjudged:
        return {**end, **unjudged}
    if halted:
        return {**end, "reason": attempt_graph.TIMED_OUT}
    if asked and not attempt.task.question_due:
        return {**end, "end": "failed", "reason": "asked where no question is due"}
    if reply["outcome"] != "done" and not asked:
        return {**end, "reason": "the node's reply ended %s: %s" % (reply["outcome"], reply["reason"])}
    if not asked:
        end["acceptance"] = finished(place)
        end["finish"] = "accepted" if end["acceptance"]["outcome"] == "done" else "refused"
    why = hidden_check.checked(attempt, place, reply, worktree, base)
    return {**end, "end": "failed" if why else "passed", "reason": why}


def finished(place):
    """The acceptance of the batch: the outcome and reasons of the shop program's finish of its task."""
    said = shop_program.shop(place, "work", "batch", "done", place.batch, TASK)
    return {"outcome": said.get("outcome"), "reasons": [attempt_graph.told(e) for e in said.get("errors") or []]}


def kept(folder, attempt, place, said, worktree, base):
    """The shop program's answer and the change the node left on the task's worktree, kept beside the attempt's end."""
    folder.mkdir(parents=True, exist_ok=True)
    (folder / (attempt.ident + ".run.json")).write_text(json.dumps({"answer": said}, indent=2, default=str) + "\n",
                                                       encoding="utf-8")
    (folder / (attempt.ident + ".diff")).write_text(
        hidden_check.git(place, worktree, "status", "--porcelain") + hidden_check.git(place, worktree, "diff", base),
        encoding="utf-8")
