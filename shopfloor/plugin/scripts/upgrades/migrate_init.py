"""`migrate init --id <bounded context id> [--purpose <context purpose>]` (b318): a new bounded context founded in the
repository it is run in, its context scaffold written and committed in one commit: `spec/index.md` (the id, its
kind, the last part of the id the title, `language: codified-2`, `imports: [base, request]` (the base pack, b609), the context purpose, if given, under `## Purpose`, b464),
`spec/universal.md` (no condition), `spec/modules/`, `spec/vocabulary/`,
`spec/capabilities/`, `.shop/backlog/`, `.shop/records/README.md` (an empty records index), `.shop/plugin-version`
(the plugin's release), `.shop/delivery.toml` (every key commented out at its default), `features/` and
`tests/scenarios/conftest.py`, each empty directory with a `.gitkeep`, and the ignore file `.gitignore` naming the
interpreter and the caches (b454; an existing one given the names it lacks, a name matched as git matches a line, its
leading or trailing slash no other entry, and left out of the commit when it lacks none, b470), and the layout file
`context.toml` the folder holds, if any, committed unchanged with them (b1060). Founded on a branch other than the
base branch `main`, it says so on stderr naming the branch, and still founds (b802). A repository with an index file or a shop
directory is refused, never merged into; an existing `features/` or conftest is left as it is."""
import re
import subprocess
import sys

import model_forms
import spec_modules
from plumbing import layout, shop_files
from plumbing.shop_refused import Refused
from record_write import README_HEAD

from upgrades.migrate_upgrade import identity, plugin_version

FORM = re.compile(r"bounded-context/[a-z0-9-]+(\.[a-z0-9-]+)+(/[A-Za-z0-9][A-Za-z0-9._-]*)+")
DEFAULT = layout.default()       # the layout a new context is founded with, unless its folder holds a layout file
CONFTEST = (DEFAULT.scenarios / "conftest.py").as_posix()
IGNORE = ".gitignore"
IGNORED = (".venv/", "__pycache__/", ".pytest_cache/", ".ruff_cache/")
BASE = "main"       # the base branch: `.shop/delivery.toml`'s default, which the founding writes commented out

INDEX = """---
id: {id}
kind: {kind}
title: {title}
language: codified-2
imports: [base, request]
---

# {title}

## Purpose
{purpose}
## Composition
"""

UNIVERSAL = """---
id: capability/{path}/universal
kind: {kind}
title: Universal conditions
narrator: every trace of every delivery and every tool
group: guarantees
language: codified-2
retired: []
---

# Universal conditions

## Purpose

The statements that are true in every state of every trace, each written once here and never restated in a
requirement.

## Behaviour
"""

DELIVERY = """# How this repository's batches are delivered (`work batch`), every key at its default: uncomment one to change it.

# The base branch `tools check` with no paths checks the branch's change against.
# base = "main"

# How many ready items a batch picks.
# batch_size = 4

# [batch]
# The prefix every push and gh call takes, such as a command that gives them credentials.
# push = ""
# The command a task's tests run with.
# tests = "python3 -m pytest -q -p work_items"
# Where a batch's worktrees go.
# worktrees = ".shop/worktrees"
# The batch rules of this context's own setup, each given to every agent that runs a batch.
# rules = []
# What drives each batch a session starts: "batch-workflow" or "graph-runner".
# driver = "batch-workflow"

# [review]
# The changed lines a pull request review reads before it says the batch is too big.
# size = 1000
# The checks a pull request review runs.
# checks = [
#   "python3 {scripts}/tools size --limit 300",
#   "python3 {scripts}/tools check --base {forked_from}",
#   "python3 {scripts}/features generate --check",
#   "python3 {scripts}/features bindings --unbound",
#   "python3 {scripts}/spec decisions --check",
# ]

# [prices]
# A model's price per million tokens, over the plugin's dated table: "<model>" = { input = 0.0, output = 0.0 }
"""

CONFTEST_TEXT = '''"""The generated features' scenarios: one `test_<capability>.py` a capability binds its feature's steps.

The plugin's pytest plugin `work_items` is loaded here, so that a plain `python -m pytest` registers each @g<n> and
@r<n> tag as a mark and runs a scenario of an `unbuilt:` requirement as a strict expected failure. Its scripts are
found on the path (PYTHONPATH), else in `$CLAUDE_PLUGIN_ROOT`, else in the plugin cache's folder of the release
`.shop/plugin-version` names."""
import importlib.util
import os
import pathlib
import sys

import pytest

ROOT = pathlib.Path(__file__).resolve().parents[2]


def _scripts():
    """The plugin's scripts directory, or None when `work_items` is importable already."""
    if importlib.util.find_spec("work_items") is not None:
        return None
    root = os.environ.get("CLAUDE_PLUGIN_ROOT")
    places = [pathlib.Path(root) / "scripts"] if root else []
    release = ROOT / ".shop" / "plugin-version"
    if release.is_file():
        home = pathlib.Path(os.environ.get("CLAUDE_CONFIG_DIR") or pathlib.Path.home() / ".claude")
        version = release.read_text().strip()
        places += sorted((home / "plugins" / "cache").glob("*/shopfloor/%s/scripts" % version))
        places += sorted((home / "plugins" / "cache").glob("*/shopsystem-bdd/%s/scripts" % version))
    for place in places:
        if (place / "work_items.py").is_file():
            return place
    raise pytest.UsageError("the plugin's pytest plugin work_items is not found: put the plugin's scripts on "
                            "PYTHONPATH or name the plugin in $CLAUDE_PLUGIN_ROOT")


def pytest_configure(config):
    if config.pluginmanager.has_plugin("work_items"):     # loaded already, as by -p work_items
        return
    scripts = _scripts()
    if scripts is not None:
        sys.path.append(str(scripts))
    config.pluginmanager.import_plugin("work_items")
'''


