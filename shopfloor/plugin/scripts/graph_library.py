"""The graph library a compiled graph needs to run (batches r422, i1470): LangGraph, the package `spec compile --target
langgraph`'s graph builds and runs its state graph with, and the version the plugin pins, the one the LangGraph
adapter's provider contract is kept at.

The probe, the install and the graph runner look for it here alone (toolchain r43-r46, i1547), at its pin: in the
interpreter that runs the plugin, then in a folder of its own in the data directory, beside GF (`home`), where `shop
tools install` puts it. It brings about 20 packages, so it goes into no environment: neither the project's nor the
interpreter's, and only the process that runs a graph has the folder on its path (`command`), never by PYTHONPATH,
which the agents and the project's tests the graph starts would be given too."""
import importlib.util
import os
import pathlib
import shutil
import subprocess
import sys
import tempfile
from importlib import metadata

import tools_grammar
from plumbing.shop_refused import Refused

NAME, VERSION = "langgraph", "1.3.0"
MISSING = "graph library missing"
NAMES = ("graph library:%s" % NAME, "version:%s" % VERSION)
WITHOUT = "no batch can be run with the graph runner (`shop work batch run <batch> --graph-runner`)"
# runs the graph of the second argument as the program, the folder of the first in place of the current one on its path
UNDER = ("import sys; sys.path[0] = sys.argv.pop(1); import runpy; del sys.argv[0]; "
         "runpy.run_path(sys.argv[0], run_name='__main__')")


def home():
    """The folder `tools install` puts it in, by its version and the interpreter's: it holds compiled modules."""
    return tools_grammar.gf_home().parent / ("%s-%s-%s" % (NAME, VERSION, sys.implementation.cache_tag))


def holds(folder):
    """Whether the folder has its `graph` module, as other packages (its checkpoints, its prebuilt agents) put modules
    of their own under its name."""
    return (folder / NAME / "graph" / "__init__.py").is_file()


def own():
    """Whether the interpreter has it itself, at the pin, its `graph` module with it."""
    try:
        return importlib.util.find_spec("%s.graph" % NAME) is not None and metadata.version(NAME) == VERSION
    except (ImportError, metadata.PackageNotFoundError):
        return False


def installed():
    """Whether the plugin's interpreter finds the graph library at its pin."""
    return own() or holds(home())


def required(command):
    """Refused under `command` where the graph library is missing, naming it, its pinned version and its install."""
    if not installed():
        raise Refused("%s: %s %s, which would run the graph, is not installed for %s: run `%s`" % (
            command, NAME, VERSION, sys.executable, tools_grammar.install_command()),
                      reason=MISSING, names=list(NAMES))


def command(graph):
    """The command that runs the program of a graph at the path `graph`, its arguments to follow."""
    if own():
        return [sys.executable, str(graph)]
    return [sys.executable, "-c", UNDER, str(home()), str(graph)]


def reach():
    """The graph library made importable in this process, for a graph built in it."""
    if not own() and str(home()) not in sys.path:
        sys.path.insert(0, str(home()))


def probe_lines():
    return ["graph library:", "  %s %s" % (NAME, VERSION) if installed() else "  %s missing: %s" % (NAME, WITHOUT)]


def install():
    """`tools install`'s graph library: the pinned version put whole into its folder by the interpreter's pip, or
    nothing. Raises Refused."""
    if installed():
        print("%s %s already installed" % (NAME, VERSION))
        return
    place = home()
    try:
        place.parent.mkdir(parents=True, exist_ok=True)
        work = tempfile.mkdtemp(prefix=".%s-" % NAME, dir=place.parent)
    except OSError as why:
        raise Refused("%s %s has no folder to go into: %s" % (NAME, VERSION, why)) from None
    made = pathlib.Path(work) / NAME
    try:
        asked = [sys.executable, "-m", "pip", "install", "%s==%s" % (NAME, VERSION), "--target", str(made)]
        # a person's pip settings for environments (into the user's, only in a virtualenv) are not of this folder
        done = subprocess.run(asked, capture_output=True, text=True,
                              env=dict(os.environ, PIP_USER="0", PIP_REQUIRE_VIRTUALENV="0"))
        if done.returncode or not holds(made):
            raise Refused("%s %s did not install: %s\n  %s" % (
                NAME, VERSION, " ".join(asked), "\n  ".join(done.stderr.strip().splitlines()[-4:])))
        shutil.rmtree(place, ignore_errors=True)
        os.rename(made, place)
    except OSError as why:
        raise Refused("%s %s did not install: %s" % (NAME, VERSION, why)) from None
    finally:
        shutil.rmtree(work, ignore_errors=True)
    print("%s %s installed" % (NAME, VERSION))
