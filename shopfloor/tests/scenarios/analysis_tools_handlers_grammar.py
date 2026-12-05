"""analysis-tools' grammar tools (toolchain r23-r29, b1085), beside analysis_tools_handlers.py: a grammar tool `g<n>`
is `pgf` unless a Given binds it to another; one that is `missing` is hidden from `shop spec parse` (a `pgf` module on
its PYTHONPATH that fails to import) and lacking in the stand-in interpreter `shop tools` runs under. The install
command and the venv command of the toolchain are the texts the plugin's own scripts path makes."""
import os
import pathlib
import shlex
import sys

HERE = pathlib.Path(__file__).resolve().parent
if str(HERE.parent) not in sys.path:
    sys.path.insert(0, str(HERE.parent))

from vocab import handler

four = sys.modules["shop_world_four"].four   # loaded before the handlers, by the glob of world_*.py

from plumbing import plugin_home

from scenarios import analysis_tools_handlers as h

GRAMMAR = "pgf"     # the grammar tool g<n> stands for
LINE = "When the person starts, the notes service shall complete the request."
INDEX = "---\nlanguage: codified-2\n---\n# Notes\n"
HIDE = 'raise ImportError("No module named %s: hidden for this test")\n'
INSTALL = "python3 %s tools install" % shlex.quote(str(plugin_home.SCRIPTS / "shop"))
VENV = "python3 -m venv .venv"
COMMANDS = {"the install command": INSTALL, "the venv command": VENV}


def bind(step, name, value):
    """`name` is `value`: bound here, or the same as an earlier step bound it to."""
    assert h.named(step).setdefault(name, value) == value, (step.text, value, h.named(step)[name])


def missing(step):
    return step.context.setdefault("grammar_missing", [])


@handler("GivenK", "grammar tool")
def given_grammar_tool(step):
    h.named(step).setdefault(step.names[0], GRAMMAR)


TOOLS = ("gf", "pgf", "gf-rgl")


@four("GivenK_A", "analysis tool", "analysis-tools")
def given_presence(step):
    """`the presence of the grammar tool g1 is `missing``: hidden from `spec` too, then the stand-in's as any analysis
    tool's (analysis_tools_handlers' `given_tool`)."""
    tool = h.tool_of(step, step.names[0]) if step.names else h.bare(step.subject or "")
    if tool in TOOLS and h.bare(step.values[0]) == "missing" and not step.text.startswith("no "):
        missing(step).append(tool)
        if tool == "pgf":     # a wheel of the interpreter running `tools`: the stand-in runs it
            step.context["runner"] = "stand-in"
    return False


PEP668 = ("error: externally-managed-environment\n\nThis environment is externally managed\n"
          "hint: See PEP 668 for the detailed specification.\n")


@four("GivenK_A", "Python interpreter", "analysis-tools")
def given_management(step):
    """`the management of this Python interpreter is `externally-managed``: the stand-in, no virtualenv, runs `tools`
    itself and its pip refuses as PEP 668 has it."""
    if "management" not in step.text:
        return False
    config = h.stand_in(step)
    config["venv"] = False
    if h.bare(step.values[0]) == "externally-managed":
        config.update(pip_fails=True, pip_error=PEP668)
    step.context["runner"] = "stand-in"


for _kind in ("index file", "session", "install command", "venv command", "version"):
    handler("GivenK", _kind)(lambda step: None)     # an instance is made by what the Givens say of it


@four("WhenRuns", "`spec parse`", "analysis-tools")
def parses(step):
    """`spec parse` of a line, in a context of grammar 4, with each grammar tool that is missing hidden from it and a
    parse cache of its own (so no cached parse answers without the grammar)."""
    if not missing(step):
        return False
    repo = step.repo
    (repo / "spec").mkdir(parents=True, exist_ok=True)
    (repo / "spec" / "index.md").write_text(INDEX)
    hidden = h.outside(step)
    for tool in missing(step):
        (hidden / ("%s.py" % tool)).write_text(HIDE % tool)
    env = {k: v for k, v in os.environ.items() if k not in ("SHOPSYSTEM_GF", "VIRTUAL_ENV")}
    env.update(PYTHONPATH=str(hidden), XDG_CACHE_HOME=str(h.outside(step)), PYTHONDONTWRITEBYTECODE="1")
    step.context["result"] = step.run("spec", "parse", LINE, env=env, timeout=120)


