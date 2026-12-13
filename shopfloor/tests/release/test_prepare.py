"""release/prepare.py (i1392, quote-258): a release prepared in a fixture context folder holding the files it writes,
named by the module's own constants: ## Unreleased's content under the release's heading with its index link (a new
line's row, or first in its line's row for a patch), the upgrading section of a new line and a patch's notes, the
version moved in every file of MOVED; refused, changing nothing, on a shipped graph its audit fails, an empty ## Unreleased, a version not above the
manifest's or a file without the old version; the command's outcome line."""
import json
import sys

import pytest
from publish_world import RELEASE

sys.path.insert(0, str(RELEASE))
import prepare

TITLE = "faster runs, and the `release` skill's own steps"
ANCHOR = "#0650-faster-runs-and-the-release-skills-own-steps"
CHANGELOG = """# Changelog

| Line | Releases |
|---|---|
| 0.64 | [0.64.0](#0640-old) |

## Unreleased

- **A new thing** (i1).

## 0.64.0: old

- An old thing.
"""
UPGRADING = """# Upgrading

## Versions

Text.

## From 0.63 to 0.64

**No upgrade step of its own.** Old.

## From 0.62 to 0.63

Older.
"""
OTHERS = {"recipes": "holds that release (`0.64.0`); not 0.64.01 nor 10.64.0\n",
          "commands": "such as `~/.claude/plugins/cache/shopfloor/shopfloor/0.64.0`; with\n",
          "plugin-version": "0.64.0\n"}


@pytest.fixture
def context(tmp_path):
    for path in {*prepare.MOVED, prepare.CHANGELOG, prepare.UPGRADING}:
        (tmp_path / path).parent.mkdir(parents=True, exist_ok=True)
    (tmp_path / prepare.MANIFEST).write_text(json.dumps({"name": "shopfloor", "version": "0.64.0"}, indent=2))
    (tmp_path / prepare.CHANGELOG).write_text(CHANGELOG)
    (tmp_path / prepare.UPGRADING).write_text(UPGRADING)
    for path, text in zip(prepare.MOVED[1:], OTHERS.values()):
        (tmp_path / path).write_text(text)
    return tmp_path


def read(context, path):
    return (context / path).read_text()


def snapshot(context):
    return {path: read(context, path) for path in {*prepare.MOVED, prepare.CHANGELOG, prepare.UPGRADING}}


def test_a_new_line_moves_unreleased_under_its_heading_with_its_index_row(context):
    previous, changed = prepare.prepare(context, "0.65.0", TITLE)
    assert previous == "0.64.0"
    assert set(changed) == {*prepare.MOVED, prepare.CHANGELOG, prepare.UPGRADING}
    text = read(context, prepare.CHANGELOG)
    assert "## Unreleased\n\n## 0.65.0: %s\n\n- **A new thing** (i1).\n\n## 0.64.0: old" % TITLE in text
    assert "|---|---|\n| 0.65 | [0.65.0](%s) |\n| 0.64 | [0.64.0](#0640-old) |" % ANCHOR in text


def test_a_new_line_has_its_upgrading_section_first(context):
    prepare.prepare(context, "0.65.0", TITLE, notes=["**Faster runs (0.65.0).** Runs are faster."])
    text = read(context, prepare.UPGRADING)
    assert ("Text.\n\n## From 0.64 to 0.65\n\n%s\n\n**Faster runs (0.65.0).** Runs are faster.\n\n"
            "## From 0.63 to 0.64" % prepare.NO_STEP) in text


def test_an_upgrade_text_opens_the_section_in_place_of_no_step(context):
    prepare.prepare(context, "0.65.0", TITLE, upgrade="**Run `shop migrate upgrade`.**")
    text = read(context, prepare.UPGRADING)
    assert "## From 0.64 to 0.65\n\n**Run `shop migrate upgrade`.**\n\n## From 0.63" in text
    assert prepare.NO_STEP not in text


