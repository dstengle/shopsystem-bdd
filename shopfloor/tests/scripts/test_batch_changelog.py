"""batch_changelog.written (b1185): a batch's changelog entries added at the end of the changelog's `## Unreleased`
heading, the heading made above the first release's when there is none."""
import batch_changelog


def test_entries_follow_the_lines_already_unreleased():
    text = "# Changelog\n\nintro\n\n## Unreleased\n\n- x\n\n## 1.0\n\n- y\n"
    assert batch_changelog.written(text, ["- a", "- b\n  more\n"]) == (
        "# Changelog\n\nintro\n\n## Unreleased\n\n- x\n- a\n- b\n  more\n\n## 1.0\n\n- y\n")


def test_an_empty_heading_takes_the_entries():
    assert batch_changelog.written("# C\n\n## Unreleased\n\n## 1.0\n", ["- a"]) == "# C\n\n## Unreleased\n\n- a\n\n## 1.0\n"


def test_a_heading_last_in_the_file():
    assert batch_changelog.written("# C\n\n## Unreleased\n- x\n", ["- a"]) == "# C\n\n## Unreleased\n\n- x\n- a\n"


def test_the_heading_made_above_the_first_release():
    assert batch_changelog.written("# C\n\n## 1.0\n- y\n", ["- a"]) == "# C\n\n## Unreleased\n\n- a\n\n## 1.0\n- y\n"
    assert batch_changelog.written("# Changelog\n", ["- a"]) == "# Changelog\n\n## Unreleased\n\n- a\n"
