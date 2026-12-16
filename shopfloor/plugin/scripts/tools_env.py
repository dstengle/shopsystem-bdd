"""tools: the project's interpreter and the tools in it, probed and installed (probe, install)."""
import json
import os
import subprocess
import sys
from pathlib import Path

import batch_git
import context_packages
from plumbing import shop_refused
from plumbing.domain_envelope import Response, error

# name, pip package, what it is for, what the workflow does without it
TOOLS = (
    ("coverage", "coverage", "which tests execute a function, and which code no test executes",
     "the scout searches for the tests a decision breaks, and a guard may rest on no test"),
    ("pytest-cov", "pytest-cov", "the coverage map made with a context for each test",
     "there is no map: the same as coverage missing"),
    ("jedi", "jedi", "exact references to a name, through imports and aliases",
     "where a change lands is counted by text search, and the count is a floor"),
    ("ast-grep", "ast-grep-cli", "search by the shape of code: a call that relies on a default, a broad except",
     "the consequence sweep searches by text and misses what text cannot say"),
    ("ruff", "ruff", "lint, line length, unused imports", "reviewers read for them"),
    ("vulture", "vulture", "code with no caller left", "reviewers find it by reading, after a removal"),
    ("import-linter", "import-linter", "the code map's import rules as checked contracts",
     "reviewers read the imports against CLAUDE.md"),
    ("hypothesis", "hypothesis", "the project's invariants as property tests", "invariants are probed by hand in review"),
)
PINS = {"ruff": "0.17.0"}  # the one version of each of these `install` puts in
VERSIONS = ("import json, sys\nfrom importlib import metadata\nout = {}\n"
            "for name in sys.argv[1:]:\n    try:\n        out[name] = metadata.version(name)\n"
            "    except metadata.PackageNotFoundError:\n        out[name] = None\n"
            "out['virtualenv'] = sys.prefix != sys.base_prefix\nprint(json.dumps(out))\n")


class Refused(shop_refused.Refused):
    pass


def interpreter(args):
    if args.python:
        return args.python, "--python"
    return project_python(".")


def project_python(root):
    """(interpreter, how found): the project's virtualenv under `root` (`.venv`, `venv`, then `$VIRTUAL_ENV`), else
    that of the main checkout where `root` is in a linked worktree, else the interpreter running this script."""
    candidates = [os.path.join(root, ".venv/bin/python"), os.path.join(root, "venv/bin/python")]
    if os.environ.get("VIRTUAL_ENV"):
        candidates.append(os.path.join(os.environ["VIRTUAL_ENV"], "bin", "python"))
    for path in candidates:
        if os.path.isfile(path):
            return os.path.abspath(path), "the project's virtualenv"
    main = main_checkout(root)
    for folder in (".venv", "venv") if main else ():
        path = os.path.join(main, folder, "bin", "python")
        if os.path.isfile(path):
            return path, "the main checkout's virtualenv"
    return sys.executable, "no virtualenv found: the interpreter running this script"


def main_checkout(root):
    """The main checkout of the linked git worktree `root` is in, at the place `root` has below its worktree's top level
    (a project folder's, b1063); None in a main checkout, a submodule, a worktree of a bare repository and outside git,
    and when git is missing or fails."""
    try:
        own = Path(root, batch_git.git(root, "rev-parse", "--git-dir").stdout.strip())
        if own.resolve() == batch_git.common_dir(root).resolve():
            return None
        first = batch_git.git(root, "worktree", "list", "--porcelain").stdout.split("\n\n")[0].splitlines()
        prefix = batch_git.git(root, "rev-parse", "--show-prefix").stdout.strip()
    except (batch_git.GitFailed, OSError):
        return None
    return None if "bare" in first else os.path.normpath(os.path.join(first[0].removeprefix("worktree "), prefix))


NONE_OF_ITS_OWN = "no Python file: the analysis tools are not probed or installed; agents search by text, and say so"


def is_python_project():
    """A Python mark at the root, or a Python file of the project's own: one under a virtualenv (a folder holding
    `pyvenv.cfg`), `.git` or `node_modules` is not (b388)."""
    marks = ("pyproject.toml", "setup.py", "setup.cfg", "pytest.ini", "requirements.txt", "tox.ini")
    if any(os.path.isfile(mark) for mark in marks):
        return True
    for where, folders, names in os.walk("."):
        if any(name.endswith(".py") for name in names):
            return True
        folders[:] = [folder for folder in folders if folder not in (".git", "node_modules")
                      and not os.path.isfile(os.path.join(where, folder, "pyvenv.cfg"))]
    return False


