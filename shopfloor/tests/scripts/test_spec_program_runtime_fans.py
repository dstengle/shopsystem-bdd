"""A langgraph program's fan-out with nothing to range over (graphs r58, r59, i1291): a run whose request does not
name a trigger referent the fan-out's body holds is refused naming the node and the referent's kind, one whose fan-out
holds no read object refused naming the node and the fan-out, instead of ending as finished."""
import pytest
import spec_program_runtime as rt
import spec_program_runtime_fans as fans


def ref(name, kind):
    return {"ref": name, "kind": kind, "value": None}


OF = {"pred": "rel", "args": ["of", ref("x1", "note"), ref("x2", "notebook")]}
FOUND = {"note": [{"id": "n1", "of": ["k1"]}], "notebook": [{"id": "k1"}]}


def program(body, names):
    fan = {"ref": "x1", "kind": "note",
           "logic": {"op": "every", "refs": [ref("x1", "note")], "body": body, "scope": None, "count": None}}
    return {"entry": "a", "relations": {}, "reads": {}, "transitions": [
        {"leaves": "a", "reaches": "b", "outcome": None, "reason": None, "fan-outs": [fan], "names": names}]}


def test_a_trigger_referent_the_request_does_not_name_refuses_the_run(monkeypatch):
    monkeypatch.setattr(rt, "PROGRAM", program([OF], [{"ref": "x2", "kind": "notebook"}]))
    monkeypatch.setattr(rt, "objects", lambda *_: FOUND)
    with pytest.raises(rt.Refusal) as refused:
        rt.router("a")({"last": {"outcome": None}, "inputs": {}})
    assert refused.value.reason == fans.UNASKED and refused.value.names == ["b", "notebook"]


def test_a_trigger_referent_the_fan_out_does_not_hold_is_not_asked_for():
    fan = program([], [{"ref": "x2", "kind": "notebook"}])["transitions"][0]["fan-outs"][0]
    assert fans.unasked(fan, [{"ref": "x2", "kind": "notebook"}], {}) == []
    assert fans.unasked({**fan, "logic": {**fan["logic"], "body": [OF]}}, [{"ref": "x2", "kind": "notebook"}],
                        {"notebook": "k1"}) == []


def test_a_fan_out_that_holds_no_read_object_refuses_the_run(monkeypatch):
    monkeypatch.setattr(rt, "PROGRAM", program([OF], [{"ref": "x2", "kind": "notebook"}]))
    monkeypatch.setattr(rt, "objects", lambda *_: FOUND)
    with pytest.raises(rt.Refusal) as refused:
        rt.router("a")({"last": {"outcome": None}, "inputs": {"notebook": "k2"}})
    assert refused.value.reason == fans.EMPTY and refused.value.names == ["b", "every note"]
