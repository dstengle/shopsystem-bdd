"""adapter_uses (b637): an adapter spec's `uses:` read, the provider operations a held contract declares, and the
port operations it realises; the scenarios of checking r135, r136 drive the failing checks and product r175 the trace,
these the cases that pass."""
import pathlib
import shutil

import adapter_uses
import shop_run

FIXTURE = pathlib.Path(__file__).parent / "fixtures" / "domain-model"
PROVIDER = "bounded-context/example.org/fixture/inventory"
INDEX = """---
id: bounded-context/example.org/fixture/domain-model/adapter/stock-inventory
kind: adapter
realises: [stock-port#r1]
providers: [%s@1.2.0]
uses:
%s---

# stock over inventory
"""
CONTRACT = """context = "%s"
version = "1.2.0"

[operations."inventory.hold"]
requirements = ["holding#r1: When a client holds an item, the inventory service shall complete the request."]

[operations."inventory.release"]
""" % PROVIDER


def spec(tmp_path, monkeypatch, *uses):
    root = tmp_path / "adapters" / "stock-inventory"
    (root / "spec").mkdir(parents=True)
    (root / "spec" / "index.md").write_text(INDEX % (PROVIDER, "".join("  - %s\n" % u for u in uses)))
    kept = root / "provider" / "example.org" / "fixture" / "inventory" / "1.2.0"
    kept.mkdir(parents=True)
    (kept / "contract.toml").write_text(CONTRACT)
    monkeypatch.setattr(adapter_uses, "realised", lambda *_, **__: {"stock.reserve": ["stock-port#r1"]})
    return root


def test_a_port_operation_that_uses_a_held_provider_operation_passes(tmp_path, monkeypatch):
    root = spec(tmp_path, monkeypatch, "stock.reserve → inventory.hold")
    assert adapter_uses.problems(root) == []


def test_a_port_operation_may_use_several_provider_operations_named_by_their_provider(tmp_path, monkeypatch):
    root = spec(tmp_path, monkeypatch, "stock.reserve → inventory.hold of %s" % PROVIDER,
                "stock.reserve -> inventory.release")
    assert adapter_uses.entries(root) == ([("stock.reserve", "inventory.hold", PROVIDER),
                                           ("stock.reserve", "inventory.release", None)], [])
    assert adapter_uses.problems(root) == []


def test_an_operation_of_another_provider_is_not_declared(tmp_path, monkeypatch):
    root = spec(tmp_path, monkeypatch, "stock.reserve → inventory.hold of bounded-context/example.org/fixture/ledger")
    assert ["inventory.hold" in p for p in adapter_uses.problems(root)] == [True]


def test_a_port_service_named_with_spaces_or_hyphens_reads(tmp_path, monkeypatch):
    root = spec(tmp_path, monkeypatch, "stock room.reserve → inventory.hold", "stock-room.reserve → inventory.hold")
    assert adapter_uses.entries(root) == ([("stock room.reserve", "inventory.hold", None),
                                           ("stock-room.reserve", "inventory.hold", None)], [])


def test_an_entry_that_does_not_read_is_a_problem(tmp_path, monkeypatch):
    root = spec(tmp_path, monkeypatch, "stock.reserve → inventory.hold", "reserve with hold")
    assert [p for p in adapter_uses.problems(root) if "reserve with hold" in p]


def test_the_requirements_a_used_operation_s_contract_lists_are_followed(tmp_path, monkeypatch):
    root = spec(tmp_path, monkeypatch, "stock.reserve → inventory.hold", "stock.cancel → inventory.release")
    assert [g[0].split(":")[0] for g in adapter_uses.governed(root, "stock.reserve")] == ["holding#r1"]
    assert adapter_uses.governed(root, "stock.cancel") == []


def test_only_the_operations_a_realised_port_line_governs_are_realised(tmp_path, monkeypatch):
    root = tmp_path / "adapters" / "stock-inventory"
    (root / "spec").mkdir(parents=True)
    text = INDEX % (PROVIDER, "")
    (root / "spec" / "index.md").write_text(text.replace("[stock-port#r1]", "[stock-port#r1, notebook#r1]"))
    monkeypatch.setattr(adapter_uses, "_ported", lambda _: {"stock-port"})
    governing = {"stock.reserve": [("stock-port#r1", "...")], "notes.add": [("notebook#r1", "...")],
                 "stock.cancel": [("stock-port#r2", "...")]}
    assert adapter_uses.realised(root, governing) == {"stock.reserve": ["stock-port#r1"]}


