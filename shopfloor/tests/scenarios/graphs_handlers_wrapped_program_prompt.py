"""features/graphs.feature's agent prompts (graphs r55, r56, i1287): graphs_handlers_wrapped_program's compile of a
declaration whose member line requests an operation bound to a plugin agent, and the Thens of the program's graph node
that has an agent prompt of its own operation (its `prompt`), the referents it holds, each object parameter the
fixture's operation takes (`TAKES`, never read off the program), and the node replies it holds, each the one a graph
transition reaching the node carries (its `reply`: the node the transition leaves, the entry when it leaves none, and
the outcome it is taken on). Loaded after graphs_handlers_wrapped_program, so tried first; every other step passed on
to it."""
import sys

W = sys.modules["shop_work_queue_world"]
P = sys.modules[next(n for n, m in list(sys.modules.items()) if n.startswith("shop_handlers_")
                     and getattr(m, "__file__", "").endswith("graphs_handlers_wrapped_program.py"))]
G = P.G
TAKES = {"notes.file": ["note"], "notes.archive": ["note"], "notes.label": ["note"]}   # the fixture's notes module


def prompted(step, w, name):
    """True when the step's thing `name` is an agent prompt: named so by a Given or by the step's own words."""
    return P.kind_of(w, name) == "agent prompt" or step.subject == "the agent prompt %s" % name


@W.local("ThenDoes")
def prompt_then(step):
    """The agent prompt a1 is for the operation o3 / holds the referent r2 / holds the node reply n2; the graph node g2
    has the agent prompt a1; the graph transition g3 has the node reply n2."""
    if not P.mine(step) or step.term not in ("for", "holds", "has"):
        return False
    w = G.world(step)
    subject, obj = (step.names + [None, None])[:2]
    prompts = w.setdefault("prompts", {})
    if step.term == "for" and prompted(step, w, subject):
        found = [n["prompt"] for n in G.graph(step)["nodes"] if (n.get("prompt") or {}).get("operation")
                 == w["bound"][obj]]
        assert found, (w["bound"][obj], G.graph(step)["nodes"])
        prompts[subject], w["kinds"][subject] = found[0], "agent prompt"
    elif step.term == "has" and P.kind_of(w, obj) == "agent prompt" or step.term == "has" and obj in prompts:
        nodes = ([G.node(step, subject)] if subject in w["bound"] else
                 [n for n in G.graph(step)["nodes"] if n.get("prompt") == prompts[obj]])
        assert nodes and nodes[0].get("prompt"), (subject, G.graph(step)["nodes"])
        held = nodes[0]["prompt"]
        assert held["operation"] == nodes[0]["operation"] and "plugin agent" in (nodes[0]["invokes"] or {}), nodes
        assert prompts.setdefault(obj, held) == held, (prompts[obj], held)
        w["bound"][subject], w["kinds"][subject], w["kinds"][obj] = nodes[0]["operation"], "graph node", "agent prompt"
    elif step.term == "has" and P.kind_of(w, obj) == "node reply":
        found = G.transition(step, subject)
        left = found["leaves"] or G.graph(step)["entry"]
        assert found.get("reply") == {"node": left, "outcome": found["outcome"]}, found
        w["bound"][obj] = found["reply"]
    elif step.term == "holds" and subject in prompts:
        held = prompts[subject]
        if P.kind_of(w, obj) == "node reply":
            assert w["bound"][obj] in held["replies"], (w["bound"][obj], held)
        else:
            want = TAKES[held["operation"]]
            assert [r["kind"] for r in held["referents"]] == want, (want, held)
            w["bound"][obj] = want[0]
    else:
        return False
    return None
