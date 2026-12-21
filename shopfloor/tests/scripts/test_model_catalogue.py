"""The catalogues' entries in `spec check` (model_catalogue, b370): an entry that mentions no item passes while its
`Since:` names a release that is a section of CHANGELOG.md (checking r58), and fails when the version it names is no
section; v_c3's facts and model.lp's rule solved over them. An entry may mention an item in a batch (checking r254), as
the base checkout has it when the check runs in a task's worktree (i1816)."""
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "tests"))
import toolchain

CHANGELOG = "# Changelog\n\n## 0.31.0: the workflow simplified\n\nThings.\n\n## 0.30.0\n\nOlder things.\n"


class Reading:
    """The part of Model that model_catalogue's mixin needs: a root, a context path, the facts and the lines."""

    def __init__(self, root):
        import model_catalogue
        self.root, self.path, self.facts, self.req_text = Path(root), "ex.com/prod/ctx", [], {}
        self.mixin = model_catalogue.CatalogueReading

    def fact(self, name, *args):
        self.facts.append((name, args))

    def node(self, ident, kind):
        self.fact("node", ident, kind)

    def asp(self):
        return "\n".join('%s(%s).' % (n, ", ".join('"%s"' % a for a in args)) for n, args in self.facts)


def violations(tmp_path, since):
    toolchain.require()
    from model_check import solve
    (tmp_path / "grammar").mkdir()
    (tmp_path / "grammar" / "rules.md").write_text(
        "# Rule catalogue\n\n## v15a\n\na requirement has no id\n\n- Purpose: every line is cited by its id.\n"
        "- Since: %s\n" % since)
    (tmp_path / "CHANGELOG.md").write_text(CHANGELOG)
    reading = Reading(tmp_path)
    reading.mixin.read_catalogues(reading)
    return {name for name, _ in solve(reading)[0]}


def test_an_entry_whose_since_names_a_release_of_the_changelog_mentions_a_release(tmp_path):
    assert "v_c3" not in violations(tmp_path, "0.31.0")


def test_an_entry_whose_since_names_a_version_no_section_has_mentions_nothing(tmp_path):
    assert "v_c3" in violations(tmp_path, "9.9.9")


def test_an_entry_that_mentions_an_item_passes(tmp_path):
    assert "v_c3" not in violations(tmp_path, "b1")


def test_an_entry_that_mentions_an_i_form_item_not_delivered_fails(tmp_path):
    from plumbing import layout
    backlog = layout.located(tmp_path).backlog
    backlog.mkdir(parents=True)
    (backlog / "i7.md").write_text("---\nid: item/ex.com/prod/ctx/i7\nstatus: ready\n---\n\n# An item\n")
    (backlog / "notes.md").write_text("---\nid: item/ex.com/prod/ctx/notes\nstatus: ready\n---\n")
    assert "v_c4" in violations(tmp_path, "i7")


def in_worktree(tmp_path, status):
    """The rules violated in a linked worktree whose own copy of i7 is `ready`, the base checkout's `status` since: what
    `work batch start` leaves, which writes `in-batch` in the base checkout only."""
    from plumbing import layout
    base, tree = tmp_path / "base", tmp_path / "tree"
    item = layout.located(base).backlog / "i7.md"
    item.parent.mkdir(parents=True)
    said = "---\nid: item/ex.com/prod/ctx/i7\nstatus: %s\n---\n\n# An item\n"
    item.write_text(said % "ready")
    for args in (("init", "-q"), ("add", "-A"),
                 ("-c", "user.name=t", "-c", "user.email=t@ex.com", "commit", "-q", "-m", "An item"),
                 ("worktree", "add", "-q", "-b", "task", str(tree))):
        subprocess.run(["git", "-C", str(base), *args], check=True)
    item.write_text(said % status)
    return violations(tree, "i7")


def test_an_item_the_base_checkout_has_in_a_batch_is_in_a_batch_in_a_tasks_worktree(tmp_path):
    assert "v_c4" not in in_worktree(tmp_path, "in-batch")


def test_an_item_the_base_checkout_has_in_no_batch_fails_in_a_worktree(tmp_path):
    assert "v_c4" in in_worktree(tmp_path, "needs-input")
