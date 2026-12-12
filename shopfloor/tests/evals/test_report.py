"""What an evaluation's report says (i1460): the verdict of each measure at the numbers of attempts and passes the rule
turns at, every verdict inconclusive on few attempts or many not run, every planned attempt told under one end, and a
record with no reply's text."""
import json

import pytest
from evaluation_world import MODULES

report = MODULES["report"]


def plan(tasks=1, attempts=20, margin=20):
    arm = {"plugin": "main", "commit": "c" * 40}
    return {"evaluation": "e", "seed": 7, "sample": "s" * 40, "attempts": attempts, "spend_limit": 15, "margin": margin,
            "tasks": {"t%d" % k: {"question_due": k == 2} for k in range(1, tasks + 1)},
            "arms": {"baseline": {**arm, "nodes": {"implementers.build": {"model": "opus"}}},
                     "variation": {**arm, "nodes": {"implementers.build": {"model": "haiku"}}}}}


def end(arm, k, what="passed", task="t1", **more):
    return {"task": task, "arm": arm, "attempt": k, "end": what, "reason": None, "asked": False, "finish": "accepted",
            "cost": 0.5 if arm == "baseline" else 0.1, "seconds": 60 + k, "requests": 10, **more}


def ends(n, passed=None, other=None):
    """`n` attempts of t1 an arm: the baseline's all passed but `passed`'s rest, the variation's likewise."""
    counts = {"baseline": n if passed is None else passed, "variation": n if other is None else other}
    return [end(a, k, "passed" if k <= counts[a] else "failed") for a in report.ARMS for k in range(1, n + 1)]


def verdict(n, margin=20, **counts):
    return report.compared(plan(attempts=n, margin=margin), ends(n, **counts))["quality"]["verdict"]


@pytest.mark.parametrize(("n", "half", "screens", "changes"), [
    (12, 0.242, "inconclusive", "inconclusive"), (20, 0.161, "holds", "inconclusive"), (35, 0.099, "holds", "holds")])
def test_all_passing_holds_from_20_attempts_to_screen_and_35_to_change_a_default(n, half, screens, changes):
    away, low, high = report.newcombe((n, n), (n, n))
    assert (away, round(low, 3), round(high, 3)) == (0, -half, half)
    assert (verdict(n, 20), verdict(n, 10)) == (screens, changes)


def test_a_variation_is_worse_from_15_passes_of_20_down_and_inconclusive_from_16():
    assert [verdict(20, other=k) for k in (14, 15, 16, 19, 20)] == ["worse", "worse", "inconclusive", "inconclusive",
                                                                  "holds"]
    assert verdict(20, passed=15) == "better" and verdict(20, passed=16) == "holds"


def test_fewer_than_5_judged_attempts_of_a_task_in_an_arm_make_every_verdict_inconclusive():
    few = [e for e in ends(20) if (e["arm"], e["attempt"]) < ("variation", 5)]
    for given, said in ((ends(20), ("holds", "better")), (few, ("inconclusive", "inconclusive"))):
        found = report.compared(plan(), given)
        assert (found["quality"]["verdict"], found["cost"]["verdict"]) == said
    assert found["why"] == ["fewer than 5 judged attempts of t1 in the variation"]
    many = [end(a, k, task=t) for a in report.ARMS for t, n in (("t1", 20), ("t2", 4)) for k in range(1, n + 1)]
    assert report.compared(plan(tasks=2), many)["quality"]["verdict"] == "inconclusive"


def test_more_than_one_in_ten_attempts_not_run_make_every_verdict_inconclusive():
    def lost(k):
        return [{**e, "end": "not run"} if e["arm"] == "baseline" and e["attempt"] <= k else e for e in ends(20)]
    assert report.compared(plan(), lost(2))["cost"]["verdict"] == "better"
    found = report.compared(plan(), lost(3))
    assert {found[m]["verdict"] for m in ("quality", "cost", "time")} == {"inconclusive"}
    assert found["why"] == ["3 attempts of the baseline not run"] and found["arms"]["baseline"]["judged"] == 17


