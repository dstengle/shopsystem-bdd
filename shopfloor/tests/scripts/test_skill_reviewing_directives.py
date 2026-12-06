"""reviewing-directives walks the person through their live directives (b1108, quote-182, quote-187), checked by
reading the skill: its frontmatter names it and its description names directives; its Process lists them with
`work directives`, proposes for each to promote it (`work idea`, then `work promote`), keep it or drop it
(`work drop`); the step that promotes or drops comes after the step that shows the proposal and says it acts only on
the person's word; every `shop work` command it names is one `work --help` lists; and the docs index names
shopfloor:reviewing-directives."""
import re

from plumbing import plugin_home
from test_skill_descriptions import description
from test_skill_shaping_items import SKILLS, choices, process

SKILL = SKILLS / "reviewing-directives" / "SKILL.md"


def first(steps, words):
    """The index of the first step that holds the words."""
    return next(n for n, step in enumerate(steps) if words in step)


def test_the_skill_has_its_name_and_description():
    text = SKILL.read_text()
    assert text.startswith("---\nname: reviewing-directives\n"), text[:60]
    said = description(SKILL)
    assert said.startswith("Use when "), said
    assert "directives" in said, said


def test_its_process_names_the_directive_commands():
    joined = "\n".join(process(SKILL))
    for command in ("work directives", "work promote", "work drop", "work idea"):
        assert command in joined, command
    for option in ("--to", "--why"):
        assert option in joined, option


def test_it_acts_only_after_showing_the_proposal_and_on_the_persons_word():
    steps = process(SKILL)
    listed, shown = first(steps, "work directives"), first(steps, "the whole proposal")
    acted = min(n for n, step in enumerate(steps) if re.search(r"work (promote|drop) <", step))
    assert listed < shown <= acted, (listed, shown, acted)
    assert "only on the person's word" in steps[shown], steps[shown]


def test_every_command_it_names_is_one_work_has():
    have = choices("work")
    named = set(re.findall(r"shop work ([a-z][a-z-]*)", SKILL.read_text()))
    assert named and named <= have, named - have


def test_the_docs_index_names_the_skill():
    assert "shopfloor:reviewing-directives" in (plugin_home.DOCS / "index.md").read_text()
