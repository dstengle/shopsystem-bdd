"""What a langgraph program's read bindings return (the LangGraph adapter's r9-r13, i1320, i1334), embedded in the
program's source between spec_program_runtime_fans' and spec_program_runtime's: every read binding is read through the
shop's read (shop.read of the adapter's provider contract), its command given the id of each thing the run's request
names of a kind its binding's operation takes, as the CLI adapter contract spells that operation's parameters
(recorded at compile, spec_program's `taking`), and no other (`referents`, r11, r12), and returns the read objects at
its reply path in the content of its command's reply, each in its model form, never the whole reply as one object
(`at`, r9). A read whose command the shop refuses, fails or breaks (`unread`, r13) fails the run as broken, naming the
read binding and the envelope's error, rather than reading no objects; a read object without a model attribute the
binding supplies (`lacking`, r10) fails it as broken, naming the read binding, the read object and the model
attribute, rather than binding a referent to nothing: the adapter fails as broken, never refuses (decision 0115)."""
from spec_program_runtime_nodes import ident, reply, run_script

LACKING = "read object without a model attribute the read binding supplies"
REFUSED = "read binding's command refused"
UNREAD = ("refused", "failed", "broken")


def referents(binding, inputs):
    """The words the read binding's command is given: of each of its operation's parameters that names a thing of a
    kind the run's request names (`inputs[<kind>]`), its id, positionals in their places, then options; nothing of a
    kind no parameter of its operation names."""
    positionals, options = [], []
    for p in binding.get("parameters") or []:
        held = inputs.get(p["kind"]) if p.get("kind") else None
        if held is None:
            continue
        if p.get("positional") is not None:
            positionals.append((p["positional"], str(ident(held))))
        elif p.get("flag"):
            options.append(p["option"])
        else:
            options += [p["option"], str(ident(held))]
    return [v for _, v in sorted(positionals)] + options


def at(content, path):
    """The read objects at the reply path `path` (`batch.tasks`, each key a step into the content): a list its
    objects, one object itself, nothing none; with no reply path the content itself."""
    for key in path.split(".") if path else []:
        content = content.get(key) if isinstance(content, dict) else None
    return content if isinstance(content, list) else [] if content is None else [content]


def read(binding, ids):
    """The reply of the read binding `binding`'s command run with the words `ids`: its outcome, reason and content."""
    return run_script(binding["command"], ids) if binding.get("command") else reply(None)


def unread(said):
    """The error a read's reply `said` ends with when the shop refused, failed or broke its command (r13), else None:
    its first error's reason, its outcome when it gives none."""
    return str(said.get("reason") or said["outcome"]) if said.get("outcome") in UNREAD else None


def lacking(binding, found):
    """[the read object's id, the model attribute] of the first read object of `found` without a model attribute the
    read binding supplies (`<object>.<attribute>`, the object holding the attribute's key), else None."""
    for o in found:
        for attribute in binding.get("supplies") or []:
            if not isinstance(o, dict) or attribute.partition(".")[2] not in o:
                return [str(ident(o)), attribute]
    return None