@four("GivenDoes", "holds", "analysis-tools")
def given_index(step):
    """`this repository holds the index file i1`: the project's spec/index.md; `... holds no index file`: none."""
    if not step.nps[0].endswith(("index file", "index file " + (step.names[-1] if step.names else ""))):
        return False
    if not step.nps[0].startswith("no "):
        h.files(step)["spec/index.md"] = INDEX


@four("GivenDoes", "has", "analysis-tools")
def given_has(step):
    """`this toolchain has the install command i2`: i2 is its text; `the grammar tool g1 has the version v1`: g1 is
    `gf`, a stand-in on PATH that says it is that version, which the plugin does not pin (`3.11.0`)."""
    kind = " ".join(step.nps[0].split()[:-1])
    if kind in COMMANDS:
        bind(step, step.names[-1], COMMANDS[kind])
    elif kind == "the version":
        h.named(step)[step.names[0]] = "gf"
        gf = h.outside(step) / "gf"
        gf.write_text("#!/bin/sh\necho 'Grammatical Framework (GF) version %s'\n" % h.named(step)[step.names[1]])
        gf.chmod(0o755)
        step.context.setdefault("env", {})["SHOPSYSTEM_GF"] = str(gf)
    else:
        return False


@four("GivenDoesNot", "pin", "analysis-tools")
def given_unpinned(step):
    """`this plugin does not pin the version v1`: v1 is a GF version other than the pinned 3.12."""
    h.named(step)[step.names[0]] = "3.11.0"


@four("ThenDoes", "name", "analysis-tools")
def names_command(step):
    """A command of the toolchain named before the Then that says the toolchain has it: bound to its text here."""
    for np in step.nps:
        kind = " ".join(np.split()[:-1])
        if kind in COMMANDS:
            bind(step, h.name_of(np), COMMANDS[kind])
    return False


@four("ThenDoes", "has", "analysis-tools")
def has_command(step):
    """`this toolchain has the install command i1`: i1 is the install command's text."""
    kind = " ".join(step.nps[0].split()[:-1])
    if kind not in COMMANDS:
        return False
    bind(step, step.names[-1], COMMANDS[kind])


@four("GivenDoesNot", "exist", "analysis-tools")
def given_no_unpacker(step):
    """`dpkg-deb` does not exist: `tools` runs with a PATH of every program on PATH but it (a folder of links)."""
    if step.subject != "`dpkg-deb`":
        return False
    bare = h.outside(step)
    for folder in os.environ.get("PATH", "").split(os.pathsep):
        for program in (pathlib.Path(folder).iterdir() if os.path.isdir(folder) else ()):
            link = bare / program.name
            if program.name != "dpkg-deb" and not link.exists() and os.access(program, os.X_OK):
                link.symlink_to(program)
    step.context.setdefault("env", {})["PATH"] = str(bare)


@four("ThenDoes", "install", "analysis-tools")
def installs_gf(step):
    """`tools install` installs `gf`: said so, and the gf at its install path answers as GF 3.12."""
    if step.nps != ["`gf`"]:
        return False
    out = step.context["result"].stdout + step.context["result"].stderr
    gf = pathlib.Path(step.context["env"]["XDG_DATA_HOME"]) / "shopsystem-bdd" / "gf-3.12" / "bin" / "gf"
    assert "gf 3.12 installed" in out, out
    import tools_grammar
    assert (tools_grammar.gf_version(gf) or "").startswith("3.12"), (tools_grammar.gf_version(gf), out)


def hook_unchanged(step):
    """The SessionStart hook changed nothing: it ran (exit 0, no usage error), and where it changes nothing at all it
    told nothing either; then world_run's check that no file changed."""
    done = step.context.get("result")
    if done is None or "--hook" not in [str(a) for a in done.args]:
        return False
    assert done.returncode == 0 and "Traceback" not in done.stderr, done.stdout + done.stderr
    if step.text.endswith("changes nothing"):
        assert done.stdout == "", done.stdout
    return False


for _term in (None, "the toolchain service"):
    four("ThenChangesNothing", _term, "analysis-tools")(hook_unchanged)
