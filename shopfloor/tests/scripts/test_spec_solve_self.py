"""spec_solve_self, the L9 of `spec logic` (i1810; consistency r70, r71): the atoms that say one referent twice and those
that do not, and, in the smallest codified-2 context, the words of the clause of a trigger, an act and an always line, a
universal condition left alone, the L9 `of` the ids asked for, and an exit that stays 0."""
import pathlib
import sys

import pytest
import spec_solve
import spec_solve_self
from plumbing import layout
from spec_lf_core import Atom, Ref

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1]))
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1] / "scenarios"))
import codified2_world
import toolchain

X, Y = Ref("x1", "stage", "while"), Ref("x2", "stage", "while")
TERMS = ("- **precede** (verb, state): a stage comes before a stage. Frame: stage precedes stage.\n"
         "- **copy** (verb, action): an agent puts a file over a file. Frame: agent copies file to file.\n")


def roles(x, y):
    return ("subject", x), ("object", y)


@pytest.mark.parametrize("atom, what", [
    (Atom("state", ("precede", 1, roles(X, X))), spec_solve_self.RELATION),
    (Atom("state", ("precede", 1, roles(X, Y))), None),
    (Atom("event", ("e1", "move", 1, roles(Y, X) + (("to", X),))), spec_solve_self.RELATION),
    (Atom("history", ("precede", 1, roles(X, X))), spec_solve_self.RELATION),
    (Atom("rel", ("of", X, X)), spec_solve_self.RELATION),
    (Atom("rel", ("of", X, Y)), None),
    (Atom("cmp2", (X, "status", "same", X)), spec_solve_self.COMPARISON),
    (Atom("cmp2", (X, "status", "same", Y)), None),
    (Atom("cmp", (X, "after", X)), spec_solve_self.COMPARISON),
    (Atom("cmp", (X, "priority", "after", "`low`")), None),
    (Atom("attr", (X, "status", "`open`")), None),
    (Atom("request", ("e1", "epics.note", "note", 1, roles(Y, X) + (("from", X),))), spec_solve_self.RELATION),
    (Atom("request", ("e1", "items.merge", "merge", 1, roles(Y, X), (("successor", X),))), None),
])
def test_an_atom_says_one_referent_twice(atom, what):
    assert spec_solve_self.kind(atom) == what


@pytest.fixture(scope="module")
def root(tmp_path_factory):
    toolchain.require()
    root = tmp_path_factory.mktemp("self")
    codified2_world.context(root, "ex.com/prod/ctx", [
        "When a session copies a file to the file, `work` shall print the file.",
        "When a session writes a file, the session shall write the file and copy the file to the file.",
        "A stage never precedes the stage.",
        "While a stage precedes another stage, when a session ends the stage, `work` shall print the stage."],
        universal=["A stage never precedes the stage."])
    index = layout.located(root).index
    index.write_text(index.read_text() + TERMS)
    return root


def test_the_words_of_each_clause_that_says_one_thing_twice(root):
    found = {f.ids[0]: f.text for f in spec_solve.run(root) if f.code == "L9"}
    assert set(found) == {"thing#r1", "thing#r2", "thing#r3"}, found
    assert found["thing#r1"] == 'thing#r1 relates a thing to itself: "a session copies a file to the file"'
    assert "copy the file to the file" in found["thing#r2"] and "write" not in found["thing#r2"]
    assert found["thing#r3"] == 'thing#r3 relates a thing to itself: "a stage never precedes the stage"'


def test_an_l9_alone_is_a_warning(root):
    found = spec_solve_self.of(root,{"thing#r1", "thing#r4"})
    assert [(f.code, f.ids) for f in found] == [("L9", ["thing#r1"])]
    assert spec_solve.report(found, False)[1] == 0
    assert not [f for f in spec_solve.run(root, entail=False) if f.code == "L9"]
