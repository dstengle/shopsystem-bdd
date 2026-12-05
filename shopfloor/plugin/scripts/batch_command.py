"""The command a batch runs in a worktree, which holds no virtual environment (b449, b940): `[batch] tests`, a chore's
check and a check of `[review] checks`, read by one rule over the places the run stands for, in order: the `tree` it
runs in, the workspace it stands for, the base checkout.

- A leading run of `NAME=value` words goes into the run's environment, the plugin's scripts kept on PYTHONPATH after
  the value given.
- A leading `python3` or `python`, after them, is `.venv/bin/python`, else `venv/bin/python`, of the first place that
  holds one (`interpreter`).
- A leading relative path under `.venv/` or `venv/` that the tree does not hold is the same path in the first place
  that holds it.
- A program that is not found fails the run, naming it (`run`).

`run` runs a command's words, as `read` (or `read_check`, of a check of `[review] checks`) gives them; `shell` gives a shell's line with its leading words so read, the rest left to the
shell."""
import os
import posixpath
import re
import shlex
import subprocess
from pathlib import Path

from batch_git import SCRIPTS, scripts_env
from plumbing import plugin_home

VENVS = (".venv", "venv")
NOT_FOUND = 127     # the shell's exit for a program it does not find
VARIABLE = re.compile(r"([A-Za-z_]\w*)=(.*)", re.DOTALL)
# one word of a shell's line, quoted or not, up to a space or a character the shell reads as its own
WORD = re.compile(r"""(?:[^\s;&|<>()`'"\\]|\\.|'[^']*'|"(?:[^"\\`]|\\.)*")+(?=\s|$)""")


def interpreter(*places):
    """`.venv/bin/python`, else `venv/bin/python`, of the first place that holds a virtual environment, else None."""
    for place in filter(None, places):
        for venv in VENVS:
            python = Path(place).resolve() / venv / "bin" / "python"
            if python.is_file():
                return python
    return None


def program(word, *places):
    """The program the leading word of a command names: the interpreter for `python3` or `python`, the path in the
    first place that holds it for one under a virtual environment the tree (the first place) does not hold."""
    if word in ("python3", "python"):
        return str(interpreter(*places) or word)
    path = posixpath.normpath(word)
    if path.split("/")[0] in VENVS and "/" in path and not (Path(places[0]) / path).exists():
        for place in filter(None, places[1:]):
            found = Path(place).resolve() / path
            if found.exists():
                return str(found)
    return word


def variables(words):
    """({name: value} of the leading `NAME=value` words, the words after them)."""
    found, rest = {}, list(words)
    while rest and VARIABLE.fullmatch(rest[0]):
        name, value = VARIABLE.fullmatch(rest.pop(0)).groups()
        found[name] = value
    return found, rest


def environment(given):
    """The environment of a run given the variables `given`: the plugin's scripts last on PYTHONPATH."""
    env = dict(scripts_env(), **given)
    if "PYTHONPATH" in given:
        env["PYTHONPATH"] = os.pathsep.join(filter(None, [given["PYTHONPATH"], str(SCRIPTS)]))
    return env


def read(words, *places):
    """(the words run, the environment they run in) of a command's `words`."""
    given, rest = variables(words)
    return [program(w, *places) for w in rest[:1]] + rest[1:], environment(given)


def read_check(words, *places):
    """`read` of a check of `[review] checks`: `python3` left as it is before a script of the plugin's own, at its
    scripts' path or, in a worktree of the plugin's own repository, in the tree's `scripts/`, or in the scripts of the
    folder the tree's layout keeps a plugin in (shopfloor's `plugin/scripts/`, plugin_home.plugin_folder, b1020);
    `tools` picks its own (b941)."""
    ran, env = read(words, *places)
    rest = variables(words)[1]
    if len(rest) > 1 and rest[0] in ("python3", "python"):
        own = {SCRIPTS.resolve()}
        if SCRIPTS.resolve().parent in {Path(p).resolve() for p in filter(None, places)}:
            own.add(Path(places[0]).resolve() / SCRIPTS.name)
        kept = plugin_home.plugin_folder(places[0])
        if kept is not None:
            own.add(Path(kept).resolve() / plugin_home.relative(plugin_home.SCRIPTS))
        if (Path(places[0]) / rest[1]).resolve().parent in own:
            ran[0] = rest[0]
    return ran, env


def kept(command, tree):
    """The check `command` with each relative path under the plugin's own scripts folder (as the plugin's home names
    it) that the context folder `tree` does not hold named where the tree's layout keeps the plugin's scripts
    (plugin_home.in_tree, b1076): a context that keeps its plugin in a folder of its own runs its own scripts; the
    command as it was when it names none."""
    own = plugin_home.relative(plugin_home.SCRIPTS)
    scripts = plugin_home.in_tree(tree, plugin_home.SCRIPTS)
    words, moved = shlex.split(command), False
    for at, word in enumerate(words):
        parts = Path(posixpath.normpath(word)).parts
        if len(parts) > 1 and parts[0] == own and not Path(word).is_absolute() and not (Path(tree) / word).exists():
            found = scripts.joinpath(*parts[1:])
            if found.exists():
                words[at], moved = found.relative_to(Path(tree)).as_posix(), True
    return shlex.join(words) if moved else command


def said(words, run_words):
    """The command as a refusal gives it: its variables, then the words run."""
    given, _ = variables(words)
    return " ".join(["%s=%s" % (n, shlex.quote(v)) for n, v in given.items()] + [shlex.quote(w) for w in run_words])


def run(words, tree, env):
    """The completed run of `words` in `tree`; a program that is not found, or not one that runs, a failed run that
    names it."""
    if not words:
        return subprocess.CompletedProcess(words, NOT_FOUND, "", "the command names no program\n")
    try:
        return subprocess.run(words, cwd=tree, capture_output=True, text=True, env=env)
    except (FileNotFoundError, PermissionError) as err:
        return subprocess.CompletedProcess(words, NOT_FOUND, "", "%s: %s\n" % (err.filename or words[0], err.strerror))


def shell(line, *places):
    """The shell's line `line` with its leading words read: PYTHONPATH's value followed by the plugin's scripts, the
    program in place of its word. A word the shell makes itself (`$(...)`) leaves the rest to it."""
    at, out = 0, ""
    while True:
        at += len(line[at:]) - len(line[at:].lstrip())
        found = WORD.match(line, at)
        if found is None:
            return out + line[at:]
        word, at = found.group(), found.end()
        given = VARIABLE.fullmatch(word)
        if given is None:
            bare = shlex.split(word)[0]
            runs = program(bare, *places)
            return out + (word if runs == bare else shlex.quote(runs)) + line[at:]
        if given.group(1) == "PYTHONPATH":
            word += (":" if given.group(2) else "") + shlex.quote(str(SCRIPTS))
        out += word + " "
