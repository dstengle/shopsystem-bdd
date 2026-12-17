"""scripts/run.py: an evaluation's file, its plan, the order of its attempts and the limit its spend keeps to."""
import json
import types

import prepare
import pytest
import run
from evaluation_world import World


@pytest.mark.parametrize("old, new, says", [
    ('attempts = 1\n', 'attempts = 0\n', "attempts"),
    ('tasks = ["greet"]\n', 'tasks = []\n', "tasks"),
    ('[variation]\nplugin = "HEAD"\n', '[variation]\nplugin = 3\n', "variation"),
    ('model = "sonnet"', 'colour = "red"', "variation.nodes.implementers.build"),
    ('[baseline]\nplugin = "HEAD"\n', '[baseline]\nplugin = "HEAD"\nnodes = 3\n', "baseline.nodes"),
    ('spend_limit = 10\n', 'spend_limit = 10\nextra = 1\n', "extra"),
])
def test_an_evaluation_out_of_form_is_refused(tmp_path, old, new, says):
    world = World(tmp_path)
    path = world.home / "evaluations" / "e.toml"
    path.write_text(path.read_text().replace(old, new))
    with pytest.raises(prepare.Refused, match=r"e\.toml: .*%s" % says.replace(".", r"\.")):
        run.evaluation(world.home, "e")


def test_a_task_of_a_unit_nobody_wrote_is_refused():
    with pytest.raises(prepare.Refused, match="no unit is called nothing"):
        run.unit("nothing")


def test_raising_the_attempts_keeps_the_order_of_the_rounds_before():
    plan = {"seed": 7, "tasks": {"a": {}, "b": {}, "c": {}}}
    assert run.order(plan, 3)[:6] == run.order(plan, 1) and len(run.order(plan, 3)) == 18


def test_another_folder_is_begun_only_when_asked(tmp_path):
    first = run.folder_of(tmp_path, "e", False)
    prepare.written(first / "plan.json", {})
    assert run.folder_of(tmp_path, "e", False) == first
    assert run.folder_of(tmp_path, "e", True).name == first.name + ".2"


def test_the_spend_never_passes_the_limit(tmp_path):
    """Attempts that each cost what they are counted at, two at once, under a limit of three of them."""
    task = prepare.Task("t", "u", "easy", False, 60, 1.0)
    arm = prepare.Arm("baseline", "c", {}, tmp_path)
    unit = types.SimpleNamespace(reserved=lambda t: t.budget,
                                 run=lambda attempt, folder: {"end": "passed", "reason": None, "cost": 1.0})
    schedule = run.Schedule(tmp_path, 3.0, 2, {"u": unit})
    schedule.run(prepare.Attempt(task, arm, k, tmp_path, ()) for k in range(1, 6))
    assert sorted(p.stem for p in (tmp_path / "attempts").glob("*.json")) == ["t.baseline.%d" % k for k in (1, 2, 3)]
    assert schedule.spent() == 3.0


def test_an_attempt_whose_provider_failed_is_tried_once_more_then_not_run(tmp_path):
    task = prepare.Task("t", "u", "easy", False, 60, 1.0)
    unit = types.SimpleNamespace(reserved=lambda t: 0.0,
                                 run=lambda attempt, folder: {"end": "provider failed", "reason": None, "cost": 0.1})
    run.Schedule(tmp_path, 3.0, 1, {"u": unit}).run([prepare.Attempt(task, prepare.Arm("b", "c", {}, tmp_path), 1,
                                                                     tmp_path, ())])
    [end] = [json.loads(p.read_text()) for p in (tmp_path / "attempts").glob("*.json")]
    assert end["end"] == "not run" and len(list((tmp_path / "spending").glob("*.json"))) == 2


def test_an_evaluation_that_changed_is_not_pooled_with_the_old_one(tmp_path, monkeypatch, capsys):
    world = World(tmp_path)
    assert world.run(monkeypatch, capsys)[0] == 0
    (world.home / "tasks" / "greet" / "item.md").write_text("changed\n")
    world.behave({})
    code, out, err = world.run(monkeypatch, capsys)
    assert code == 1 and "outcome: refused" in out and "begun with another" in err
