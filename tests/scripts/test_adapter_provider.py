"""adapter_provider (b550): a contract's term lines read in the glossary's entry form, a renamed word in every place
the contract names it, and the terms read into an adapter spec's lexicon; the scenarios of checking r106-r109 drive
the clash and the assumed description."""
import pathlib
import shutil

import adapter_provider
import shop_run
import spec_lexicon

FIXTURE = pathlib.Path(__file__).parent / "fixtures" / "domain-model"
INDEX = """---
id: bounded-context/example.org/fixture/domain-model/adapter/stock-inventory
title: stock over inventory
kind: adapter
realises: [notebook#r1]
providers: [bounded-context/example.org/fixture/inventory@1.2.0]
language: codified-2
imports: [request]
---

# stock over inventory

## Purpose

The adapter that realises the notes service's needs with inventory's operations.

## Composition
"""
CONTRACT = """context = "bounded-context/example.org/fixture/inventory"
version = "1.2.0"
status = "published"
terms = ["%s (noun): A set. Plural: %ss."]

[objects."%s"]
"""

OBJECTS = {"note": {"attributes": ["text (text)", "status: draft | active | retired"],
                    "relations": ["carries → tag (many)"]},
           "tag": {}}


def test_a_verb_s_slots_are_read_as_kinds():
    assert adapter_provider.bullet("add (verb, action): Forms: adds, added. Frame: <actor> adds <note>.", OBJECTS,
                                   {}) == "- **add** (verb, action): Forms: adds, added. Frame: agent adds note."
    assert adapter_provider.bullet("carry (verb, state): Forms: carries, carried. Frame: <from> carries <to>.",
                                   OBJECTS, {}).endswith("Frame: note carries tag.")


def test_an_attribute_takes_its_values_or_its_type_off_its_object():
    assert adapter_provider.bullet("status (attribute of note)", OBJECTS, {}) == (
        "- **status** (attribute of note): Values (adjective): `draft`, `active`, `retired`.")
    assert adapter_provider.bullet("text (attribute of note)", OBJECTS, {}).endswith("Type: text.")


def test_a_renamed_word_is_read_under_its_new_word_everywhere():
    renamed = {"note": "kept note"}
    assert adapter_provider.bullet("note (noun): A short text. Plural: notes.", OBJECTS, renamed) == (
        "- **kept note** (noun): A short text. Plural: kept notes.")
    assert adapter_provider.bullet("status (attribute of note)", OBJECTS, renamed).startswith(
        "- **status** (attribute of kept note)")
    assert adapter_provider.bullet("carry (verb, state): Frame: <from> carries <to>.", OBJECTS, renamed).endswith(
        "Frame: kept note carries tag.")


def test_a_term_with_no_text_is_an_entry():
    found = spec_lexicon.entry(adapter_provider.bullet("the notes service (proper noun)", OBJECTS, {}), "c")
    assert found is not None and found.term == "the notes service" and found.category == "actor"


def test_a_line_that_is_no_term_is_none():
    assert adapter_provider.bullet("no part of speech", OBJECTS, {}) is None


def test_two_senses_of_one_word_of_one_contract_are_both_kept(monkeypatch):
    contract = {"objects": {"batch": {"attributes": ["status: open | done"]}, "task": {"attributes": ["status: run"]}},
                "terms": ["status (attribute of batch)", "status (attribute of task)"]}
    monkeypatch.setattr(adapter_provider, "adapter", lambda root: True)
    monkeypatch.setattr(adapter_provider, "_others", lambda root: [])
    monkeypatch.setattr(adapter_provider, "contracts", lambda root: [("c.toml", "p", contract)])
    terms, clashes = adapter_provider._read("root")
    assert [(t.term, t.category) for t in terms] == [("status", "attribute"), ("status", "attribute")]
    assert clashes == []


def test_a_word_of_an_earlier_contract_clashes_with_a_later_one(monkeypatch):
    first = {"objects": {}, "terms": ["note (noun): A text."]}
    second = {"objects": {}, "terms": ["note (noun): A memo."]}
    monkeypatch.setattr(adapter_provider, "adapter", lambda root: True)
    monkeypatch.setattr(adapter_provider, "_others", lambda root: [])
    monkeypatch.setattr(adapter_provider, "contracts", lambda root: [("a", "p1", first), ("b", "p2", second)])
    terms, clashes = adapter_provider._read("root")
    assert len(terms) == 1 and clashes == [("note", "p2", "the contract of p1")]


def test_an_adapter_spec_is_checked_in_its_own_folder(tmp_path):
    """`spec check` run in the adapter spec's folder, from below it and through a symlink reads it as its whole path:
    one that conforms passes; a provider's clashing term (`artifact`, the request pack's) is named."""
    for part in ("spec", "features"):
        shutil.copytree(FIXTURE / part, tmp_path / "ctx" / part)
    folder = tmp_path / "ctx" / "adapters" / "stock-inventory"
    (folder / "spec").mkdir(parents=True)
    (folder / "spec" / "index.md").write_text(INDEX)
    kept = folder / "provider" / "example.org" / "fixture" / "inventory" / "1.2.0"
    kept.mkdir(parents=True)
    (tmp_path / "link").symlink_to(folder)

    def checks(word):
        (kept / "contract.toml").write_text(CONTRACT % (word, word, word))
        return [shop_run.run("spec", "check", cwd=folder),
                shop_run.run("spec", "--root", "..", "check", cwd=folder / "spec"),
                shop_run.run("spec", "--root", "link", "check", cwd=tmp_path),
                shop_run.run("spec", "--root", folder, "check")]

    for done in checks("crate"):
        assert done.gave("passed"), done.stdout + done.stderr
    for done in checks("artifact"):
        assert done.gave("failed") and "the term artifact of the provider" in done.stdout, done.stdout + done.stderr
        assert "adapters//" not in done.stdout


def test_a_held_contract_s_relation_out_of_its_form_is_a_file_problem_of_spec_check(tmp_path):
    """b981: a relation with no arrow, read for a frame's `<from>` and `<to>`, crashed `spec check`."""
    for part in ("spec", "features"):
        shutil.copytree(FIXTURE / part, tmp_path / "ctx" / part)
    folder = tmp_path / "ctx" / "adapters" / "stock-inventory"
    (folder / "spec").mkdir(parents=True)
    (folder / "spec" / "index.md").write_text(INDEX)
    kept = folder / "provider" / "example.org" / "fixture" / "inventory" / "1.2.0" / "contract.toml"
    kept.parent.mkdir(parents=True)
    term = '"carry (verb, state): Forms: carries, carried. Frame: <from> carries <to>."]'
    text = (CONTRACT % ("crate", "crate", "crate")).replace('"]', '", %s' % term, 1)
    kept.write_text(text + 'relations = ["carries"]\n')
    done = shop_run.run("spec", "check", cwd=folder)
    assert done.gave("failed"), done.stdout + done.stderr
    assert "%s: objects.crate: relations: 'carries' is not " % kept.relative_to(folder).as_posix() in done.stdout
