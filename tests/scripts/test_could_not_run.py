"""A check that could not run refuses, naming what is missing, apart from one that ran and found something (b942,
decision 0156): the analysis tools, clingo, the grammar tools, pytest and a capability that cannot be generated."""
import argparse
import json
import os
import pathlib
import subprocess
import sys

import pytest

REPO = pathlib.Path(__file__).resolve().parents[2]
sys.path[:0] = [str(REPO / "scripts"), str(REPO / "tests")]
import adapter_cli_respond
import toolchain

LINE = "When a session ends a stage, `work` shall print the stage."
FIXTURE = REPO / "tests" / "scripts" / "fixtures" / "generate" / "repo"
PATHS = ("SHOPSYSTEM_MODEL_PYTHON", "SHOPSYSTEM_MODEL_REEXEC", "SHOPSYSTEM_GF", "VIRTUAL_ENV")


def put(path, text, mode=0o644):
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(text)
    path.chmod(mode)
    return path


def answered(program, *args, cwd, **environ):
    """The response `program` gives under `--json`."""
    env = {k: v for k, v in os.environ.items() if k not in PATHS}
    done = subprocess.run([sys.executable, str(REPO / "scripts" / program), *args, "--json"], cwd=cwd,
                          capture_output=True, text=True, env={**env, **environ}, timeout=120)
    assert done.stdout.startswith("{"), done.stdout + done.stderr
    return json.loads(done.stdout)


def reasons(response):
    return "\n".join(e["reason"] for e in response["errors"])


# --- the analysis tools ---

def linted(tmp_path, missing=(), finding=""):
    """`tools check` of a file, by a stand-in of the project's interpreter that lacks the tools `missing`."""
    put(tmp_path / "app.py", "x = 1\n")
    put(tmp_path / ".venv" / "bin" / "python", """#!%s
import json, sys
if sys.argv[1] == "-c":
    print(json.dumps(dict({n: None if n in %r else "1.0" for n in sys.argv[3:]}, virtualenv=True)))
elif sys.argv[2] == "ruff" and %r:
    sys.exit(%r)
""" % (sys.executable, tuple(missing), finding, finding), 0o755)
    return answered("tools", "check", "app.py", cwd=tmp_path)


def test_a_lint_that_found_something_failed(tmp_path):
    found = linted(tmp_path, finding="app.py:1:1: F401")
    assert found["outcome"] == "failed" and "F401" in found["content"], found


@pytest.mark.parametrize("finding", ["", "app.py:1:1: F401"])
def test_a_lint_with_a_tool_missing_is_refused_after_the_others_ran(tmp_path, finding):
    found = linted(tmp_path, ["vulture"], finding)
    assert found["outcome"] == "refused", found
    assert found["errors"] == [{"reason": "analysis tool missing", "names": ["analysis tool:vulture"]}]
    assert "== ruff ==\n%s" % (finding or "clean") in found["content"], found["content"]


# --- clingo ---

def test_a_check_and_the_rules_without_clingo_are_refused(tmp_path):
    put(tmp_path / "spec" / "index.md", "---\nid: bounded-context/ex.com/prod/ctx\n---\n# ctx\n")
    put(tmp_path / "hidden" / "clingo.py", 'raise ImportError("hidden", name="clingo")\n')
    for command in (["check"], ["rules"], ["logic"]):
        found = answered("spec", *command, cwd=tmp_path, PYTHONPATH=str(tmp_path / "hidden"),
                         PATH=str(tmp_path / "empty"), SHOPSYSTEM_MODEL_REEXEC="1")
        assert found["outcome"] == "refused" and "clingo" in reasons(found), found


# --- the grammar tools ---

def without(tmp_path, tool):
    """The environment in which the grammar tool `tool` alone is missing, with no grammar compiled before."""
    import tools_grammar
    toolchain.require()
    env = {"XDG_CACHE_HOME": str(tmp_path / "cache"), "XDG_DATA_HOME": str(tmp_path / "data"), "PATH": "/usr/bin:/bin"}
    here = tmp_path / "data" / "shopsystem-bdd"
    here.mkdir(parents=True)
    if tool != "gf":
        env["SHOPSYSTEM_GF"] = tools_grammar.gf_binary()
    if tool != "gf-rgl":
        (here / ("gf-rgl-" + tools_grammar.RGL_RELEASE)).symlink_to(tools_grammar.rgl_path())
    if tool == "pgf":
        put(tmp_path / "hidden" / "pgf.py", 'raise ImportError("No module named \'pgf\'")\n')
        env["PYTHONPATH"] = str(tmp_path / "hidden")
    return env


@pytest.mark.parametrize("tool", ["gf", "gf-rgl", "pgf"])
@pytest.mark.parametrize("command", [["check"], ["logic"], ["parse", LINE]], ids=lambda c: c[0])
def test_the_language_without_a_grammar_tool_is_refused(tmp_path, command, tool):
    found = answered("spec", "--root", str(FIXTURE), *command, cwd=tmp_path, **without(tmp_path, tool))
    assert found["outcome"] == "refused" and "no " + tool in reasons(found).replace("gf-rgl is missing", "no gf-rgl"), found
    if command != ["parse", LINE]:
        assert found["errors"][0]["names"] == ["grammar tool:" + tool], found


def test_features_without_a_grammar_tool_are_refused(tmp_path):
    found = answered("features", "generate", "--check", "--root", str(FIXTURE), "work-queue", cwd=tmp_path,
                     **without(tmp_path, "gf"))
    assert found["outcome"] == "refused" and "no gf" in reasons(found), found


# --- a capability that cannot be generated ---

def test_a_check_of_features_whose_capability_is_refused_is_refused(tmp_path):
    toolchain.require()
    found = answered("features", "generate", "--check", "--root", str(FIXTURE.parent / "broken"), "thing", cwd=tmp_path)
    assert found["outcome"] == "refused" and "thing#r" in reasons(found), found


# --- pytest ---

def test_decisions_with_no_pytest_are_refused(tmp_path):
    root = put(tmp_path / "spec" / "index.md", "---\nid: bounded-context/ex.com/prod/ctx\n---\n# ctx\n").parents[1]
    put(root / "tests" / "test_a.py", "def test_a():\n    pass\n")
    put(root / "spec" / "decisions" / "0001-a.md", "---\nid: design-decision/ex.com/prod/ctx/a\nsummary: s\n"
        "status: accepted\ntier: check\nenforced_by: [tests/test_a.py::test_a]\n---\n# a\n\n## Decision\nSo.\n")
    stand_in = put(root / ".venv" / "bin" / "python", "#!/bin/sh\necho \"$0: No module named pytest\" >&2\nexit 1\n", 0o755)
    found = answered("spec", "--root", str(root), "decisions", "--check", cwd=root)
    assert found["outcome"] == "refused" and "pytest" in reasons(found) and str(stand_in) in reasons(found), found
    assert "spec/decisions/index.md" in found["content"], found
    stand_in.write_text("#!/bin/sh\necho 'E: No module named pytest'\necho '1 failed'\nexit 1\n")
    assert answered("spec", "--root", str(root), "decisions", "--check", cwd=root)["outcome"] == "failed"


# --- a handler's 2 ---

@pytest.mark.parametrize("code, outcome", [(0, "passed"), (1, "failed"), (2, "refused")])
def test_a_checks_exit_read(capsys, code, outcome):
    adapter_cli_respond.respond("spec", lambda args: code, argparse.Namespace(json=True, check=True))
    assert json.loads(capsys.readouterr().out)["outcome"] == outcome
