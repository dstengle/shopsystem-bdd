"""The driving instruction (batches r466-r469, i1475, i1548, i1532) where the scenarios do not reach: the graph runner
named alone whatever the settings file holds, the missing graph library named with its installation, the setting of a
driver no longer in the delivery settings form, the instruction's command as a shell reads it, and no instruction from
a graph run however it ends."""
import shlex
import sys

import batch_graph_run
import batch_instruction
import batch_plan
import delivery_settings
import graph_library
import pytest
import tools_grammar
from backlog_testing import git
from batch_driving import GRAPH_RUNNER
from plumbing import layout, plugin_home
from plumbing.shop_refused import Refused


def settings(root, text):
    path = layout.located(root).delivery
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(text, encoding="utf-8")


@pytest.mark.parametrize("installed", [True, False])
@pytest.mark.parametrize("text", ["", '[batch]\ndriver = "batch-workflow"\n', '[batch]\ndriver = "the graph"\n'])
def test_a_batch_opened_is_told_the_graph_runner_alone_whatever_the_settings_hold(tmp_path, monkeypatch, text,
                                                                                    installed):
    monkeypatch.setattr(graph_library, "installed", lambda: installed)
    git(tmp_path, "init", "-q")
    settings(tmp_path, text)
    told = batch_instruction.opened(tmp_path, "batch-7")
    assert told[0].startswith("driving instruction: %s: " % GRAPH_RUNNER)
    assert told[1:] == ([] if installed else [batch_instruction.lacking()])
    assert "batch-workflow" not in "".join(told) and "Workflow tool" not in "".join(told)


def test_the_missing_graph_library_is_named_with_its_version_and_the_toolchain_s_installation():
    said = batch_instruction.lacking()
    assert "%s %s " % (graph_library.NAME, graph_library.VERSION) in said
    assert "`%s`" % tools_grammar.install_command() in said


def test_the_driver_is_no_setting_of_the_form(tmp_path, monkeypatch):
    monkeypatch.setattr(delivery_settings.shop_files, "committed", lambda *given: given[-1]())
    with pytest.raises(Refused):
        delivery_settings.set_setting(tmp_path, "batch.driver", "graph-runner")
    assert "batch.driver" not in delivery_settings.NAMES


def test_the_graph_runner_s_request_is_one_command_a_shell_reads_whole(tmp_path):
    root = tmp_path / "a folder"
    root.mkdir()
    git(root, "init", "-q")
    request = batch_instruction.of(root, "batch-7")["request"]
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


@pytest.mark.parametrize("outcome, status", [
    ("refused", "building"), ("broken", "in-review"), ("refused", "abandoned"), ("broken", "awaiting-merge"),
    ("done", "awaiting-merge")])
def test_a_graph_run_hands_its_batch_to_no_other_driver(tmp_path, monkeypatch, outcome, status):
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
    assert response.outcome == outcome and "driving instruction" not in response.content
    assert "driving instruction" not in batch_graph_run.text(response)
