"""The 0.38.0 upgrade step "the domain contract" (the domain contract design, §9.6): on the frozen 0.37 copies of the
notes-cli example and the docs-shop fixture, `migrate upgrade` scaffolds the domain model, the vocabulary and the CLI
contract, imports the request pack and names by file and id each line a session rewords; a second run changes
nothing; and the copy reworded by hand passes `spec check`, `features generate --check` and `spec logic`."""
import json
import re
import shutil
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "tests"))

import domain_model
import shop_run
import toolchain
from plumbing import plugin_home
from upgrades import migrate_upgrade
from upgrades import migrate_upgrade_domain as step
from upgrades import migrate_upgrade_groups, migrate_withheld

FROZEN = ROOT / "tests/scripts/fixtures/upgrade-0.37"


def git(root, *args):
    return subprocess.run(["git", *args], cwd=root, capture_output=True, text=True, check=True).stdout


def repository(tmp_path, name, edit=None, release="0.37.0"):
    root = tmp_path / name
    shutil.copytree(FROZEN / name, root)
    if edit:
        edit(root)
    (root / ".shop").mkdir()
    (root / ".shop/plugin-version").write_text(release + "\n")
    git(root, "init", "-q", "-b", "main")
    git(root, "config", "user.name", "t")
    git(root, "config", "user.email", "t@example.org")
    git(root, "add", "-A")
    git(root, "commit", "-q", "-m", "0.37")
    return root


def migrate(root, command="upgrade"):
    return shop_run.run("migrate", command, cwd=root)


def module_field(release):
    """The field a capability names its module with once upgraded to `release`: the 0.46.0 step "modules" writes
    `module:` in place of the `area:` the 0.38.0 step gave it."""
    return "module" if migrate_upgrade.number(release) >= (0, 46, 0) else "area"


def before_line(release):
    """What stands before r1's line once upgraded to `release`: the 0.85.0 step "requirement groups" writes the
    requirement under its own heading, with its group's title, in place of the group's bullet, unless the plugin's
    release withholds it (upgrades r80)."""
    title = re.search(r"(?m)^### \[g1\] (.*)$", (FROZEN / "notes-cli/spec/capabilities/notes.md").read_text()).group(1)
    there = migrate_upgrade.number(release)
    applied = there >= (0, 85, 0) and not migrate_withheld.withheld(migrate_upgrade_groups.NAME, there, (0, 37, 0))
    return "### [r1] %s\n" % title if applied else "- [r1] "


def test_notes_cli_is_scaffolded_and_its_lines_named(tmp_path):
    root = repository(tmp_path, "notes-cli")
    done = migrate(root)
    assert done.returncode == 0, done.stderr
    model = domain_model.load(root)
    assert set(model.objects) >= {"note", "tag", "file"}
    notes = model.services["notes"]
    assert [o.name for o in notes.operations] == ["add", "list", "remove"]
    assert [p.name for p in notes.operation("add").parameters] == ["title", "tag"]
    assert "the person" in model.actors
    vocabulary = (root / "spec/vocabulary/notes-cli.md").read_text()
    assert "- **note** (noun) → object note." in vocabulary
    assert "- **add** (verb, action) → operation notes.add." in vocabulary
    assert "- **the notes service** (proper noun) → service notes." in vocabulary
    assert "- **the person** (proper noun) → actor the person." in (root / "spec/vocabulary/shared.md").read_text()
    contract = (root / "spec/adapters/cli.toml").read_text()
    assert '[operations."notes.add"]\ncommand = "notes add"' in contract
    assert 'title = { option = "--title" }' in contract
    index = (root / "spec/index.md").read_text()
    assert "imports: [request]" in index and "## Glossary" not in index and "## Relations" not in index
    capability = (root / "spec/capabilities/notes.md").read_text()
    plugin = json.loads(plugin_home.MANIFEST.read_text())["version"]
    assert "\n%s: notes-cli\n" % module_field(plugin) in capability
    assert "\n%sWhen the person runs `notes add`" % before_line(plugin) in capability       # no line reworded
    assert (root / "spec/moves.json").read_text() == "{}\n"
    assert git(root, "status", "--porcelain") == ""                       # one commit
    assert (root / ".shop/plugin-version").read_text() == plugin + "\n"       # the release upgraded to
    out = done.stdout
    assert "spec/capabilities/notes.md r1 requests notes.add(title, tag)" in out
    assert "spec/capabilities/notes.md r2 requests notes.add(title)" in out
    assert "spec/capabilities/notes.md r3 says print" in out
    assert "`notes`, spec/index.md: Kind of: tool" in out
    assert "delete, spec/index.md: a tool's act" in out


