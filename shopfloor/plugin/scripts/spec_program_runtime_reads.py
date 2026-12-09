"""What a langgraph program's read bindings return (the LangGraph adapter's r8-r10, i1320), embedded in the program's
source between spec_program_runtime_fans' and spec_program_runtime's: every read binding is read through the shop's
read (shop.read of the adapter's provider contract), its command given the id of each thing the run's request names
(`referents`, r8), and returns the read objects at its reply path in the content of its command's reply, each in its
model form, never the whole reply as one object (`at`, r9); a read object without a model attribute the binding
supplies (`lacking`, r10) fails the run as broken, naming the read binding, the read object and the model attribute,
rather than binding a referent to nothing: the adapter fails as broken, never refuses (decision 0115)."""
from spec_program_runtime_nodes import ident, reply, run_script

LACKING = "read object without a model attribute the read binding supplies"


def referents(program, inputs):
    """The id of each thing the run's request names (`inputs[<kind>]`), of each kind a transition of the program
    binds, once and in order: the words every read binding's command is given."""
    kinds = dict.fromkeys(b["kind"] for t in program["transitions"] for b in t.get("binds") or [])
    return [str(ident(inputs[k])) for k in kinds if inputs.get(k) is not None]


def at(content, path):
    """The read objects at the reply path `path` (`batch.tasks`, each key a step into the content): a list its
    objects, one object itself, nothing none; with no reply path the content itself."""
    for key in path.split(".") if path else []:
        content = content.get(key) if isinstance(content, dict) else None
    return content if isinstance(content, list) else [] if content is None else [content]


def read(binding, ids):
    """The read objects of the read binding `binding`: its command run with the ids `ids`, those at its reply path."""
    said = run_script(binding["command"], ids) if binding.get("command") else reply(None)
    return at(said["content"], binding.get("reply path"))


def lacking(binding, found):
    """[the read object's id, the model attribute] of the first read object of `found` without a model attribute the
    read binding supplies (`<object>.<attribute>`, the object holding the attribute's key), else None."""
    for o in found:
        for attribute in binding.get("supplies") or []:
            if not isinstance(o, dict) or attribute.partition(".")[2] not in o:
                return [str(ident(o)), attribute]
    return None