def test_a_trace_follows_an_adapter_spec_in_it_into_its_provider_s_requirements(tmp_path, monkeypatch):
    import adapter_annotate
    import product_trace
    root = spec(tmp_path, monkeypatch, "stock.reserve → inventory.hold")
    monkeypatch.setattr(adapter_annotate, "governing", lambda _: {})
    found = product_trace.provided(tmp_path, [("a1", ["stock-port#r1"], root)], {"stock-port#r1"})
    assert [(rid, why) for rid, _, why in found] == [
        ("holding#r1", "governs the operation inventory.hold of %s@1.2.0, which a1 uses for stock.reserve" % PROVIDER)]
    assert product_trace.provided(tmp_path, [("a1", ["stock-port#r1"], root)], {"notebook#r1"}) == []


MODEL = """---
id: module/example.org/fixture/stock
kind: port
imports: [notes]
---

# Stock

## Purpose

The stock the notes service reaches through a driven port.

```model
object reservation kind of request
  relations: for → note (one)

service stock
  operation reserve(note, quantity)  outcomes: done → the reservation
```
"""
VOCABULARY = """---
id: vocabulary/example.org/fixture/stock
kind: vocabulary
module: stock
---

# The words of stock

## Terms

- **reservation** (noun) → object reservation. Stock set aside for a note.
- **reserve** (verb, action) → operation stock.reserve. Forms: reserves, reserved. Frame: <actor> reserves <note>.
- **the stock service** (proper noun) → service stock.
"""
PORT = """---
id: capability/example.org/fixture/domain-model/stock-port
kind: capability
title: Stock port
narrator: the notes service
group: service
module: stock
specifies: service stock
language: codified-2
retired: []
unbuilt: []
---

# Stock port

## Purpose
What the notes service needs of the stock it reaches.

## Behaviour

### [g1] A note reserved is reserved
- [r1] When the notes service reserves a note, the stock service shall complete the request.
"""


def nested(tmp_path):
    """A bounded context with the driven port `stock`, and the folder its adapter spec is kept in."""
    for part in ("spec", "features"):
        shutil.copytree(FIXTURE / part, tmp_path / "ctx" / part)
    spec = tmp_path / "ctx" / "spec"
    (spec / "modules" / "stock.md").write_text(MODEL)
    (spec / "vocabulary" / "stock.md").write_text(VOCABULARY)
    (spec / "capabilities" / "stock-port.md").write_text(PORT)
    notes, index = spec / "modules" / "notes.md", spec / "index.md"
    notes.write_text(notes.read_text().replace("imports: []\n", "imports: [stock]\n"))
    row = "| notes | core | notebook |\n"
    index.write_text(index.read_text().replace(row, row + "| stock | port | stock-port |\n"))
    folder = tmp_path / "ctx" / "adapters" / "stock-inventory"
    kept = folder / "provider" / "example.org" / "fixture" / "inventory" / "1.2.0"
    kept.mkdir(parents=True)
    (kept / "contract.toml").write_text(CONTRACT)
    (folder / "spec").mkdir()
    (tmp_path / "link").symlink_to(folder)
    return folder


def test_an_adapter_spec_is_checked_in_its_own_folder(tmp_path, monkeypatch):
    """`spec check` run in the adapter spec's folder, from below it and through a symlink reads it as its whole path:
    one whose port operation uses an operation passes; one that uses none, or realises no line, is named."""
    folder = nested(tmp_path)
    index = folder / "spec" / "index.md"
    text = INDEX.replace("# stock over inventory", "# stock over inventory\n\n## Purpose\n\nOver inventory.\n\n"
                         "## Composition").replace("kind: adapter", "kind: adapter\ntitle: stock over inventory\n"
                                                   "language: codified-2\nimports: [request]")

    def checks(written):
        index.write_text(written)
        return [shop_run.run("spec", "check", cwd=folder),
                shop_run.run("spec", "--root", "..", "check", cwd=folder / "spec"),
                shop_run.run("spec", "--root", "link", "check", cwd=tmp_path),
                shop_run.run("spec", "--root", folder, "check")]

    for done in checks(text % (PROVIDER, "  - stock.reserve → inventory.hold\n")):
        assert done.gave("passed"), done.stdout + done.stderr
    for done in checks(text.replace("[stock-port#r1]", "[stock-port#r1, stock-port#r9]") % (PROVIDER, "")):
        assert done.gave("failed"), done.stdout + done.stderr
        assert "the port operation stock.reserve, which stock-port#r1 governs, uses no operation" in done.stdout
        assert "realises the requirement id stock-port#r9, which no requirement has" in done.stdout
    monkeypatch.chdir(folder)
    assert adapter_uses.realised(".") == {"stock.reserve": ["stock-port#r1"]}
    assert adapter_uses.realised(tmp_path / "link") == {"stock.reserve": ["stock-port#r1"]}
