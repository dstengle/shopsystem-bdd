"""Invariants in `spec logic` (b542; spec_lf_invariant, spec_solve_invariant, grammar/check.lp): the ways an always or
never line is broken, a clash only a broken state gives ruled out, one a requirement says by itself kept, two
invariants that cannot both hold, a construct with no reading named unread, and nothing written with no invariant."""
import sys

import plugin_found
import pytest
import spec_context
import spec_solve
import spec_solve_invariant
from plumbing import layout

SCENARIOS = layout.located(plugin_found.CONTEXT).scenarios
sys.path.insert(0, str(SCENARIOS.parent))
sys.path.insert(0, str(SCENARIOS))
import codified2_world
import toolchain

END = "when the session ends the stage, `work` shall %sprint the stage."
FOLLOWS = "While a session follows a stage, "


@pytest.fixture(autouse=True)
def tools():
    toolchain.require()


def world(root, *lines, universal=()):
    codified2_world.context(root, "ex.com/prod/ctx", list(lines), universal=universal)
    return root


def found(root, *lines, universal=()):
    return [(f.code, f.ids) for f in spec_solve.run(world(root, *lines, universal=universal), entail=False)]


def broken(root, line):
    """The ways the line is broken, each literal as its name and terms, a thing by its name."""
    ctx = spec_context.load(world(root, line))
    assert not ctx.refused, ctx.refused
    return [[tuple(getattr(x, "name", x) for x in lit) for lit in way]
            for way in ctx.invariants["thing#r1"].broken]


def test_the_ways_a_line_is_broken(tmp_path):
    cases = {"A session never follows a stage.": [[("rel", "e_follow", "x1", "x2", "pos")]],
             "A session always follows a stage.": [[("norel", "e_follow", "o", "x1", "k_stage")]],
             "While a stage is `done`, a session always follows the stage.": [
                 [("val", "x1", "t_stage_status", "v_done", "pos"), ("rel", "e_follow", "x2", "x1", "neg")]],
             FOLLOWS + "another session never follows the stage.": [
                 [("rel", "e_follow", "x1", "x2", "pos"), ("apart", "x3", "x1"),
                  ("rel", "e_follow", "x3", "x2", "pos")]]}
    for n, (line, ways) in enumerate(cases.items()):
        got = broken(tmp_path / str(n), line)
        shape = [[(lit[0],) + tuple(x for x in lit[1:] if x[:1] == "x" or x in ("pos", "neg", "s", "o")) for lit in way]
                 for way in got]
        assert shape == [[(lit[0],) + tuple(x for x in lit[1:] if x[:1] == "x" or x in ("pos", "neg", "s", "o"))
                          for lit in way] for way in ways], (line, got)


def test_a_premise_of_any_kind_of_clause_puts_out_a_state_only_both_lines_give(tmp_path):
    bare = "While a session has no worktree, when the session ends a stage, `work` shall not print the stage."
    one, two, always = FOLLOWS + END % "", bare, FOLLOWS + "the session always has a worktree."
    assert found(tmp_path / "a", one, two) == [("L1", ["thing#r1", "thing#r2"])]
    assert found(tmp_path / "b", one, two, always) == []
    assert found(tmp_path / "c", one, two, universal=[always]) == []     # a universal condition's as well


def test_another_thing_is_another_only_where_the_lines_say_two(tmp_path):
    alone = FOLLOWS + "another session never follows the stage."
    # one session may be both lines' session: the clash stands
    run = FOLLOWS + "when the person runs `work start`, `work` shall %sprint the stage."
    assert found(tmp_path / "a", run % "", run % "not ", alone) == [("L1", ["thing#r1", "thing#r2"])]
    # the session that ends the stage follows it, and another session does too: two
    mine, other = FOLLOWS + END % "", FOLLOWS + "when another session ends the stage, `work` shall not print the stage."
    assert found(tmp_path / "b", mine, other) == [("L1", ["thing#r1", "thing#r2"])]
    assert found(tmp_path / "c", mine, other, alone) == []


def test_a_state_one_line_says_by_itself_is_still_checked(tmp_path):
    run = "While a session has no worktree, when the person runs `work start`, `work` shall %sprint the session."
    assert found(tmp_path, run % "", run % "not ", "A session always has a worktree.") == [
        ("L1", ["thing#r1", "thing#r2"])]


def test_two_invariants_contradict_only_where_both_apply_and_no_state_meets_both(tmp_path):
    always, never = "A session always follows a stage.", "A session never follows a stage."
    tied = "While a session has a worktree, the session never follows a stage."
    done = "While a stage is `done`, a session never follows the stage."
    both = [("L1", ["thing#r1", "thing#r2"])]
    assert found(tmp_path / "a", always, never) == both
    assert found(tmp_path / "b", always, tied) == both
    assert found(tmp_path / "c", always, done) == []     # it may follow another stage
    assert found(tmp_path / "d", done.replace("never", "always"), done) == both
    assert found(tmp_path / "e", done.replace("never", "always"), done.replace("done", "open")) == []
    assert found(tmp_path / "f", always, FOLLOWS + "another session never follows the stage.") == []
    assert found(tmp_path / "g", always, universal=[never]) == [("L1", ["thing#r1", "U1"])]
    # While clauses that exclude each other: there is no state in which both apply
    coded = "While the `x` stage is `%s`, a session %s the stage."
    assert found(tmp_path / "h", coded % ("open", "always follows"), coded % ("done", "never follows")) == []
    assert found(tmp_path / "i", coded % ("done", "always follows"), coded % ("done", "never follows")) == both
    assert found(tmp_path / "j", "While no session follows a stage, a session always has a worktree.",
                 "While a session follows a stage, the session never has a worktree.") == []


def test_a_line_with_no_reading_is_named_unread(tmp_path):
    root = world(tmp_path, "A session always follows at least two stages.")
    assert spec_solve.unread(root) == [("thing#r1", "no translation of count in an always or never line")]


def test_no_invariant_writes_nothing():
    assert spec_solve_invariant.program({}) == ""
