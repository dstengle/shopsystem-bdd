"""What an evaluation says: the figures of its attempts, the variation compared with the baseline, a verdict a measure
and the report's text.

    python3 evals/report.py <the evaluation's folder>

prints it again from the folder run.py keeps. `compared` takes the evaluation's plan and its attempts' ends as data,
so that every rule of a verdict is tested without a run.

Quality is the pass rate over the judged attempts (`JUDGED`): the difference of the arms' with Newcombe's 95% interval
of two Wilson intervals. Cost and time are the ratio of the arms' means with a 95% interval of resampling the attempts
of each task in each arm. A verdict is `better`, `worse`, `holds` (quality alone: the interval includes 0 and stays
above minus the margin) or `inconclusive`, and every verdict is inconclusive while a task has fewer than LEAST judged
attempts in an arm or more than one in ten of an arm's attempts were not run.

Every attempt planned is told, under its end or as not started; none is left out. No prompt and no reply's text is in a
report, so that it can be kept as a record. Standard library only."""
import json
import math
import random
import statistics
import sys
from pathlib import Path

ARMS = ("baseline", "variation")
JUDGED = ("passed", "failed", "broken", "reached outside")
NOT_RUN, NOT_STARTED = "not run", "not started"
LEAST = 5
NOT_RUN_SHARE = 0.10
Z = statistics.NormalDist().inv_cdf(0.975)
RESAMPLES = 5000
BETTER, WORSE, HOLDS, INCONCLUSIVE = "better", "worse", "holds", "inconclusive"
TOKENS = ("output_tokens", "new_input_tokens", "cache_read_tokens")


def wilson(passed, n):
    """Wilson's 95% interval of a rate of `passed` in `n`."""
    rate, spread = passed / n, Z * Z / n
    middle = (rate + spread / 2) / (1 + spread)
    half = Z * math.sqrt(rate * (1 - rate) / n + spread / (4 * n)) / (1 + spread)
    return max(0.0, middle - half), min(1.0, middle + half)


def newcombe(base, varied):
    """(the difference of the rates of `varied` and `base`, each (passed, n), its lower end, its upper end)."""
    (p1, n1), (p2, n2) = varied, base
    (l1, u1), (l2, u2) = wilson(p1, n1), wilson(p2, n2)
    r1, r2 = p1 / n1, p2 / n2
    return (r1 - r2, r1 - r2 - math.sqrt((r1 - l1) ** 2 + (u2 - r2) ** 2),
            r1 - r2 + math.sqrt((u1 - r1) ** 2 + (r2 - l2) ** 2))


def quality(low, high, margin):
    """The verdict of a difference's interval, the margin as a share."""
    if low > 0:
        return BETTER
    if high < 0:
        return WORSE
    return HOLDS if low > -margin else INCONCLUSIVE


def ratio(base, varied, seed):
    """(the ratio of the mean of `varied` to that of `base`, its lower end, its upper end), each {task: [figure]}, by
    resampling within each task; None when an arm has none or the baseline's mean is 0."""
    def mean(groups):
        held = [x for g in groups for x in g]
        return sum(held) / len(held) if held else 0.0
    if not mean(base.values()) or not any(varied.values()):
        return None
    pick = random.Random(seed)
    found = []
    for _ in range(RESAMPLES):
        below = mean(pick.choices(g, k=len(g)) for g in base.values() if g)
        if below:
            found.append(mean(pick.choices(g, k=len(g)) for g in varied.values() if g) / below)
    found.sort()
    return (mean(varied.values()) / mean(base.values()), found[int(0.025 * len(found))],
            found[min(len(found) - 1, int(0.975 * len(found)))])


def planned(plan, ends):
    """Every attempt of the plan, in its order, each as its end holds it, else as one not started."""
    held = {(e["task"], e["arm"], e["attempt"]): e for e in ends}
    return [held.get((task, arm, k)) or {"task": task, "arm": arm, "attempt": k, "end": NOT_STARTED, "reason": None}
            for task in plan["tasks"] for arm in ARMS for k in range(1, plan["attempts"] + 1)]


