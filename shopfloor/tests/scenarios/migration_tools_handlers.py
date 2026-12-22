"""migration-tools' handlers in grammar 4 (b240, phase 19): the Givens hold the files of the repository `migrate`
runs in, tracked (committed before the command runs) or not (`an uncommitted change u1`, the file `u1.md`); every
`migrate ...` command of the generated feature runs the real script, and the hooks' commands run as hooks/hooks.json
has them, both from the plugin migration_old.plugin gives; the Thens (migration_tools_handlers_thens.py) read what it
printed and the files it left.

The scenario's instances are its lines' things; their example data is the given block. So a Given of an instance or
a link records nothing (a `local` of work_queue_world's table, which keeps the other worlds' Givens out of this
repository), "the release of this repository is `v`" writes `.shop/plugin-version` holding v, "the release of
`migrate` is `v`" runs `migrate` and the hooks from a copy of the plugin whose plugin.json says v (`ours`), and the
Thens find the files a noun phrase names by its kind (`FILES`, `ledger`)."""
import json
import os
import pathlib
import re
import shlex
import subprocess
import sys

HERE = pathlib.Path(__file__).resolve().parent
if str(HERE.parent) not in sys.path:
    sys.path.insert(0, str(HERE.parent))

from vocab import handler, runner

from scenarios.migration_old import CONTEXT, Old, plugin

WHO = {"GIT_AUTHOR_NAME": "t", "GIT_AUTHOR_EMAIL": "t@t", "GIT_COMMITTER_NAME": "t", "GIT_COMMITTER_EMAIL": "t@t"}
HOOKS = {"`migrate status --hook`": "SessionStart"}
PURPOSE = "Notes kept for a household."     # the context purpose a founding is given (b464)


def _queue_world():
    """work_queue_world as the other handler modules load it (its `local` table is that copy's)."""
    import importlib.util
    if "shop_work_queue_world" not in sys.modules:
        spec = importlib.util.spec_from_file_location("shop_work_queue_world", HERE / "work_queue_world.py")
        sys.modules["shop_work_queue_world"] = module = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(module)
    return sys.modules["shop_work_queue_world"]


local = _queue_world().local


def bare(word):
    return word.strip("`")


def held(step):
    return step.context.setdefault("tracked", {})


def migration(step):
    """True in a scenario of features/migration-tools.feature, or of a group of upgrades' own (founding, b318)."""
    return sys.modules["vocab"].origin(step.request.node) in ("migration-tools", "upgrades")


def violated(step, term):
    """The rules the scenario's own Given says the term `term` violates (`the term t1 violates `v_t11``), which
    `migrate` names: read off the scenario's steps, at least one."""
    said = re.compile(r"the term %s violates `([vw]_\w+)`$" % re.escape(term))
    codes = [m.group(1) for s in sys.modules["vocab"].vocab4.requested.scenario(step.request.node).steps
             if (m := said.match(s.name))]
    assert codes, "no Given says the term %s violates a rule" % term
    return codes


# --- Givens ---


@handler("GivenCode", "tracked file")
@handler("GivenCodeText", "tracked file")
def given_tracked(step):
    text = step.docstring if step.docstring is not None else step.quoted[0][1:-1]
    held(step)[bare(step.names[0])] = text + "\n"


def recorded(step):
    """An instance, a value or a link of the scenario's lines: the given block holds it."""
    if not migration(step):
        return False
    if step.kind == "uncommitted change":
        rel = "%s.md" % step.names[0]
        step.context.setdefault("untracked", {})[rel] = "not committed\n"
    if re.match(r"the context id \w+ does not conform to ", step.text):     # founded with no bounded context id
        step.context["context id"] = "not-a-context-id"
    if step.attribute == "release" and step.kind == "repository":     # the release `migrate` reads of it
        held(step)[".shop/plugin-version"] = bare(step.values[0]) + "\n"
        step.context["repository release"] = bare(step.values[0])
    if step.attribute == "release" and step.kind in ("tool", "plugin") and bare(step.subject or "") in ("migrate", "this plugin"):
        step.context["migrate"] = bare(step.values[0])                 # the plugin `migrate` runs from says it
    return None


for _template in ("GivenK", "GivenK_A", "GivenDoes", "GivenDoesNot"):
    local(_template)(recorded)
for _kind in ("capability", "feature", "requirement", "scenario", "term", "initiative"):
    local("GivenK", _kind)(recorded)
    local("GivenK_A", _kind)(recorded)


# --- the When ---


def ours(step):
    """(root, version) of the plugin `migrate` runs from: of the release of `migrate` a Given gave, else the default;
    holding no upgrade step after the repository's release when every upgrade step a Given gave a release is not after
    it (upgrades#r67)."""
    releases = list(step.context.get("releases", {}).values())
    here = step.context.get("repository release", "")
    last = here if releases and re.fullmatch(r"[\d.]+", here) and all(
        _number(r) <= _number(here) for r in releases) else None
    return plugin(step.context.get("migrate"), last, step.context.get("step of the release"),
                  step.context.get("step at its own release", False))


