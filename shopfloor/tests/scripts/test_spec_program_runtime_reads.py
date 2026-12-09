"""A langgraph program's reads (the LangGraph adapter's r8-r10, i1320): every read binding's command given the id of
each thing the run's request names, the read objects at its reply path in its reply's content, and a read object
without a model attribute its binding supplies failing the run as broken (decision 0115), naming the read binding,
the object and the attribute."""
import pytest
import spec_program_runtime as rt
import spec_program_runtime_reads as reads

REPLY = {"batch": {"id": "batch-303", "tasks": [{"id": "t1", "status": "open"}, {"id": "t2", "status": "done"}]}}
PROGRAM = {"transitions": [{"binds": [{"ref": "x1", "kind": "batch"}]}, {"binds": [{"ref": "x2", "kind": "batch"}]},
                           {}], "reads": {"task": {"command": "work batch status", "reply path": "batch.tasks",
                                                    "supplies": ["task.status"]}}}


def test_the_reply_path_names_the_read_objects_in_the_reply():
    assert reads.at(REPLY, "batch.tasks") == REPLY["batch"]["tasks"]
    assert reads.at(REPLY, "batch") == [REPLY["batch"]]
    assert reads.at(REPLY, "batch.items") == []
    assert reads.at([{"id": "t1"}], None) == [{"id": "t1"}]


def test_each_thing_the_request_names_is_given_once():
    assert reads.referents(PROGRAM, {"batch": "batch-303", "note": "n1"}) == ["batch-303"]
    assert reads.referents(PROGRAM, {}) == []


def test_every_read_binding_is_run_with_the_things_the_request_names(monkeypatch):
    ran = []
    monkeypatch.setattr(reads, "run_script", lambda command, words: ran.append((command, words)) or
                        {"outcome": "done", "content": REPLY})
    monkeypatch.setattr(rt, "PROGRAM", PROGRAM)
    assert rt.objects({"batch": "batch-303"}) == {"task": REPLY["batch"]["tasks"]}
    assert ran == [("work batch status", ["batch-303"])]


def test_a_read_object_without_a_supplied_attribute_fails_the_run_as_broken(monkeypatch):
    lacking = {"batch": {"tasks": [{"id": "t1", "status": "open"}, {"id": "t2"}]}}
    monkeypatch.setattr(reads, "run_script", lambda command, words: {"outcome": "done", "content": lacking})
    monkeypatch.setattr(rt, "PROGRAM", PROGRAM)
    with pytest.raises(rt.Broken) as broken:
        rt.objects({"batch": "batch-303"}, {"runs": [{"node": "a"}], "trace": [], "cost": 0.5})
    assert broken.value.outcome == "broken" and broken.value.reason == reads.LACKING
    assert broken.value.names == ["reads.task", "t2", "task.status"]
    assert broken.value.spent["runs"] == [{"node": "a"}] and broken.value.spent["cost"] == 0.5


NODE = "import json\nprint(json.dumps({'outcome': 'done', 'errors': [], 'content': None}))\n"
READ = ("import json, sys\nbatch = sys.argv[sys.argv.index('--json') + 1]\n"
        "print(json.dumps({'outcome': 'returned', 'errors': [], 'content': {'batch': {'id': batch, 'tasks': "
        "[{'id': batch + '-t1', 'status': 'open'}, {'id': batch + '-t2'}]}}}))\n")


def test_a_program_run_whose_read_object_lacks_a_supplied_attribute_ends_broken(tmp_path):
    """The program's source run alone: its read given the batch the request names, the read objects at its reply
    path, and the one without a status the run's failure as broken, naming it, with the node run that already ran."""
    import json
    import subprocess
    import sys

    import spec_program_source
    (tmp_path / "node.py").write_text(NODE)
    (tmp_path / "read.py").write_text(READ)
    x1 = {"ref": "x1", "kind": "batch", "value": None}
    condition = {"op": "while", "refs": [x1], "body": [], "scope": None, "count": None}
    program = {"entry": "a", "relations": {}, "orders": {},
               "nodes": [{"operation": "a", "invokes": {"script command": "node.py"}},
                         {"operation": "b", "invokes": {"script command": "node.py"}}],
               "transitions": [{"leaves": "a", "reaches": "b", "outcome": "done", "reason": None, "exit": None,
                                "binds": [x1], "condition": {"logic": condition}}],
               "reads": {"task": {"operation": "batches.status", "command": "read.py", "supplies": ["task.status"],
                                  "reply path": "batch.tasks"}}}
    path = tmp_path / "program.py"
    path.write_text(spec_program_source.source(tmp_path, program))
    ran = subprocess.run([sys.executable, str(path), "--inputs", json.dumps({"batch": "batch-9"})],
                         capture_output=True, text=True, cwd=tmp_path, timeout=120)
    said = json.loads(ran.stdout)
    assert said["outcome"] == "broken", said
    assert said["errors"][0]["names"] == ["reads.task", "batch-9-t2", "task.status"]
    assert [r["node"] for r in said["runs"]] == ["a"]
