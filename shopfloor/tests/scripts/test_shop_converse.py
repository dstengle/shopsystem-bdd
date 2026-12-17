"""shop_converse's binding of the shop agent's answer (i1711, decision 0201): the node graph.toml binds, and the
plugin's own binding of it, grant the shop agent only the tools decision 0201 permits a node that builds no task."""
import langgraph_target
import shop_converse
from plumbing import layout, plugin_home

PERMITTED = {"Read", "Glob", "Grep", "Bash(grep:*)", "Bash(sed -n:*)", "Bash(head:*)", "Bash(python3:*)",
             "Bash(git:*)"}


def held(binding):
    assert binding["agent"] == "shop-agent"
    assert binding["permission_mode"] == "dontAsk"
    assert {"Read", "Glob", "Grep", "Bash(grep:*)", "Bash(sed -n:*)", "Bash(head:*)"} <= set(binding["allowed_tools"])
    assert set(binding["allowed_tools"]) <= PERMITTED


def test_the_shop_agents_answer_is_bound_with_the_tools_decision_0201_permits():
    held(langgraph_target.contract(layout.of(plugin_home.HOME).folder)["nodes"][shop_converse.ANSWER])
    held(shop_converse.PLUGINS)
