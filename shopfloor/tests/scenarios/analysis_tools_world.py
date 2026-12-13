"""analysis-tools' project and stand-in interpreter, for analysis_tools_handlers.py: the files a Given writes, the FAKE
interpreter that answers as its config says and logs what it is asked to run, and how a handler runs `tools` in the
project."""
import hashlib
import json
import os
import pathlib
import subprocess
import sys

from plumbing import plugin_home

from scenarios import analysis_tools_macos

MAP = ".shop/scratch/tools/coverage"
UNCOMMITTED = "src/fresh.py"     # a Python file no commit holds (code-analysis r27)
NAMES = ("coverage", "pytest-cov", "jedi", "ast-grep", "ruff", "vulture", "import-linter", "hypothesis")

CART = """\"\"\"The cart.\"\"\"


def refund(order):
    return -order


def total(items):
    \"\"\"Sum the items.\"\"\"
    return sum(items)


class Cart:
    def total(self, items):
        return sum(items)
"""

# stands in for an interpreter (and for lint-imports) beside it: answers as the config beside it says
FAKE = r"""import json, os, runpy, sys
here = os.path.dirname(os.path.abspath(__file__))
config = json.load(open(os.path.join(here, "fake.json")))
tool, args = os.path.basename(sys.argv[0]), sys.argv[1:]
REAL = %r


def note(*words):
    with open(config["log"], "a") as log:
        log.write(json.dumps([tool, *words]) + "\n")


def reply(text, failing=True):
    if text:
        print(text)
    sys.exit(1 if text and failing else 0)


if tool == "lint-imports":
    note(*args)
    reply(config.get("import-linter", ""))
if args[:1] == ["-c"]:
    found = {name: (None if name in config["missing"] else "1.0") for name in args[2:]}
    print(json.dumps(dict(found, virtualenv=config["venv"])))
    sys.exit(0)
if args[:3] == ["-m", "pip", "install"]:
    note(*args[1:])
    if config["pip_fails"]:
        sys.stderr.write(config["pip_error"])
        sys.exit(1)
    if args[3].split("==")[0] in config["unavailable"]:
        sys.exit("ERROR: No matching distribution found for " + args[3])
    if "--target" in args:     # a package with a graph module, as LangGraph's, in the folder given (i1547)
        made = os.path.join(args[args.index("--target") + 1], args[3].split("==")[0], "graph")
        os.makedirs(made)
        open(os.path.join(made, "__init__.py"), "w").close()
    sys.exit(0)
if args[:1] == ["-m"] and args[1] in ("ruff", "vulture"):
    note(*args[1:])
    given = [a for a in args[2:] if a.endswith(".py")]
    gone = [a + ":1:1: E902 No such file or directory" for a in given if not os.path.isfile(a)]
    found = config.get(args[1], "")
    if found and given and found.split(":")[0] not in given:     # a finding is of a file it is given (b1064)
        found = ""
    reply("\n".join(gone + [found] if found else gone))
if args[:2] == ["-m", "pytest"]:
    note(*args[1:])
    if config["pytest"] == "noop":
        reply(config["pytest_out"], failing=False)
    os.execv(REAL, [REAL] + args)
for blocked in config["block"]:
    sys.modules[blocked] = None
sys.executable = os.path.abspath(sys.argv[0])
sys.argv = args
runpy.run_path(args[0], run_name="__main__")
""" % sys.executable


# --- the project ---

def git(root, *args):
    done = subprocess.run(["git", "-c", "user.name=t", "-c", "user.email=t@t", *args], cwd=root,
                          capture_output=True, text=True)
    assert done.returncode == 0, done.stderr
    return done.stdout.strip()


def commit(root, message="m"):
    git(root, "add", "-A")
    git(root, "commit", "-q", "--allow-empty", "-m", message)
    return git(root, "rev-parse", "--short", "HEAD")


def put(root, files):
    """Write these files into the project and commit them; return the commit."""
    for name, text in files.items():
        (root / name).parent.mkdir(parents=True, exist_ok=True)
        (root / name).write_text(text)
    return commit(root)


def started(root, files=None, project=True):
    """The project as a git repository with a pytest.ini and src/cart.py (none with `project` false), once; these files
    added. A project folder's top level is a repository already (b1064): the project is first committed in it."""
    fresh = not (root / ".git").exists()
    if fresh and (root.parent / ".git").exists():
        fresh = subprocess.run(["git", "rev-parse", "-q", "--verify", "HEAD"], cwd=root, capture_output=True).returncode
    elif fresh:
        git(root, "init", "-q")
    if fresh:
        project = {"pytest.ini": "[pytest]\ntestpaths = tests\npythonpath = src\n", "src/cart.py": CART} if project else {}
        files = {**project, **(files or {})}
    return put(root, files or {})