def compared(plan, ends):
    """The evaluation's figures: {attempts, arms, quality, cost, time, why}; `why` says why every verdict is
    inconclusive, when a rule makes it so."""
    attempts = planned(plan, ends)
    judged = {arm: {t: [a for a in attempts if (a["arm"], a["task"]) == (arm, t) and a["end"] in JUDGED]
                    for t in plan["tasks"]} for arm in ARMS}
    arms, why = {}, []
    for arm in ARMS:
        mine = [a for group in judged[arm].values() for a in group]
        passed, cost = sum(a["end"] == "passed" for a in mine), sum(a["cost"] for a in mine)
        due = {d: [a for a in mine if plan["tasks"][a["task"]]["question_due"] is d] for d in (True, False)}
        finished = [a for a in mine if a.get("finish")]
        arms[arm] = {"judged": len(mine), "passed": passed, "cost": cost,
                     "cost for each passed attempt": cost / passed if passed else None,
                     "asked where due": [sum(a["asked"] for a in due[True]), len(due[True])],
                     "asked where not due": [sum(a["asked"] for a in due[False]), len(due[False])],
                     "finish accepted": [sum(a["finish"] == "accepted" for a in finished), len(finished)],
                     **{k: sum(a.get(k) or 0 for a in mine) for k in TOKENS}}
        few = [t for t, group in judged[arm].items() if len(group) < LEAST]
        if few:
            why.append("fewer than %d judged attempts of %s in the %s" % (LEAST, ", ".join(few), arm))
        lost = sum(a["arm"] == arm and a["end"] == NOT_RUN for a in attempts)
        if lost > NOT_RUN_SHARE * plan["attempts"] * len(plan["tasks"]):
            why.append("%d attempts of the %s not run" % (lost, arm))
    out = {"attempts": attempts, "arms": arms, "why": why, "quality": None, "cost": None, "time": None}
    if all(arms[a]["judged"] for a in ARMS):
        away, low, high = newcombe(*((arms[a]["passed"], arms[a]["judged"]) for a in ARMS))
        out["quality"] = {"difference": away, "low": low, "high": high,
                          "verdict": INCONCLUSIVE if why else quality(low, high, plan["margin"] / 100)}
        for name, key in (("cost", "cost"), ("time", "seconds")):
            found = ratio(*({t: [a[key] for a in g] for t, g in judged[arm].items()} for arm in ARMS), plan["seed"])
            if found:
                word = BETTER if found[2] < 1 else WORSE if found[1] > 1 else INCONCLUSIVE
                out[name] = {"ratio": found[0], "low": found[1], "high": found[2],
                             "verdict": INCONCLUSIVE if why else word}
    return out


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
            rows.append([task, arm, "%d/%d" % (sum(a["end"] == "passed" for a in mine), len(mine)),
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
    if found["quality"]:
        q = found["quality"]
        lines.append("pass rate %s against %s: %+.0f points (%+.0f to %+.0f), margin %g: %s" % (
            *("%d/%d" % (arms[a]["passed"], arms[a]["judged"]) for a in ARMS), 100 * q["difference"],
            100 * q["low"], 100 * q["high"], plan["margin"], q["verdict"]))
        for name in ("cost", "time"):
            r = found[name]
            lines.append("%s ratio %.2f (%.2f to %.2f): %s" % (name, r["ratio"], r["low"], r["high"], r["verdict"])
                         if r else "%s ratio: none to take: %s" % (name, INCONCLUSIVE))
    else:
        lines.append("no arm to compare: %s" % INCONCLUSIVE)
    lines += ["every verdict is %s: %s" % (INCONCLUSIVE, w) for w in found["why"]]
    lines.append("cost for each passed attempt: %s against %s" % tuple(
        dollars(arms[a]["cost for each passed attempt"]) for a in ARMS))
    for name in ("asked where due", "asked where not due", "finish accepted"):
        lines.append("%s: %s against %s" % (name, *("%d/%d" % tuple(arms[a][name]) for a in ARMS)))
    for title, kinds in (("not passed", JUDGED[1:]), (NOT_RUN, (NOT_RUN,)), (NOT_STARTED, (NOT_STARTED,))):
        mine = [a for a in attempts if a["end"] in kinds]
        if mine:
            lines += ["", "%s:" % title] + ["- %s %s %d%s" % (
                a["task"], a["arm"], a["attempt"],
                ": " + ", ".join(x for x in (a["end"], a["reason"]) if x) if kinds != (NOT_STARTED,) else "")
                for a in mine]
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
