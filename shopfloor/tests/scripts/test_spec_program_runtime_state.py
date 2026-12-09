"""A langgraph program's state atom (i1336): a graph transition's precondition holding a state verb whose frame has a
preposition (batches r273's `the kept change conflicts with a kept change`, conflict's frame <kept change> conflicts
with <kept change>) is evaluated by the roles the verb's frame names, the subject and the preposition's, not only
subject and object: the transition taken while the shared referent the run's request names satisfies it, and not
taken otherwise, in the runtime and in a program's source run alone."""
import json

import shop_run
import spec_program_runtime as rt
import spec_program_source

X1 = {"ref": "x1", "kind": "kept change", "value": None}
X5 = {"ref": "x5", "kind": "kept change", "value": None}
CONFLICT = {"pred": "state", "args": ["conflict", 1, [["subject", X1], ["with", X5]]]}
CONDITION = {"op": "while", "refs": [X1, X5], "body": [CONFLICT], "scope": None, "count": None}
KEPT = {"kept change": [{"id": "k1", "conflicts with": ["k2"]}, {"id": "k2", "conflicts with": []},
                        {"id": "k3", "conflicts with": []}]}
TRANSITION = {"leaves": "a", "reaches": "b", "outcome": None, "reason": None, "exit": None, "binds": [X1],
              "condition": {"logic": CONDITION}}


def program(reads):
    return {"entry": "a", "relations": {"conflict": "conflicts with"}, "orders": {},
            "nodes": [{"operation": "a", "invokes": {"script command": "node.py"}},
                      {"operation": "b", "invokes": {"script command": "node.py"}}],
            "transitions": [TRANSITION], "reads": reads}


def test_a_state_atom_with_a_preposition_holds_of_the_objects_its_roles_name(monkeypatch):
    monkeypatch.setattr(rt, "PROGRAM", program({}))
    assert rt.holds(CONDITION, KEPT, {"x1": KEPT["kept change"][0]})
    assert not rt.holds(CONDITION, KEPT, {"x1": KEPT["kept change"][1]})


def test_a_transition_whose_precondition_has_a_preposition_is_taken_while_it_holds(monkeypatch):
    monkeypatch.setattr(rt, "PROGRAM", program({}))
    monkeypatch.setattr(rt, "objects", lambda *_: KEPT)
    assert rt.router("a")({"last": {"outcome": "done"}, "inputs": {"kept change": "k1"}}) == ["b"]
    assert rt.router("a")({"last": {"outcome": "done"}, "inputs": {"kept change": "k3"}}) == [rt.END]


NODE = "import json\nprint(json.dumps({'outcome': 'done', 'errors': [], 'content': None}))\n"
READ = ("import json\nprint(json.dumps({'outcome': 'returned', 'errors': [], 'content': %s}))\n"
        % json.dumps(KEPT["kept change"]))


def test_a_program_run_takes_the_transition_only_while_its_precondition_holds(tmp_path):
    """The program's source run alone twice: the kept change the request names conflicts with a kept change, so the
    transition to b is taken; it conflicts with none, so the run ends after a."""
    (tmp_path / "node.py").write_text(NODE)
    (tmp_path / "read.py").write_text(READ)
    reads = {"kept change": {"operation": "batches.changes", "command": "read.py",
                             "supplies": ["kept change.conflicts with"], "reply path": None, "parameters": []}}
    path = tmp_path / "program.py"
    path.write_text(spec_program_source.source(tmp_path, program(reads)))
    ran = {}
    for kept in ("k1", "k3"):
        said = shop_run.run(path, "--inputs", json.dumps({"kept change": kept}), cwd=tmp_path, timeout=120)
        ran[kept] = json.loads(said.stdout)
    assert [r["node"] for r in ran["k1"]["runs"]] == ["a", "b"], ran["k1"]
    assert [r["node"] for r in ran["k3"]["runs"]] == ["a"], ran["k3"]
