"""The review brief's runs and Rules in a shop whose context folder sits below the git top and keeps its plugin in a
folder of its own (b1076): each `[review] checks` run that names the plugin's scripts by the plugin's own path finds
them where the context's layout keeps the plugin, so none exits 2, and the Rules quote the CLAUDE.md of the shop's
root."""
import subprocess

import batch_brief

CHECKS = ["python3 scripts/tools size --limit 300", "python3 scripts/tools check --base {forked_from}",
          "python3 scripts/features generate --check", "python3 scripts/features bindings --unbound",
          "python3 scripts/spec decisions --check"]
STAND_IN = "import sys\nprint('clean', sys.argv[1:])\n"


def git(where, *args):
    return subprocess.run(["git", *args], cwd=where, capture_output=True, text=True, check=True).stdout


def nested_shop(top):
    """A git repository at `top` holding CLAUDE.md and the context folder `ctx`, whose layout keeps its code in
    `plugin/scripts` (a plugin folder with its grammar and manifest) and whose review checks are shopfloor's: the
    context folder."""
    git(top, "init", "-q", "-b", "main")
    for key, value in (("user.name", "someone"), ("user.email", "someone@example.com"), ("commit.gpgsign", "false")):
        git(top, "config", key, value)
    (top / "CLAUDE.md").write_text("# CLAUDE.md\n\nThe shop's rules.\n")
    ctx = top / "ctx"
    plugin = ctx / "plugin"
    (plugin / "grammar").mkdir(parents=True)
    (plugin / "grammar" / "rules.md").write_text("# rules\n")
    (plugin / ".claude-plugin").mkdir()
    (plugin / ".claude-plugin" / "plugin.json").write_text('{"name": "stand-in"}\n')
    (plugin / "scripts").mkdir()
    for name in ("tools", "features", "spec"):
        (plugin / "scripts" / name).write_text(STAND_IN)
    (ctx / "context.toml").write_text('code = ["plugin/scripts"]\n')
    (ctx / ".shop").mkdir()
    (ctx / ".shop" / "delivery.toml").write_text("[review]\nchecks = [%s]\n" % ", ".join('"%s"' % c for c in CHECKS))
    git(top, "add", "-A")
    git(top, "commit", "-q", "-m", "a nested shop")
    return ctx


def test_each_run_finds_the_plugins_scripts_where_the_layout_keeps_them(tmp_path):
    ctx = nested_shop(tmp_path)
    forked = git(tmp_path, "rev-parse", "HEAD").strip()
    commands = batch_brief.checks(ctx, ctx, forked)
    assert len(commands) == len(CHECKS)
    runs = batch_brief._all(commands, ctx, None, ctx)
    for command, done in runs.items():
        assert done.returncode in (0, 1), (command, done.returncode, done.stderr)
        assert "plugin/scripts/" in command, command


def test_the_rules_quote_the_claude_md_of_the_shops_root(tmp_path):
    ctx = nested_shop(tmp_path)
    rules = batch_brief._rules(ctx)
    assert str(tmp_path / "CLAUDE.md") in rules and "no CLAUDE.md" not in rules, rules


def test_a_claude_md_in_the_context_folder_is_the_one_quoted(tmp_path):
    ctx = nested_shop(tmp_path)
    (ctx / "CLAUDE.md").write_text("# the context's\n")
    assert str(ctx / "CLAUDE.md") in batch_brief._rules(ctx)
