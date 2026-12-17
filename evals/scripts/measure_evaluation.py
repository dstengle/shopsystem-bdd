"""The verdicts of an evaluation: its variation compared with its baseline by quality, cost and duration (capability
evaluations; the operation `evaluations.compare`, withheld from the CLI: scripts/report.py calls it).

`compared` takes the standard tasks and the attempts as data. A standard task, by its name, is `question_due`: whether
it calls for a question. An attempt is

- `task`, `arm` (one of ARMS) and `attempt`, which one it is;
- `state`: FINISHED, BROKEN or NOT_RUN;
- of one finished, `passed`, whether what it left is all that its task's hidden check asks, and `asked`, whether it has
  a question, and optionally `question`, the question it asked;
- of one that ran, `cost` in dollars and `seconds`;
- of one not run, `tried` when it was to start and could not (a provider that failed), and not left out by a limit.

Quality is the difference of the arms' pass rates with Newcombe's 95% interval of two Wilson intervals; cost and duration
the ratio of the arms' means with a 95% interval of resampling the attempts of each task in each arm. Standard library
only."""
import math
import random
import statistics

ARMS = ("baseline", "variation")
FINISHED, BROKEN, NOT_RUN = "finished", "broken", "not run"
PASSED, NOT_PASSED = "passed", "not passed"
BETTER, WORSE, HOLDS, INCONCLUSIVE = "better", "worse", "holds", "inconclusive"
LEAST = 5       # attempts of a standard task in an arm, below which every verdict is inconclusive
NOT_RUN_SHARE = 0.10        # of an arm's attempts, tried and not run, above which every verdict is inconclusive
Z = statistics.NormalDist().inv_cdf(0.975)
RESAMPLES = 5000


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


def of_difference(low, high, margin):
    """The standing a difference's interval gives quality, the margin as a share."""
    if low > 0:
        return BETTER
    if high < 0:
        return WORSE
    return HOLDS if low > -margin else INCONCLUSIVE


def of_ratio(low, high):
    """The standing a ratio's interval gives cost or duration."""
    return BETTER if high < 1 else WORSE if low > 1 else INCONCLUSIVE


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


def result(tasks, attempt):
    """Whether the attempt counts as passed: a broken one does not, and a finished one does where it meets the hidden
    check of its task and asked just where a question is due; None of one not run, which counts for nothing."""
    if attempt["state"] == NOT_RUN:
        return None
    if attempt["state"] == BROKEN:
        return NOT_PASSED
    rightly = bool(attempt["asked"]) == tasks[attempt["task"]]["question_due"]
    return PASSED if attempt["passed"] and rightly else NOT_PASSED


def unsettled(tasks, attempts, ran):
    """Why every verdict is inconclusive, one reason a rule of an arm; `ran` is {arm: {task: its attempts that ran}}."""
    why = []
    for arm in ARMS:
        few = [t for t, group in ran[arm].items() if len(group) < LEAST]
        if few:
            why.append("fewer than %d judged attempts of %s in the %s" % (LEAST, ", ".join(few), arm))
        mine = [a for a in attempts if a["arm"] == arm]
        lost = sum(a["state"] == NOT_RUN and bool(a.get("tried")) for a in mine)
        if lost > NOT_RUN_SHARE * len(mine):
            why.append("%d attempts of the %s not run" % (lost, arm))
    return why


def reviewed(tasks, attempts):
    """{arm: {recall, precision}}, each [held, of], of the attempts that ran of the standard tasks whose unit is
    `review`: an attempt's `seeds` are its planted findings and its `found` its fix now findings, each with the `seeds`
    it holds (None where its reply was not read, so that it holds none). None where no task's unit is `review`."""
    if not any(t.get("unit") == "review" for t in tasks.values()):
        return None
    out = {}
    for arm in ARMS:
        mine = [a for a in attempts if a["arm"] == arm and a["state"] != NOT_RUN
                and tasks[a["task"]].get("unit") == "review"]
        found = [f for a in mine for f in a.get("found") or []]
        hit = [{x for f in a.get("found") or [] for x in f["seeds"]} for a in mine]
        held = [s in h for a, h in zip(mine, hit) for s in a.get("seeds") or []]
        out[arm] = {"recall": [sum(held), len(held)], "precision": [sum(bool(f["seeds"]) for f in found), len(found)]}
    return out


def confirmed(tasks, attempts):
    """[{task, arm, attempt, question, result}] of each attempt that asked where its task calls for a question, in
    their order: a pattern cannot judge what a question means, so the person confirms its check's answer."""
    return [{k: a.get(k) for k in ("task", "arm", "attempt", "question", "result")} for a in attempts
            if a["state"] != NOT_RUN and a.get("asked") and tasks[a["task"]]["question_due"]]


def compared(tasks, attempts, margin, seed):
    """The variation compared with the baseline: {attempts, named, questions, why, quality, cost, duration, review}.

    `attempts` are those given, in their order, each with its `result`; `named` those of them broken or not run;
    `questions` each question asked where one is due, with its attempt's result (`confirmed`); `why`
    the reasons every verdict is inconclusive, none when no rule makes it so. `quality` is {verdict, difference, low,
    high} and `cost` and `duration` {verdict, ratio, low, high}, the verdict alone where the attempts give no figure.
    `review` is the recall and the precision of each arm (`reviewed`). `margin` is in points; `seed` the
    resampling's."""
    attempts = [{**a, "result": result(tasks, a)} for a in attempts]
    ran = {arm: {t: [a for a in attempts if (a["arm"], a["task"]) == (arm, t) and a["state"] != NOT_RUN]
                 for t in tasks} for arm in ARMS}
    why = unsettled(tasks, attempts, ran)
    out = {"attempts": attempts, "named": [a for a in attempts if a["state"] != FINISHED],
           "questions": confirmed(tasks, attempts), "why": why,
           "review": reviewed(tasks, attempts),
           **{measure: {"verdict": INCONCLUSIVE} for measure in ("quality", "cost", "duration")}}
    groups = [[a for g in ran[arm].values() for a in g] for arm in ARMS]
    if not all(groups):
        return out
    away, low, high = newcombe(*((sum(a["result"] == PASSED for a in mine), len(mine)) for mine in groups))
    out["quality"] = {"difference": away, "low": low, "high": high,
                      "verdict": INCONCLUSIVE if why else of_difference(low, high, margin / 100)}
    for measure, key in (("cost", "cost"), ("duration", "seconds")):
        found = ratio(*({t: [a[key] for a in g] for t, g in ran[arm].items()} for arm in ARMS), seed)
        if found:
            out[measure] = {"ratio": found[0], "low": found[1], "high": found[2],
                            "verdict": INCONCLUSIVE if why else of_ratio(*found[1:])}
    return out
