"""spec_program's conditions (graphs r34, r35, i1244): the model attributes a While box refers to, an attribute's
value compared among them, and the refusal naming one no read binding supplies; a shared referent the operation does not
take, inherited (r43, i1277, r64, i1332)."""
import pytest
import spec_program
from plumbing import layout
from plumbing.shop_refused import Refused
from spec_lf_core import Atom, Box, Ref


def test_a_compared_attribute_is_one_the_box_refers_to():
    x = Ref("x1", "note", "a note")
    said = Box("while", (x,), (Atom("cmp", (x, "priority", "after", "`low`")),))
    assert spec_program.refers(said, {}) == ["note.priority"]
    with pytest.raises(Refused) as refused:
        spec_program.unread({"r1": {"reads": spec_program.refers(said, {})}}, {"note": {"supplies": ["note.status"]}})
    assert refused.value.names == ["note.priority"]


def test_a_time_clause_comparison_refers_to_no_attribute():
    x = Ref("x1", "note", "a note")
    said = Box("while", (x,), (Atom("cmp", (x, "after", "`the deadline`")),))
    assert spec_program.refers(said, {}) == []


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


def test_an_operation_takes_a_shared_referent_of_its_parameter_s_kind_or_a_kind_of_it(monkeypatch):
    """r43 (i1277), r64 (i1332): a member line's shared referent of a kind the graph's operation takes a parameter of
    (or a kind it is a kind of) is bound to what the run's request names; one of a kind it does not take is
    inherited by the line's transition."""
    import domain_model
    import spec_graph_taken
    from domain_model_parse import Object, Operation, Parameter, Service
    archive, add = Operation("notes", "archive"), Operation("notes", "add")
    archive.parameters = (Parameter("note", "object", targets=("note",)),)
    add.parameters = (Parameter("text", "text"),)
    model = domain_model.Model(objects={"note": Object("note"), "memo": Object("memo", kind_of="note")},
                               services={"notes": Service("notes", operations=[archive, add])})
    assert spec_program.takes(model, "notes.archive", "note") and spec_program.takes(model, "notes.archive", "memo")
    assert not spec_program.takes(model, "notes.add", "note") and not spec_program.takes(model, "notes.file", "note")
    shared = [{"ref": "x1", "kind": "note"}]
    monkeypatch.setattr(spec_graph_taken, "binds", lambda line: shared)
    assert spec_graph_taken.inherits(model, "notes.archive", "a line") == []
    assert spec_graph_taken.inherits(model, "notes.add", "a line") == shared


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
    """The LangGraph adapter's r9 (i1320): graph.toml's read binding holds an optional `reply_path`, text, kept as the
    read's `reply path`; one that is no text refused naming the binding's line."""
    read = '[reads.task]\noperation = "batches.status"\ncommand = "work batch status"\nsupplies = ["task.status"]\n'
    assert refused_line(tmp_path, '[nodes."a"]\ncommand = "a"\n' + read + "reply_path = 1\n") == "3"
    assert refused_line(tmp_path, read + 'reply_path = ""\n') == "1"
    contract = layout.located(tmp_path).adapter_contracts / spec_program.CONTRACT
    contract.write_text(read + 'reply_path = "batch.tasks"\n')
    assert spec_program.contract(tmp_path)["reads"]["task"]["reply_path"] == "batch.tasks"
    assert spec_program.reading({"task": {**spec_program.contract(tmp_path)["reads"]["task"]}}) == {"task": {
        "operation": "batches.status", "command": "work batch status", "supplies": ["task.status"],
        "reply path": "batch.tasks"}}


def test_a_referent_whose_kind_no_read_binding_returns_is_refused_naming_its_kind():
    """i1337 (the LangGraph adapter's decision 0007): a referent of a condition, of its box or a box within it, whose
    kind no read binding returns (no `[reads.<kind>]`) is refused, naming the kind, though it reads no attribute."""
    x, f = Ref("x1", "task", "a task"), Ref("x2", "file", "a file")
    inner = Box("some", (f,), (Atom("rel", ("of", f, x)),))
    said = spec_program.condition(Box("while", (x,), (inner,)), {})
    with pytest.raises(Refused) as refused:
        spec_program.unreturned({"r1": said}, {"task": {"supplies": ["task.status"]}})
    assert refused.value.reason == spec_program.UNRETURNED and refused.value.names == ["file"]
    spec_program.unreturned({"r1": said}, {"task": {"supplies": ["task.status"]}, "file": {"supplies": ["file.of"]}})


def test_a_read_binding_holds_the_parameters_of_its_operation():
    """The LangGraph adapter's r11, r12 (i1334): each read binding of a program holds its operation's parameters, as
    the CLI adapter contract spells them, each with the kind of thing it names, so its command is given only those."""
    from types import SimpleNamespace as N
    batch = N(name="batch", type="object", targets=["batch"])
    model = N(services={"batches": N(operation=lambda name: N(parameters=(batch,)) if name == "status" else None)})
    cli = N(operations={"batches.status": N(parameters={"batch": N(positional=0, option=None, flag=False)})})
    reads = {"task": {"operation": "batches.status", "command": "work batch status"},
             "note": {"operation": "notes.list", "command": "notes list"}}
    taken = spec_program.taking(reads, model, cli)
    assert taken["task"]["parameters"] == [{"name": "batch", "positional": 0, "option": None, "flag": False,
                                            "kind": "batch"}]
    assert taken["note"]["parameters"] == [] and taken["task"]["command"] == "work batch status"
