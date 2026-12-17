"""One attempt of the unit `graph`: a standard batch of the sample product run by the arm's shop program, `work batch
run <batch>`, from its entry to its end, then judged; its cost, tokens, sessions and time read from the node runs of
the batch's run log (run_log), with the agent models and efforts they ran on and the acceptance of the batch's last
finish (`acceptance`). The arm's node settings stand in the sample's delivery settings file (prepare's).

`run` and `reserved` are what run.py calls of every unit. A standard batch is a task whose folder holds, beside
`item.md`, its other items, each in a file of its id (`i4.md`), all ready: the shop opens one batch of them. `budget`
of its task.toml is the dollars one agent may spend, the attempt being counted at AGENTS times that; `timeout` the
seconds the whole run may take, after which the shop program and every agent it started are ended, and the seconds
each agent may take, after which evals' wrapper kills it (agent_call); the end keeps each agent it started
(`processes`).

The shop program refusing the run with no graph run named is a toolchain it misses, LangGraph among them: the
evaluation is refused, naming what it names.

Its hidden check (hidden_check's) runs once the run has ended, told beside its own:

- SHOP_EVAL_WORKTREE: the worktree of the batch's branch, every delivered item gathered there;
- SHOP_EVAL_BASE: the commit the branch left `main` at;
- SHOP_EVAL_REPLY: the run's `outcome` and `reason`, and the `question` its agents asked;
- SHOP_EVAL_ITEMS: {item: {"status", "question"}} as JSON, the question the one an agent asked of it, else null.

The attempt's provider failed (`provider failed`, which run.py tries once more) where a node run that did not end done
tells a provider's failure (`PROVIDER`). Else it is `broken` where the run has no end to judge: its time was reached,
or it was refused with no question asked; `reached outside` where an agent's tool call named a folder it may not read,
naming each transcript and its tool call."""
import contextlib
import json
import re
from pathlib import Path

import agent_call
import hidden_check
import prepare
import run_log
import shop_program
import transcripts

AGENTS = 4     # the agents' budgets an attempt is counted at
FINISH = "batches.finish"
QUESTION = "open question"
TIMED_OUT = "the time limit was reached"
PROVIDER_FAILED = "provider failed"     # the end run.py tries once more
# the reason of a node run whose agent's provider did not answer it
PROVIDER = re.compile(r"overloaded|rate.?limit|usage limit|hit your (\w+ )?limit|/login|invalid api key|oauth|"
                      r"authenticat|credit balance|api error: (5\d\d|429|40[138]|connection)|connection error|unable to connect|"
                      r"econn|enotfound|etimedout|eai_again|fetch failed|socket hang up", re.IGNORECASE)


def reserved(task):
    """The dollars the attempt is counted at while it runs."""
    return AGENTS * task.budget


def run(attempt, folder):
    with opened(attempt) as (place, items):
        said, halted = ran(place, attempt.task.timeout)
        if said is not None and said.get("outcome") == "refused" and not (said.get("content") or {}).get("graph run"):
            raise prepare.Refused("the shop program of %s does not run %s, for want of its toolchain: %s" % (
                attempt.arm.name, place.batch, "; ".join(told(e) for e in said.get("errors") or []) or "no reason"))
        entries = run_log.read(run_log.located(said, place.notes, place.batch))
        state = final(said)
        kept(folder, attempt, place, said, state)
        end = judged(attempt, place, items, entries, said, state, halted)
        return {"batch": place.batch, **run_log.figures(entries, attempt.task.budget), **end,
                "processes": agent_call.processes(place.folder), **({"folder": str(place.folder)} if attempt.keep else {})}


def told(error):
    names = [str(n) for n in error.get("names") or []]
    return "%s%s" % (error.get("reason"), " (%s)" % ", ".join(names) if names else "")


def ran(place, timeout):
    """(the shop program's answer to the batch's run, whether it was ended at its time): None for an answer ended."""
    try:
        return shop_program.shop(place, "work", "batch", "run", place.batch, timeout=timeout), False
    except prepare.TimedOut:
        return None, True


@contextlib.contextmanager
def opened(attempt):
    """(the attempt's Place, the ids of its items), one batch of every item of the task open."""
    items = list(prepare.items(attempt.home, attempt.task.name))
    with prepare.opened(attempt) as place:
        out = [i for i in items if item(place, i)["status"] != "in-batch"]
        if out:
            raise prepare.Fault("the batch of the task %s leaves out %s" % (attempt.task.name, ", ".join(out)))
        yield place, items


