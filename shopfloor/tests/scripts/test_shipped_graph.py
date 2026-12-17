"""shipped_graph (batches r455, graphs r81, r82, i1546, i1561): the graph the plugin ships for batches.run is the one
this context's specification declares, its audit; it holds nothing of the checkout that wrote it; the program written
from it runs in the context's folders, always with the plugin's own programs, where a graph the context declares itself
is run with those its CLI adapter contract names; a specification that declares no graph for the operation is
refused."""
import ast
import json
import re

import domain_model
import langgraph_target
import plugin_found
import pytest
import shipped_graph
import shop_run
from plumbing import layout, plugin_home

OPERATION = "batches.run"


def programs(source):
    return ast.literal_eval(re.search(r"^PROGRAMS = (\{.+\})$", source, re.MULTILINE).group(1))


def test_the_graph_the_plugin_ships_is_current():
    done = shop_run.run("spec", "--root", plugin_found.CONTEXT, "shipped", "graph", OPERATION, "--check", "--json")
    assert json.loads(done.stdout)["outcome"] == "passed", done.stdout + done.stderr


def test_it_names_no_folder_of_the_checkout_that_wrote_it():
    text = plugin_home.graph(OPERATION).read_text()
    assert str(plugin_found.CONTEXT) not in text and set(json.loads(text)) == {"entry", "nodes", "route", "takes"}


def test_its_program_takes_the_context_s_folders_settings_and_the_plugin_s_programs(tmp_path):
    """Its agent nodes settled by the context's settings file (i1724), which the shipped graph holds nothing of."""
    delivery = layout.located(tmp_path).delivery
    delivery.parent.mkdir(parents=True, exist_ok=True)
    delivery.write_text('[agents]\nimplementer = { model = "haiku", effort = "max" }\n')
    source = shipped_graph.source(tmp_path, OPERATION)
    assert "\nCONTEXT = %r\n" % str(tmp_path.resolve()) in source
    nodes = json.loads(ast.literal_eval(re.search(r"^GRAPH = json\.loads\((.+)\)$", source, re.MULTILINE).group(1)))
    built = next(n for n in nodes["nodes"] if n["operation"] == "implementers.build")
    assert (built["model"], built["effort"]) == ("haiku", "max")
    assert not [n for n in json.loads(plugin_home.graph(OPERATION).read_text())["nodes"] if "model" in n]
    assert programs(source) == {"work": str(plugin_home.script("work"))}


@pytest.fixture
def product(tmp_path):
    """A context whose CLI adapter contract names programs of its own, one of them `work`."""
    contract = layout.located(tmp_path).adapter_contracts / "cli.toml"
    contract.parent.mkdir(parents=True)
    contract.write_text('[programs]\nwork = "bin/work"\nnotes = "bin/notes"\n')
    return tmp_path


def test_a_program_the_context_s_contract_names_is_still_the_plugin_s(product):
    assert programs(shipped_graph.source(product, OPERATION)) == {"work": str(plugin_home.script("work"))}


def test_a_graph_the_context_declares_keeps_its_contract_s_programs(product, monkeypatch):
    graph = json.loads(plugin_home.graph(OPERATION).read_text())
    monkeypatch.setattr(langgraph_target, "routed", lambda root, operation: (graph, []))
    found, _ = langgraph_target.written(product, OPERATION)
    own = product.resolve() / "bin"
    assert programs(found["source"]) == {"work": str(own / "work"), "notes": str(own / "notes")}


@pytest.mark.parametrize("how", ["--write", "--check"])
def test_an_operation_the_specification_declares_no_graph_for_is_refused(tmp_path, how):
    fixture = layout.located(layout.located(plugin_home.PLACE).script_tests / "fixtures" / "domain-model")
    fixture.copy_spec(tmp_path)
    assert not domain_model.load(tmp_path).graphs
    done = shop_run.run("spec", "--root", tmp_path, "shipped", "graph", OPERATION, how, "--json")
    said = json.loads(done.stdout)
    assert said["outcome"] == "refused" and OPERATION in said["errors"][0]["names"], said
    assert not plugin_home.in_tree(tmp_path, plugin_home.graph(OPERATION)).exists()
