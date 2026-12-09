"""A langgraph program's reads (graphs r62-r64, i1284): every read binding's command given the id of each shared
referent the run's request names, the read objects at its reply path in its reply's content, and a read object
lacking a model attribute its binding supplies refusing the run, naming the read binding, the object and the
attribute."""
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


def test_each_shared_referent_the_request_names_is_given_once():
    assert reads.referents(PROGRAM, {"batch": "batch-303", "note": "n1"}) == ["batch-303"]
    assert reads.referents(PROGRAM, {}) == []


def test_every_read_binding_is_run_with_the_shared_referents(monkeypatch):
    ran = []
    monkeypatch.setattr(reads, "run_script", lambda command, words: ran.append((command, words)) or
                        {"content": REPLY})
    monkeypatch.setattr(rt, "PROGRAM", PROGRAM)
    assert rt.objects({"batch": "batch-303"}) == {"task": REPLY["batch"]["tasks"]}
    assert ran == [("work batch status", ["batch-303"])]


def test_a_read_object_without_a_supplied_attribute_refuses_the_run(monkeypatch):
    lacking = {"batch": {"tasks": [{"id": "t1", "status": "open"}, {"id": "t2"}]}}
    monkeypatch.setattr(reads, "run_script", lambda command, words: {"content": lacking})
    monkeypatch.setattr(rt, "PROGRAM", PROGRAM)
    with pytest.raises(rt.Refusal) as refused:
        rt.objects({"batch": "batch-303"})
    assert refused.value.reason == reads.LACKING
    assert refused.value.names == ["reads.task", "t2", "task.status"]
