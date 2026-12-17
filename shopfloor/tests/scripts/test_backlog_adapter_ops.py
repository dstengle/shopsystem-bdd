"""backlog_adapter_ops (b489): an operation an item's model lines add, with no table on the item, given its table by
the lay as `work line --expose` writes it; an operation the model held already, or one
the item tables or withholds, given none."""
import shutil
from pathlib import Path

import adapter_tables
import backlog_adapter
import backlog_adapter_ops
import backlog_model
import backlog_section
from plumbing import layout

FIXTURE = Path(__file__).resolve().parent / "fixtures" / "domain-model" / "spec"
PIN = '[operations."notes.pin"]\ncommand = "notes pin"'


def _root(tmp_path):
    shutil.copytree(FIXTURE, tmp_path / "spec")
    return tmp_path


def _blocks(lines, tables=(), withheld=()):
    blocks = backlog_section.Blocks(models=[backlog_model.ModelBlock("notes", tuple(lines))])
    if tables or withheld:
        blocks.adapters.append(backlog_adapter.AdapterBlock(
            "cli", tuple((adapter_tables.operations(t)[0], t) for t in tables), tuple(withheld)))
    return blocks


def _contract(root):
    return (root / "spec" / "adapters" / "cli.toml").read_text()


def test_a_new_operation_gets_its_table(tmp_path):
    root = _root(tmp_path)
    blocks = _blocks(["service notes", "  operation pin(note)  outcomes: done"])
    files = []
    backlog_adapter_ops.lay(root, blocks, files)
    table = adapter_tables.table(_contract(root), "notes.pin")
    assert table.startswith(PIN) and 'note = { option = "--note"' in table
    assert "spec/adapters/cli.toml" in files


def test_an_operation_the_model_held_gets_no_table(tmp_path):
    root = _root(tmp_path)
    contract = root / "spec" / "adapters" / "cli.toml"
    contract.write_text(adapter_tables.without(_contract(root), "notes.archive"))
    backlog_adapter_ops.lay(root, _blocks(["service notes", "  operation archive(note, reason)  outcomes: done"]), [])
    assert adapter_tables.table(_contract(root), "notes.archive") is None


def test_an_operation_the_item_tables_or_withholds_gets_only_the_item_s(tmp_path):
    root = _root(tmp_path)
    lines = ["service notes", "  operation pin(note)  outcomes: done"]
    own = PIN.replace("notes pin", "notes stick")
    backlog_adapter_ops.lay(root, _blocks(lines, tables=[own]), [])
    assert adapter_tables.table(_contract(root), "notes.pin") == own
    other = _root(tmp_path / "other")
    backlog_adapter_ops.lay(other, _blocks(lines, withheld=["notes.pin"]), [])
    assert adapter_tables.table(_contract(other), "notes.pin") is None
    assert "notes.pin" in adapter_tables.unexposed(_contract(other))


def test_an_unoffered_operation_is_refused_whatever_the_contract_holds(tmp_path):
    lines = ["service notes", "  operation pin(note)  outcomes: done"]
    bare = _root(tmp_path / "bare")
    (layout.default(bare).adapter_contracts / "cli.toml").unlink()
    tabled = _root(tmp_path / "tabled")
    (layout.default(tabled).adapter_contracts / "cli.toml").write_text(_contract(tabled) + "\n" + PIN + "\n")
    withheld = _root(tmp_path / "withheld")
    backlog_adapter_ops.lay(withheld, _blocks(["service notes"], withheld=["notes.pin"]), [])
    for root in (bare, tabled, withheld):
        reasons = backlog_adapter_ops.unoffered(root, _blocks(lines))
        assert len(reasons) == 1 and reasons[0].startswith("notes.pin: "), root
    assert backlog_adapter_ops.unoffered(bare, _blocks(lines, withheld=["notes.pin"])) == []


def test_an_adapter_entry_of_no_operation_is_refused(tmp_path):
    """i1700: an operation the item tables or withholds that neither the domain model nor its model lines hold is
    named (items r171, r172); one the model holds, or one its model lines add, is not."""
    root = _root(tmp_path)
    gone = PIN.replace("notes.pin", "notes.gone")
    for blocks in (_blocks(["service notes"], tables=[gone]), _blocks(["service notes"], withheld=["notes.gone"])):
        reasons = backlog_adapter_ops.unheld(root, blocks)
        assert len(reasons) == 1 and reasons[0].startswith("notes.gone: "), reasons
    lines = ["service notes", "  operation pin(note)  outcomes: done"]
    assert backlog_adapter_ops.unheld(root, _blocks(lines, tables=[PIN], withheld=["notes.archive"])) == []


def _absent(root):
    """`root`'s index saying `cli: absent` (context_cli, i1668)."""
    index = layout.located(root).index
    index.write_text(index.read_text().replace("\nkind: ", "\ncli: absent\nkind: ", 1))
    return root


def test_with_no_command_line_only_the_tables_of_new_operations_are_left_out(tmp_path):
    """i1668 f1: with `cli: absent`, the item's table of an operation the model held is kept (applying r10, r13) and
    its withholding of one takes the table out (r11); only the table of an operation its model lines add is not
    written (r78)."""
    lines = ["service notes", "  operation pin(note)  outcomes: done"]
    own = adapter_tables.table(_contract(_root(tmp_path / "seed")), "notes.archive").replace(
        '"notes archive"', '"notes stow"')
    tabled = _absent(_root(tmp_path / "tabled"))
    backlog_adapter_ops.lay(tabled, _blocks(lines, tables=[own, PIN]), [])
    assert adapter_tables.table(_contract(tabled), "notes.archive") == own
    assert adapter_tables.table(_contract(tabled), "notes.pin") is None
    withheld = _absent(_root(tmp_path / "withheld"))
    backlog_adapter_ops.lay(withheld, _blocks(lines, withheld=["notes.archive"]), [])
    assert adapter_tables.table(_contract(withheld), "notes.archive") is None
    assert "notes.archive" in adapter_tables.unexposed(_contract(withheld))
