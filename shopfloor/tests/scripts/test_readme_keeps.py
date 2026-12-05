"""What the plugin keeps (b1110): plugin/README.md has a section, after the first screen and before Install, that says
the person's words are quoted under .shop/quotes/ of their own repository, beside the items, records and spec, and
that nothing leaves the machine but what the session pushes or posts."""
from plumbing import plugin_home

HEADING = "## What the plugin keeps"


def keeps():
    """The section's text, its heading line not in it."""
    rows = plugin_home.README.read_text(encoding="utf-8").splitlines()
    start = rows.index(HEADING) + 1
    end = next((i for i in range(start, len(rows)) if rows[i].startswith("## ")), len(rows))
    return " ".join(rows[start:end])


def test_the_section_comes_after_the_first_screen_and_before_install():
    rows = plugin_home.README.read_text(encoding="utf-8").splitlines()
    assert rows.index("## A requirement and its scenario") < rows.index(HEADING) < rows.index("## Install")


def test_it_names_where_the_persons_words_are_quoted():
    text = keeps()
    assert "`.shop/quotes/" in text and "your repository" in text
    assert "UserPromptSubmit" in text


def test_it_names_the_other_files_kept_there():
    text = keeps()
    assert [w for w in ("items", "records", "spec") if w not in text] == []


def test_it_says_nothing_leaves_the_machine_but_what_is_pushed_or_posted():
    text = keeps()
    assert "Nothing leaves your machine" in text
    assert "push" in text and "`gh`" in text


def test_it_says_an_issue_report_goes_upstream_only_once_its_draft_is_agreed():
    """b1133: with the reporting-an-issue skill, a report goes to dstengle/shopfloor only after the person agrees."""
    text = keeps()
    assert "reporting-an-issue" in text and "dstengle/shopfloor" in text
    assert "agree" in text and "draft" in text
