"""spec_program's graph adapter contract (i1244, i1274): a contract out of its form refused naming its line, one in it
read, a node binding's grants and a read binding's reply path in their form; the things a program's entry operation
takes (i1383)."""
import pytest
import spec_program
from plumbing import layout
from plumbing.shop_refused import Refused


def refused_line(tmp_path, text):
    """The name a graph adapter contract holding `text` is refused with (i1274)."""
    lay = layout.located(tmp_path)
    lay.adapter_contracts.mkdir(parents=True, exist_ok=True)
    path = lay.adapter_contracts / spec_program.CONTRACT
    path.write_bytes(text if isinstance(text, bytes) else text.encode())
    with pytest.raises(Refused) as refused:
        spec_program.contract(tmp_path)
    assert refused.value.reason == spec_program.MALFORMED
    return refused.value.names[0].rsplit(":", 1)[1]


def test_a_contract_out_of_its_form_is_refused_naming_its_line(tmp_path):
    ok = '[nodes."notes.add"]\ncommand = "notes add"\n'
    assert refused_line(tmp_path, ok + "agent = \n") == "3"
    assert refused_line(tmp_path, ok + '[nodes."notes.file"]\nrun = "notes file"\n') == "3"
    assert refused_line(tmp_path, ok + '[reads.note]\noperation = "notes.list"\nsupplies = []\n') == "3"
    assert refused_line(tmp_path, ok + '[reads.note]\noperation = "x"\ncommand = "y"\nsupplies = "z"\n') == "3"
    assert refused_line(tmp_path, ok + '[reads.note]\noperation = "x"\ncommand = "y"\n') == "3"
    assert refused_line(tmp_path, ok + '[reads.note]\noperation = "x"\ncommand = "y"\nsupplies = []\n') == "3"
    assert refused_line(tmp_path, ok.encode() + b'agent = "\xff"\n') == "3"


def test_a_contract_in_its_form_is_read(tmp_path):
    lay = layout.located(tmp_path)
    lay.adapter_contracts.mkdir(parents=True, exist_ok=True)
    (lay.adapter_contracts / spec_program.CONTRACT).write_text(
        '[nodes."notes.add"]\nagent = "a"\n[reads.note]\noperation = "notes.list"\ncommand = "notes list"\n'
        'supplies = ["note.status"]\n')
    assert spec_program.contract(tmp_path)["nodes"] == {"notes.add": {"agent": "a"}}


def test_a_program_takes_the_things_its_entry_operation_takes():
    """graph-runner r20 (i1383): each parameter of the graph's operation, its name and the kind of thing it names, is
    what a run's request names; an operation the model does not hold takes none."""
    import domain_model
    from domain_model_parse import Object, Operation, Parameter, Service
    archive = Operation("notes", "archive")
    archive.parameters = (Parameter("note", "object", targets=("note",)), Parameter("text", "text"))
    model = domain_model.Model(objects={"note": Object("note")},
                               services={"notes": Service("notes", operations=[archive])})
    assert spec_program.entered(model, "notes.archive") == [{"name": "note", "kind": "note"},
                                                            {"name": "text", "kind": None}]
    assert spec_program.entered(model, "notes.file") == []


def test_a_node_binding_grants_its_agent_a_permission_mode_and_allowed_tools(tmp_path):
    """r48, r49 (i1283): a plugin agent's `permission_mode` and `allowed_tools`, the node's `grants`; a command's, or
    ones out of their form, refused naming the binding's line."""
    ok = '[nodes."notes.add"]\ncommand = "notes add"\n'
    assert refused_line(tmp_path, ok + 'permission_mode = "dontAsk"\n') == "1"
    assert refused_line(tmp_path, ok + '[nodes."notes.file"]\nagent = "a"\nallowed_tools = "Bash"\n') == "3"
    assert refused_line(tmp_path, ok + '[nodes."notes.file"]\nagent = "a"\npermission_mode = 1\n') == "3"
    binding = {"agent": "a", "permission_mode": "dontAsk", "allowed_tools": ["Bash(python3:*)"]}
    assert spec_program.grants(binding) == {"permission mode": "dontAsk", "allowed tools": ["Bash(python3:*)"]}
    assert spec_program.grants({"agent": "a"}) is None


def test_a_read_binding_names_the_reply_path_of_its_read_objects(tmp_path):
    """i1320: graph.toml's read binding holds an optional `reply_path`, text, in the contract's form; one that is no
    text refused naming the binding's line (the program reads nothing since i1383, until i1384 retires the bindings)."""
    read = '[reads.task]\noperation = "batches.status"\ncommand = "work batch status"\nsupplies = ["task.status"]\n'
    assert refused_line(tmp_path, '[nodes."a"]\ncommand = "a"\n' + read + "reply_path = 1\n") == "3"
    assert refused_line(tmp_path, read + 'reply_path = ""\n') == "1"
    contract = layout.located(tmp_path).adapter_contracts / spec_program.CONTRACT
    contract.write_text(read + 'reply_path = "batch.tasks"\n')
    assert spec_program.contract(tmp_path)["reads"]["task"]["reply_path"] == "batch.tasks"