def branched(root, branch, added=None):
    """The project's commits as its base branch `main` and a branch `work` forked from it, checked out; with branch
    `differs`, src/cart.py (the file the finding is in) changed on `work`, with `others` src/other.py added on it
    and src/cart.py left; with `uncommitted` src/fresh.py (UNCOMMITTED) written on `work` and no commit made of it
    (code-analysis r27); the lines `added` ({path: text}) appended to their files on `work`; nothing with no branch
    given."""
    if not branch:
        return
    git(root, "branch", "-M", "main")
    git(root, "checkout", "-q", "-b", "work")
    if branch == "differs":
        put(root, {"src/cart.py": (root / "src/cart.py").read_text() + "\n\ndef changed():\n    return 1\n"})
    if branch == "others":
        put(root, {"src/other.py": "def other():\n    return 1\n"})
    if branch == "uncommitted":
        (root / UNCOMMITTED).write_text("import os\n")
    if added:
        put(root, {path: (root / path).read_text() + text for path, text in added.items()})


# --- the interpreter ---

def fake(where, log=None, **config):
    """An interpreter at <where>/bin/python that answers as a virtualenv with the tools it is told to have,
    logs what it is asked to run in `log` (default <where>/calls.log), and runs the rest as the real one."""
    (where / "bin").mkdir(parents=True)
    config = {"missing": [], "venv": True, "pip_fails": False, "pip_error": "", "pytest": "run",
              "pytest_out": "", "block": [], "unavailable": [], **config, "log": str(log or where / "calls.log")}
    (where / "bin" / "fake.json").write_text(json.dumps(config))
    for name in ("python", "lint-imports"):
        (where / "bin" / name).write_text("#!%s\n%s" % (sys.executable, FAKE))
        (where / "bin" / name).chmod(0o755)
    return where / "bin" / "python"


def interpreter(context):
    """The config of the stand-in interpreter, made on first use."""
    return context.setdefault("fake", {})


def calls(python):
    log = pathlib.Path(json.loads((pathlib.Path(python).parent / "fake.json").read_text())["log"])
    return [json.loads(line) for line in log.read_text().splitlines()] if log.exists() else []


def pip_calls(python):
    return [call[3] for call in calls(python) if call[:3] == ["python", "pip", "install"]]


# --- GF ---

GF_SAYS = "#!/bin/sh\necho 'Grammatical Framework (GF) version 3.12.0'\n"


# the platform `tools` runs on, and the packages of GF it downloads: the stand-in for the platform's own, by its file
# URL and sha256, and for the other platform's a file that is not there
PLATFORM = "import platform\nplatform.system = lambda: %r\nplatform.machine = lambda: %r\n"
DOWNLOAD = """import sys
sys.path.insert(0, %r)
import tools_grammar, tools_pkg
tools_grammar.GF_URL, tools_grammar.GF_SHA256 = %r
tools_pkg.URL, tools_pkg.SHA256 = %r
"""


def gf_stub(data, missing, env, platform=None):
    """GF at its install path under the data directory <data>: a stand-in that says its version; with GF `missing`,
    nothing there, and the release package of the platform that `tools install` downloads (DOWNLOAD): `gf_package`, or
    on macOS analysis_tools_macos' with its `pkgutil` on PATH. A sitecustomize on PYTHONPATH tells `tools` of it, and
    of the <platform>, a (system, machine), it runs on: Linux x86_64 with GF missing and none given, as the package is
    that one's, whatever machine the test runs on."""
    platform = platform or (("Linux", "x86_64") if missing else None)
    gf, told = data / "shopsystem-bdd" / "gf-3.12" / "bin" / "gf", PLATFORM % platform if platform else ""
    if missing:
        macos = platform[0] == "Darwin"
        made = analysis_tools_macos.package(data / "gf.pkg", GF_SAYS) if macos else gf_package(data / "gf.deb")
        mine, gone = (made.as_uri(), hashlib.sha256(made.read_bytes()).hexdigest()), ((data / "gone").as_uri(), "")
        told += DOWNLOAD % (str(plugin_home.SCRIPTS), gone if macos else mine, mine if macos else gone)
        if macos:
            env["PATH"] = os.pathsep.join([str(analysis_tools_macos.pkgutil(data / "macos")), os.environ["PATH"]])
    else:
        gf.parent.mkdir(parents=True)
        gf.write_text(GF_SAYS)
        gf.chmod(0o755)
    if told:
        (data / "site").mkdir()
        (data / "site" / "sitecustomize.py").write_text(told)
        held = env.get("PYTHONPATH") or os.environ.get("PYTHONPATH")
        env["PYTHONPATH"] = os.pathsep.join(filter(None, [str(data / "site"), held]))
    return gf


