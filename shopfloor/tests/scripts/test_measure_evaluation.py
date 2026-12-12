"""measure_evaluation's thresholds (i1480): the interval each standing turns at, the margin of 20 and of 10 points, the
least attempts of a standard task, the share of attempts not run, and what counts in an arm's figures. The requirement
lines' own cases are the scenarios of features/evaluations.feature."""
import measure_evaluation as rule
import pytest

MEASURES = ("quality", "cost", "duration")


def attempt(arm, k, passed=True, task="t1", **more):
    return {"task": task, "arm": arm, "attempt": k, "state": "finished", "passed": passed, "asked": False,
            "cost": 0.5, "seconds": 60.0, **more}


def arms(n, base, varied, **more):
    """`n` attempts of t1 an arm, `base` and `varied` of them passed; `more` is of the variation's."""
    return [attempt("baseline", k, k <= base) for k in range(1, n + 1)] + [
        attempt("variation", k, k <= varied, **more) for k in range(1, n + 1)]


def compared(attempts, margin=20, due=False):
    tasks = {a["task"]: {"question_due": due} for a in attempts}
    return rule.compared(tasks, attempts, margin, 7)


def standings(found):
    return [found[m]["verdict"] for m in MEASURES]


def test_the_standing_of_a_difference_turns_at_0_and_at_minus_the_margin():
    assert [rule.of_difference(low, high, 0.2) for low, high in (
        (0.01, 0.3), (0, 0.3), (-0.3, -0.01), (-0.19, 0), (-0.2, 0.1), (-0.3, 0.1))] == [
        "better", "holds", "worse", "holds", "inconclusive", "inconclusive"]


def test_the_standing_of_a_ratio_turns_at_1():
    assert [rule.of_ratio(*ends) for ends in ((0.5, 0.99), (0.5, 1), (1, 1.5), (1.01, 1.5))] == [
        "better", "inconclusive", "inconclusive", "worse"]


@pytest.mark.parametrize(("n", "screens", "changes"), [
    (12, "inconclusive", "inconclusive"), (20, "holds", "inconclusive"), (35, "holds", "holds")])
def test_all_passing_holds_by_20_points_from_20_attempts_and_by_10_from_35(n, screens, changes):
    assert [compared(arms(n, n, n), margin)["quality"]["verdict"] for margin in (20, 10)] == [screens, changes]


def test_quality_is_worse_from_15_passes_of_20_down_and_better_the_other_way():
    assert [compared(arms(20, 20, k))["quality"]["verdict"] for k in (15, 16)] == ["worse", "inconclusive"]
    assert compared(arms(20, 15, 20))["quality"]["verdict"] == "better"


@pytest.mark.parametrize("arm", rule.ARMS)
def test_five_attempts_of_every_task_in_each_arm_settle_a_verdict_and_four_do_not(arm):
    whole = arms(5, 5, 0, cost=0.1, seconds=120.0)
    assert standings(compared(whole)) == ["worse", "better", "worse"] and compared(whole)["why"] == []
    short = [a for a in whole if (a["arm"], a["attempt"]) != (arm, 5)]
    assert standings(compared(short)) == ["inconclusive"] * 3
    other = [{**a, "task": "t2"} for a in short]       # few of one task are few, whatever the other has
    assert compared(whole + other)["why"] == ["fewer than 5 judged attempts of t2 in the %s" % arm]
    assert standings(compared(whole + other)) == ["inconclusive"] * 3


def test_an_attempt_not_run_is_no_attempt_of_its_task():
    lost = [{**a, "state": "not run"} if a["attempt"] == 5 else a for a in arms(5, 5, 0, cost=0.1)]
    found = compared(lost)
    assert standings(found) == ["inconclusive"] * 3 and [a["attempt"] for a in found["named"]] == [5, 5]
    assert [a["result"] for a in found["named"]] == [None, None]


def test_over_one_in_ten_of_an_arm_tried_and_not_run_make_every_verdict_inconclusive():
    def lost(k, **more):
        return compared([{**a, "state": "not run", **more} if a["arm"] == "baseline" and a["attempt"] <= k else a
                         for a in arms(20, 20, 0, cost=0.1, seconds=120.0)])
    assert standings(lost(2, tried=True)) == ["worse", "better", "worse"]
    assert standings(lost(3, tried=True)) == ["inconclusive"] * 3
    assert standings(lost(3)) == ["worse", "better", "worse"]      # left out by a limit


def test_a_broken_attempt_is_not_passed_whoever_passed_it_and_its_cost_counts():
    found = compared([{**a, "state": "broken"} if a["arm"] == "variation" else a for a in arms(20, 20, 20, cost=1.0)])
    assert found["quality"]["verdict"] == "worse" and found["cost"]["ratio"] == pytest.approx(2)
    assert len(found["named"]) == 20


@pytest.mark.parametrize(("due", "standing"), [(True, "better"), (False, "worse")])
def test_a_question_moves_quality_by_whether_one_is_due(due, standing):
    """The variation's attempts asked and the baseline's did not, every one judged passed."""
    assert compared(arms(20, 20, 20, asked=True), due=due)["quality"]["verdict"] == standing


@pytest.mark.parametrize(("due", "asked", "judged", "result"), [
    (True, True, True, "passed"), (True, True, False, "not passed"), (True, False, True, "not passed"),
    (True, False, False, "not passed"), (False, False, True, "passed"), (False, False, False, "not passed"),
    (False, True, True, "not passed"), (False, True, False, "not passed")])
def test_an_attempt_passes_where_its_check_is_met_and_it_asked_just_where_a_question_is_due(due, asked, judged, result):
    assert rule.result({"t1": {"question_due": due}}, attempt("variation", 1, judged, asked=asked)) == result


def test_an_arm_with_no_attempt_and_a_cost_of_nothing_are_inconclusive():
    assert standings(compared([attempt("baseline", k) for k in range(1, 21)])) == ["inconclusive"] * 3
    free = [{**a, "cost": 0.0} if a["arm"] == "baseline" else a for a in arms(20, 20, 20, seconds=120.0)]
    assert standings(compared(free)) == ["holds", "inconclusive", "worse"]
