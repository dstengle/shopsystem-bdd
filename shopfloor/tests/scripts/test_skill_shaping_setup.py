"""b1142: shaping-items' setup and first-item steps name what a fresh context needs, as the fresh-install trial of
0.52.0 found missing: a git identity before `migrate init`, its `--purpose`, the actor's own vocabulary entry before
the first lines, and the values a rating takes."""
import re

from plumbing import plugin_home

SHAPING = plugin_home.SKILLS / "shaping-items" / "SKILL.md"


def setup_steps():
    """The numbered steps of `## A repository with no spec yet`."""
    section = SHAPING.read_text().split("\n## A repository with no spec yet\n", 1)[1].split("\n## ", 1)[0]
    return [s.strip() for s in re.split(r"(?m)^(?=\d+\. )", section) if re.match(r"\d+\. ", s.strip())]


def process_step(n):
    section = SHAPING.read_text().split("\n## Process\n", 1)[1].split("\n## ", 1)[0]
    return next(s.strip() for s in re.split(r"(?m)^(?=\d+\. )", section) if s.startswith("%d. " % n))


def test_a_git_identity_comes_before_migrate_init():
    text = "\n".join(setup_steps())
    init = text.index("migrate init --id")
    for key in ("git config user.name", "git config user.email"):
        assert key in text and text.index(key) < init, key


def test_migrate_init_is_given_the_purpose():
    step = next(s for s in setup_steps() if "migrate init --id" in s)
    assert "migrate init --id <id> --purpose" in step, step
    assert "purpose" in step.split("migrate init", 1)[0].lower(), step


def test_the_first_item_writes_the_actors_own_entry_before_its_lines():
    step = next(s for s in setup_steps() if s.startswith("5. "))
    entry = "- **the person** (proper noun) → actor the person."
    assert "actor the person kind of agent" in step and entry in step, step
    assert step.index(entry) < step.index("before the first line"), step


def test_the_rating_step_names_the_allowed_values():
    step = process_step(3)
    for values in ("low-value|medium-value|high-value", "low-urgency|medium-urgency|high-urgency",
                   "small|medium|large"):
        assert values in step, values
