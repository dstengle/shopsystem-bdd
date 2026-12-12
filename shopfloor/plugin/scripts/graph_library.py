"""The graph library a compiled program needs to run (batches r409, i1470): LangGraph, the package `spec compile --target
langgraph`'s program builds and runs its state graph with, and the version the plugin pins, the one the LangGraph
adapter's provider contract is kept at. It is looked for in the interpreter that runs the plugin, which is the one a
program is run with."""
import importlib.util
import sys

from plumbing.shop_refused import Refused

NAME, VERSION = "langgraph", "1.3.0"
MISSING = "graph library missing"
NAMES = ("graph library:%s" % NAME, "version:%s" % VERSION)


def installed():
    """Whether the interpreter has the graph library: its `graph` module, as other packages (its checkpoints, its
    prebuilt agents) put modules of their own under its name."""
    try:
        return importlib.util.find_spec("%s.graph" % NAME) is not None
    except ImportError:
        return False


def required(command):
    """Refused under `command` where the graph library is missing, naming it, its pinned version and its install."""
    if not installed():
        raise Refused("%s: %s is not installed in %s, which would run the program: install the version the plugin pins, "
                      "`%s -m pip install %s==%s`" % (command, NAME, sys.executable, sys.executable, NAME, VERSION),
                      reason=MISSING, names=list(NAMES))
