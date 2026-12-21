"""What may follow where grammar 4 stopped (spec_follow4, i1780): the candidates checked side by side give the terms one
process gives, in the same order, and leave the parse cache whole; a reader that shows no such terms never looks for
them."""
import json
import os
import shutil
import sys
from types import SimpleNamespace

import pytest
import readiness_bar
import request_lines
import spec_follow4
import spec_gf
import spec_grammar4
import spec_language
import toolchain
from plumbing import layout, plugin_home

FIXTURE = layout.located(plugin_home.PLACE).script_tests / "fixtures" / "codified-2"
MANY = "When a session frobs a file, `work` shall print the file."             # stops after "a session"
ONLY_TO = "When the person runs `work start`, `work` shall give a file."      # only "to" may follow


@pytest.fixture
def fresh(monkeypatch, tmp_path):
    """fresh(): the fixture's context with a parse cache of its own that holds nothing, its grammar compiled."""
    toolchain.require()
    name = spec_grammar4._named(FIXTURE)[2]
    compiled = spec_gf.cache() / name

    def make(label):
        monkeypatch.setenv("XDG_CACHE_HOME", str(tmp_path / label))
        shutil.copytree(compiled, spec_gf.cache() / name)
        return tmp_path / label
    return make


@pytest.fixture
def no_terms(monkeypatch):
    toolchain.require()

    def found(*args):
        raise AssertionError("the terms that may follow were looked for")
    monkeypatch.setattr(spec_follow4, "terms", found)


def counted(monkeypatch):
    """The candidates this process parses itself, as they are parsed."""
    seen, real = [], spec_grammar4._gf_trees
    monkeypatch.setattr(spec_grammar4, "_gf_trees", lambda *a: seen.append(a[2]) or real(*a))
    return seen


@pytest.mark.parametrize("line", [MANY, ONLY_TO])
def test_the_terms_checked_side_by_side_are_those_of_one_process_in_the_same_order(fresh, monkeypatch, line):
    fresh("one")
    monkeypatch.setattr(spec_follow4, "workers", lambda jobs, cpus=None: 1)
    alone = spec_grammar4.hint(FIXTURE, line)
    fresh("many")
    monkeypatch.setattr(spec_follow4, "workers", lambda jobs, cpus=None: 3)
    parsed = counted(monkeypatch)
    assert spec_grammar4.hint(FIXTURE, line) == alone
    assert alone["follow"]
    assert len(parsed) == 1             # the line itself: every candidate was a worker's


def test_the_parse_cache_is_whole_after_the_workers_wrote_it(fresh, monkeypatch):
    kept = fresh("many")
    monkeypatch.setattr(spec_follow4, "workers", lambda jobs, cpus=None: 4 if jobs else 1)
    first = spec_grammar4.hint(FIXTURE, MANY)
    files = [p for p in (kept / "shopsystem-bdd").glob("parse*/**/*") if p.is_file()]
    assert files and not [p for p in files if p.name.startswith(".tmp-")]
    for path in files:
        json.loads(path.read_text())
    parsed = counted(monkeypatch)
    monkeypatch.setattr(spec_follow4, "_pool", lambda *a: pytest.fail("a kept candidate was checked again"))
    assert spec_grammar4.hint(FIXTURE, MANY) == first and parsed == []


def test_workers_that_fail_leave_the_candidates_to_this_process(fresh, monkeypatch):
    fresh("many")
    first = spec_grammar4.hint(FIXTURE, MANY)
    fresh("failed")
    monkeypatch.setattr(spec_follow4, "workers", lambda jobs, cpus=None: 2)
    monkeypatch.setattr(sys, "executable", shutil.which("false"))
    assert spec_grammar4.hint(FIXTURE, MANY) == first


def test_the_workers_are_bounded_by_the_cores_and_by_the_candidates():
    assert [spec_follow4.workers(480, cpus) for cpus in (1, 4, 32)] == [1, 4, 32]
    assert [spec_follow4.workers(jobs, 32) for jobs in (0, 1, 15, 16, 40, 157)] == [1, 1, 1, 4, 10, 32]
    assert spec_follow4.workers(10 ** 6) <= os.cpu_count()


@pytest.mark.usefixtures("no_terms")
def test_a_hint_without_the_terms_has_the_same_prefix_and_nearest_words():
    hint = spec_language.hint(FIXTURE, "When a session writs a file, `work` shall print the file.", follow=False)
    assert hint["prefix"] == "When a session" and "writes" in hint["near"]
    assert hint["follow"] is None


@pytest.mark.usefixtures("no_terms")
def test_the_readiness_bar_never_looks_for_the_terms_that_may_follow():
    class Blocks(list):
        universal = (("U1", MANY),)
    group = SimpleNamespace(requirements=[("r1", MANY)])
    reasons = readiness_bar._parses(FIXTURE, Blocks([SimpleNamespace(capability="thing", groups=[group])]))
    assert list(reasons) == ["thing#r1", "universal#U1"]
    assert "; parsed up to: When a session; nearest words: " in reasons["thing#r1"]


@pytest.mark.usefixtures("no_terms")
def test_the_check_of_a_request_s_lines_never_looks_for_the_terms_that_may_follow():
    with pytest.raises(request_lines.Refused, match="parsed up to: When a session\n  nearest words: "):
        request_lines.check(FIXTURE, [MANY])
