"""graph_library's place (i1547): LangGraph looked for at its pin, in the interpreter and then in its own folder of the
data directory; a graph run with that folder on its path alone, none of it in what the graph starts; an install that
puts nothing in its place when pip fails, whatever the person's pip settings."""
import json
import os
import subprocess
import sys
import types

import graph_library
import pytest
from plumbing.shop_refused import Refused

GRAPH = """import json, os, subprocess, sys
import langgraph.graph
child = subprocess.run([sys.executable, "-c", "import sys; print(sys.path)"], capture_output=True, text=True).stdout
print(json.dumps({"from": langgraph.graph.__file__, "argv": sys.argv, "main": __name__, "path": sys.path, "child": child,
                  "PYTHONPATH": os.environ.get("PYTHONPATH")}))
"""


@pytest.fixture
def home(tmp_path, monkeypatch):
    """The library's folder under a data directory of the test's own, which holds none yet; the interpreter has none."""
    monkeypatch.setenv("XDG_DATA_HOME", str(tmp_path / "data"))
    monkeypatch.setattr(graph_library, "own", lambda: False)
    return graph_library.home()


def put(folder):
    module = folder / "langgraph" / "graph" / "__init__.py"
    module.parent.mkdir(parents=True)
    module.write_text("")
    return module


def test_the_interpreter_s_own_is_taken_at_the_pin_alone(monkeypatch):
    monkeypatch.setattr(graph_library.importlib.util, "find_spec", lambda _name: types.SimpleNamespace())
    for version, own in ((graph_library.VERSION, True), ("0.2.0", False)):
        monkeypatch.setattr(graph_library.metadata, "version", lambda _name, version=version: version)
        assert graph_library.own() is own


def test_it_is_found_in_its_folder_and_refused_naming_the_install_where_there_is_none(home):
    assert not graph_library.installed()
    with pytest.raises(Refused, match="shop tools install") as refused:
        graph_library.required("work batch run")
    assert refused.value.names == list(graph_library.NAMES)
    put(home)
    assert graph_library.installed()
    graph_library.required("work batch run")


def test_a_graph_runs_on_the_folder_s_library_and_what_it_starts_is_given_none_of_it(home, tmp_path):
    module, graph = put(home), tmp_path / "graph-shipped.py"
    graph.write_text(GRAPH)
    (tmp_path / "runpy.py").write_text("raise ImportError('a module of the folder it is run in')\n")
    env = {k: v for k, v in os.environ.items() if k != "PYTHONPATH"}
    done = subprocess.run([*graph_library.command(graph), "--inputs", "{}"], cwd=tmp_path, env=env, capture_output=True,
                          text=True)
    assert done.returncode == 0, done.stderr
    said = json.loads(done.stdout)
    assert (said["from"], said["argv"], said["main"]) == (str(module), [str(graph), "--inputs", "{}"], "__main__")
    assert said["path"][0] == str(home) and "" not in said["path"]
    assert str(home) not in said["child"] and said["PYTHONPATH"] is None


def test_the_interpreter_s_own_runs_the_graph_as_it_is(monkeypatch):
    monkeypatch.setattr(graph_library, "own", lambda: True)
    assert graph_library.command("graph.py") == [sys.executable, "graph.py"]


@pytest.mark.parametrize("fails", [True, False])
def test_an_install_puts_the_whole_library_in_place_or_nothing(home, monkeypatch, capsys, fails):
    ran = []

    def pip(command, **given):
        ran.append((command, given["env"]))
        put(graph_library.pathlib.Path(command[command.index("--target") + 1]))     # as far as pip came
        return types.SimpleNamespace(returncode=int(fails), stderr="no index\n", stdout="")
    monkeypatch.setenv("PIP_USER", "1")
    monkeypatch.setattr(graph_library.subprocess, "run", pip)
    if fails:
        with pytest.raises(Refused, match="langgraph 1.3.0 did not install: .*\n  no index"):
            graph_library.install()
        assert list(home.parent.iterdir()) == []
    else:
        graph_library.install()
        graph_library.install()
        assert capsys.readouterr().out == "langgraph 1.3.0 installed\nlanggraph 1.3.0 already installed\n"
        assert list(home.parent.iterdir()) == [home]
    assert len(ran) == 1 and "langgraph==1.3.0" in ran[0][0] and ran[0][1]["PIP_USER"] == "0"
