"""One attempt of the unit `node`: the node `implementers.build` of the arm's program run once on its task, then judged.

`run` (what run.py calls of every unit, `attempt_<unit>.py`) takes a prepare.Attempt, the ledger its agents' spend is
kept in and the folder its files are kept in, and returns the attempt's end with its figures; `reserved` is what the
attempt is counted at while it runs.

The node gets what a live one gets: the next request the shop's routing returns after the batch is resumed, the prompt
the program writes of it, and the program's own `run_agent` with the node's grants. The evaluation's settings stand
over the node's agent, agent model and effort. What the node's build earns is then read once, with no repair: whether
the shop's finish accepts it, and whether the hidden check passes.

The hidden check is `checks/<task>/check.py` of the evaluations' home, run by pytest once the agent has ended, in a
process that is told by its environment:

- SHOP_EVAL_WORKTREE: the task's finished worktree;
- SHOP_EVAL_BASE: the commit the worktree was at before the agent started;
- SHOP_EVAL_REPLY: a JSON file of the node's reply, its `outcome`, `reason` and `question`.

An end is one of (`ENDS`): `passed`, the hidden check passed (where a question is due, it reads the question); `failed`;
`broken`, no reply to judge or a refusal that is no question; `reached outside`, a tool call that names a folder the
agent may not read; and, for run.py, `provider failed`."""
import json
import re
import subprocess
import sys

import agent_call
import prepare

NODE, RESUME = "implementers.build", "batches.resume"
ENDS = ("passed", "failed", "broken", "reached outside")
PROVIDER = "provider failed"
QUESTION = "open question"
CHECK_TIMEOUT = 300


def reserved(task):
    """The dollars the attempt is counted at while it runs: its one agent's budget."""
    return task.budget


def run(attempt, ledger, folder):
    with prepare.opened(attempt) as place:
        program = prepare.program(attempt, place)
        settings = attempt.arm.nodes.get(NODE, {})
        program.subprocess = calls = agent_call.Calls(ledger, attempt, place, settings.get("effort"))
        node = next(n for n in program.PROGRAM["nodes"] if n["operation"] == NODE)
        request, because = requested(program, place)
        worktree = worktree_of(place, request["branch"])
        base = git(place, worktree, "rev-parse", "HEAD").strip()
        said = built(program, node, settings, request, because, attempt.task.timeout)
        call = calls.last
        kept(folder, attempt, call, git(place, worktree, "status", "--porcelain") + git(place, worktree, "diff", base))
        end = judged(attempt, place, said, call, worktree, base, request["task"])
        return {**call.figures(), **end, **({"folder": str(place.folder)} if attempt.keep else {})}


def requested(program, place):
    """(the next request of the build node, the reply it follows), as the program gets them: the batch resumed by the
    program, and the shop's route asked what follows."""
    node = next(n for n in program.PROGRAM["nodes"] if n["operation"] == RESUME)
    said = program.run_script(node["invokes"]["script command"], [place.batch])
    way = program.routed(RESUME, said, None, {"batch": place.batch}, "resume")
    found = [r for r in way.get("requests") or [] if r["operation"] == NODE]
    if said["outcome"] != "done" or len(found) != 1:
        raise prepare.Fault("%s is not resumed to one build: %s" % (place.batch, way.get("refused") or said["reason"]))
    return found[0], program.followed({"id": "resume", "node": RESUME, **said})


def given(settings):
    """The agent, agent model and effort the evaluation's settings give a node, each only where they do."""
    return {k: settings[k] for k in ("agent", "model", "effort") if settings.get(k)}


def choices(program, node, settings):
    """{agent, model, effort} as the program's `run_agent` takes them: what the program gives the node, the evaluation's
    settings over it. A version of the graph that compiles its models in takes no effort: agent_call gives it."""
    if not hasattr(program, "chosen"):
        return {"agent": settings.get("agent") or node["invokes"]["plugin agent"],
                "model": settings.get("model") or node.get("model")}
    return {**program.chosen(node), **given(settings)}


