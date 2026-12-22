"""conversation_grants (shop-conversations r30, r31, i1872): the table of the conversation routes has a row of each
route, its agent a plugin agent; a route that only reads or keeps words permits no tool that edits a file, nor any
Bash call but the shop's commands its row names; release releases nothing, and says why (i1894)."""
import re

import conversation_grants
import conversation_routes
from plumbing import layout, plugin_home

EDITS = {"Edit", "Write", "NotebookEdit"}


def declared(agent):
    text = (plugin_home.AGENTS / ("%s.md" % agent)).read_text(encoding="utf-8")
    return re.search(r"(?m)^tools: (.+)$", text).group(1).split(", ")


def test_no_route_lacks_a_row():
    assert set(conversation_grants.ROUTES) == set(conversation_routes.DESTINATIONS)
    for route, (grants, instructions) in conversation_grants.ROUTES.items():
        assert instructions.strip(), route
        declared(grants["agent"])


def test_a_route_that_reads_or_keeps_words_edits_no_file():
    for route in ("recall", "keep", "discuss", "ask", "decide", "session", "release"):
        grants, _ = conversation_grants.ROUTES[route]
        assert grants["permission_mode"] == "dontAsk", route
        assert not EDITS & set(grants["allowed_tools"]) and not EDITS & set(declared(grants["agent"])), route
        bash = [tool for tool in grants["allowed_tools"] if tool.startswith("Bash")]
        assert all(tool.startswith("Bash(%s " % conversation_grants.SHOP) for tool in bash), route


def test_recall_and_release_run_only_the_shops_reading_commands():
    for route in ("recall", "release"):
        allowed = conversation_grants.ROUTES[route][0]["allowed_tools"]
        assert allowed == conversation_grants.READS + conversation_grants.shop(*conversation_grants.READING)


def test_investigate_writes_in_the_scratch_folder_alone_and_decide_gives_no_go_ahead():
    grants, told = conversation_grants.ROUTES["investigate"]
    scratch = layout.default().scratch.as_posix()
    assert [tool for tool in grants["allowed_tools"] if tool.split("(")[0] in EDITS] == ["Write(%s/**)" % scratch]
    assert scratch in told and "work record" in told
    go_ahead = conversation_grants.shop("work go-ahead")[0]
    assert go_ahead not in conversation_grants.ROUTES["decide"][0]["allowed_tools"]


def test_release_releases_nothing_and_says_why():
    instructions = conversation_grants.instructions("release")
    assert "Release nothing" in instructions and "i1894" in instructions


def test_a_route_row_overrides_the_nodes_grants():
    node = {"agent": "shop-agent", "permission_mode": "bypassPermissions", "role": "judge"}
    bound = conversation_grants.binding("recall", node)
    assert bound["permission_mode"] == "dontAsk" and bound["role"] == "judge"
    assert bound["agent"] == "shop-conversant"
    assert "allowed_tools" not in conversation_grants.binding("answer", {**node, "allowed_tools": ["Read"]})