def versions(python, packages=None):
    """{package: its version or None, "virtualenv": bool} of `python`: the analysis tools', or the packages given."""
    names = [package for _, package, _, _ in TOOLS] if packages is None else list(packages)
    done = subprocess.run([python, "-c", VERSIONS] + names, capture_output=True, text=True)
    if done.returncode:
        raise Refused("%s does not run: %s" % (python, done.stderr.strip()[-300:]))
    return json.loads(done.stdout)


def probed(args):
    if not is_python_project():
        raise Refused("no analysis tools are known for this project's language (looked for Python): "
                      "agents search by text, and say so")
    python, why = interpreter(args)
    return python, why, versions(python)


def cmd_probe(args):
    """The analysis tools, of a project with a Python file, the grammar tools and the graph library; the check failed,
    naming each that is missing."""
    import graph_library
    import tools_grammar
    if is_python_project():
        python, why, found = probed(args)
    else:
        python, why, found = None, NONE_OF_ITS_OWN, {package: None for _, package, _, _ in TOOLS}
    tools = TOOLS if python else ()
    grammar, binary = tools_grammar.probed()
    missing = [name for name, package, _, _ in tools if not found[package]]
    missing += [name for name, version in grammar.items() if version is None]
    library = graph_library.VERSION if graph_library.installed() else None
    missing += [] if library else [graph_library.NAME]
    if getattr(args, "json", False):
        print(json.dumps({"python": python, "source": why, "grammar": grammar,
                          "graph library": {graph_library.NAME: library},
                          "tools": {name: found[package] for name, package, _, _ in tools}}))
    elif args.log:
        print("Probe: tools -> %s; graph library: %s %s" % (", ".join(
            "%s %s" % (name, found[package] or "missing") for name, package, _, _ in tools) or NONE_OF_ITS_OWN,
            graph_library.NAME, library or "missing"))
    else:
        for name, package, what, _ in tools:
            print("%s %s" % (name, found[package]) if found[package] else "%s missing: %s" % (name, what))
        print("python: %s (%s)" % (python, why) if python else NONE_OF_ITS_OWN)
        print("\n".join(tools_grammar.probe_lines(grammar, binary) + graph_library.probe_lines()))
    return Response("failed", None, [error("missing tool", missing)]) if missing else 0


def cmd_install(args):
    """The analysis tools into the project's interpreter (none in a project with no Python file), the grammar tools,
    then the graph library into its own folder, each whatever became of the others; refused when one of the first two
    is not installed, failed when the library alone is not."""
    import graph_library
    import tools_grammar
    refused = install_analysis(args)
    try:
        tools_grammar.install()
    except tools_grammar.Refused as why:
        print("the grammar tools are not installed: %s" % why)
        refused = 1
    try:
        graph_library.install()
    except shop_refused.Refused as why:
        print("the graph library is not installed: %s\n  Without it: %s." % (why, graph_library.WITHOUT))
        return refused or Response("failed", None, [error(graph_library.MISSING, graph_library.NAMES)])
    return refused


def install_analysis(args):
    if not is_python_project():
        print(NONE_OF_ITS_OWN)
        return 0
    python, why, found = probed(args)
    held = context_packages.held(".")
    found.update(versions(python, [context_packages.name(r) for r in held]) if held else {})
    refused = context_packages.install(python, why, found, held)
    missing = [tool for tool in TOOLS if not found[tool[1]]]
    if not missing:
        print("every tool is present")
        return refused
    failed = {}
    if not found["virtualenv"]:
        failed = {tool[0]: ("%s is not a virtualenv (%s): nothing is installed into it" % (python, why), "")
                  for tool in missing}
    else:
        for name, package, _, _ in missing:
            requirement = "%s==%s" % (package, PINS[name]) if name in PINS else package
            command = [python, "-m", "pip", "install", requirement]
            done = subprocess.run(command, capture_output=True, text=True)
            if done.returncode:
                failed[name] = (" ".join(command), "\n".join(done.stderr.strip().splitlines()[-4:]))
            else:
                print("%s installed" % name)
    for name, _, what, without in missing:
        if name in failed:
            command, error = failed[name]
            print("%s is missing.\n  It is for: %s.\n  Without it: %s.\n  Tried: %s\n  %s"
                  % (name, what, without, command, error.replace("\n", "\n  ")))
    return 1 if failed or refused else 0