def test_every_named_file_has_the_version_moved(context):
    prepare.prepare(context, "0.65.0", TITLE)
    assert json.loads(read(context, prepare.MANIFEST))["version"] == "0.65.0"
    texts = [read(context, path) for path in prepare.MOVED[1:]]
    assert texts == ["holds that release (`0.65.0`); not 0.64.01 nor 10.64.0\n",
                     "such as `~/.claude/plugins/cache/shopfloor/shopfloor/0.65.0`; with\n", "0.65.0\n"]


def test_a_patch_goes_first_in_its_lines_row_and_its_notes_end_its_lines_section(context):
    prepare.prepare(context, "0.64.1", "a fix", notes=["**A fix (0.64.1).** Fixed."])
    text = read(context, prepare.CHANGELOG)
    assert "| 0.64 | [0.64.1](#0641-a-fix) · [0.64.0](#0640-old) |" in text
    assert "| 0.65" not in text
    upgrading = read(context, prepare.UPGRADING)
    assert "**No upgrade step of its own.** Old.\n\n**A fix (0.64.1).** Fixed.\n\n## From 0.62" in upgrading


def test_a_patch_without_notes_leaves_upgrading_alone(context):
    _, changed = prepare.prepare(context, "0.64.1", "a fix")
    assert prepare.UPGRADING not in changed
    assert read(context, prepare.UPGRADING) == UPGRADING


@pytest.mark.parametrize("version", ["0.64.0", "0.63.9", "0.65"])
def test_a_version_not_above_the_manifests_is_refused(context, version):
    before = snapshot(context)
    with pytest.raises(prepare.Refused):
        prepare.prepare(context, version, TITLE)
    assert snapshot(context) == before


def test_an_empty_unreleased_is_refused_changing_nothing(context):
    (context / prepare.CHANGELOG).write_text(CHANGELOG.replace("- **A new thing** (i1).\n", ""))
    before = snapshot(context)
    with pytest.raises(prepare.Refused, match="Unreleased is empty"):
        prepare.prepare(context, "0.65.0", TITLE)
    assert snapshot(context) == before


def test_a_file_without_the_old_version_is_refused_naming_it(context):
    (context / prepare.MOVED[2]).write_text("no version here\n")
    before = snapshot(context)
    with pytest.raises(prepare.Refused, match=prepare.MOVED[2]):
        prepare.prepare(context, "0.65.0", TITLE)
    assert snapshot(context) == before


@pytest.mark.parametrize("code", [0, 1, 2])
def test_a_shipped_graph_its_audit_fails_is_refused_changing_nothing(context, code):
    """The audit is the context's own shop-ci, here a stand-in that keeps what it is asked and exits as it would."""
    (context / prepare.GRAPHS).mkdir(parents=True)
    (context / prepare.GRAPHS / "batches.run.json").write_text("{}")
    (context / prepare.SHOP_CI).parent.mkdir(parents=True, exist_ok=True)
    (context / prepare.SHOP_CI).write_text(
        "import sys\nopen('asked', 'w').write(' '.join(sys.argv[1:]))\n"
        "sys.exit('failed: stale' if %d == 1 else %d)\n" % (code, code))
    before = snapshot(context)
    if code:
        with pytest.raises(prepare.Refused, match="batches.run.json: %s" % ("failed: stale" if code == 1 else "exit 2")):
            prepare.prepare(context, "0.65.0", TITLE)
        assert snapshot(context) == before
    else:
        assert prepare.prepare(context, "0.65.0", TITLE)[1]
    assert (context / "asked").read_text() == "spec shipped graph batches.run --check"


def test_the_command_prints_its_outcome(context, monkeypatch, capsys):
    monkeypatch.chdir(context)
    assert prepare.main(["0.65.0", "--title", TITLE]) == 0
    assert capsys.readouterr().out.startswith("outcome: prepared 0.65.0 from 0.64.0: ")
    assert prepare.main(["0.65.0", "--title", TITLE]) == 1
    assert capsys.readouterr().out.startswith("outcome: refused: version 0.65.0 is not above")