def test_cost_and_time_are_judged_by_the_ratio_of_the_means():
    found = report.compared(plan(), ends(20))
    assert found["cost"]["ratio"] == pytest.approx(0.2) and found["cost"]["verdict"] == "better"
    assert found["time"]["low"] < 1 < found["time"]["high"] and found["time"]["verdict"] == "inconclusive"
    dearer = [{**e, "cost": 1.0} if e["arm"] == "variation" else e for e in ends(20)]
    assert report.compared(plan(), dearer)["cost"]["verdict"] == "worse"
    assert report.ratio({"t1": [0.0]}, {"t1": [1.0]}, 7) is None


def test_an_arm_is_charged_for_its_failures():
    arms = report.compared(plan(), ends(20, other=10))["arms"]
    assert arms["baseline"]["cost for each passed attempt"] == pytest.approx(0.5)
    assert arms["variation"]["cost for each passed attempt"] == pytest.approx(0.2)
    assert report.compared(plan(), ends(20, other=0))["arms"]["variation"]["cost for each passed attempt"] is None


def test_every_planned_attempt_is_told_under_one_end():
    kinds = ["passed", "failed", "broken", "reached outside", "not run"]
    given = [end("baseline", k, what, reason="why %d" % k) for k, what in enumerate(kinds, 1)]
    found = report.compared(plan(attempts=6), given)
    assert len(found["attempts"]) == 12 and sum(e["end"] == "not started" for e in found["attempts"]) == 7
    assert (found["arms"]["baseline"]["judged"], found["arms"]["baseline"]["passed"]) == (4, 1)
    assert found["arms"]["baseline"]["cost"] == pytest.approx(2.0)
    said = report.text(plan(attempts=6), given, 2.5)
    assert "12 attempts planned: 4 judged, 1 not run, 7 not started; spent $2.50 of $15.00" in said
    for line in ("- t1 baseline 2: failed, why 2", "- t1 baseline 3: broken, why 3",
                 "- t1 baseline 4: reached outside, why 4", "- t1 baseline 5: not run, why 5", "- t1 baseline 6",
                 "- t1 variation 1"):
        assert line in said.splitlines()


def test_the_report_begins_with_what_the_arms_differ_in():
    assert report.text(plan(), ends(20), 1).startswith("e: implementers.build, model opus -> haiku, at ccccccccc; sample")
    two = plan()
    two["arms"]["variation"]["nodes"]["implementers.build"]["effort"] = "low"
    two["arms"]["variation"]["commit"] = "d" * 40
    assert report.text(two, ends(20), 1).startswith("e: the arms differ in 3 settings: plugin ccccccccc -> ddddddddd; ")


def test_where_a_question_is_due_it_is_counted_apart():
    given = [end(a, k, task=t, asked=t == "t2") for a in report.ARMS for t in ("t1", "t2") for k in range(1, 6)]
    arms = report.compared(plan(tasks=2, attempts=5), given)["arms"]
    assert arms["variation"]["asked where due"] == [5, 5] and arms["variation"]["asked where not due"] == [0, 5]


def test_the_record_holds_every_attempt_as_json():
    body = report.record(plan(attempts=5), [end("baseline", 1, **{"finish said": ["a long refusal"]})], 0.5)
    data = json.loads(body.split("```json\n")[1].split("```")[0])
    assert len(data["ends"]) == 10 and data["spent"] == 0.5 and "a long refusal" not in body


def test_a_question_where_one_is_due_is_not_passed_and_is_told_apart_when_its_check_failed():
    given = [end(a, k, "failed" if (a, k) == ("variation", 1) else "passed", task="t2", asked=True, finish=None,
                 **({"reason": "test_x"} if k == 1 else {})) for a in report.ARMS for k in range(1, 6)]
    two = plan(tasks=2, attempts=5)
    assert report.compared(two, given)["arms"]["variation"]["passed"] == 4
    said = report.text(two, given, 1).splitlines()
    for title in ("not passed:", "of those, asked where a question is due, though the check failed:"):
        at = said.index(title)
        assert said[at + 1:at + 3] in (["- t2 variation 1: failed, test_x"], ["- t2 variation 1: failed, test_x", ""])
