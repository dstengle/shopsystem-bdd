"""What a command over a whole context reads once (b956): a tree translated to its logical form once for a
vocabulary, the words of the vocabulary built and sorted once, a line parsed once by `spec check`; counted, not
timed."""
import collections
import hashlib
import importlib.machinery
import importlib.util
import json
import pathlib
import shutil
import sys

import pytest
import spec_grammar4
import spec_lf
import spec_lf_clause
import spec_meaning
import spec_parse_cache
import spec_read
import spec_rgl_vocab
import spec_value_kinds
import toolchain
from plumbing import plugin_home

REPO = pathlib.Path(__file__).resolve().parents[2]
SCRIPTS = plugin_home.SCRIPTS
FIXTURE = pathlib.Path(__file__).resolve().parent / "fixtures" / "generate" / "repo"
MODELLED = plugin_home.DOCS / "examples" / "notes-cli"     # a context with a domain model, whose facts read each line too


@pytest.fixture
def repo(tmp_path):
    toolchain.require()
    shutil.copytree(FIXTURE, tmp_path / "repo")
    (tmp_path / "repo" / "spec" / "capabilities" / "legacy.md").unlink()
    return tmp_path / "repo"


def command(name):
    loader = importlib.machinery.SourceFileLoader("once_" + name, str(SCRIPTS / name))
    module = importlib.util.module_from_spec(importlib.util.spec_from_loader(loader.name, loader))
    loader.exec_module(module)
    return module.main


def counted(monkeypatch, module, name, said):
    """How often each `said(args)` the function `name` of `module` is called with."""
    calls, function = collections.Counter(), getattr(module, name)

    def call(*args):
        calls[said(args)] += 1
        return function(*args)
    monkeypatch.setattr(module, name, call)
    return calls


def tree(root):
    """(the vocabulary, the tree of the first line of the work-queue capability)."""
    path = root / "spec" / "capabilities" / "work-queue.md"
    vocab = spec_grammar4.sources(root)[0]
    line = spec_read.capability(path).groups[0].requirements[0].text
    return vocab, spec_grammar4.parse(root, line).tree


def test_generate_translates_each_tree_at_most_once(repo, monkeypatch):
    calls = counted(monkeypatch, spec_lf_clause, "rule", lambda args: spec_meaning.write(args[1]))
    monkeypatch.chdir(repo)
    monkeypatch.setattr(sys, "argv", ["features", "generate"])
    assert command("features")() == 0
    assert calls and set(calls.values()) == {1}, calls


def test_spec_check_parses_each_line_once(tmp_path, monkeypatch):
    toolchain.require()
    shutil.copytree(MODELLED, tmp_path / "notes")
    calls = counted(monkeypatch, spec_grammar4, "_parse", lambda args: args[1])
    assert command("spec")(["--root", str(tmp_path / "notes"), "check", "--json"]) == 0
    assert calls and set(calls.values()) == {1}, calls


def test_the_forms_kept_go_with_their_vocabulary(repo):
    vocab, text = tree(repo)
    first, state = spec_lf.translate(vocab, text)
    assert spec_lf.translate(vocab, text) == (first, state)
    other = spec_rgl_vocab.read(repo)
    again, own = spec_lf.translate(other, text)
    assert own is not state and own.vocab is other and again == first
    assert set(spec_lf._names) == {id(other)}


def test_a_refused_translation_is_refused_again(repo):
    vocab, _ = tree(repo)
    for _ in range(2):
        with pytest.raises(ValueError):
            spec_lf.form(vocab, "NoSuchFun x")


def test_the_words_of_a_vocabulary_are_built_once(repo):
    vocab = spec_grammar4.sources(repo)[0]
    assert spec_grammar4._words_of(vocab) is spec_grammar4._words_of(vocab)
    assert spec_grammar4._words_of(vocab) == {w.replace(" ", spec_grammar4.spec_rgl.TOKEN) for w in vocab.words}


def test_the_words_are_sorted_once_and_the_key_stays_the_same(monkeypatch):
    sorts = []
    monkeypatch.setattr(spec_parse_cache, "sorted", lambda x: sorts.append(1) or sorted(x), raising=False)
    words = frozenset({"café", 'a "quoted" word', "b956"})
    for text in ("a b", "café `x y`", 'a "b"'):
        blob = json.dumps([spec_parse_cache.VERSION, "sha", "Req", text, sorted(words), 50], ensure_ascii=False)
        assert spec_parse_cache.key("sha", "Req", text, words, 50) == hashlib.sha256(blob.encode()).hexdigest()
    assert len(sorts) == 1


def test_a_tree_of_no_short_form_reads_no_vocabulary():
    assert spec_value_kinds.refusal(None, "Simple (K_One x)") is None
