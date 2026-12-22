"""What keeps a langgraph builder's cost near a usual one's (i1444): its prompt teaching files read in slices, found
with Grep's context and read with Read's offset and limit, in every implementer's prompt; its grants holding the
read-only lookups grep, sed -n and head, named there with every read-only tool granted to combine in one call
(decision 0199); and its `claude -p` run writing its prompt cache at the 5-minute rate,
unless the environment already says otherwise."""
import langgraph_nodes
import langgraph_prompts as lp
import langgraph_target
from plumbing import plugin_home

RUN = {"batch": "batch-7", "task": "t2", "item": "i9", "branch": "batch-7-i9"}
IMPLEMENTERS = (("implementers.build", None), ("implementers.repair", {"node": "batches.finish"}),
                ("implementers.repair", {"node": "batches.submit", "reason": "breaking scenario"}),
                ("implementers.correct", None))


def test_the_tools_text_teaches_reading_in_slices():
    said = lp.PROMPT_TOOLS
    assert "offset and limit" in said and "Grep" in said and "-n" in said
    assert "-A" in said and "-B" in said and "-C" in said
    assert "never Read a whole file" in said


def test_every_implementer_prompt_holds_the_slices_text():
    for operation, because in IMPLEMENTERS:
        said = lp.prompt_of(operation, dict(RUN, operation=operation), because, "/ctx", "python3 /s/shop")
        assert lp.PROMPT_TOOLS in said, operation


def test_an_agent_writes_its_cache_at_the_5_minute_rate(monkeypatch):
    monkeypatch.delenv("FORCE_PROMPT_CACHING_5M", raising=False)
    assert langgraph_nodes.agent_env()["FORCE_PROMPT_CACHING_5M"] == "1"


def test_an_environment_s_own_cache_rate_is_kept(monkeypatch):
    monkeypatch.setenv("FORCE_PROMPT_CACHING_5M", "0")
    assert langgraph_nodes.agent_env()["FORCE_PROMPT_CACHING_5M"] == "0"


NPM = ("Bash(npm ci --ignore-scripts:*)", "Bash(npm run:*)")     # on the locked packages alone (decision 0232)


def test_implementer_nodes_are_granted_the_read_only_lookups_and_nothing_that_writes():
    """graph-runner r26, decision 0199: the build, repair and correct nodes of this context's graph adapter
    contract grant grep, sed -n and head, the reviewer node its reading tools and those alone (i1469)."""
    nodes = langgraph_target.contract(plugin_home.PLACE)["nodes"]
    for operation in ("implementers.build", "implementers.repair", "implementers.correct"):
        tools = langgraph_target.grants(nodes[operation])["allowed tools"]
        assert set(lp.READ_ONLY) <= set(tools), operation
        assert not [t for t in tools if t.startswith("Bash(") and t not in lp.READ_ONLY
                    and t not in ("Bash(python3:*)", "Bash(git:*)", *NPM)], (operation, tools)
        assert set(NPM) <= set(tools), operation
    for operation, node in nodes.items():       # npm nowhere else (decision 0232)
        if operation not in ("implementers.build", "implementers.repair", "implementers.correct"):
            assert "npm" not in str(node.get("allowed_tools", "")), operation
    assert langgraph_target.grants(nodes["reviews.review"])["allowed tools"] == [
        "Read", "Glob", "Grep", "Bash(grep:*)", "Bash(sed -n:*)", "Bash(head:*)"]


def test_every_implementer_prompt_names_its_granted_lookups_to_combine_in_one_call():
    """graph-runner r27: each read-only tool the node grants, a tool or a shell lookup, named in its prompt, to
    combine in one call; none where it grants none."""
    grants = {"allowed tools": ["Read", "Edit", "Bash(python3:*)", "Bash(grep:*)", "Bash(sed -n:*)", "Bash(head:*)"]}
    for operation, because in IMPLEMENTERS:
        said = lp.prompt_of(operation, dict(RUN, operation=operation), because, "/ctx", "python3 /s/shop",
                            grants=grants)
        assert "Read-only tools your grants allow: Read, grep, sed -n and head." in said, operation
        assert "in one call" in said and "&&" in said, operation
        assert "Read-only tools" not in lp.prompt_of(operation, dict(RUN, operation=operation), because, "/ctx")
    assert lp.prompt_lookups({"allowed tools": ["Edit", "Bash(python3:*)"]}) == ""


def test_a_read_only_tool_that_is_no_shell_lookup_is_named_too():
    """graph-runner r27 (finding f1): Read, Grep and Glob are read-only tools as the shell lookups are, named where
    granted, as tool calls to give side by side rather than a Bash command."""
    said = lp.prompt_lookups({"allowed tools": ["Read", "Glob", "Grep", "Edit"]})
    assert "Read-only tools your grants allow: Read, Glob and Grep." in said and "in one call" in said
    assert "&&" not in said


def test_the_review_prompt_names_the_reviewer_s_read_only_tools_after_its_brief():
    """graph-runner r27 (finding f1): the review node of this context's graph adapter contract grants Read, Glob,
    Grep and the shell lookups, and its prompt, its brief's path, names them; with no grants, its brief's path alone."""
    grants = langgraph_target.grants(langgraph_target.contract(plugin_home.PLACE)["nodes"]["reviews.review"])
    said = lp.prompt_of("reviews.review", {}, None, brief="/b.md", grants=grants)
    assert said.startswith("/b.md") and "Read-only tools your grants allow: Read, Glob, Grep, grep, sed -n "\
        "and head." in said
    assert "in one call" in said and "&&" in said
    assert lp.prompt_of("reviews.review", {}, None, brief="/b.md") == "/b.md"


def test_the_review_prompt_tells_the_reviewer_to_read_in_slices_and_no_implementer_s_tools_text():
    """graph-runner r29 (i1469): the review node of this context's graph adapter contract has the reviewer role, and
    its prompt the slice rule an implementer's holds, not the rest of the tools text; no other role's."""
    binding = langgraph_target.contract(plugin_home.PLACE)["nodes"]["reviews.review"]
    assert langgraph_target.agent_role(binding) == "reviewer"
    said = lp.prompt_of("reviews.review", {}, None, brief="/b.md", role="reviewer")
    assert said == "/b.md\n\n" + lp.PROMPT_SLICES and lp.PROMPT_TOOLS.endswith(lp.PROMPT_SLICES)
    assert lp.prompt_slices("implementer") == lp.prompt_slices(None) == ""
