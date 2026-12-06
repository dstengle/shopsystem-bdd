"""The 0.53.0 upgrade step "status gates" (b3, upgrades#r52; decision 0156): from 0.53.0 every `shop` command exits 0
but on a crash, a refusal and a failed check included, so a line that reads the exit of a `shop` command no longer
gates on what it did. The step changes no file, and reports, as `notes`, each status gate of a tracked file, by its
path from the top folder of the repository and its line, with the gate on the outcome in its place:
`<command> 2>&1 | grep -qx 'outcome: passed'` (`outcome: done` of a command that is no check), the line each command
says last (adapter_cli_respond's `say`). A status gate is a line that runs a `shop` command (`shop <name>`, or the
plugin's script `.../shop <name>`) and reads its exit:
- any such line of a CI workflow (`.github/workflows/*.yml`, `.gitlab-ci.yml`), of a Makefile (`Makefile`,
  `GNUmakefile`, `*.mk`), of `.shop/delivery.toml`'s `[batch] tests` and `[review] checks`, and of the check of a chore
  of a backlog item not delivered nor withdrawn (`Check: ...` of its `## Chore`): each of them gates on its exit;
- a line of a shell script (`*.sh`, `*.bash`, or a shebang naming a shell) that reads it: before `&&` or `||`, after
  `if`, `while`, `until` or `!`, or anywhere in a script that says `set -e`.
A line that already reads `outcome:` is gated on its outcome, and left out."""
import re
import subprocess
from pathlib import Path

from plumbing import layout
from plumbing.frontmatter import frontmatter

from upgrades.migrate_upgrade_ids import Changes

NAME = "status gates"
WHAT = ("name by path and line each line of a tracked file that reads the exit of a shop command, with the gate on its "
        "outcome in its place")
GATE = "2>&1 | grep -qx 'outcome: passed'"
NAMES = ("work", "spec", "model", "measure", "migrate", "tools", "features")
COMMAND = re.compile(r"""(?:^|(?<=[\s;&|(`'"=]))(?:[\w.${}/-]*/)?shop["']?[ \t]+(?:%s)\b[^;&|)`'"\n]*"""
                     % "|".join(NAMES))
READS = re.compile(r"^\s*(?:if|while|until|elif|!)\s")
SET_E = re.compile(r"^\s*set\s+-[a-zA-Z]*e", re.MULTILINE)
SHEBANG = re.compile(r"^#!.*\b(?:ba|z|k|da)?sh\b")
DONE = ("delivered", "withdrawn")


def _top(root):
    return layout.top_level(root) or Path(root)


def _tracked(top):
    out = subprocess.run(["git", "ls-files", "-z"], cwd=top, capture_output=True, text=True, check=True).stdout
    return [rel for rel in out.split("\0") if rel]


def _text(path):
    try:
        return path.read_text()
    except (OSError, UnicodeDecodeError):
        return None


def _all(text):
    """Every line that runs a `shop` command: (line number, line)."""
    return [(n, line) for n, line in enumerate(text.splitlines(), 1) if COMMAND.search(line)]


def _script(text):
    """The lines of a shell script that read a `shop` command's exit."""
    if SET_E.search(text):
        return _all(text)
    out = []
    for n, line in _all(text):
        after = line[COMMAND.search(line).end():]
        if READS.match(line) or re.match(r"\s*(?:&&|\|\|)", after):
            out.append((n, line))
    return out


def _delivery(text):
    """The lines of `[batch] tests` and `[review] checks` that run a `shop` command."""
    out, table, key = [], None, None
    for n, line in enumerate(text.splitlines(), 1):
        header = re.match(r"^\s*\[([^\]]+)\]\s*$", line)
        if header:
            table, key = header.group(1).strip(), None
            continue
        named = re.match(r"^\s*(\w+)\s*=", line)
        key = named.group(1) if named else key
        if (table, key) in (("batch", "tests"), ("review", "checks")) and COMMAND.search(line):
            out.append((n, line))
    return out


def _chore(text):
    """The `Check:` line of a live item's `## Chore` that runs a `shop` command."""
    if str(frontmatter(text)[0].get("status", "")) in DONE:
        return []
    return [(n, line) for n, line in _all(text) if line.startswith("Check:")]


def reader(rel, path, backlog):
    """How the tracked file `rel` is read for its status gates, or None when it holds none."""
    name = rel.rsplit("/", 1)[-1]
    if (rel.startswith(".github/workflows/") and name.endswith((".yml", ".yaml"))) or rel == ".gitlab-ci.yml":
        return _all
    if name in ("Makefile", "GNUmakefile", "makefile") or name.endswith(".mk"):
        return _all
    if rel == backlog[0]:
        return _delivery
    if rel.startswith(backlog[1]) and name.endswith(".md"):
        return _chore
    if name.endswith((".sh", ".bash")):
        return _script
    if "." not in name:
        try:
            with open(path, "rb") as handle:
                first = handle.readline(200).decode("utf-8", "replace")
        except OSError:
            return None
        return _script if SHEBANG.match(first) else None
    return None


def gates(root):
    """Each status gate of a tracked file: (path from the top folder, line number, line)."""
    top = _top(root)
    lay = layout.located(root)
    kept = (lay.delivery.resolve().relative_to(top.resolve()).as_posix(),
            lay.backlog.resolve().relative_to(top.resolve()).as_posix() + "/")
    out = []
    for rel in _tracked(top):
        path = top / rel
        read = reader(rel, path, kept)
        text = _text(path) if read else None
        if text and "shop" in text:
            out += [(rel, n, line.strip()) for n, line in read(text) if "outcome:" not in line]
    return out


def plan(root):
    changes = Changes()
    changes.notes = []
    for rel, n, line in gates(Path(root)):
        commands = [m.group(0).strip() for m in COMMAND.finditer(line)]
        instead = "; ".join("%s %s" % (command, GATE) for command in commands)
        changes.notes.append("%s: %s:%d: %s reads the exit of shop, 0 from 0.53.0 on a refusal and a failed check: "
                             "gate on its outcome, %s (outcome: done of a command that is no check)"
                             % (NAME, rel, n, line, instead))
    return changes