def item(place, name):
    """The item `name` as the attempt's shop shows it."""
    said = shop_program.shop(place, "work", "show", name)
    held = (said.get("content") or {}).get("item") if isinstance(said.get("content"), dict) else None
    if not held:
        raise prepare.Fault("the item %s is not shown: %s" % (name, said.get("errors")))
    return held


def final(said):
    """The final state of the graph run the shop program's answer names, {} where it names none."""
    path = ((said or {}).get("content") or {}).get("graph run") if isinstance((said or {}).get("content"), dict) \
        else None
    try:
        held = json.loads(Path(path).read_text(encoding="utf-8")) if path else {}
    except (OSError, ValueError):
        held = {}
    return held if isinstance(held, dict) else {}


def asked_of(state):
    """{item: the question an agent asked of it}, of the run's node runs."""
    found = {}
    for r in state.get("runs") or []:
        content = r.get("content") if isinstance(r.get("content"), dict) else {}
        question = str(content.get("question") or "").strip()
        if r.get("outcome") == "refused" and r.get("reason") == QUESTION and question:
            found[(r.get("request") or {}).get("item")] = question
    return found


def judged(attempt, place, items, entries, said, state, halted):
    """The attempt's end, as {end, reason, asked, question, finish, acceptance}; `question` the questions asked, `finish`
    accepted where the shop's finish refused no task, `acceptance` the response of its last finish."""
    finishes = [e for e in entries if e.get("operation") == FINISH]
    asked = asked_of(state)
    end = {"end": "broken", "reason": None, "asked": bool(asked), "question": "\n".join(asked.values()) or None,
           "acceptance": acceptance_of(finishes),
           "finish": None if not finishes else "accepted" if {e.get("outcome") for e in finishes} == {"done"}
           else "refused"}
    unjudged = unjudgeable(attempt, place, entries)
    if unjudged:
        return {**end, **unjudged}
    if halted:
        return {**end, "reason": TIMED_OUT}
    if asked and not attempt.task.question_due:
        return {**end, "end": "failed", "reason": "asked where no question is due"}
    if said.get("outcome") != "done" and not asked:     # a question due is given to the check whatever the run's end
        why = "; ".join(told(e) for e in said.get("errors") or []) or str(state.get("reason"))
        return {**end, "reason": "the run ended %s: %s" % (said.get("outcome"), why)}
    statuses = {i: {"status": item(place, i)["status"], "question": asked.get(i)} for i in items}
    reply = {"outcome": said.get("outcome"), "reason": state.get("reason"), "question": "\n".join(asked.values()) or None}
    base = hidden_check.git(place, place.notes, "merge-base", "main", place.batch).strip()
    why = hidden_check.checked(attempt, place, reply, hidden_check.worktree_of(place, place.batch), base,
                               {"SHOP_EVAL_ITEMS": json.dumps(statuses)})
    return {**end, "end": "failed" if why else "passed", "reason": why}


def unjudgeable(attempt, place, entries):
    """{end, reason} of an attempt no check judges, of its node runs `entries`: its provider failed, or an agent's
    tool call reached outside; None else."""
    failed = {str(e.get("reason")) for e in entries
              if e.get("outcome") != "done" and PROVIDER.search(str(e.get("reason") or ""))}
    if failed:
        return {"end": PROVIDER_FAILED, "reason": "; ".join(sorted(failed))}
    outside = {x for e in entries if e.get("session")
               for x in transcripts.reached(e["session"], attempt.denied, place.folder.name)}
    if outside:
        return {"end": "reached outside", "reason": "; ".join(sorted(outside))}
    return None


def acceptance_of(finishes):
    """The acceptance of the batch: the outcome and the reasons of the response of the last of its finishes, None
    where it was never finished."""
    if not finishes:
        return None
    last = finishes[-1]
    return {"outcome": last.get("outcome"), "reasons": [str(last["reason"])] if last.get("reason") else []}


def kept(folder, attempt, place, said, state):
    """The shop program's answer, the state the graph ended with and the change on each branch of the batch, kept
    beside the attempt's end."""
    folder.mkdir(parents=True, exist_ok=True)
    (folder / (attempt.ident + ".run.json")).write_text(json.dumps({"answer": said, "final": state}, indent=2,
                                                                   default=str) + "\n", encoding="utf-8")
    branches = hidden_check.git(place, place.notes, "for-each-ref", "--format=%(refname:short)",
                                "refs/heads/%s*" % place.batch).split()
    (folder / (attempt.ident + ".diff")).write_text("".join(
        "# %s\n%s" % (b, hidden_check.git(place, place.notes, "diff", "main...%s" % b)) for b in branches),
        encoding="utf-8")
