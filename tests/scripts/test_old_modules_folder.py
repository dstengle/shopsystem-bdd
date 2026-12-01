"""A repository that holds its model files in the old modules folder `spec/model/` (b927, checking r183, parsing r32):
every command that reads the domain model refuses it naming the folder and `shop migrate upgrade`, `spec check` fails
with that one file problem, with `spec/modules/` beside it or not, and what reads no model goes on."""
import json
import os

import pytest
import shop_run
from backlog_testing import git, state, work, write_item
from test_backlog_terms import modelled  # noqa: F401  (the fixture)

SAID = "spec/model/ is the modules folder of a release before 0.47.0: run shop migrate upgrade"
LINE = "When the person adds a note, the notes service shall file the note."
HELD = "\n## Requirements\n\n### notebook\n\n#### [g90] Kept\n- [r90] %s\n" % LINE
CHECKED = "0 violations, 0 warnings, 0 unresolved references, 1 file problems"


@pytest.fixture(params=("alone", "beside"))
def old(request, modelled):  # noqa: F811
    """The old folder in place of `spec/modules/`, or one of its model files beside it."""
    if request.param == "alone":
        git(modelled, "mv", "spec/modules", "spec/model")
    else:
        (modelled / "spec/model").mkdir()
        (modelled / "spec/model/kept.md").write_text((modelled / "spec/modules/notes.md").read_text())
    (modelled / ".shop/plugin-version").write_text("0.46.0\n")
    git(modelled, "add", "-A")
    git(modelled, "commit", "-q", "-m", "the old modules folder")
    return modelled


@pytest.mark.parametrize("program, args", [
    ("spec", ("parse", LINE)), ("spec", ("lexicon",)), ("spec", ("lexicon", "--check")), ("spec", ("logic",)),
    ("spec", ("facts",)), ("spec", ("annotate",)), ("spec", ("coupling",)), ("spec", ("explain", "notebook#r1")),
    ("spec", ("parse", "--item", "b1", LINE)), ("features", ("generate", "--check", "--root", ".")),
    ("work", ("line", "b1", "--into", "notebook", LINE)), ("work", ("ready", "b2"))])
def test_a_reader_of_the_model_refuses_it(old, program, args):
    write_item(old, "b2", status="shaped", title="Keep the notes", body=HELD)
    before = state(old)
    root = () if program == "features" else ("--root", old)
    done = shop_run.run(program, *root, *args, cwd=old)
    assert done.gave("refused") and SAID in done.stderr, done.stdout + done.stderr
    assert state(old) == before


@pytest.mark.parametrize("args", [(), ("--item", "b1")])
def test_the_check_fails_with_the_folder_its_one_file_problem(old, args):
    done = shop_run.run("spec", "--root", old, "check", *args)
    assert done.gave("failed") and done.stdout.splitlines() == ["file: " + SAID, CHECKED], done.stdout + done.stderr
    found = json.loads(shop_run.run("spec", "--root", old, "check", "--json", *args).stdout)["content"]
    assert found["problems"] == [SAID] and found["violations"] == [], found


@pytest.mark.parametrize("args", [("list",), ("show", "b1"), ("backlog",)])
def test_the_backlog_is_read(old, args):
    write_item(old, "b2", status="shaped", title="Keep the notes", body=HELD)
    done = work(old, *args)
    assert done.returncode == 0 and SAID not in done.stdout + done.stderr, done.stdout + done.stderr


def test_the_upgrades_commands_go_on(old):
    done = shop_run.run("migrate", "status", cwd=old)
    assert done.returncode == 0 and 'pending upgrade step 0.47.0 "the modules folder"' in done.stdout, done.stderr


@pytest.mark.parametrize("script, hook", [("shop", ("migrate", "status", "--hook")), ("conversation_hook", ("names",)),
                                          ("conversation_hook", ("directives",)), ("request_hook", ("watch",)),
                                          ("tutorial_hook", ("status",))])
def test_a_session_starts(old, script, hook):
    done = shop_run.run(script, *hook, cwd=old, input='{"session_id": "s", "cwd": "%s"}' % old, timeout=60,
                        env=dict(os.environ, SHOPSYSTEM_WORK_GH="false"))
    assert done.returncode == 0 and SAID not in done.stdout + done.stderr, done.stdout + done.stderr


def test_an_old_folder_with_no_model_file_is_none(modelled):  # noqa: F811
    (modelled / "spec/model").mkdir()
    (modelled / "spec/model/.gitkeep").write_text("")
    done = shop_run.run("spec", "--root", modelled, "parse", LINE)
    assert done.returncode == 0, done.stderr


@pytest.mark.parametrize("release", ["0.23.1", "0.31.0", "0.37.0", "0.44.0", "0.46.0"])
def test_migrate_upgrade_moves_the_files_and_the_model_is_read(modelled, release):  # noqa: F811
    """The upgrade the refusal names runs whatever release is recorded: no earlier step reads the folder as it is."""
    git(modelled, "mv", "spec/modules", "spec/model")
    (modelled / "spec/decisions").mkdir(exist_ok=True)
    (modelled / "spec/decisions/0001-kept.md").write_text(
        "---\nid: design-decision/ex.com/prod/ctx/kept\nkind: design-decision\nsummary: Kept.\nstatus: accepted\n---\n")
    (modelled / ".shop/plugin-version").write_text(release + "\n")
    git(modelled, "add", "-A")
    git(modelled, "commit", "-q", "-m", "the old modules folder")
    done = shop_run.run("migrate", "upgrade", cwd=modelled)
    assert done.returncode == 0, done.stdout + done.stderr
    assert (modelled / "spec/modules/notes.md").is_file() and not (modelled / "spec/model").exists()
    assert shop_run.run("spec", "--root", modelled, "parse", LINE).returncode == 0
