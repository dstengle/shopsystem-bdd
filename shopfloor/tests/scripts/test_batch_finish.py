"""The checks `work batch done` runs itself (i1464): every check run and one refusal holding each that failed
(batch_finish, shop_refused's `RefusedAll`), the audit of the item's own scenarios alone, none in a context that keeps
no step vocabulary (batch_audit), the findings of each analysis tool read and compared by file and text (batch_lint),
and the one repair several reasons of one refusal lead to (batch_route)."""
import shutil
import tempfile

import batch_audit
import batch_finish
import batch_lint
import batch_refusals
import batch_route
import pytest
from batch_git import git
from plumbing import domain_envelope, layout, plugin_home
from plumbing.shop_files import Refused

VOCABULARY = ("def load_handlers(tests_dir):\n    pass\n\n\ndef duplicates():\n    return []\n\n\n"
              "def lookup(template, term):\n    return not template.startswith('ThenRefuses')\n")


def refusing(reason, *names):
    def check():
        raise Refused("work batch done: t1: %s: said\nits output" % reason, reason=reason, names=names)
    return check


def test_every_check_is_run_and_each_that_failed_is_an_error_of_the_one_refusal():
    ran = []
    with pytest.raises(Refused) as why:
        batch_finish.held([refusing("one", "file:a"), lambda: ran.append("two")],
                          beside=[refusing("three", "file:b"), lambda: ran.append("four")])
    assert sorted(ran) == ["four", "two"]
    assert domain_envelope.refused(why.value).errors == [
        {"reason": "one", "names": ["file:a"]}, {"reason": "three", "names": ["file:b"]}]
    assert "one: said\nits output" in str(why.value) and "three: said\nits output" in str(why.value)
    assert batch_refusals.reason(why.value) == "work batch done: t1: one: said; work batch done: t1: three: said"


def test_one_failed_check_is_refused_as_it_is_and_none_is_no_refusal():
    with pytest.raises(Refused) as why:
        batch_finish.held([refusing("one")], beside=[lambda: None])
    assert why.value.reason == "one" and batch_finish.held([lambda: None]) is None


def test_the_tests_run_only_once_no_cheap_check_refused_and_the_checks_along_them_run_either_way():
    ran = []
    with pytest.raises(Refused) as why:
        batch_finish.held([lambda: None], beside=[refusing("lint")], then=[lambda: ran.append("tests")],
                          along=[refusing("audit")])
    assert ran == [] and [e["reason"] for e in domain_envelope.refused(why.value).errors] == ["lint", "audit"]
    with pytest.raises(Refused) as why:
        batch_finish.held([lambda: None], beside=[lambda: None], then=[refusing("tests")], along=[lambda: None])
    assert why.value.reason == "tests"


def test_a_context_with_no_step_vocabulary_of_its_own_is_not_audited(tmp_path, monkeypatch):
    """One bound with plain pytest-bdd, as the tutorial's notes: no audit is run, though the plugin's own context
    keeps a step vocabulary an audit would fall back to (i1502)."""
    lay = layout.located(tmp_path)
    lay.feature("notes").parent.mkdir(parents=True)
    lay.feature("notes").write_text("# generated from x\nFeature: Notes\n\n  @g1 @r1\n  Scenario: S\n    Given a note n1\n")
    monkeypatch.setattr(batch_audit.subprocess, "run", lambda *_a, **_k: pytest.fail("the audit was run"))
    assert batch_audit.unhandled(tmp_path, tmp_path, ["notes#r1"]) == []
    batch_audit.refuse(tmp_path, tmp_path, ["notes#r1"], "batch-1-i1", "work batch done: t1")


