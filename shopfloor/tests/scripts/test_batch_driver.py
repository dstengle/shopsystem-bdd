"""The batch brief `work batch start` writes (b389): its acceptance-test invocation loads the plugin's pytest plugin, and
for a context with no step bindings, program or adapter contract yet it says how the first task makes them."""
from types import SimpleNamespace

import batch_driver
from batch_git import SCRIPTS
from batch_plan import Batch, Task
from plumbing import plugin_home


def _brief(root, monkeypatch, ids=("notes#r1", "notes#r2")):
    monkeypatch.setattr(batch_driver, "push_prefix", lambda root: None)
    monkeypatch.setattr(batch_driver.backlog_lines, "read", lambda item, _rel: None)
    monkeypatch.setattr(batch_driver.backlog_lines, "ids", lambda _blocks: list(ids))
    monkeypatch.setattr(batch_driver.backlog_chore, "said", lambda item, tree=None: [])
    batch = Batch(name="batch-1", ident="batch/x/batch-1", status="building", base="main", forked_from="0",
                  branch="batch-1", pull_request=None, tasks=[Task("t1", "b7", "pending", "batch-1-b7")])
    return batch_driver.text(root, batch, [SimpleNamespace(name="b7", title="Add a note", decisions=())])


def _built(root):
    (root / "spec" / "modules").mkdir(parents=True)
    (root / "spec" / "adapters").mkdir()
    (root / "spec" / "adapters" / "cli.toml").write_text("[programs]\n", encoding="utf-8")
    (root / "tests" / "scenarios").mkdir(parents=True)
    (root / "tests" / "scenarios" / "test_notes.py").write_text("", encoding="utf-8")


def test_the_acceptance_tests_load_the_plugins_pytest_plugin(tmp_path, monkeypatch):
    _built(tmp_path)
    text = _brief(tmp_path, monkeypatch)
    tree = batch_driver.tree_path(tmp_path, "batch-1-t1")      # the task's worktree, its folder (r434)
    assert ("`python3 %s features test --root %s -q tests/scenarios/test_notes.py -m \"r1 or r2\"`"
            % (SCRIPTS / "shop", tree)) in text


def test_the_acceptance_tests_run_by_the_checkouts_virtual_environment(tmp_path, monkeypatch):
    _built(tmp_path)
    python = tmp_path / "venv" / "bin" / "python"
    python.parent.mkdir(parents=True)
    python.write_text("", encoding="utf-8")
    assert "`%s %s features test --root " % (python, SCRIPTS / "shop") in _brief(tmp_path, monkeypatch)


def test_a_context_with_no_step_vocabulary_is_told_of_no_audit_and_no_lint(tmp_path, monkeypatch):
    """r442, i1502: a finish runs both itself and no audit there (test_batch_finish), so no brief speaks of either."""
    _built(tmp_path)
    text = _brief(tmp_path, monkeypatch)
    assert "vocab --check" not in text and "Nothing to audit" not in text and "tools check" not in text


def test_a_context_with_its_bindings_and_contract_gets_no_first_batch_section(tmp_path, monkeypatch):
    _built(tmp_path)
    assert "## A fresh context" not in _brief(tmp_path, monkeypatch)


def test_a_capability_with_no_test_module_is_bound_by_its_task(tmp_path, monkeypatch):
    _built(tmp_path)
    (tmp_path / "tests" / "scenarios" / "test_notes.py").unlink()
    text = _brief(tmp_path, monkeypatch)
    assert "- Step bindings: none yet; this task writes tests/scenarios/test_notes.py" in text
    assert "## A fresh context" in text and "features vocab" in text
    assert "%s, section 7 (The batch), shows a whole module" % (plugin_home.DOCS / "tutorial.md") in text


def test_a_context_with_a_model_and_no_adapter_contract_is_told_how_to_make_one(tmp_path, monkeypatch):
    _built(tmp_path)
    (tmp_path / "spec" / "adapters" / "cli.toml").unlink()
    text = _brief(tmp_path, monkeypatch)
    assert "## A fresh context" in text
    assert "spec/adapters/cli.toml" in text and "spec annotate" in text and "v_a1" in text
    assert "a remote and gh" in text


def test_batch_rules_that_are_not_a_list_of_texts_are_refused(tmp_path):
    (tmp_path / ".shop").mkdir()
    (tmp_path / ".shop" / "delivery.toml").write_text('[batch]\nrules = "one"\n', encoding="utf-8")
    try:
        batch_driver.batch_rules(tmp_path)
    except batch_driver.Refused as why:
        assert "[batch] rules is not a list of texts" in str(why)
    else:
        raise AssertionError("a text in place of a list was taken")


def test_the_driver_runs_the_batch_by_the_graph_runner_alone(tmp_path, monkeypatch):
    """i1630: the brief is the driver's whole prompt; it runs `work batch run` once, in the background,
    and follows the outcome it ends with: no loop on `work batch advance` nor `work batch next`."""
    _built(tmp_path)
    text = _brief(tmp_path, monkeypatch)
    assert "`shop work batch run batch-1 --json`" in text and "`run_in_background`" in text
    assert "--graph-runner" not in text
    assert "work batch advance" not in text and "shop work batch next" not in text
    assert "- `done`: the batch is `awaiting-merge`" in text
    assert "- `refused`: the batch is abandoned" in text and "`shop work batch status batch-1`" in text
    assert "any new gap of `shop work batch run`" in text


def test_the_driver_ends_its_turn_until_the_run_s_completion_notice(tmp_path, monkeypatch):
    """b635: the driver ends its turn once the run is started and goes on when its completion notice wakes it; a
    foreground wait is forbidden."""
    _built(tmp_path)
    text = _brief(tmp_path, monkeypatch)
    assert "end your turn" in text and "completion notice wakes you" in text
    assert "foreground wait" in text and "forbidden" in text


def test_the_xpass_rule_allows_a_reworded_line_whose_behaviour_exists(tmp_path, monkeypatch):
    """b248: an XPASS of a new id of an item with `retired:` ids is a reworded line whose behaviour exists, as
    building-a-batch says; only an XPASS of a line that is no reword means a step too loose."""
    _built(tmp_path)
    text = _brief(tmp_path, monkeypatch)
    assert "means a test step is too loose" not in text
    assert "`retired:` ids" in text and "reworded line whose behaviour exists" in text
    assert "taken out of `unbuilt:`" in text and "no reword" in text and "too loose" in text
