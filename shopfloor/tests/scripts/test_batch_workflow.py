"""The batch workflow, plugin/workflows/batch.js (decision 0177, b1158): a Workflow tool script that drives a batch by
`work batch advance --json` in place of a driver agent; checked by reading it, as the skills' tests read their skills,
and building-a-batch starts it."""
import re

from plumbing import plugin_home

SCRIPT = plugin_home.HOME / "workflows" / "batch.js"
SKILL = plugin_home.SKILLS / "building-a-batch" / "SKILL.md"


def text():
    return SCRIPT.read_text(encoding="utf-8")


def test_it_begins_with_a_pure_literal_meta():
    source = text()
    assert source.startswith("export const meta = {"), source[:80]
    meta = source[:source.index("\n}\n") + 2]
    assert re.search(r"(?m)^  name: '[a-z-]+',$", meta), meta
    assert re.search(r"(?m)^  description: '[^']+',$", meta), meta
    assert "${" not in meta and "`" not in meta and "args." not in meta, meta


def test_it_runs_advance_as_json_through_a_runner():
    source = text()
    assert "work batch advance ${B} --json" in source, "no advance command"
    assert re.search(r"await agent\(\s*`Run this from", source), "no runner agent"
    assert "JSON.parse(" in source and ".content" in source, "the advance envelope is not unwrapped"


def test_it_names_the_shipped_agent_types():
    source = text()
    for name in ("shopfloor:batch-implementer", "shopfloor:pr-reviewer"):
        assert name in source, name
        assert (plugin_home.AGENTS / (name.split(":")[1] + ".md")).is_file(), name


def test_it_branches_on_the_steps_advance_returns():
    source = text()
    for instruction in ("build task", "review change", "fix finding", "stop"):
        assert re.search(r"step\.instruction (?:===|!==) '%s'" % instruction, source), instruction


def test_it_stays_deterministic_on_resume():
    source = text()
    assert "Date.now" not in source and "Math.random" not in source


def test_building_a_batch_starts_it():
    skill = SKILL.read_text(encoding="utf-8")
    assert "workflows/batch.js" in skill and "Workflow tool" in skill, "building-a-batch does not start the workflow"
