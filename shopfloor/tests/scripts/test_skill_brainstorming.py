"""The plugin's own brainstorming skill (b952, design-decision 0158): adapted from superpowers' brainstorming in this
system's terms, short since it is read every time, ending in shaping-items, with superpowers' MIT notice kept and no
dependency on superpowers; checked by reading the skill as test_skill_shaping_items.py reads its skills."""
import json
import re

from plumbing import plugin_home
from test_skill_shaping_items import SKILLS

PLUGIN = plugin_home.HOME

SKILL = SKILLS / "brainstorming" / "SKILL.md"
NOTICE = PLUGIN / "THIRD_PARTY_NOTICES.md"
COPYRIGHT = "Copyright (c) 2025 Jesse Vincent"
DROPPED = ("writing-plans", "docs/superpowers", "hard-gate", "visual companion", "human partner")
MIT = """MIT License

Copyright (c) 2025 Jesse Vincent

Permission is hereby granted, free of charge, to any person obtaining a copy
of this software and associated documentation files (the "Software"), to deal
in the Software without restriction, including without limitation the rights
to use, copy, modify, merge, publish, distribute, sublicense, and/or sell
copies of the Software, and to permit persons to whom the Software is
furnished to do so, subject to the following conditions:

The above copyright notice and this permission notice shall be included in all
copies or substantial portions of the Software.

THE SOFTWARE IS PROVIDED "AS IS", WITHOUT WARRANTY OF ANY KIND, EXPRESS OR
IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF MERCHANTABILITY,
FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT. IN NO EVENT SHALL THE
AUTHORS OR COPYRIGHT HOLDERS BE LIABLE FOR ANY CLAIM, DAMAGES OR OTHER
LIABILITY, WHETHER IN AN ACTION OF CONTRACT, TORT OR OTHERWISE, ARISING FROM,
OUT OF OR IN CONNECTION WITH THE SOFTWARE OR THE USE OR OTHER DEALINGS IN THE
SOFTWARE."""


def test_the_frontmatter_names_the_skill_and_what_it_is_used_in_place_of():
    head = SKILL.read_text().split("---\n")[1]
    assert re.search(r"(?m)^name: brainstorming$", head), head
    description = re.search(r"(?m)^description: (.+)$", head).group(1)
    assert len(description) <= 1024, len(description)
    assert "superpowers:brainstorming" in description and "shaping-items" in description, description


def test_the_skill_is_short_and_one_file():
    assert len(SKILL.read_text().split()) <= 900
    assert [p.name for p in SKILL.parent.iterdir()] == ["SKILL.md"]


def test_nothing_of_what_was_dropped_is_named():
    text = SKILL.read_text().lower()
    assert [word for word in DROPPED if word in text] == []


def test_the_skill_ends_in_shaped_items_or_an_idea():
    text = SKILL.read_text()
    assert "shaping-items' Process" in text and "shop work idea" in text and "raising-a-request" in text


def test_the_last_line_is_the_credit():
    last = SKILL.read_text().strip().splitlines()[-1]
    assert "superpowers' brainstorming" in last and COPYRIGHT in last and "MIT" in last, last
    path = re.search(r"\]\(([^)]*THIRD_PARTY_NOTICES\.md)\)", last).group(1)
    assert (SKILL.parent / path).resolve() == NOTICE


def test_the_notice_holds_the_licence_whole_and_what_was_adapted():
    text = NOTICE.read_text()
    assert MIT in text
    for said in ("superpowers", "https://github.com/obra/superpowers", "7.0.2", "skills/brainstorming/SKILL.md"):
        assert said in text.split(MIT)[0], said
    assert "THIRD_PARTY_NOTICES.md" in (PLUGIN / "README.md").read_text()
    assert "Apache License" in (PLUGIN / "LICENSE").read_text() and COPYRIGHT not in (PLUGIN / "LICENSE").read_text()


def test_the_plugin_requires_no_superpowers():
    assert "dependencies" not in json.loads((PLUGIN / ".claude-plugin" / "plugin.json").read_text())
    assert "superpowers" not in (SKILLS / "building-a-batch" / "SKILL.md").read_text()
    assert "wins over superpowers" not in (SKILLS / "shaping-items" / "SKILL.md").read_text()
