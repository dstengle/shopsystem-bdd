"""What the review's `change.diff` and patches leave out (batch_brief_change, i1781): a Markdown file whose lines are
long shows its changed words with no neighbouring row, a generated file is one line with its path and its counts, and
the check that a generated file is up to date is among the brief's runs. Each is proved in a shop whose context folder
sits below the git top."""
import batch_base_merge
import batch_brief
import batch_brief_change as change
import pytest
from plumbing import layout, plugin_home
from test_review_brief_runs import git, nested_shop

FILLER = "words that no commit touches and that nobody has to read again " * 12
ROWS = ["| `scripts/%s.py` | the concern of %s: %sits end |" % (n, n, FILLER) for n in ("one", "two", "three")]
CORPUS_TEST = "test_corpus_spec.py"


def put(path, text):
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(text, encoding="utf-8")


def commit(ctx, subject):
    git(ctx, "add", "-A")
    git(ctx, "commit", "-q", "-m", subject)
    return git(ctx, "rev-parse", "HEAD").strip()


def places(ctx):
    laid = layout.located(ctx)
    corpus = plugin_home.in_tree(ctx, plugin_home.SPEC_CORPUS)
    return {"feature": laid.feature("shelf"), "page": plugin_home.in_tree(ctx, plugin_home.DOCS / "work-structure.md"),
            "corpus": corpus / "shelf.md", "readme": corpus / "README.md", "map": ctx / "docs" / "reference" / "code-map.md",
            "code": laid.code[0] / "one.py", "test": laid.script_tests / CORPUS_TEST, "item": laid.backlog / "i1.md"}


@pytest.fixture
def shop(tmp_path):
    """(the context folder, its files by name, the commit the changes start from)."""
    ctx = nested_shop(tmp_path)
    held = places(ctx)
    for name, path in held.items():
        put(path, "\n".join(ROWS) + "\n" if name == "map" else "old %s\nkept\n" % name)
    return ctx, held, commit(ctx, "the base")


def written(ctx, base):
    return change.text(ctx, "diff", "%s..HEAD" % base)


def test_a_long_row_shows_only_its_changed_words(shop):
    ctx, held, base = shop
    put(held["map"], "\n".join([ROWS[0], ROWS[1].replace("its end", "another end"), ROWS[2]]) + "\n")
    commit(ctx, "a row")
    said = written(ctx, base)
    assert "[-its-]{+another+} end |" in said, said
    assert "| `scripts/two.py` | the concern of two:" in said and "@@ -2 +2 @@" in said
    assert "+++ b/ctx/docs/reference/code-map.md" in said
    assert "one.py" not in said and "three.py" not in said and FILLER not in said
    assert len(said) < 600, said


def test_an_added_row_is_shown_whole(shop):
    ctx, held, base = shop
    row = ROWS[0].replace("one", "four")
    put(held["map"], "\n".join([*ROWS, row]) + "\n")
    commit(ctx, "a new row")
    said = written(ctx, base)
    assert "{+%s+}" % row in said and "three.py" not in said


def test_a_change_of_spacing_alone_is_said(shop):
    ctx, held, base = shop
    put(held["map"], "\n".join([ROWS[0], "  " + ROWS[1], ROWS[2]]) + "\n")
    commit(ctx, "an indent")
    assert change.SPACING in written(ctx, base)


def test_a_markdown_file_of_short_lines_and_a_new_one_are_shown_as_git_shows_them(shop):
    ctx, held, base = shop
    put(held["readme"], "new readme\nkept\n")
    put(ctx / "docs" / "new.md", ROWS[0] + "\n")
    commit(ctx, "short lines")
    assert written(ctx, base) == git(ctx, "diff", "%s..HEAD" % base)


def test_a_generated_file_is_one_line_with_its_counts(shop):
    ctx, held, base = shop
    for name in ("feature", "page", "corpus", "code", "item"):
        put(held[name], "new %s\nmore\nkept\n" % name)
    commit(ctx, "generated")
    said = written(ctx, base)
    listed = [line for line in said.splitlines() if line.startswith(change.GENERATED)]
    assert listed == ["%s ctx/%s +2 -1" % (change.GENERATED, held[n].relative_to(ctx).as_posix())
                      for n in ("feature", "corpus", "page")], said
    for name in ("feature", "page", "corpus"):
        assert "new %s" % name not in said
    assert "+new code" in said and "i1.md" not in said


