"""tools: ruff, vulture and import-linter over the paths given or changed (check): with no paths, the Python files
the working tree changed against `--base`, files no commit holds yet among them (code-analysis r27), else its kept changes since it forked from its base branch (`base`),
`main` or the branch the `base` of `.shop/delivery.toml` names (b490); none there is a refusal naming that branch
(b293); paths given with `--base` are refused, naming the base revision (code-analysis r26). import-linter runs with `scripts/` on its path
when `.importlinter` names a root package there (b614). A tool that is missing is a refusal naming it, once each of the
others ran and printed (b942): a check that could not run, apart from one that found something. The changed files
are read relative to the context folder, which may be below the top level of its git repository (b1064), and given
to the tools relative to the context folder `--root` names, which the check runs from (i1424). Where the settings
hold the code rule `size`, a changed Python file over the size limit fails the check, printed with its line count
(code-analysis r28), as `work batch done` refuses it."""
import configparser
import os
import shutil
import subprocess
import tomllib

import delivery_settings
import tools_layout
import tools_size
from plumbing import layout
from tools_env import TOOLS, Refused, probed


def settings():
    """The data of the context's settings file, `.shop/delivery.toml`; none when there is no such file."""
    path = layout.located(layout.context_folder()).delivery
    try:
        return tomllib.loads(path.read_text(encoding="utf-8")) if path.is_file() else {}
    except tomllib.TOMLDecodeError as err:
        raise Refused("%s: %s" % (path, err)) from None


def base():
    """The base branch of the repository: the `base` of `.shop/delivery.toml`, else `main`."""
    named = settings().get("base")
    return named if isinstance(named, str) and named else "main"


def sized(changed, folder):
    """The size rule, where the settings hold it (code-analysis r28): each changed Python file over the size limit
    printed with its line count, as `work batch done` refuses it (tools_size's `exceeding`); True when there is one."""
    print("== size ==")
    over = [(path, tools_size.line_count(folder / path)) for path in changed if (folder / path).is_file()]
    over = [(path, count) for path, count in over if count > tools_size.DEFAULT_LIMIT]
    for path, count in over:
        print("%s %d" % (path, count))
    print("over the size limit of %d lines: %s" % (tools_size.DEFAULT_LIMIT, ", ".join(p for p, _ in over))
          if over else "no changed Python file over %d lines" % tools_size.DEFAULT_LIMIT)
    return bool(over)


def linter(python):
    """`lint-imports` beside the interpreter, else the one on PATH (a user install's, b614), else beside it."""
    beside = os.path.join(os.path.dirname(python), "lint-imports")
    return beside if os.path.isfile(beside) else shutil.which("lint-imports") or beside


def linter_env(folder):
    """The environment import-linter runs in from the context folder `folder`: `scripts/` first on PYTHONPATH when a
    root package `.importlinter` names is a folder of it (the plumbing, b614), else the environment as it is."""
    config = configparser.ConfigParser()
    try:
        config.read(folder / ".importlinter", encoding="utf-8")
    except configparser.Error:
        return None
    named = config.get("importlinter", "root_packages", fallback="").split()
    named += config.get("importlinter", "root_package", fallback="").split()
    code = layout.located(folder).code
    if not any((folder / name.split(".")[0]).is_dir() for folder in code for name in named):
        return None
    paths = [os.path.abspath(folder) for folder in code] + [p for p in os.environ.get("PYTHONPATH", "").split(os.pathsep) if p]
    return dict(os.environ, PYTHONPATH=os.pathsep.join(paths))


def kept(since):
    """The Python files changed against `since`, relative to the context folder: of it alone, when it is below the top
    level of its repository (b1064); a file moved and left as it was is no change (b1020). Against a revision (no
    range), the working tree's: a Python file no commit holds yet is one too (code-analysis r27)."""
    folder = layout.context_folder()
    prefix = subprocess.run(["git", "rev-parse", "--show-prefix"], capture_output=True, text=True,
                            cwd=folder).stdout.strip()
    done = subprocess.run(["git", "-c", "diff.renameLimit=0", "diff", "--name-status", "-M", "--diff-filter=d", since,
                           "--", ":(top)*.py"], capture_output=True, text=True, cwd=folder)
    if done.returncode:
        raise Refused(done.stderr.strip())
    rows = [line.split("\t") for line in done.stdout.splitlines()]
    changed = [row[-1][len(prefix):] for row in rows if row[0] != "R100" and row[-1].startswith(prefix)]
    return changed + (tools_layout.untracked(folder) if "..." not in since else [])


def rooted(args):
    """Run from the context folder `--root` names (i1424): the paths given, and an interpreter given as a path, read
    from the current folder first."""
    root = os.path.abspath(getattr(args, "root", None) or ".")
    args.paths = [os.path.relpath(os.path.abspath(path), root) for path in args.paths]
    if args.python and os.sep in args.python:
        args.python = os.path.abspath(args.python)
    os.chdir(root)


def cmd_check(args):
    rooted(args)
    python, _why, found = probed(args)
    paths, folder = args.paths, layout.context_folder()
    if args.base and paths:     # the files given or those differing from the base revision, never both (code-analysis r26)
        raise Refused("the files are linted with the base revision {names}: --base lints the Python files that differ "
                      "from it; name the files, or give --base without them", reason="file with a base revision",
                      names=["base revision:%s" % args.base])
    if args.base or not paths:
        since = args.base or base() + "...HEAD"   # the base branch: the kept changes since the fork, not its later tip
        changed = kept(since)
        if not changed and not args.base:     # nothing checked is no clean check (b293)
            raise Refused("no Python file differs from the base branch {names}: name the files to check, or give "
                          "--base <commit>", reason="no Python file differing from the base branch",
                          names=["base branch:%s" % since.split("...")[0]])
        paths = [os.path.relpath(folder / path) for path in changed]
    missing, reported = [], []
    if args.base or not args.paths:     # the layout rule reads what the change adds (b1022)
        reported += ["layout"] if tools_layout.check(since, changed, folder) else []
        if "size" in delivery_settings.code_rules(settings()):     # the size rule, as the finish holds it (r28)
            reported += ["size"] if sized(changed, folder) else []
    project = folder / "pyproject.toml"
    contracts = (folder / ".importlinter").is_file() or (
        project.is_file() and "[tool.importlinter" in project.read_text(encoding="utf-8"))
    runs = (("ruff", "ruff", [python, "-m", "ruff", "check", "--output-format=concise"] + paths, bool(paths)),
            ("vulture", "vulture", [python, "-m", "vulture", "--min-confidence", "80"] + paths, bool(paths)),
            ("import-linter", "import-linter", [linter(python)], contracts))
    for name, package, command, applies in runs:
        print("== %s ==" % name)
        if not found[package]:
            print("missing: %s" % next(tool[3] for tool in TOOLS if tool[0] == name))
            missing.append(name)
        elif not applies:
            print("nothing to check" if name != "import-linter" else "the project states no import contracts")
        else:
            env, cwd = (linter_env(folder), folder) if name == "import-linter" else (None, None)
            done = subprocess.run(command, capture_output=True, text=True, env=env, cwd=cwd)
            print((done.stdout + done.stderr).strip() or "clean")
            if done.returncode:
                reported.append(name)
    if missing:
        raise Refused("the check could not run: missing from %s: {names}; %s" % (
            python, "found something: %s" % ", ".join(reported) if reported else "nothing else found"),
            reason="analysis tool missing", names=["analysis tool:%s" % name for name in missing])
    return 1 if reported else 0
