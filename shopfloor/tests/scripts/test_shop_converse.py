"""shop_converse's binding of the shop agent's answer (i1711, i1714): the node graph.toml binds, and the plugin's own
binding of it, run the shop agent bypassing permissions with no allow-list, so its node run denies no tool call
(shop-conversations r4)."""
import langgraph_target
import shop_converse
from plumbing import layout, plugin_home


def held(binding):
    assert binding["agent"] == "shop-agent"
    assert binding["permission_mode"] == "bypassPermissions"
    assert not binding.get("allowed_tools")


def test_the_shop_agents_answer_is_bound_to_deny_no_tool_call():
    held(langgraph_target.contract(layout.of(plugin_home.HOME).folder)["nodes"][shop_converse.ANSWER])
    held(shop_converse.PLUGINS)