def test_a_corpus_no_test_checks_is_shown_whole(shop):
    ctx, held, base = shop
    held["test"].unlink()
    put(held["corpus"], "new corpus\n")
    commit(ctx, "no check")
    assert "+new corpus" in written(ctx, base)
    assert change.checks(ctx, base, []) == []


def test_a_commits_patch_is_written_the_same_way(shop, tmp_path):
    ctx, held, base = shop
    put(held["feature"], "new feature\nkept\n")
    put(held["map"], "\n".join(ROWS).replace("two: ", "two and more: ") + "\n")
    commit(ctx, "both of them")
    (patch,) = batch_brief.patches(ctx, "%s..HEAD" % base, tmp_path / "review").values()
    said = patch.read_text()
    assert said.startswith("commit ") and "both of them\n" in said
    assert "%s ctx/features/shelf.feature +1 -1" % change.GENERATED in said and "new feature" not in said
    assert "{+two and more:+}" in said.replace("[-two:-]", "") and "three.py" not in said


def test_a_merges_resolution_is_written_the_same_way(shop, tmp_path, monkeypatch):
    ctx, held, _ = shop
    git(ctx, "checkout", "-q", "-b", "side")
    put(held["feature"], "side feature\nkept\n")
    commit(ctx, "the side")
    git(ctx, "checkout", "-q", "main")
    put(held["code"], "main code\nkept\n")
    commit(ctx, "main moves on")
    git(ctx, "merge", "-q", "--no-ff", "--no-commit", "side")
    put(held["feature"], "settled feature\nkept\n")
    merge = commit(ctx, "the merge")
    monkeypatch.setattr(batch_base_merge, "merges", lambda *_: [(merge, "the merge")])
    monkeypatch.setattr(batch_base_merge.batch_findings, "open_findings", lambda *_: [])
    batch = type("Batch", (), {"name": "batch-1", "base": "main", "branch": "batch-1"})
    batch_base_merge.section(ctx, ctx, batch, merge, tmp_path / "review")
    said = (tmp_path / "review" / "commits" / ("%s.merge.patch" % merge[:12])).read_text()
    assert "the merge" in said and "settled feature" not in said
    assert "%s ctx/features/shelf.feature +1 -1" % change.GENERATED in said, said


def test_each_changed_kind_of_generated_file_has_its_check_once(shop):
    ctx, held, base = shop
    assert change.checks(ctx, base, []) == []
    for name in ("feature", "page", "corpus"):
        put(held[name], "new %s\n" % name)
    commit(ctx, "generated")
    found = change.checks(ctx, base, [])
    scripts = plugin_home.SCRIPTS
    assert found == ["python3 %s/shop features generate --check" % scripts,
                     "python3 -m pytest -q -n 0 tests/scripts/%s" % CORPUS_TEST,
                     "python3 %s/shop spec show work --check" % scripts]
    assert change.checks(ctx, base, found) == []
    assert change.checks(ctx, base, ["python3 plugin/scripts/features generate --check"]) == found[1:]


def test_a_tree_that_keeps_the_plugin_is_checked_by_its_own_scripts(shop):
    """Finding f1 of batch-524: a generator the batch changes is the one that judges its generated file."""
    ctx, held, base = shop
    put(plugin_home.in_tree(ctx, plugin_home.script("shop")), "import sys\nprint('own', *sys.argv[1:])\n")
    for name in ("feature", "page"):
        put(held[name], "new %s\n" % name)
    commit(ctx, "generated")
    found = change.checks(ctx, base, [])
    assert found == ["python3 plugin/scripts/shop features generate --check",
                     "python3 plugin/scripts/shop spec show work --check"]
    assert [batch_brief._run(c, ctx).stdout for c in found] == [
        "own features generate --check\n", "own spec show work --check\n"]
    assert change.checks(ctx, base, found) == []


def test_the_briefs_runs_hold_the_check_of_a_changed_generated_file(shop, monkeypatch):
    ctx, held, base = shop
    put(held["page"], "new page\n")
    commit(ctx, "the page")
    monkeypatch.setattr(batch_brief, "base_runs", lambda root, batch, commands: dict.fromkeys(commands, 0))
    monkeypatch.setattr(batch_brief, "_all", lambda commands, *_, **__: {})
    commands = batch_brief.runs(ctx, ctx, type("Batch", (), {"name": "batch-1", "forked_from": base}))[0]
    assert commands[-1].endswith("shop spec show work --check") and len(commands) == 5
