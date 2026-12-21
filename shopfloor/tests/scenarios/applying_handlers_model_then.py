"""The Thens of applying's scenarios of what an apply keeps of an item's model lines, terms and operation tables
(r10-r17, r53-r58; laying's r28-r41 before b872, b746, b790), `work_queue_world.local`s tried before applying_handlers' own, over
applying_handlers_model's worlds: each Then by its own polarity, verb and kinds (`THENS`, b764; one of no entry
refused), reading a file of the specification the apply done changed (`kept`). The adapter contract holding the
item's table once, or no table of the operation withheld and it under `[unexposed]`, or the table of `notes.pin`
written from the model; notes' model holding the restating line once in place of the element it restates; labels'
model holding `object tag` and notes' importing labels; notes' layer holding the moved term and shared's not; the
module's file without what the item retires."""
import re
import sys
import tomllib

M = next(m for m in list(sys.modules.values())
         if str(getattr(m, "__file__", "") or "").endswith("/applying_handlers_model.py"))   # loaded before this
L, world, parts = M.L, M.world, sys.modules["shop_world_four"].parts


def kept(step, rel):
    """The lines of the specification's file `rel`, which the apply done changed."""
    return L.kept(step, rel).split("\n")


def _contract(step, tag):
    """The adapter contract holds the item's table once (g10, g13), or the table of `notes.pin` written from the model
    (g77)."""
    text = "\n".join(kept(step, M.CONTRACT))
    if tag == "r77":
        assert text.count('[operations."notes.pin"]') == 1, text
        assert 'command = "notes pin"' in text and '[operations."notes.pin".parameters]' in text, text
    else:
        operation = tomllib.loads(text)["operations"][M.OPERATION]                      # annotated by the apply
        note = operation["parameters"]["note"]
        assert operation["command"] == "notes archive" and note["positional"] == 1, text
        assert note["example"] == "o1" and text.count('[operations."%s"]' % M.OPERATION) == 1, text


def _withheld(step, tag):
    """No table of the withheld operation, which the contract lists under `[unexposed]` (g11)."""
    text = "\n".join(kept(step, M.CONTRACT))
    assert '[operations."%s"' % M.OPERATION not in text, text
    assert re.search(r'(?ms)^\[unexposed\].*"%s"' % re.escape(M.OPERATION), text), text


def _untabled(step, tag):
    """In a context with no command line (g78): the apply done, no adapter contract of the specification holds a table
    of `notes.pin`, the other operations' tables kept."""
    w = world(step)
    assert w["response"].outcome == "done", (step.text, w["response"])
    for contract in (w["tree"] / M.CONTRACT).parent.glob("*.toml"):
        text = contract.read_text()
        assert '"notes.pin"' not in text, (contract.name, text)
    assert '[operations."%s"]' % M.OPERATION in (w["tree"] / M.CONTRACT).read_text()


def _restated(step, tag):
    """notes' model holds the item's line once in place of the element it restates."""
    lines = kept(step, M.MODEL)
    if tag == "r14":
        assert [x for x in lines if x.startswith("  operation archive(")] == [M.ARCHIVED[1]], lines
    elif tag == "r15":
        at = lines.index(M.HEADER)
        end = next((i for i in range(at + 1, len(lines)) if not lines[i].startswith(" ")), len(lines))
        assert lines.count(M.HEADER) == 1 and tuple(lines[at:end]) == M.NOTE and M.NOTE_OLD not in lines, lines
    else:
        old, new = M.LONE[tag]
        head = old.partition(":")[0] if tag == "r16" else "actor the person"
        assert [x for x in lines if x.startswith(head)] == [new] and old not in lines, lines


def _moved(step, tag):
    """The module holds what the item moves there, and the module it moved from does not."""
    if tag == "r53":
        target, source = kept(step, M.LABELS), kept(step, M.MODEL)
        assert target.count("object tag") == 1 and "  relations: of → note (one)" in target, target
        assert "object tag" not in source and "imports: [labels]" in source, source
    else:
        target, source = kept(step, M.NOTES), kept(step, M.SHARED)
        assert target.count(M.PERSON) == 1 and M.PERSON not in source, (target, source)


