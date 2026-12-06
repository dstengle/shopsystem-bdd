"""reviewing-reports takes each open report into the backlog, answers it or declines it (b1148, quote-173, quote-174),
checked by reading the skill: its frontmatter names it and says when it fires; its Process lists the open reports,
then takes one in as a new item or to an item with a shaping note, answers it or declines it with a reason or as a
duplicate of its original; every `shop work` command it names is one `work --help` lists or one of the CLI's
contract, spec/adapters/cli.toml (b1093's commands); it closes no report silently; and the docs index names
shopfloor:reviewing-reports."""
import re
import tomllib

from plumbing import layout, plugin_home
from test_skill_descriptions import description
from test_skill_shaping_items import REPO, SKILLS, choices, process

SKILL = SKILLS / "reviewing-reports" / "SKILL.md"
THE_FOUR_ENDS = ("work take in --report", "work take in to --report", "work answer report --report",
                 "work decline report --report")
REPORT_VERBS = {"work take", "work decline", "work list", "work answer"}   # whose report commands are b1093's


def named(text):
    """Each `shop work ...` command the text names, its words up to the first option or placeholder."""
    return {" ".join(found.split()) for found in re.findall(r"shop (work(?: [a-z][a-z-]*)+)", text)}


def contract():
    """The commands of the CLI's contract, spec/adapters/cli.toml."""
    operations = tomllib.loads((layout.located(REPO).adapter_contracts / "cli.toml").read_text())["operations"]
    return {operation["command"] for operation in operations.values() if "command" in operation}


def test_the_skill_has_its_name_and_description():
    text = SKILL.read_text()
    assert text.startswith("---\nname: reviewing-reports\n"), text[:60]
    said = description(SKILL)
    assert said.startswith("Use when "), said
    for words in ("reports", "new item", "shaping note", "answers", "declines", "duplicate"):
        assert words in said, words


def test_it_lists_the_reports_before_deciding_on_each():
    steps = process(SKILL)
    listed = next(n for n, step in enumerate(steps) if "work list reports" in step)
    decided = next(n for n, step in enumerate(steps) if "work decline report" in step)
    assert listed < decided, (listed, decided)
    joined = "\n".join(steps)
    for end in THE_FOUR_ENDS:
        assert end in joined, end
    for option in ("--shaping-note", "--answer", "--reason", "--original", "--item"):
        assert option in joined, option


def test_every_command_it_names_is_one_work_has_or_its_contract_names():
    have, promised = choices("work"), contract()
    commands = named(SKILL.read_text())
    unknown = [c for c in sorted(commands) if c not in promised and c.split()[1] not in have]
    assert commands and unknown == [], unknown
    multi = {c for c in commands if " ".join(c.split()[:2]) in REPORT_VERBS}
    assert multi <= promised, multi - promised


def test_it_closes_no_report_silently():
    text = SKILL.read_text()
    assert "closed silently" in text and "always with its reason" in text
    assert "stays open" in "\n".join(process(SKILL))


def test_the_docs_index_names_the_skill():
    assert "shopfloor:reviewing-reports" in (plugin_home.DOCS / "index.md").read_text()
