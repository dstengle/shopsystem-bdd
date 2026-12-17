"""What an evaluation says: the figures of its attempts, the variation compared with the baseline, a verdict a measure
and the report's text.

    python3 scripts/report.py <the evaluation's folder>

prints it again from the folder an evaluation's run keeps. `compared` takes the evaluation's plan and its attempts' ends
as data, so that every rule of a verdict is tested without a run.

The verdicts are measure_evaluation's (the capability evaluations), given each end as the state of an attempt
(`STATES`): one that reached outside has no result to judge, so it is broken, and one not started was not run. An
attempt passes where its hidden check passed it and it asked just where a question is due; of those not passed, one
that asked where a question is due and whose check failed is told apart.

Every attempt planned is told, under its end or as not started; none is left out. No prompt and no reply's text is in a
report, so that it can be kept as a record, but each question asked where one is due, named with its attempt's result
for the person to confirm, since a pattern cannot judge what a question means."""
import json
import statistics
import sys
from pathlib import Path

import measure_evaluation
from measure_evaluation import ARMS, INCONCLUSIVE, PASSED, newcombe, ratio  # noqa: F401  (the rule's, read here too)

JUDGED = ("passed", "failed", "broken", "reached outside")
NOT_RUN, NOT_STARTED = "not run", "not started"
STATES = {"passed": measure_evaluation.FINISHED, "failed": measure_evaluation.FINISHED,
          "broken": measure_evaluation.BROKEN, "reached outside": measure_evaluation.BROKEN,
          NOT_RUN: measure_evaluation.NOT_RUN, NOT_STARTED: measure_evaluation.NOT_RUN}
TOKENS = ("output_tokens", "new_input_tokens", "cache_read_tokens")


def planned(plan, ends):
    """Every attempt of the plan, in its order, each as its end holds it, else as one not started."""
    held = {(e["task"], e["arm"], e["attempt"]): e for e in ends}
    return [held.get((task, arm, k)) or {"task": task, "arm": arm, "attempt": k, "end": NOT_STARTED, "reason": None}
            for task in plan["tasks"] for arm in ARMS for k in range(1, plan["attempts"] + 1)]


def compared(plan, ends):
    """The evaluation's figures: {attempts, arms, questions, quality, cost, time, why}; `why` says why every verdict is
    inconclusive, when a rule makes it so, and `questions` names each question asked where one is due."""
    found = measure_evaluation.compared(
        plan["tasks"], [{**a, "state": STATES[a["end"]], "passed": a["end"] == "passed", "tried": a["end"] == NOT_RUN}
                        for a in planned(plan, ends)], plan["margin"], plan["seed"])
    arms = {}
    for arm in ARMS:
        mine = [a for a in found["attempts"] if a["arm"] == arm and a["end"] in JUDGED]
        passed, cost = sum(a["result"] == PASSED for a in mine), sum(a["cost"] for a in mine)
        due = {d: [a for a in mine if plan["tasks"][a["task"]]["question_due"] is d] for d in (True, False)}
        finished = [a for a in mine if a.get("finish")]
        arms[arm] = {"judged": len(mine), "passed": passed, "cost": cost,
                     "cost for each passed attempt": cost / passed if passed else None,
                     "asked where due": [sum(a["asked"] for a in due[True]), len(due[True])],
                     "asked where not due": [sum(a["asked"] for a in due[False]), len(due[False])],
                     "finish accepted": [sum(a["finish"] == "accepted" for a in finished), len(finished)],
                     **{k: sum(a.get(k) or 0 for a in mine) for k in TOKENS}}
    return {"attempts": found["attempts"], "arms": arms, "questions": found["questions"], "why": found["why"],
            "quality": found["quality"],
            "cost": found["cost"], "time": found["duration"], "review": found["review"]}


def varied(plan):
    """What the arms differ in, as words: the plugin's commit, then each setting of a node."""
    base, other = (plan["arms"][a] for a in ARMS)
    out = []
    if base["commit"] != other["commit"]:
        out.append("plugin %s -> %s" % (base["commit"][:9], other["commit"][:9]))
    for node in sorted({*base["nodes"], *other["nodes"]}):
        for key in ("agent", "model", "effort"):
            a, b = (arm["nodes"].get(node, {}).get(key) for arm in (base, other))
            if a != b:
                out.append("%s, %s %s -> %s" % (node, key, a or "the node's own", b or "the node's own"))
    return out


def dollars(x):
    return "none" if x is None else "$%.4f" % x if x < 0.1 else "$%.2f" % x


def seconds(x):
    return "%.0f s" % x


def spread(values, said):
    """`median (least-greatest)` of the figures that are known."""
    held = [v for v in values if v is not None]
    return "%s (%s-%s)" % tuple(said(f(held)) for f in (statistics.median, min, max)) if held else "unknown"


