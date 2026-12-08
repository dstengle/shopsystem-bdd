"""features/graphs.feature's graph nodes that grant (graphs r48, r49, i1283): graphs_handlers_wrapped_program's compile
of a declaration whose node binding grants a permission mode or an allowed tool (its contract's `permission_mode` and
`allowed_tools` beside the binding's `agent`), and the Then of the program's graph node granting it: the node whose
`grants` holds the permission mode or the allowed tool bound. Loaded after graphs_handlers_wrapped_program, so tried
first; every other step passed on to it."""
import sys

W = sys.modules["shop_work_queue_world"]
P = sys.modules[next(n for n, m in list(sys.modules.items()) if n.startswith("shop_handlers_")
                     and getattr(m, "__file__", "").endswith("graphs_handlers_wrapped_program.py"))]
G = P.G
KEYS = {"permission mode": "permission mode", "allowed tool": "allowed tools"}


@W.local("ThenDoes")
def grants(step):
    """The graph node g2 grants the permission mode p1 / the allowed tool a1."""
    if not P.mine(step) or step.term not in ("grant", "grants"):
        return False
    w = G.world(step)
    subject, obj = step.names[:2]
    kind = P.kind_of(w, obj)
    assert kind in KEYS, (kind, step.text)

    def granted(node):
        held = (node.get("grants") or {}).get(KEYS[kind])
        return w["bound"][obj] in (held if isinstance(held, list) else [held])
    found = [n for n in G.graph(step)["nodes"] if granted(n)]
    assert found, (kind, w["bound"][obj], G.graph(step)["nodes"])
    w["bound"][subject], w["kinds"][subject] = found[0]["operation"], "graph node"
    return None


sys.modules["vocab"].handler("ThenDoes", "grant")(P.untaken)       # `features vocab --check`
