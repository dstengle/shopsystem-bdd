"""The driver setting and the driving instruction (batches r428-r431, r458, r459, shop r28, i1475, i1548) where the scenarios do not
reach: a driver setting out of the form refused before a batch is laid and never read as the batch workflow, the setting
set by its bare name, the instruction's command as a shell reads it, and no instruction from a graph run whose batch is
no longer one to drive."""
import json
import shlex
import sys
import tomllib

import batch_graph_run
import batch_instruction
import batch_plan
import batch_start
import delivery_settings
import driver_setting
import graph_library
import pytest
from backlog_testing import git
from batch_driving import GRAPH_RUNNER, WORKFLOW
from plumbing import layout, plugin_home
from plumbing.shop_refused import Refused


def settings(root, text):
    path = layout.located(root).delivery
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(text, encoding="utf-8")


@pytest.mark.parametrize("installed", [True, False])
@pytest.mark.parametrize("text, driver", [("", None), ('[batch]\npush = ""\n', None),
                                          ('[batch]\ndriver = "batch-workflow"\n', WORKFLOW),
                                          ('[batch]\ndriver = "graph-runner"\n', GRAPH_RUNNER)])
def test_the_chosen_driver_is_the_settings_else_by_whether_the_graph_library_is_installed(
        tmp_path, monkeypatch, text, driver, installed):
    monkeypatch.setattr(graph_library, "installed", lambda: installed)
    git(tmp_path, "init", "-q")
    settings(tmp_path, text)
    expected = driver or (GRAPH_RUNNER if installed else WORKFLOW)
    assert driver_setting.chosen(tmp_path) == expected
    told = batch_instruction.opened(tmp_path, "batch-7")
    assert told[0].startswith("driving instruction: %s: " % expected)
    assert told[1:] == ([] if driver or installed else [batch_instruction.LACKING])
    assert driver_setting.problem(tomllib.loads(text)) is None and delivery_settings.problems(text) == []


@pytest.mark.parametrize("value", ['"graph runner"', '""', "3", '["graph-runner"]'])
def test_a_driver_out_of_the_form_is_refused_before_a_batch_is_laid(tmp_path, monkeypatch, value):
    monkeypatch.setattr(batch_start, "next_name", lambda _root: pytest.fail("a batch is laid"))
    text = "[batch]\ndriver = %s\n" % value
    settings(tmp_path, text)
    with pytest.raises(Refused) as refused:
        batch_start._build(tmp_path, "main", None)
    assert refused.value.names == ["driver setting:batch.driver"]
    assert delivery_settings.problems(text) == ["batch.driver"]


def test_the_driver_is_set_by_its_bare_name_and_no_other_is(tmp_path, monkeypatch):
    monkeypatch.setattr(delivery_settings.shop_files, "committed", lambda *given: given[-1]())
    delivery_settings.set_setting(tmp_path, "batch.driver", "graph-runner")
    assert driver_setting.chosen(tmp_path) == GRAPH_RUNNER
    with pytest.raises(Refused) as refused:
        delivery_settings.set_setting(tmp_path, "batch.driver", "graph")
    assert refused.value.names == ["setting value:graph"]
    assert driver_setting.chosen(tmp_path) == GRAPH_RUNNER


def test_the_graph_runner_s_request_is_one_command_a_shell_reads_whole(tmp_path):
    root = tmp_path / "a folder"
    root.mkdir()
    git(root, "init", "-q")
    request = batch_instruction.of(root, "batch-7", GRAPH_RUNNER)["request"]
    words = shlex.split(request.split("`")[1])
    assert words[1:] == [str(plugin_home.script("shop")), "--root", str(root.resolve()), "work", "batch", "run",
                         "batch-7", "--graph-runner"]


def test_the_graph_runner_s_request_names_the_interpreter_the_graph_library_was_looked_for_in(tmp_path, monkeypatch):
    looked_in = []
    monkeypatch.setattr(graph_library, "installed", lambda: looked_in.append(sys.executable) or True)
    git(tmp_path, "init", "-q")
    python = tmp_path / ".venv" / "bin" / "python"      # the project's own, which is not asked
    python.parent.mkdir(parents=True)
    python.touch()
    [told] = batch_instruction.opened(tmp_path, "batch-7")
    assert [shlex.split(told.split("`")[1])[0]] == looked_in


def test_the_batch_workflow_s_request_leaves_the_directives_and_the_tag_to_the_session(tmp_path):
    request = batch_instruction.of(tmp_path, "batch-7", WORKFLOW)["request"]
    args = json.loads(request[request.index("{"):request.rindex("}") + 1])["args"]
    assert args == {"batch": "batch-7", "root": str(tmp_path.resolve()), "scripts": str(plugin_home.SCRIPTS),
                    "directives": batch_instruction.DIRECTIVES, "tag": batch_instruction.TAG}


@pytest.mark.parametrize("outcome, status, told", [
    ("refused", "building", True), ("broken", "in-review", True), ("refused", "abandoned", False),
    ("broken", "awaiting-merge", False), ("done", "awaiting-merge", False)])
def test_a_graph_run_refused_or_broken_leaves_the_batch_to_the_batch_workflow_while_there_is_one_to_drive(
        tmp_path, monkeypatch, outcome, status, told):
    git(tmp_path, "init", "-q")
    batch = batch_plan.Batch("batch-1", "batch/x/batch-1", "building", "main", "0" * 40, "batch-1", None)
    monkeypatch.setattr(batch_plan, "find", lambda *_: batch)
    monkeypatch.setattr(graph_library, "installed", lambda: True)
    monkeypatch.setattr(batch_graph_run, "compiled", lambda *_: tmp_path / "graph.py")

    def ended(*_):
        batch.status = status
        return tmp_path / "graph-run-1.json", {"outcome": outcome, "reason": "why"}
    monkeypatch.setattr(batch_graph_run, "run", ended)
    response = batch_graph_run.driven(tmp_path, "batch-1")
    assert response.outcome == outcome and ("driving instruction" in response.content) is told
    said = batch_graph_run.text(response)
    assert ("driving instruction: batch-workflow: run the Workflow tool with {" in said) is told
