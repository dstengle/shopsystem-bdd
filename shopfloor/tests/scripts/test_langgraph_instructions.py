"""A graph's agent node prompted with its context's project instructions (the adapter's r24, i1452, adapter decision
0012): `run_agent` passes the text of each CLAUDE.md from the context folder up to its repository's root, outermost
first, as `--append-system-prompt`, keeping `--setting-sources ''` and only the grants its node gives; none where the
context has no CLAUDE.md."""
import langgraph_nodes
import langgraph_runtime as rt

GRANTS = {"permission mode": "dontAsk", "allowed tools": ["Bash(python3:*)", "Read"]}


def ran(monkeypatch, context, grants=None):
    """The arguments `run_agent` starts claude with, run in the context folder `context`."""
    seen = []

    class Process:
        def __init__(self, args, **_):
            seen.append(args)

        def communicate(self, **_):
            return '{"type": "result", "structured_output": {"outcome": "done"}}', ""
    monkeypatch.setattr(rt.subprocess, "Popen", Process)
    monkeypatch.setattr(langgraph_nodes, "CONTEXT", str(context))
    assert rt.run_agent("a", "go", grants=grants)["outcome"] == "done"
    return seen[-1]


def granted(args):
    """The options of a claude run that grant it something, each with its value."""
    options = ("--permission-mode", "--allowedTools", "--settings", "--add-dir", "--dangerously-skip-permissions")
    at = [i for i, word in enumerate(args) if word in options]
    return args[at[0]:] if at else []


def repository(tmp_path):
    """A repository whose root holds a CLAUDE.md and whose context folder `ctx` holds one of its own."""
    (tmp_path / ".git").mkdir(parents=True)
    (tmp_path / "CLAUDE.md").write_text("# outer\nWeigh lines' clarity first.\n")
    context = tmp_path / "ctx"
    context.mkdir()
    (context / "CLAUDE.md").write_text("# inner\nThe context's own rule.\n")
    return context


def test_an_agent_is_prompted_with_each_claude_md_up_to_the_repository_s_root_outermost_first(monkeypatch, tmp_path):
    args = ran(monkeypatch, repository(tmp_path), GRANTS)
    appended = args[args.index("--append-system-prompt") + 1]
    assert "Weigh lines' clarity first." in appended and "The context's own rule." in appended
    assert appended.index("# outer") < appended.index("# inner")


def test_its_settings_stay_empty_and_its_grants_its_node_s(monkeypatch, tmp_path):
    args = ran(monkeypatch, repository(tmp_path), GRANTS)
    assert args[args.index("--setting-sources") + 1] == ""
    assert granted(args) == ["--permission-mode", "dontAsk", "--allowedTools", "Bash(python3:*)", "Read"]
    assert granted(ran(monkeypatch, repository(tmp_path / "again"), None)) == []


def test_a_claude_md_above_the_repository_s_root_is_not_read(monkeypatch, tmp_path):
    (tmp_path / "CLAUDE.md").write_text("# beyond\n")
    args = ran(monkeypatch, repository(tmp_path / "repo"))
    assert "# beyond" not in args[args.index("--append-system-prompt") + 1]


def test_an_agent_is_prompted_with_none_where_the_context_has_no_claude_md(monkeypatch, tmp_path):
    (tmp_path / ".git").mkdir()
    args = ran(monkeypatch, tmp_path, GRANTS)
    assert "--append-system-prompt" not in args
    assert args[args.index("--setting-sources") + 1] == ""