def _number(version):
    return tuple(int(p) for p in version.split("."))


def hook(step, name, folder=None, cache=None):
    """The first hook of `name`, run in `folder` (the repository) with `cache` (a new one), where a plugin notice is
    kept (i1885): `stdout` is what the session is told, `told` what the person is, "" when they are told nothing."""
    root = ours(step)[0]
    command = json.loads((root / "hooks/hooks.json").read_text())["hooks"][name][0]["hooks"][0]["command"]
    cache = cache or step.request.getfixturevalue("tmp_path_factory").mktemp("cache")
    env = dict(os.environ, CLAUDE_PLUGIN_ROOT=str(root), PYTHON=sys.executable, XDG_CACHE_HOME=str(cache), **WHO)
    done = subprocess.run(command, shell=True, cwd=folder or step.repo, env=env, capture_output=True, text=True)
    done.told = ""
    if done.stdout.startswith("{"):
        said = json.loads(done.stdout)
        done.told = said["systemMessage"]
        done.stdout = said.get("hookSpecificOutput", {}).get("additionalContext", "")
    return done


def runs_migrate(step):
    old = step.context["old"] = Old(step.repo)
    for rel, text in held(step).items():
        old.write(rel, text)
    old.git("add", "-A")
    old.git("commit", "-q", "--allow-empty", "-m", "the repository")
    old.git("branch", "-M", step.context.get("branch", "main"))     # the branch founded on (r46, b802)
    for rel, text in step.context.get("untracked", {}).items():
        old.write(rel, text)
    old.keep()
    step.context["commits"] = len(old.git("log", "--oneline").stdout.splitlines())
    if step.command in HOOKS:
        step.context["done"] = hook(step, HOOKS[step.command])
        return
    args = shlex.split(bare(step.command))[1:]
    step.context["ran"] = list(args)
    if args == ["run"]:
        args += ["--context", CONTEXT]
    if args == ["init"] and any(code == "`--id`" for code, _ in step.options):
        args += ["--id", step.context.get("context id", "bounded-context/%s" % CONTEXT)]
    if args[:1] == ["init"] and any(code == "`--purpose`" for code, _ in step.options):
        args += ["--purpose", PURPOSE]
    run = runner(step.repo, step.request, scripts=ours(step)[0] / "scripts")
    step.context["done"] = run("migrate", *args, env=dict(os.environ, **WHO))


for _command in sys.modules["vocab"].vocab4.requested.commands("migrate"):
    handler("WhenRuns", _command)(runs_migrate)


# --- what the Thens read ---


def said(step):
    done = step.context["done"]
    return done.stdout + done.stderr


def read(step, rel):
    return (step.repo / rel).read_text()


def ledger(step):
    """[(entry name, {field: value})] of the given block's decision ledger, in its order."""
    text, out = held(step).get("spec/decisions.md", ""), []
    for name, body in re.findall(r"^## decision/(\S+)\n(.*?)(?=^## |\Z)", text, re.MULTILINE | re.DOTALL):
        out.append((name, dict(re.findall(r"^(\w+): (.*)$", body, re.MULTILINE))))
    return out


def decision_file(name):
    """The design-decision `migrate run` writes of the ledger entry `name` (an entry with no number is the eighth)."""
    return "spec/decisions/%s.md" % (name if re.match(r"\d", name) else "0008-" + name)


def entries(step):
    """{the scenario's ledger entry name: the given ledger's entry}: the one that supersedes first."""
    found = ledger(step)
    ordered = sorted(found, key=lambda e: "supersedes" not in e[1])
    return {"l%d" % k: name for k, (name, _) in enumerate(ordered, 1)}


def pending(step):
    """The titles of the upgrade steps after the repository's release, up to the plugin's: every one of them, as a
    query and a session's start return them (upgrades r10, r11, r66); of `migrate upgrade`, all but the step r80
    withholds from an upgrade while the plugin's release is in its window, as the line names them, not as the code."""
    sys.path.insert(0, str(ours(step)[0] / "scripts"))
    from upgrades import migrate_upgrade
    version = held(step).get(".shop/plugin-version", "0.23.1").strip()
    key = tuple(int(p) for p in version.split(".")) if re.fullmatch(r"[\d.]+", version) else (0, 23, 1)
    there = _number(ours(step)[1])
    upgrade = step.context.get("ran") == ["upgrade"] and R80_FROM <= there < R80_BEFORE
    return [title for release, title, *_ in migrate_upgrade.STEPS
            if key < _number(release) <= there and not (upgrade and title == R80_STEP)]


R80_STEP, R80_FROM, R80_BEFORE = "requirement groups", (0, 85, 1), (0, 86, 0)     # upgrades r80
