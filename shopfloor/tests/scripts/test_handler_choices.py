"""Handlers of a printed thing chosen among several (b283): a name a Then leaves to one of several candidates and no
later Then names fails at the scenario's end (vocab's `scenario_end`), analysis-tools' and feature-file-tools' alike;
a request Given that rewrites its template text finds the text there first; and feature-reading's counter-example
"a tag only in a docstring finds no feature file" fails with its Given flipped to "the feature file f1 has the tag t1"
(a feature file with a docstring and no scenario is written with one, so its tags and its docstring are read)."""
import os
import pathlib
import re
import subprocess
import sys
from types import SimpleNamespace

import plugin_found
import pytest
from plumbing import layout

LAID = layout.located(plugin_found.CONTEXT)
SCENARIOS = LAID.scenarios
sys.path.insert(0, str(SCENARIOS.parent))
sys.path.insert(0, str(SCENARIOS))
import vocab

COUNTER = "the feature file f1 does not have the tag t1"
FLIPPED = "the feature file f1 has the tag t1"


def module(file):
    """The handler module of tests/scenarios/<file>, loaded as the scenarios load it."""
    vocab.load_handlers(SCENARIOS)
    return next(m for m in list(sys.modules.values()) if getattr(m, "__file__", None)
                and pathlib.Path(m.__file__).resolve() == (SCENARIOS / file).resolve())


def step(context, repo=None, **fields):
    return SimpleNamespace(context=context, repo=repo, text="", **fields)


def test_a_name_left_to_several_commits_fails_at_the_scenario_end():
    thens = module("analysis_tools_handlers_thens.py")
    context = {"result": SimpleNamespace(stdout='"commit": "abc1"\n"commit": "def2"\n', stderr="", returncode=0)}
    thens.observe(step(context), "the commit c2", ["abc1", "def2"])
    assert "c2" not in context.get("named", {})
    problems = vocab.scenario_end(context)
    assert any("c2" in p and "abc1" in p and "def2" in p for p in problems), problems
    thens.bind(step(context), "c2", "def2")
    assert vocab.scenario_end(context) == []


def test_a_name_of_one_printed_commit_is_bound_and_leaves_nothing_waiting():
    thens = module("analysis_tools_handlers_thens.py")
    context = {}
    thens.observe(step(context), "the commit c2", ["abc1", "abc1"])
    assert context["named"]["c2"] == "abc1" and vocab.scenario_end(context) == []


def test_a_scenario_title_printed_among_several_keeps_every_candidate():
    handlers = module("feature_file_tools_handlers.py")
    world = {"kinds": {"s1": "scenario", "s2": "scenario", "s3": "scenario title"}, "facts": [], "values": {}}
    context = {"ff": world, "result": SimpleNamespace(stdout="s1\ns2\n", stderr="", returncode=0)}
    handlers.prints(step(context, nps=["the scenario title s3"]))
    assert "s3" not in world["values"] and world["one_of"]["s3"] == ["s1", "s2"]
    problems = vocab.scenario_end(context)
    assert any("s3" in p and "s1" in p and "s2" in p for p in problems), problems


def test_a_scenario_title_printed_alone_is_bound():
    handlers = module("feature_file_tools_handlers.py")
    world = {"kinds": {"s1": "scenario", "s2": "scenario", "s3": "scenario title"}, "facts": [], "values": {}}
    context = {"ff": world, "result": SimpleNamespace(stdout="s2\n", stderr="", returncode=0)}
    handlers.prints(step(context, nps=["the scenario title s3"]))
    assert world["values"]["s3"] == "s2" and vocab.scenario_end(context) == []


def test_a_request_given_refuses_a_template_without_the_text_it_rewrites(tmp_path):
    givens = module("requests_handlers_givens.py")
    path = tmp_path / "q1.md"
    path.write_text("---\nid: q1\n---\n\n1. another line\n")
    with pytest.raises(AssertionError, match="1. line 1"):
        givens.rewrite(path, "\n1. line 1\n", "\n1. elsewhere\n")
    path.write_text("---\nid: q1\n---\n\n1. line 1\n")
    givens.rewrite(path, "\n1. line 1\n", "\n1. elsewhere\n")
    assert "1. elsewhere" in path.read_text() and "line 1" not in path.read_text()


def run_g3(tmp_path, given):
    """feature-reading's g3, its Given `COUNTER` replaced by `given`, run through the scenarios' conftest; its
    `--confcutdir` the test's own folder, or pytest collects every folder above it, all of /tmp among them (i1735)."""
    text = (LAID.features / "feature-reading.feature").read_text()
    # the scenario of r3, its tag line with or without its group's tag (i1776)
    block = re.search(r"(?ms)^  [^\n]*@r3\b[^\n]*\n.*?(?=^  @|\Z)", text).group(0)
    assert COUNTER in block, block
    head = text[:text.index("\n  @")]
    feature = tmp_path / "g3.feature"
    feature.write_text(head + "\n" + block.replace(COUNTER, given))
    module = tmp_path / "test_g3.py"
    module.write_text("import sys\nfrom pathlib import Path\nfrom pytest_bdd import scenarios\n\n"
                      "sys.modules['shop_feature_file_tools_world'].bind(globals(), Path(%r))\nscenarios(%r)\n"
                      % (str(LAID.folder), str(feature)))
    env = dict(os.environ, PYTHONPATH="%s:%s" % (SCENARIOS.parent, plugin_found.SCRIPTS))
    return subprocess.run([sys.executable, "-m", "pytest", "-q", "-p", "no:cacheprovider", "-c",
                           str(LAID.folder / "pytest.ini"), "--rootdir", str(LAID.folder),
                           "--confcutdir", str(tmp_path), "-n", "0", "-p", "scenarios.conftest", str(module)],
                          cwd=LAID.folder, env=env, capture_output=True, text=True, timeout=600)


def test_the_docstring_tag_counter_example_passes_as_written(tmp_path):
    done = run_g3(tmp_path, COUNTER)
    assert done.returncode == 0, done.stdout + done.stderr


def test_the_docstring_tag_counter_example_fails_with_its_given_flipped(tmp_path):
    done = run_g3(tmp_path, FLIPPED)
    assert done.returncode == 1 and "1 failed" in done.stdout, done.stdout + done.stderr
