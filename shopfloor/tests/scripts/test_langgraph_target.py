"""langgraph_target's graph adapter contract (i1244, i1274): a contract out of its form refused naming its line, one
in it read, a node binding's grants and agent role in their form; the things a graph's entry operation takes (i1383)."""
import agent_models
import langgraph_choices
import langgraph_target
import pytest
from plumbing import layout, plugin_home
from plumbing.shop_refused import Refused


def refused_line(tmp_path, text):
    """The name a graph adapter contract holding `text` is refused with (i1274)."""
    lay = layout.located(tmp_path)
    lay.adapter_contracts.mkdir(parents=True, exist_ok=True)
    path = lay.adapter_contracts / langgraph_target.CONTRACT
    path.write_bytes(text if isinstance(text, bytes) else text.encode())
    with pytest.raises(Refused) as refused:
        langgraph_target.contract(tmp_path)
    assert refused.value.reason == langgraph_target.MALFORMED
    return refused.value.names[0].rsplit(":", 1)[1]


def test_a_contract_out_of_its_form_is_refused_naming_its_line(tmp_path):
    ok = '[nodes."notes.add"]\ncommand = "notes add"\n'
    assert refused_line(tmp_path, ok + "agent = \n") == "3"
    assert refused_line(tmp_path, ok + '[nodes."notes.file"]\nrun = "notes file"\n') == "3"
    assert refused_line(tmp_path, ok.encode() + b'agent = "\xff"\n') == "3"


def test_a_contract_in_its_form_is_read(tmp_path):
    lay = layout.located(tmp_path)
    lay.adapter_contracts.mkdir(parents=True, exist_ok=True)
    (lay.adapter_contracts / langgraph_target.CONTRACT).write_text(
        '[nodes."notes.add"]\nagent = "a"\n')
    assert langgraph_target.contract(tmp_path)["nodes"] == {"notes.add": {"agent": "a"}}


def test_a_graph_takes_the_things_its_entry_operation_takes():
    """graph-runner r20 (i1383): each parameter of the graph's operation, its name and the kind of thing it names, is
    what a run's request names, a flag none of them (batches r405); an operation the model does not hold takes none."""
    import domain_model
    from domain_model_parse import Object, Operation, Parameter, Service
    archive = Operation("notes", "archive")
    archive.parameters = (Parameter("note", "object", targets=("note",)), Parameter("text", "text"),
                          Parameter("quietly", "flag"))
    model = domain_model.Model(objects={"note": Object("note")},
                               services={"notes": Service("notes", operations=[archive])})
    assert langgraph_target.entered(model, "notes.archive") == [{"name": "note", "kind": "note"},
                                                            {"name": "text", "kind": None}]
    assert langgraph_target.entered(model, "notes.file") == []


def test_a_node_binding_grants_its_agent_a_permission_mode_and_allowed_tools(tmp_path):
    """r48, r49 (i1283): a plugin agent's `permission_mode` and `allowed_tools`, the node's `grants`; a command's, or
    ones out of their form, refused naming the binding's line."""
    ok = '[nodes."notes.add"]\ncommand = "notes add"\n'
    assert refused_line(tmp_path, ok + 'permission_mode = "dontAsk"\n') == "1"
    assert refused_line(tmp_path, ok + '[nodes."notes.file"]\nagent = "a"\nallowed_tools = "Bash"\n') == "3"
    assert refused_line(tmp_path, ok + '[nodes."notes.file"]\nagent = "a"\npermission_mode = 1\n') == "3"
    binding = {"agent": "a", "permission_mode": "dontAsk", "allowed_tools": ["Bash(python3:*)"]}
    assert langgraph_target.grants(binding) == {"permission mode": "dontAsk", "allowed tools": ["Bash(python3:*)"]}
    assert langgraph_target.grants({"agent": "a"}) is None



def test_a_node_binding_names_its_run_endings(tmp_path):
    """checking r261-r263 (i1841): a node binding's `endings`, each refusal reason's why a text, an empty one read for
    `spec check` to name; endings out of their form refused naming the binding's line."""
    ok = '[nodes."notes.add"]\ncommand = "notes add"\n'
    assert refused_line(tmp_path, ok + 'endings = "no text"\n') == "1"
    assert refused_line(tmp_path, ok + '[nodes."notes.add".endings]\n"no text" = 1\n') == "1"
    lay = layout.located(tmp_path)
    (lay.adapter_contracts / langgraph_target.CONTRACT).write_text(
        ok + '[nodes."notes.add".endings]\n"no text" = "it is asked again"\n"no pen" = ""\n')
    assert langgraph_target.contract(tmp_path)["nodes"]["notes.add"]["endings"] == {
        "no text": "it is asked again", "no pen": ""}


def test_a_node_binding_names_the_agent_role_its_agent_model_is_of(tmp_path):
    """graph-runner r30, r38 (i1453): a plugin agent's `role`, one of agent_models' roles, runs it on that role's
    model, a role the settings do not hold on its default; a command's role, or a role no agent role is, refused naming
    the binding's line."""
    ok = '[nodes."notes.add"]\ncommand = "notes add"\n'
    assert refused_line(tmp_path, ok + 'role = "fixer"\n') == "1"
    assert refused_line(tmp_path, ok + '[nodes."notes.file"]\nagent = "a"\nrole = "builder"\n') == "3"
    assert refused_line(tmp_path, ok + '[nodes."notes.file"]\nagent = "a"\nrole = ["fixer"]\n') == "3"
    assert refused_line(tmp_path, ok + '[nodes."notes.file"]\nagent = "a"\nrole = {}\n') == "3"
    lay = layout.located(tmp_path)
    lay.delivery.parent.mkdir(parents=True, exist_ok=True)
    lay.delivery.write_text('[agents]\nfixer = "haiku"\n')

    def model(binding):
        node = {"operation": "notes.file", "invokes": langgraph_target.invokes(binding),
                "role": langgraph_target.agent_role(binding)}
        return langgraph_choices.chosen_of(node, agent_models.read(tmp_path), plugin_home.HOME)["model"]
    assert model({"agent": "a", "role": "fixer"}) == "haiku"
    assert model({"agent": "a", "role": "reviewer"}) == "opus"
    assert model({"agent": "a"}) is None
    assert langgraph_target.agent_role({"command": "notes add", "role": "fixer"}) is None


def test_an_agent_of_one_role_plays_it_where_its_node_binding_names_none():
    """i1815: the settler's role is its agent's own, so its binding is read by a plugin that has no such role; a role
    the binding names is taken first."""
    assert langgraph_target.agent_role({"agent": "question-settler"}) == "settler"
    assert langgraph_target.agent_role({"agent": "question-settler", "role": "judge"}) == "judge"
    assert set(agent_models.AGENT_ROLES.values()) <= set(agent_models.DEFAULTS)
