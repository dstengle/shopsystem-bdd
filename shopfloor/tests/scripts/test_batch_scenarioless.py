"""batch_scenarioless over a capability written without groups (i1761): a requirement no group has is found with no
scenario when no scenario of the feature is tagged with its `@r<n>`, and the submit's refusal names it as a
requirement; a requirement a group has is never found by its own id."""
import batch_scenarioless
import pytest
from plumbing import layout
from plumbing.shop_files import Refused
from test_model_spec import COMMIT, START, codified, generated


def tree(tmp_path, lines, *tags):
    lay = layout.located(tmp_path)
    for path, text in ((lay.capability("wq"), codified("wq", lines)), (lay.feature("wq"), generated("wq", *tags))):
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(text)
    return tmp_path


def test_a_requirement_no_group_has_with_no_scenario_is_refused_by_its_id(tmp_path):
    root = tree(tmp_path, ["### [r1] Start", START, "", "### [r2] Commit", COMMIT], ("r1", []))
    assert batch_scenarioless.scenarioless(root) == ["wq#r2"]
    with pytest.raises(Refused) as refused:
        batch_scenarioless.check(root, "work batch review", "batch-1")
    assert "v_s3" in str(refused.value) and "wq#r2" in str(refused.value)
    assert refused.value.names == ["requirement:wq#r2"]


def test_each_requirement_with_its_scenario_passes(tmp_path):
    root = tree(tmp_path, ["### [r1] Start", START, "", "### [r2] Commit", COMMIT], ("r1", []), ("r2", []))
    assert batch_scenarioless.scenarioless(root) == []