def table(plan, attempts):
    rows = [["task", "arm", "pass", "asked", "finish", "cost: median (least-greatest)", "time", "requests"]]
    for task in plan["tasks"]:
        for arm in ARMS:
            mine = [a for a in attempts if (a["task"], a["arm"]) == (task, arm) and a["end"] in JUDGED]
            done = [a for a in mine if a.get("finish")]
            rows.append([task, arm, "%d/%d" % (sum(a["result"] == PASSED for a in mine), len(mine)),
                         str(sum(a["asked"] for a in mine)),
                         "%d/%d" % (sum(a["finish"] == "accepted" for a in done), len(done)),
                         spread([a["cost"] for a in mine], dollars), spread([a["seconds"] for a in mine], seconds),
                         spread([a.get("requests") for a in mine], lambda n: "%g" % n)])
    wide = [max(len(r[k]) for r in rows) for k in range(len(rows[0]))]
    return ["  ".join(x.ljust(w) for x, w in zip(r, wide)).rstrip() for r in rows]


def text(plan, ends, spent):
    """The report."""
    found = compared(plan, ends)
    attempts, arms = found["attempts"], found["arms"]
    count = {e: sum(a["end"] == e for a in attempts) for e in (*JUDGED, NOT_RUN, NOT_STARTED)}
    changes = varied(plan)
    commits = sorted({plan["arms"][a]["commit"][:9] for a in ARMS})
    head = "; ".join(changes) or "the arms do not differ"
    if len(changes) > 1:
        head = "the arms differ in %d settings: %s" % (len(changes), head)
    lines = ["%s: %s, at %s; sample %s" % (plan["evaluation"], head, " and ".join(commits), plan["sample"][:9]),
             "%d attempts planned: %d judged, %d not run, %d not started; spent $%.2f of $%.2f"
             % (len(attempts), sum(count[e] for e in JUDGED), count[NOT_RUN], count[NOT_STARTED], spent,
                plan["spend_limit"]),
             "ends: %s" % ", ".join("%d %s" % (count[e], e) for e in count), "", *table(plan, attempts), ""]
    if "difference" in found["quality"]:
        q = found["quality"]
        lines.append("pass rate %s against %s: %+.0f points (%+.0f to %+.0f), margin %g: %s" % (
            *("%d/%d" % (arms[a]["passed"], arms[a]["judged"]) for a in ARMS), 100 * q["difference"],
            100 * q["low"], 100 * q["high"], plan["margin"], q["verdict"]))
        for name in ("cost", "time"):
            r = found[name]
            lines.append("%s ratio %.2f (%.2f to %.2f): %s" % (name, r["ratio"], r["low"], r["high"], r["verdict"])
                         if "ratio" in r else "%s ratio: none to take: %s" % (name, INCONCLUSIVE))
    else:
        lines.append("no arm to compare: %s" % INCONCLUSIVE)
    lines += ["every verdict is %s: %s" % (INCONCLUSIVE, w) for w in found["why"]]
    lines.append("cost for each passed attempt: %s against %s" % tuple(
        dollars(arms[a]["cost for each passed attempt"]) for a in ARMS))
    for name in ("asked where due", "asked where not due", "finish accepted"):
        lines.append("%s: %s against %s" % (name, *("%d/%d" % tuple(arms[a][name]) for a in ARMS)))
    for name in ("recall", "precision") if found["review"] else ():
        lines.append("%s of the reviews: %s against %s" % (name, *("%d/%d" % tuple(found["review"][a][name])
                                                                 for a in ARMS)))
    for title, told in (("not passed", lambda a: a["end"] in JUDGED and a["result"] != PASSED),
                        ("of those, asked where a question is due, though the check failed",
                         lambda a: a["end"] == "failed" and a["asked"] and plan["tasks"][a["task"]]["question_due"]),
                        (NOT_RUN, lambda a: a["end"] == NOT_RUN), (NOT_STARTED, lambda a: a["end"] == NOT_STARTED)):
        mine = [a for a in attempts if told(a)]
        if mine:
            lines += ["", "%s:" % title] + ["- %s %s %d%s" % (
                a["task"], a["arm"], a["attempt"],
                ": " + ", ".join(x for x in (a["end"], a["reason"]) if x) if a["end"] != NOT_STARTED else "")
                for a in mine]
    if found["questions"]:
        lines += ["", "asked where a question is due, for the person to confirm:"] + [
            "- %s %s %d: %s: %s" % (q["task"], q["arm"], q["attempt"], q["result"],
                                    " / ".join((q["question"] or "unknown").splitlines()))
            for q in found["questions"]]
    return "\n".join(lines) + "\n"


def record(plan, ends, spent):
    """The body of the record an evaluation is kept as: the report, then every attempt as JSON."""
    data = {**plan, "spent": round(spent, 4),
            "ends": [{k: v for k, v in e.items() if k != "finish said"} for e in planned(plan, ends)]}
    return ("In each `against`, the baseline's figure comes first and the variation's second.\n\n```text\n%s```\n\n"
            "## Every attempt\n\n```json\n%s\n```\n" % (text(plan, ends, spent), json.dumps(data, indent=1)))


def held(folder):
    """(the plan, the attempts' ends, the dollars spent) an evaluation's folder keeps."""
    def rows(name):
        return [json.loads(p.read_text()) for p in sorted((folder / name).glob("*.json"))]
    return (json.loads((folder / "plan.json").read_text()), rows("attempts"),
            sum(r.get("cost") or 0.0 for r in rows("spending")))


if __name__ == "__main__":
    print(text(*held(Path(sys.argv[1]))), end="")
