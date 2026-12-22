"""`shop`, the plugin's one command (decision 0132): `shop <command> <args>` runs the plugin's command of that name with
the same arguments, its output and exit unchanged, and `shop --help` lists the commands."""
import subprocess
import sys

import pytest
from plumbing import layout, plugin_home

SCRIPTS = plugin_home.SCRIPTS
COMMANDS = ("work", "spec", "measure", "migrate", "tools", "features")


def run(*args, cwd=None):
    return subprocess.run([sys.executable, *args], capture_output=True, text=True, timeout=600, cwd=cwd)


@pytest.mark.parametrize("command", COMMANDS)
def test_shop_answers_a_command_as_the_command_does(command):
    shop, direct = run(str(SCRIPTS / "shop"), command, "--help"), run(str(SCRIPTS / command), "--help")
    assert (shop.stdout, shop.stderr, shop.returncode) == (direct.stdout, direct.stderr, direct.returncode)
    assert shop.returncode == 0 and shop.stdout.startswith(f"usage: shop {command}"), shop.stdout


def test_shop_keeps_a_refusal_and_its_exit():
    shop, direct = run(str(SCRIPTS / "shop"), "spec", "nosuch"), run(str(SCRIPTS / "spec"), "nosuch")
    assert direct.returncode == 0 and direct.stderr.endswith("outcome: refused\n"), direct.stderr
    assert (shop.stdout, shop.stderr, shop.returncode) == (direct.stdout, direct.stderr, direct.returncode)


def test_shop_runs_from_another_directory(tmp_path):
    done = run(str(SCRIPTS / "shop"), "tools", "--help", cwd=tmp_path)
    assert done.returncode == 0 and done.stdout.startswith("usage: shop tools"), done.stderr


def test_shop_help_lists_every_command():
    done = run(str(SCRIPTS / "shop"), "--help")
    assert done.returncode == 0 and done.stdout.startswith("usage: shop"), done.stdout
    for command in COMMANDS:
        assert command in done.stdout
    assert "model" not in done.stdout


def test_shop_refuses_a_command_it_does_not_run():
    for args in ([], ["model"], ["nosuch"]):
        done = run(str(SCRIPTS / "shop"), *args)
        assert done.returncode == 0 and "usage: shop" in done.stderr, (args, done.stderr)
        assert done.stderr.endswith("outcome: refused\n"), (args, done.stderr)


def test_shop_runs_a_subcommand_that_takes_no_root_from_the_context_folder(tmp_path):
    """`shop --root c1 features count --by-tag` counts c1's features, not the current folder's (i1450 f1)."""
    for folder, tag in (("c1", "r1"), (".", "r9")):
        features = layout.located(tmp_path / folder).features
        features.mkdir(parents=True)
        (features / "a.feature").write_text(f"Feature: a\n\n  @{tag}\n  Scenario: one\n    Given x\n")
    done = run(str(SCRIPTS / "shop"), "--root", "c1", "features", "count", "--by-tag", cwd=tmp_path)
    assert "r1" in done.stdout and "r9" not in done.stdout, done.stdout + done.stderr


def entry():
    """The program `shop` as a module."""
    from importlib.machinery import SourceFileLoader
    from importlib.util import module_from_spec, spec_from_loader
    loader = SourceFileLoader("shop_entry", str(SCRIPTS / "shop"))
    shop = module_from_spec(spec_from_loader("shop_entry", loader))
    loader.exec_module(shop)
    return shop


@pytest.mark.parametrize("args", [
    ("spec", "list", "decisions"), ("work", "list"), ("measure", "batch", "batch-1"), ("migrate", "status"),
    ("features", "count", "--by-tag"), ("features", "vocab"), ("tools", "size"), ("tools", "code-map", "x")])
def test_a_root_after_any_subcommand_is_the_root_before_the_command(tmp_path, args):
    """r34 (i1868): the same output and outcome, whichever side of the subcommand the folder is given."""
    index = layout.located(tmp_path / "c1").index
    index.parent.mkdir(parents=True)
    index.write_text("---\nid: bounded-context/ex.com/prod/c1\n---\n# c1\n")
    before = run(str(SCRIPTS / "shop"), "--root", "c1", *args, cwd=tmp_path)
    for given in (("--root", "c1"), ("--root=c1",)):
        after = run(str(SCRIPTS / "shop"), *args, *given, cwd=tmp_path)
        assert (after.stdout, after.stderr, after.returncode) == (before.stdout, before.stderr, before.returncode)
        assert "unrecognized arguments: --root" not in after.stderr, after.stderr


def test_shop_takes_the_root_out_of_the_command_s_arguments_up_to_the_separator():
    shop = entry()
    assert shop.rooted_after(["explain", "a#r1", "--root", "c1"]) == (["c1"], ["explain", "a#r1"])
    assert shop.rooted_after(["test", "-q", "--root=c1", "--", "--root", "c2"]) == (
        ["c1"], ["test", "-q", "--", "--root", "c2"])
    assert shop.rooted_after(["explain", "--root"]) == ([], ["explain", "--root"])
    assert shop.passed_on("c1", "features", ["test", "-q"]) == ["test", "--root", "c1", "-q"]


def test_shop_refuses_two_different_roots_and_takes_one_folder_given_twice(tmp_path):
    """r35 (i1868): each folder is named; one folder spelled two ways is one."""
    for folder in ("c1", "c2"):
        (tmp_path / folder).mkdir()
    done = run(str(SCRIPTS / "shop"), "--root", "c2", "spec", "list", "decisions", "--root", "c1", cwd=tmp_path)
    assert done.stderr == ("shop: two context folders given: --root c2 and --root c1\noutcome: refused\n"), done.stderr
    assert done.returncode == 0 and not done.stdout, done.stdout
    same = run(str(SCRIPTS / "shop"), "--root", "c1", "tools", "size", "--root", str(tmp_path / "c1"), cwd=tmp_path)
    assert "two context folders" not in same.stderr, same.stderr


def test_shop_moves_to_the_folder_for_each_subcommand_that_reads_no_root():
    shop = entry()
    for sub in ("map", "tests-of", "untested", "refs", "probe", "install"):
        assert shop.moved("tools", ["--python", "py", sub]) and shop.passed_on("c1", "tools", [sub]) == [sub], sub
    for sub in ("count", "list", "deprecated", "bindings", "test"):
        assert shop.moved("features", ["--dir", "f", sub]), sub
    for command, sub in (("tools", "check"), ("tools", "size"), ("features", "generate"), ("features", "vocab")):
        assert shop.passed_on("c1", command, [sub]) == ["--root", "c1", sub], (command, sub)