def _retired(step, tag):
    """The module's file without what the item retires."""
    rel, line = M.RETIRES[tag][1]
    assert line not in kept(step, rel), (step.text, rel)


def _no_operation(step, tag):
    """The domain model holds no line of the operation the item retires (g74), and notes' service its other
    operations; else the restating line in place of the element (`_restated`)."""
    if tag != "r74":
        return _restated(step, tag)
    lines = kept(step, M.MODEL)
    assert not [x for x in lines if x.strip().startswith("operation pin(") or x == "    outcomes: done"], lines
    assert "service notes" in lines and M.ARCHIVED[0] in lines and "  operation list()  outcomes: returned → " \
        "every note" in lines, lines


def _no_table(step, tag):
    """The adapter contract holds no table of the operation the item retires (g74), the other operations' kept."""
    text = "\n".join(kept(step, M.CONTRACT))
    assert '"notes.pin"' not in text and '[operations."%s"]' % M.OPERATION in text, text


def _aggregate(step, tag):
    """notes' model keeps the aggregate `note`, holding `tag` and not the element `folder` the item retires (g79)."""
    lines = kept(step, M.MODEL)
    at = lines.index("aggregate note")
    end = next((i for i in range(at + 1, len(lines)) if not lines[i].startswith(" ")), len(lines))
    held = [p.strip() for x in lines[at + 1:end] for p in x.strip()[len("holds:"):].split(";")]
    assert "object folder" not in lines and held == ["tag"], lines


def _module(step, tag):
    """The module kept: holding what the item moves (g53-g55), or without what it retires (g56-g58, g72)."""
    (_moved if tag in ("r53", "r54", "r55") else _retired)(step, tag)


# Each Then of these groups by its polarity, its verb (`keep` of any of applying_handlers' KEEPS) and the kinds of its
# things (a keep's object alone, its subject re-keyed to its program): what it reads.
THENS = {(True, "keep", "adapter contract"): lambda step, tag: kept(step, M.CONTRACT),
         (False, "keep", "operation table"): _withheld,
         (False, "keep", "adapter contract"): _untabled,
         (True, "has", ("operation", "operation table")): _contract,
         (True, "holds", ("adapter contract", "operation table")): _contract,
         (True, "holds", ("model", "model line")): _restated,      # "this domain model"
         (True, "keep", "model line"): _restated,
         (True, "keep", "domain model"): lambda step, tag: kept(step, M.MODEL),
         (True, "keep", "module"): _module,
         (True, "holds", ("module", "model line")): _moved,
         (True, "holds", ("module", "term")): _moved,
         (False, "holds", ("module", "model line")): _retired,
         (False, "holds", ("module", "term")): _retired,
         (False, "holds", ("adapter contract", "operation")): _no_table,
         (True, "keep", "aggregate"): _aggregate,
         (False, "holds", ("aggregate", "element")): _aggregate}
THENS.update({(False, "holds", ("domain model", k)): _restated for k in ("element", "event", "actor")})
THENS[(False, "holds", ("domain model", "operation"))] = _no_operation


def then(step):
    """The Thens of these groups, each by its own kind (`THENS`); a Then of no entry refused, so that one added to a
    group is never passed unchecked."""
    tag = M.group(step)
    if tag is None or "tree" not in world(step):
        return False
    kinds = tuple(k for k, _ in parts(step))
    verb = "keep" if step.term in L.KEEPS else {"have": "has", "hold": "holds"}.get(step.term, step.term)
    key = (step.template == "ThenDoes", verb, kinds[-1] if verb == "keep" else kinds)
    if key not in THENS:
        raise AssertionError("applying_handlers_model_then takes no Then %s: %s" % (key, step.text))
    THENS[key](step, tag)


for _template in ("ThenDoes", "ThenDoesNot"):
    L.W.local(_template)(then)
