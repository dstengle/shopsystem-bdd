"""reviewing-operations runs the operational review every few batches and turns what moved into backlog items (b1163,
quote-187, quote-188), checked by reading the skill: its frontmatter names it and its description names how the
system performs across batches; its Process runs `measure review batches` and writes each piece of work with
`work idea`; every `shop work` and `shop measure` command it names is one `--help` lists; and the docs index names
shopfloor:reviewing-operations."""
import re

from plumbing import plugin_home
from test_skill_descriptions import description
from test_skill_shaping_items import SKILLS, choices, process

SKILL = SKILLS / "reviewing-operations" / "SKILL.md"


def test_the_skill_has_its_name_and_description():
    text = SKILL.read_text()
    assert text.startswith("---\nname: reviewing-operations\n"), text[:60]
    said = description(SKILL)
    assert said.startswith("Use when "), said
    assert "across batches" in said, said


def test_its_process_runs_the_review_and_writes_items():
    joined = "\n".join(process(SKILL))
    for command in ("measure review batches", "--batch", "work idea", "work annotate"):
        assert command in joined, command


def test_every_command_it_names_is_one_its_script_has():
    text = SKILL.read_text()
    for script in ("work", "measure"):
        have = choices(script)
        named = set(re.findall(r"shop %s ([a-z][a-z-]*)" % script, text))
        assert named and named <= have, (script, named - have)


def test_the_docs_index_names_the_skill():
    assert "shopfloor:reviewing-operations" in (plugin_home.DOCS / "index.md").read_text()
