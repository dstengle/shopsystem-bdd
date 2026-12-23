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


def test_reading_holds_what_a_run_is_told_lists_the_shop():
    for command in ("work names", "work backlog", "work directives", "work epic show", "work context paths",
                    "measure show"):
        assert command in conversation_grants.READING, command


def permitted(grants):
    prefix = "Bash(%s " % conversation_grants.SHOP
    return {tool[len(prefix):-len(":*)")] for tool in grants.get("allowed_tools", []) if tool.startswith(prefix)}


def test_what_a_route_is_told_it_may_run_is_what_it_is_permitted(tmp_path):
    for route, (grants, _) in conversation_grants.ROUTES.items():
        told = conversation_grants.instructions(route, tmp_path)
        commands = permitted(grants)
        if not commands:
            assert "may run" not in told, route
            continue
        listed = re.search(r"may run these shop commands alone: (.+?)\.\n", told).group(1)
        assert set(re.findall(r"`([^`]+)`", listed)) == commands, route
        assert 'work listing shop --search "<words>"' in told, route


def test_investigate_writes_in_the_scratch_folder_alone_and_decide_gives_no_go_ahead(tmp_path):
    grants, told = conversation_grants.granted("investigate", tmp_path)
    scratch = layout.located(tmp_path).scratch.resolve().as_posix()
    # A path is given to Edit rules, which hold for the Write tool too; Claude Code takes no Write(<path>) rule
    assert [tool for tool in grants["allowed_tools"] if tool.split("(")[0] in EDITS] == ["Edit(/%s/**)" % scratch]
    assert "Write" in declared(grants["agent"])
    assert scratch in told and "work record" in told
    # A trial filed six ideas: at most three, the most worth doing, are filed; the rest are named in the record
    assert "at most three ideas" in told and "name the rest in the record" in told
    go_ahead = conversation_grants.shop("work go-ahead")[0]
    assert go_ahead not in conversation_grants.ROUTES["decide"][0]["allowed_tools"]


def test_investigates_scratch_folder_is_absolute_and_of_the_root_given(tmp_path):
    """f7: Claude Code reads a relative rule against the folder its agent stands in, so once the agent changed folder
    its writes to the scratch folder were denied; the grant is the scratch folder of the root given, absolute, in
    Claude Code's `//<path>` form, never the plugin's or the process's folder."""
    node = {"agent": "shop-agent"}
    scratch = layout.located(tmp_path).scratch.resolve().as_posix()
    bound = conversation_grants.binding("investigate", node, tmp_path)
    edits = [tool for tool in bound["allowed_tools"] if tool.split("(")[0] in EDITS]
    assert edits == ["Edit(/%s/**)" % scratch] and edits[0].startswith("Edit(//")
    told = conversation_grants.instructions("investigate", tmp_path)
    assert scratch in told and conversation_grants.SCRATCH not in told
    for other in (plugin_home.HOME, layout.of().folder):
        assert layout.located(other).scratch.resolve().as_posix() not in edits[0]


def test_release_releases_nothing_and_says_why(tmp_path):
    instructions = conversation_grants.instructions("release", tmp_path)
    assert "Release nothing" in instructions and "i1894" in instructions


def test_a_route_row_overrides_the_nodes_grants(tmp_path):
    node = {"agent": "shop-agent", "permission_mode": "bypassPermissions", "role": "judge"}
    bound = conversation_grants.binding("recall", node, tmp_path)
    assert bound["permission_mode"] == "dontAsk" and bound["role"] == "judge"
    assert bound["agent"] == "shop-conversant"
    assert "allowed_tools" not in conversation_grants.binding("answer", {**node, "allowed_tools": ["Read"]}, tmp_path)