def gf_package(deb):
    """A Debian package at <deb> as GF's release is one, an ar archive of debian-binary, control.tar.xz and
    data.tar.xz, whose data holds ./usr/bin/gf (the stand-in) and a library folder ./usr/lib/gf-ghc-9.6."""
    import io
    import tarfile

    def archive(files):
        out = io.BytesIO()
        with tarfile.open(fileobj=out, mode="w:xz") as tar:
            for name, text in files.items():
                info = tarfile.TarInfo(name)
                if text is None:
                    info.type, info.mode = tarfile.DIRTYPE, 0o755
                    tar.addfile(info)
                    continue
                info.size, info.mode = len(text.encode()), 0o755
                tar.addfile(info, io.BytesIO(text.encode()))
        return out.getvalue()
    members = [("debian-binary", b"2.0\n"), ("control.tar.xz", archive({"./control": "Package: gf\n"})),
               ("data.tar.xz", archive({"./usr": None, "./usr/bin": None, "./usr/bin/gf": GF_SAYS,
                                        "./usr/lib": None, "./usr/lib/gf-ghc-9.6": None}))]
    with open(deb, "wb") as out:
        out.write(b"!<arch>\n")
        for name, blob in members:
            out.write(("%-16s%-12d%-6d%-6d%-8s%-10d`\n" % (name, 0, 0, 0, "100644", len(blob))).encode())
            out.write(blob + (b"\n" if len(blob) % 2 else b""))
    return deb


# --- the RGL ---

def rgl_source(gf, where, env):
    """A gf-rgl source tree at <where>, one empty module of each the RGL's build compiles, named to `tools install` by
    $SHOPSYSTEM_GF_RGL_SRC; the stand-in GF at <gf> made the real one, which builds it in a moment."""
    sys.path.insert(0, str(plugin_home.SCRIPTS))
    import tools_grammar
    real = tools_grammar.gf_binary({k: v for k, v in os.environ.items() if k != "XDG_DATA_HOME"})
    assert real, "no gf to build the RGL with: run `python3 scripts/tools install`"
    gf.write_text('#!/bin/sh\nexec %s "$@"\n' % real)
    (where / "src" / "prelude").mkdir(parents=True)
    (where / "src" / "prelude" / "Prelude.gf").write_text("resource Prelude = { oper SS : Type = {s : Str} ; }\n")
    for module in tools_grammar.RGL_MODULES:
        path = where / "src" / (module + ".gf")
        path.parent.mkdir(exist_ok=True)
        name = path.stem
        (path.parent / (name + "Abs.gf")).write_text("abstract %sAbs = { cat C ; }\n" % name)
        path.write_text("concrete %s of %sAbs = open Prelude in { lincat C = SS ; }\n" % (name, name))
    env["SHOPSYSTEM_GF_RGL_SRC"] = str(where)


# --- running tools ---

def invoke(run, repo, context, argv, outside=None):
    """Run tools in the project: with the stand-in (at `.venv` of the project, which tools finds, when `fake_at` says
    so) or the --python given, or the real one; its map made first if wanted. The context's `runner` is the
    Python it is run by, this one when none is set."""
    if "fake" in context and "python" not in context:
        at = context.get("fake_at")
        log = outside() / "calls.log" if at else None    # the log of a stand-in in the project kept out of it
        context["python"] = fake(at or outside(), log=log, **context["fake"])
        context["discover"] = context.get("discover") or bool(at)
    option = []
    if not context.get("discover"):
        option = ["--python", str(context.get("python", sys.executable))]
    env = {k: v for k, v in os.environ.items() if k not in ("VIRTUAL_ENV", "PYTEST_ADDOPTS", "SHOPSYSTEM_GF")}
    env.update(context.get("env", {}))
    runner = context.get("python") if context.get("runner") == "stand-in" else context.get("runner")
    return run("tools", *option, *argv, cwd=repo, env=env, python=runner)


def mapped(run, repo, context, outside=None):
    done = invoke(run, repo, context, ["map"], outside)
    assert done.returncode == 0, done.stderr
    context["map_commit"] = git(repo, "rev-parse", "--short", "HEAD")
    if context.get("no_revision"):     # the map with no revision file (code-analysis r24, r25)
        (repo / (MAP + ".at")).unlink()