def test_a_wrapped_line_is_read_whole(tmp_path):
    """A requirement wrapped onto an indented continuation line, which spec_read joins, is read whole: its
    parameters scaffolded and its report as the unwrapped line's."""
    (tmp_path / "plain").mkdir()
    plain = migrate(repository(tmp_path / "plain", "notes-cli")).stdout

    def wrap(root):
        capability = root / "spec/capabilities/notes.md"
        text = capability.read_text()
        assert "`--title` option and the `--tag` option" in text
        capability.write_text(text.replace("`--title` option and the `--tag` option",
                                           "`--title` option and\n  the `--tag` option", 1))
    (tmp_path / "wrapped").mkdir()
    root = repository(tmp_path / "wrapped", "notes-cli", wrap)
    done = migrate(root)
    assert done.returncode == 0, done.stderr
    notes = domain_model.load(root).services["notes"]
    assert [p.name for p in notes.operation("add").parameters] == ["title", "tag"]
    assert 'tag = { option = "--tag"' in (root / "spec/adapters/cli.toml").read_text()
    assert done.stdout == plain


def test_a_second_run_changes_nothing(tmp_path):
    root = repository(tmp_path, "notes-cli")
    assert migrate(root).returncode == 0
    head = git(root, "rev-parse", "HEAD")
    again = migrate(root)
    assert again.returncode == 0 and "no upgrade step is pending" in again.stdout
    assert git(root, "rev-parse", "HEAD") == head
    assert step.plan(root).texts == {}


def test_docs_shop_is_scaffolded_with_its_state_verbs_as_relations(tmp_path):
    root = repository(tmp_path, "docs-shop")
    done = migrate(root)
    assert done.returncode == 0, done.stderr
    model = domain_model.load(root)
    assert model.objects["shopper"].relation("owns").targets == ("cart",)
    assert model.objects["cart"].attribute("load").values == ("empty", "full")
    assert model.objects["shopper"].relation("has").targets == ("cart",)       # cart | of | shopper
    assert model.objects["till"].relation("for").targets == ("shopper",)       # till | for | shopper
    vocabulary = (root / "spec/vocabulary/shop.md").read_text()
    assert "- **own** (verb, state) → relation shopper.owns." in vocabulary
    assert "pick, spec/index.md: a verb that names no operation" in done.stdout


def test_the_reworded_notes_cli_passes_the_checks_after_the_later_steps(tmp_path):
    """The notes CLI as the 0.38.0 step leaves it and a session rewords it, its model files in the old modules folder,
    which the checks refuse (b927), brought to the plugin's release by the steps after it."""
    toolchain.require()
    reworded = repository(tmp_path, "notes-cli-reworded", release="0.38.0")
    refused = shop_run.run("spec", "--root", reworded, "parse", "When the person runs `notes add`, `notes` shall exit.")
    assert refused.gave("refused") and "spec/model/" in refused.stderr, refused.stdout + refused.stderr
    done = migrate(reworded)
    assert done.returncode == 0, done.stdout + done.stderr
    # the requirement groups step leaves each feature to `features generate`, as its note tells a session (i1542 f1)
    written = shop_run.run("features", "generate", "--root", reworded)
    assert written.returncode == 0, written.stdout + written.stderr
    check = shop_run.run("spec", "--root", reworded, "check")
    assert check.returncode == 0 and "0 violations, 0 warnings" in check.stdout, check.stdout + check.stderr
    generated = shop_run.run("features", "generate", "--root", reworded, "--check")
    assert generated.returncode == 0, generated.stdout + generated.stderr
    logic = shop_run.run("spec", "--root", reworded, "logic")
    assert logic.returncode == 0 and "no findings" in logic.stdout, logic.stdout + logic.stderr


def test_a_layout_file_that_moves_the_spec_folder_holding_a_modules_folder_is_left_alone(tmp_path):
    """The guard reads the modules folders where the context's layout file puts its spec folder (b1044)."""
    for name in ("modules", "model"):
        root = tmp_path / name
        (root / "specs" / name).mkdir(parents=True)
        (root / "context.toml").write_text('spec = "specs"\n')
        (root / "specs/index.md").write_text("---\nid: bounded-context/ex.org/shop\n---\n")
        assert step.plan(root).texts == {}
