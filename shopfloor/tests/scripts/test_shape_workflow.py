"""The shaping workflow, plugin/workflows/shape.js (b1160): a Workflow tool script that shapes several items at once,
one `shopfloor:item-shaper` agent per item in parallel; checked by reading it, as test_batch_workflow.py reads
batch.js, and shaping-items' "Shaping several items at once" starts it."""
import re

from plumbing import plugin_home

SCRIPT = plugin_home.HOME / "workflows" / "shape.js"
SKILL = plugin_home.SKILLS / "shaping-items" / "SKILL.md"


def text():
    return SCRIPT.read_text(encoding="utf-8")


def test_it_begins_with_a_pure_literal_meta():
    source = text()
    assert source.startswith("export const meta = {"), source[:80]
    meta = source[:source.index("\n}\n") + 2]
    assert re.search(r"(?m)^  name: '[a-z-]+',$", meta), meta
    assert re.search(r"(?m)^  description: '[^']+',$", meta), meta
    assert "${" not in meta and "`" not in meta and "args." not in meta, meta


def test_it_takes_the_waves_arguments():
    source = text()
    for name in ("items", "root", "scripts", "directives", "quote"):
        assert re.search(r"\bargs\.%s\b" % name, source), name
        assert name in source[:source.index("\n}\n")], "the meta's whenToUse does not name %s" % name


def test_it_dispatches_one_item_shaper_per_item_in_parallel():
    source = text()
    assert "agentType: 'shopfloor:item-shaper'" in source, "no item-shaper agent"
    assert (plugin_home.AGENTS / "item-shaper.md").is_file()
    assert re.search(r"await parallel\(ITEMS\.map\(", source), "the items are not shaped in parallel"


def test_each_agent_has_the_wave_and_its_own_item_named():
    source = text()
    assert "Your item: \\`${one.item}\\`" in source, "the agent's own item is not named"
    assert "${table()}" in source and "${DIRECTIVES}" in source, "the wave or the directives are not in the brief"


def test_it_returns_each_items_reply():
    source = text()
    assert "enum: ['ready', 'shaped']" in source and "question" in source and "refusal" in source
    assert re.search(r"(?m)^return \{ items: replies", source), "the replies are not returned"


def test_it_stays_deterministic_on_resume():
    source = text()
    assert "Date.now" not in source and "Math.random" not in source


def test_shaping_items_starts_it():
    skill = SKILL.read_text(encoding="utf-8")
    assert "${CLAUDE_PLUGIN_ROOT}/workflows/shape.js" in skill and "Workflow tool" in skill, \
        "shaping-items does not start the workflow"
