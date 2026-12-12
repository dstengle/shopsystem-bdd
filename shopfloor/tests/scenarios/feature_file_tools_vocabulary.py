"""The step vocabulary of an audit (scenarios r54, r55, i1502). `no step vocabulary exists`: the scenario's context holds
no tests, and the plugin the audit is run from is a copy of it alone (its scripts and grammar) in a folder outside this
repository, as an installed plugin is, so that the context its files are kept in has no step vocabulary either. `the step
vocabulary s2 exists`: that of the context this plugin is developed in, which the audit of a context with none reads."""
import os
import shutil

from plumbing import layout, plugin_home

KIND = "step vocabulary"
CONTEXT = "bounded-context/ex.com/prod/ctx"     # the id the example data's index gives (the handlers' INDEX)
IGNORED = shutil.ignore_patterns("__pycache__")


def absent(w):
    return ("exist", ("no", KIND), None, True) in w["facts"]


def held(step, w):
    """The step vocabulary a Given says exists is there for the audit to read."""
    if any(v == "exist" and w["kinds"].get(a) == KIND for v, a, _, pos in w["facts"] if pos and isinstance(a, str)):
        vocabulary = layout.located(plugin_home.PLACE).scenarios / "vocab.py"
        assert vocabulary.is_file(), vocabulary


def installed(step):
    """The program `features` of a copy of the plugin outside this repository, and the environment it is run in."""
    copy = step.request.getfixturevalue("tmp_path_factory").mktemp("installed").resolve() / "plugin"
    for part in (plugin_home.SCRIPTS, plugin_home.GRAMMAR):
        shutil.copytree(part, copy / plugin_home.relative(part), ignore=IGNORED)
    assert not layout.located(step.repo).tests.exists(), "the context holds tests"
    env = {k: v for k, v in os.environ.items() if k != "PYTHONPATH"}
    return str(copy / plugin_home.relative(plugin_home.script("features"))), dict(env, CLAUDE_PLUGIN_ROOT=str(copy))
