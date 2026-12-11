"""What keeps a langgraph builder's cost near a usual one's (i1444): its prompt teaching files read in slices, found
with Grep's context and read with Read's offset and limit, in every implementer's prompt; its grants holding the
read-only lookups grep, sed -n and head, named there to combine in one call (decision 0199); and its `claude -p` run
writing its prompt cache at the 5-minute rate, unless the environment already says otherwise."""
import langgraph_nodes
import langgraph_prompts as lp
import langgraph_target
from plumbing import plugin_home

RUN = {"batch": "batch-7", "task": "t2", "item": "i9", "branch": "batch-7-i9"}
IMPLEMENTERS = (("implementers.build", None), ("implementers.repair", {"node": "batches.finish"}),
                ("implementers.repair", {"node": "batches.submit", "reason": "breaking scenario"}),
                ("implementers.correct", None), ("implementers.look at", None))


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


def test_implementer_nodes_are_granted_the_read_only_lookups_and_nothing_that_writes():
    """graph-runner r26, decision 0199: the build, repair, correct and look-at nodes of this context's graph adapter
    contract grant grep, sed -n and head, the reviewer only its reading tools."""
    nodes = langgraph_target.contract(plugin_home.PLACE)["nodes"]
    for operation in ("implementers.build", "implementers.repair", "implementers.correct", "implementers.look at"):
        tools = langgraph_target.grants(nodes[operation])["allowed tools"]
        assert set(lp.READ_ONLY) <= set(tools), operation
        assert not [t for t in tools if t.startswith("Bash(") and t not in lp.READ_ONLY
                    and t not in ("Bash(python3:*)", "Bash(git:*)")], (operation, tools)
    assert langgraph_target.grants(nodes["reviews.review"])["allowed tools"] == ["Read", "Glob", "Grep"]


def test_every_implementer_prompt_names_its_granted_lookups_to_combine_in_one_call():
    """graph-runner r27: each read-only lookup the node grants named in its prompt, to combine in one call; none
    where it grants none, and the review's prompt its brief alone."""
    grants = {"allowed tools": ["Read", "Bash(python3:*)", "Bash(grep:*)", "Bash(sed -n:*)", "Bash(head:*)"]}
    for operation, because in IMPLEMENTERS:
        said = lp.prompt_of(operation, dict(RUN, operation=operation), because, "/ctx", "python3 /s/shop",
                            grants=grants)
        assert "Read-only lookups your grants allow: grep, sed -n and head." in said, operation
        assert "in one call" in said and "&&" in said, operation
        assert "Read-only lookups" not in lp.prompt_of(operation, dict(RUN, operation=operation), because, "/ctx")
    assert lp.prompt_lookups({"allowed tools": ["Read", "Edit"]}) == ""
    assert lp.prompt_of("reviews.review", {}, None, brief="/b.md", grants=grants) == "/b.md"
