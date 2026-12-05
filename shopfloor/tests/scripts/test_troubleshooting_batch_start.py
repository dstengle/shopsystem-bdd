"""Troubleshooting's entries for `work batch start`'s up-front refusals (b1125): docs/troubleshooting.md has an entry
for each of the checks b394 and b507 put before a batch opens, under one section: no remote to push the batch's
branch to (batch_publishing, batches r229), gh missing or not logged in (batch_publishing, r230), and laid scenarios
whose run stopped before any of them (batch_laid's `unrun`, r231). Each entry shows what the session says, in a
```text block whose words are the script's own, and what to ask the session for."""
import re

from plumbing import plugin_home

SECTION = "## Opening a batch is refused"
ENTRIES = {
    '### "no shared store": the repository has no remote': (
        "work batch start: no shared store: this repository has no remote `origin` to push the batch's branch to",
        "add a remote"),
    '### "issue host denying access": gh is missing or not logged in': (
        ("work batch start: issue host denying access: the issue host the batch's pull request is opened on cannot "
         "be reached from this session (gh auth status failed: "),
        "gh auth login"),
    '### "its laid scenarios could not be run"': (
        ": its laid scenarios could not be run, so they neither passed nor failed (",
        "set up the tests"),
}
SOURCES = ("batch_publishing.py", "batch_laid.py")


def page():
    return (plugin_home.DOCS / "troubleshooting.md").read_text(encoding="utf-8")


def sections(text, level):
    """{heading: body} of each heading of `level` hashes in `text`."""
    parts = re.split(r"(?m)^(%s .*)$" % ("#" * level), text)
    return dict(zip(parts[1::2], parts[2::2]))


def test_the_section_is_there_before_a_batch_stops():
    text = page()
    assert SECTION in sections(text, 2), "no %r section" % SECTION
    assert text.index(SECTION) < text.index("## A batch stops")


def test_each_refusal_has_its_entry():
    entries = sections(sections(page(), 2)[SECTION], 3)
    assert sorted(set(ENTRIES) - set(entries)) == []


def test_each_entry_quotes_the_session_and_says_what_to_ask():
    entries = sections(sections(page(), 2)[SECTION], 3)
    for heading, (said, ask) in ENTRIES.items():
        body = entries.get(heading, "")
        blocks = re.findall(r"```text\n(.*?)```", body, re.DOTALL)
        assert any(said in block for block in blocks), "%s: no ```text block saying %r" % (heading, said)
        assert ask in body, "%s: does not say %r" % (heading, ask)


def test_the_quoted_words_are_the_scripts_own():
    """Each fixed part of a quoted message is in the format string of the script that says it."""
    source = "".join((plugin_home.SCRIPTS / name).read_text(encoding="utf-8") for name in SOURCES)
    source = re.sub(r'"\s*\n\s*"', "", source)          # a string continued on the next line, joined
    for heading, (said, _) in ENTRIES.items():
        fixed = said.replace("`origin`", "`%s`").replace("work batch start: ", "%s: ")
        fixed = fixed.split(" (gh auth status failed: ")[0]
        assert fixed in source or fixed.lstrip(": ") in source, "%s: %r is not what the script says" % (heading, fixed)