def test_the_audit_names_the_step_with_no_handler_of_the_item_s_scenarios_alone(tmp_path):
    here, there = layout.located(plugin_home.PLACE), layout.located(tmp_path)
    shutil.copytree(here.spec, there.spec)
    there.feature("batches").parent.mkdir(parents=True)
    shutil.copy2(here.feature("batches"), there.feature("batches"))
    there.scenarios.mkdir(parents=True)
    (there.scenarios / "vocab.py").write_text(VOCABULARY)
    found = batch_audit.unhandled(tmp_path, tmp_path, ["batches#r443"])
    assert [(path, step) for path, _, step, _ in found] == [
        (there.relative(there.feature("batches")), "the batches service refuses this request")], found
    line = there.feature("batches").read_text().splitlines()[found[0][1] - 1]
    assert line.strip() == "Then the batches service refuses this request" and "no handler for" in found[0][3]


LINT = """== layout ==
src/a.py:9: layout path spec
== size ==
src/a.py 301
== ruff ==
src/a.py:3:8: F401 [*] `os` imported but unused
Found 1 error.
== vulture ==
src/a.py:3: unused import 'os' (90% confidence)
== import-linter ==
Broken contracts
plumbing is not allowed to import tools:

-   plumbing.a -> tools.b (l.4)
"""


def test_the_findings_of_each_analysis_tool_are_read_and_no_layout_or_size_finding():
    files = {"src/a.py": "src/a.py", "src/plumbing/a.py": "src/plumbing/a.py"}
    assert batch_lint.findings(LINT, files) == [
        ("src/a.py", 3, "F401 [*] `os` imported but unused"),
        ("src/a.py", 3, "unused import 'os' (90% confidence)"),
        ("src/plumbing/a.py", 4, "plumbing.a -> tools.b")]
    assert batch_lint.findings(LINT, {"src/other.py": None}) == []


def test_a_finding_a_moved_file_held_under_its_old_name_is_not_added(monkeypatch):
    monkeypatch.setattr(batch_lint, "changed", lambda *_: {"src/new.py": "src/old.py"})
    monkeypatch.setattr(batch_lint, "linted", lambda *_: "== ruff ==\nsrc/new.py:9:1: F811 `f` redefined from line 4\n"
                                                         "src/new.py:2:8: F401 `re` imported but unused\n")
    monkeypatch.setattr(batch_lint, "_at_base", lambda _root, _batch, names: [
        (name, 5, "F811 `f` redefined from line 2") for name in names])
    batch = type("Batch", (), {"forked_from": "0"})
    assert batch_lint.adding(".", batch, ".") == [("src/new.py", 2, "F401 `re` imported but unused")]


def test_a_finding_the_base_held_is_not_added_where_the_temporary_folder_is_a_link(tmp_path, monkeypatch):
    """macOS reaches its temporary folder through a symbolic link (i1563): the base's files are linted all the same."""
    repo, real, link = tmp_path / "repo", tmp_path / "real", tmp_path / "link"
    repo.mkdir()
    real.mkdir()
    link.symlink_to(real, target_is_directory=True)
    monkeypatch.setattr(tempfile, "tempdir", str(link))
    git(repo, "init", "-q")
    git(repo, "config", "user.name", "t")
    git(repo, "config", "user.email", "t@example.com")
    shas = []
    for text in ("import os\n", "import os\nimport re\n"):
        (repo / "a.py").write_text(text)
        git(repo, "add", "a.py")
        git(repo, "commit", "-q", "-m", "a")
        shas.append(git(repo, "rev-parse", "HEAD").stdout.strip())
    batch = type("Batch", (), {"forked_from": shas[0]})
    found = batch_lint.adding(repo, batch, repo)
    assert found and all(line == 2 and "re" in text and "os" not in text for _, line, text in found), found


def test_the_repairs_several_reasons_lead_to_are_one_holding_the_things_of_each():
    def made(line, **things):
        return dict({"operation": "implementers.repair", "task": "t1", "file": [], "kept change": None}, lines=[line],
                    **things)
    first = dict(made("batches#r348"), **{"kept change": "abc1234"})
    second = dict(made("batches#r441"), file=["src/a.py"])
    other = {"operation": "batches.submit", "batch": "batch-1", "lines": ["batches#r400"]}
    assert batch_route.merged([first, other, second]) == [
        dict(first, file=["src/a.py"], lines=["batches#r348", "batches#r441"]), other]
