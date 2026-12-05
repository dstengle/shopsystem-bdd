"""reporting-an-issue files a user's bug report or feature request on the plugin's repository (b1092, quote-172,
quote-173), checked by reading the skill: its frontmatter names it and says when it fires; its Process names
dstengle/shopfloor, `gh issue create`, plugin.json, the user's plugin-version file and `tools probe`; the step that posts comes
after the step that shows the draft and posts only on the person's yes; it leaves out what is private unless they
agree; and the docs index names shopfloor:reporting-an-issue."""
from plumbing import layout, plugin_home
from test_skill_descriptions import description
from test_skill_shaping_items import SKILLS, process

SKILL = SKILLS / "reporting-an-issue" / "SKILL.md"
PLUGIN_VERSION = layout.default().plugin_version.as_posix()   # the user's file of the plugin release


def _first(steps, words):
    return next(n for n, step in enumerate(steps) if words in step)


def test_the_skill_has_its_name_and_description():
    text = SKILL.read_text()
    assert text.startswith("---\nname: reporting-an-issue\n"), text[:60]
    said = description(SKILL)
    for words in ("bug", "feature", "shopfloor"):
        assert words in said, words


def test_its_process_names_the_repository_and_the_facts():
    steps = "\n".join(process(SKILL))
    for words in ("dstengle/shopfloor", "gh issue create", "plugin.json", PLUGIN_VERSION, "tools probe"):
        assert words in steps, words


def test_it_posts_only_after_showing_the_draft_and_on_their_yes():
    steps = process(SKILL)
    shown, posted = _first(steps, "draft"), _first(steps, "gh issue create")
    assert shown < posted, (shown, posted)
    assert "only on their yes" in steps[posted], steps[posted]


def test_it_leaves_out_what_is_private_unless_they_agree():
    steps = "\n".join(process(SKILL))
    assert "private" in steps and "unless they agree" in steps


def test_the_docs_index_names_the_skill():
    assert "shopfloor:reporting-an-issue" in (plugin_home.DOCS / "index.md").read_text()