def built(program, node, settings, request, because, timeout):
    """The reply of the node, run as the program runs it; None where its text is no reply the program can read."""
    prompt = program.prompt(node, request, because)
    try:
        return program.run_agent(prompt=prompt, timeout=timeout, grants=node.get("grants"),
                                 **choices(program, node, settings))
    except ValueError:
        return None


def judged(attempt, place, said, call, worktree, base, task):
    """The attempt's end, as {end, reason, asked, finish}."""
    end = {"end": "broken", "reason": None, "asked": False, "finish": None}
    why = call.broke()
    if why == "provider":
        return {**end, "end": PROVIDER, "reason": "provider failed"}
    outside = agent_call.reached(call.session, attempt.denied, place.folder.name)
    if outside:
        return {**end, "end": "reached outside", "reason": "; ".join(outside)}
    outcome = (said or {}).get("outcome")
    content = (said or {}).get("content") if isinstance((said or {}).get("content"), dict) else {}
    asked = outcome == "refused" and said["reason"] == QUESTION and bool(str(content.get("question") or "").strip())
    if why or not content:
        return {**end, "reason": why or agent_call.UNREAD}
    if outcome != "done" and not asked:
        return {**end, "reason": "a refusal that is no question" if outcome == "refused" else
                "an outcome that is neither done nor refused"}
    if asked and not attempt.task.question_due:
        return {**end, "end": "failed", "reason": "asked where no question is due", "asked": True}
    if not asked:
        done = prepare.shop(place, "work", "batch", "done", place.batch, task)
        end["finish"] = "accepted" if done.get("outcome") == "done" else "refused"
        end["finish said"] = [e.get("reason") for e in done.get("errors") or []]
    failed = checked(attempt, place, content, worktree, base)
    return {**end, "end": "failed" if failed else "passed", "reason": failed, "asked": asked}


def checked(attempt, place, reply, worktree, base):
    """The names of the hidden check's tests that failed, None when it passed; a check that cannot be run is a fault."""
    path = attempt.home / "checks" / attempt.task.name / "check.py"
    told = place.folder / "reply.json"
    told.write_text(json.dumps({k: reply.get(k) for k in ("outcome", "reason", "question")}), encoding="utf-8")
    env = prepare.environment({**place.env, "SHOP_EVAL_WORKTREE": worktree, "SHOP_EVAL_BASE": base,
                               "SHOP_EVAL_REPLY": str(told)})
    words = [sys.executable, "-m", "pytest", "-q", "-rfE", "--tb=no", "-p", "no:cacheprovider", "-c", "/dev/null",
             "--rootdir", str(path.parent), "--confcutdir", str(path.parent), str(path)]
    try:
        done = subprocess.run(words, cwd=place.folder, env=env, capture_output=True, text=True, timeout=CHECK_TIMEOUT)
    except subprocess.TimeoutExpired:
        return "the hidden check did not end in %d s" % CHECK_TIMEOUT
    if done.returncode == 0:
        return None
    failed = re.findall(r"(?m)^(?:FAILED|ERROR) \S*?::(\S+)", done.stdout)
    if done.returncode != 1 or not failed:
        raise prepare.Fault("the hidden check %s is not run: %s" % (path, (done.stdout + done.stderr).strip()[-600:]))
    return ", ".join(failed)


def git(place, worktree, *words):
    return prepare.ran(["git", *words], worktree, env=prepare.environment(place.env))


def worktree_of(place, branch):
    """The worktree of the attempt's checkout that is on `branch`."""
    path = None
    for line in git(place, place.notes, "worktree", "list", "--porcelain").splitlines():
        if line.startswith("worktree "):
            path = line[len("worktree "):]
        elif line == "branch refs/heads/%s" % branch:
            return path
    raise prepare.Fault("no worktree is on %s" % branch)


def kept(folder, attempt, call, diff):
    """The agent's whole reply and the change it left, kept beside the attempt's end."""
    folder.mkdir(parents=True, exist_ok=True)
    (folder / ("%s.%s.reply.txt" % (attempt.ident, call.session))).write_text(call.out + call.err, encoding="utf-8")
    (folder / ("%s.%s.diff" % (attempt.ident, call.session))).write_text(diff, encoding="utf-8")
