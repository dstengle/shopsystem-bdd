"""Setup proposes the context's id and purpose and asks only to confirm (b1103): shaping-items' step founding the
context in 'A repository with no spec yet' has the session propose the id from the folder's name and the purpose from
the person's words, and getting-started's §3 shows the session proposing them and the person confirming; neither asks
the person to write `bounded-context/<domain>/<path>` themselves."""
import re

from plumbing import plugin_home

SHAPING = plugin_home.SKILLS / "shaping-items" / "SKILL.md"
PAGE = plugin_home.DOCS / "getting-started.md"


def section(text, heading):
    return text.split("\n" + heading + "\n", 1)[1].split("\n## ", 1)[0]


def founding_step():
    steps = re.split(r"(?m)^(?=\d+\. )", section(SHAPING.read_text(encoding="utf-8"), "## A repository with no spec yet"))
    return next(s for s in steps if "migrate init --id" in s)


def test_the_skill_proposes_the_id_from_the_folder_and_the_purpose_from_the_person_s_words():
    step = founding_step()
    assert "propose" in step and "folder" in step and "the person's words" in step, step
    assert "confirm" in step, step
    assert "ask the person for its id" not in step


def test_getting_started_shows_the_session_proposing_and_the_person_confirming():
    part = section(PAGE.read_text(encoding="utf-8"), "## 3. Set up the repository")
    assert "The session asks you two things" not in part
    assert "propose" in part and "confirm" in part, part