def scaffold(ident, purpose=None, lay=DEFAULT):
    """{path: text} of the context scaffold of the bounded context `ident`, its context purpose, if given, under the
    index file's `## Purpose` (b464), each path relative to the folder of a context laid out as `lay`."""
    path = ident.split("/", 1)[1]
    said = "\n%s\n" % purpose.strip() if purpose and purpose.strip() else ""
    keep = (lay.spec / spec_modules.NAME, lay.vocabulary, lay.capabilities, lay.backlog)
    files = {lay.index: INDEX.format(id=ident, kind=model_forms.kind_of("index file"),
                                     title=ident.rsplit("/", 1)[1], purpose=said),
             lay.universal: UNIVERSAL.format(path=path, kind=model_forms.kind_of("universal conditions file")),
             **{folder / ".gitkeep": "" for folder in keep},
             lay.records / "README.md": README_HEAD,
             lay.plugin_version: plugin_version() + "\n",
             lay.delivery: DELIVERY}
    return {lay.relative(rel): text for rel, text in files.items()}


def ignore_text(root):
    """The ignore file's text: the repository's own, if any, with each name of IGNORED it lacks added at its end; a
    name it holds with or without a trailing slash is not lacked (b470), as git matches a line: one with a leading
    slash is anchored at the top, so it covers no name of IGNORED, each to be ignored at any depth (b487)."""
    path = root / IGNORE
    text = path.read_text() if path.is_file() else ""
    held = {line.strip().rstrip("/") for line in text.splitlines()}
    missing = [name for name in IGNORED if name.rstrip("/") not in held]
    if text and not text.endswith("\n"):
        text += "\n"
    return text + "".join(name + "\n" for name in missing)


def check(root, ident):
    """Refused unless `ident` is a bounded context id and the repository at `root` holds no context yet."""
    if ident is None:
        raise Refused("the bounded context at %s is founded with no context id: give {names} "
                      "bounded-context/<domain>/<path>" % root, reason="bounded context with no context id",
                      names=["parameter:context id"])
    if not FORM.fullmatch(ident):
        raise Refused("the context id %s is not a bounded context id: bounded-context/<domain>/<path>, "
                      "its <domain> a domain name with a dot (example.org)" % ident,
                      reason="context id not a bounded context id", names=["parameter:context id"])
    lay = layout.located(root)
    if lay.index.exists():
        raise Refused("this bounded context has an index file already: spec/index.md; nothing written",
                      reason="index file present", names=["file:spec/index.md"])
    if lay.shop.exists():
        raise Refused("this repository has a shop directory already: .shop; nothing written",
                      reason="shop directory present", names=["file:.shop"])


def branch_warning(root):
    """The warning of a founding on a branch other than the base branch (b802), naming the branch; None on the base
    branch or a detached HEAD."""
    done = subprocess.run(["git", "symbolic-ref", "--short", "-q", "HEAD"], cwd=root, capture_output=True, text=True)
    branch = done.stdout.strip()
    if done.returncode != 0 or not branch or branch == BASE:
        return None
    return ("warning: this bounded context is founded on the branch %s, not the base branch %s; its batches fork "
            "from %s: rename it with git branch -M %s, or set base in .shop/delivery.toml" % (branch, BASE, BASE, BASE))


def run(args):
    """Found the bounded context in the top level of the git repository the request starts in."""
    here = layout.start_folder()
    root = layout.top_level(here)
    if root is None:
        raise Refused("could not find a git repository at %s" % here)
    check(root, args.id)
    if not identity(root):      # the person's name and email, asked for, never made up (b415)
        raise Refused('git has no identity to commit the context with: ask the person for theirs and set it with git '
                      'config user.name "…" and git config user.email "…"; nothing written')
    lay = layout.located(root)
    files = scaffold(args.id, getattr(args, "purpose", None), lay)
    if not lay.features.exists():
        files[lay.relative(lay.features / ".gitkeep")] = ""
    conftest = lay.relative(lay.scenarios / "conftest.py")
    if not (root / conftest).exists():
        files[conftest] = CONFTEST_TEXT
    ignore = ignore_text(root)
    if not (root / IGNORE).is_file() or (root / IGNORE).read_text() != ignore:     # one that lacks nothing left alone
        files[IGNORE] = ignore

    made = sorted({p for rel in files for p in (root / rel).parents if root in p.parents and not p.exists()},
                  key=lambda p: -len(p.parts))
    found = [layout.FILE] if (root / layout.FILE).is_file() else []     # committed as it is, never rewritten (b1060)

    def write():
        for rel, text in files.items():
            (root / rel).parent.mkdir(parents=True, exist_ok=True)
            (root / rel).write_text(text)
    try:
        shop_files.committed(root, sorted([*files, *found]), "migrate init: %s" % args.id, write)
    except Refused:
        for folder in made:      # the files are put back by `committed`; the folders it made go too
            if folder.is_dir() and not any(folder.iterdir()):
                folder.rmdir()
        raise
    for rel in sorted(files):
        print("wrote %s" % rel)
    warning = branch_warning(root)
    if warning:
        print(warning, file=sys.stderr)
    return 0
