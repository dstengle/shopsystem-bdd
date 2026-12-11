"""What keeps a langgraph builder's cost near a usual one's (i1444): its prompt teaching files read in slices, found
with Grep's context and read with Read's offset and limit, in every implementer's prompt; and its `claude -p` run
writing its prompt cache at the 5-minute rate, unless the environment already says otherwise."""
import langgraph_nodes
import langgraph_prompts as lp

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
