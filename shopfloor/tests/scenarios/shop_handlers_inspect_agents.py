"""Handlers of features/shop.feature's inspection of a settings file's agent roles and node settings (shop r23,
r25-r27, i1224, i1459), beside shop_handlers_inspect.py, whose world and run they share; each a
`work_queue_world.local` tried before its. An agent role given is the judge, a node setting the one of `NODE`, the
operation the graph adapter contract written beside it binds to a plugin agent; a thing one has is in the delivery
settings form (`FORMED`) or, once a Given says it does not conform, out of it (`OUTSIDE`), a node setting by its
effort. The settings file is the context's delivery settings, written before shop_handlers_inspect's `runs` commits the
repository. `names the agent role a1`, `names the node setting n1`: the one error names `agent role:judge`, `node
setting:<NODE>`."""
import sys

from plumbing import layout, toml_edit

I = next(m for m in list(sys.modules.values())
         if getattr(m, "__file__", None) and m.__file__.endswith("/shop_handlers_inspect.py"))
W = sys.modules["shop_work_queue_world"]
ROLE, NODE = "judge", "notes.add"
KEYS = {"agent model": "model", "agent effort": "effort", "plugin agent": "agent"}
FORMED = {"model": "opus", "effort": "high", "agent": "batch-implementer"}
OUTSIDE = {"model": "gpt", "effort": "extreme", "agent": "no-such-agent"}


def world(step):
    return step.context.setdefault("inspect_agents", {"kinds": {}, "has": {}, "held": [], "outside": set()})


def given_instance(step):
    """`an agent role a1`, `an agent model a2`, `an agent effort a2`, `a plugin agent p1`, `a node setting n1`, `a
    settings file s1`."""
    if not I.ours(step) or step.kind not in ("agent role", "node setting", "settings file", *KEYS):
        return False
    world(step)["kinds"][step.names[0]] = step.kind


def given_does(step):
    """`the settings file s1 holds the agent role a1`, `the agent role a1 has the agent model a2`."""
    if not I.ours(step) or not step.subject or len(step.names) != 2:
        return False
    w = world(step)
    kinds = [w["kinds"].get(n) for n in step.names]
    if step.term == "holds" and kinds[0] == "settings file" and kinds[1] in ("agent role", "node setting"):
        w["held"].append(step.names[1])
    elif step.term == "has" and kinds[0] == "agent role" and kinds[1] in KEYS:
        w["has"][step.names[0]] = step.names[1]
    else:
        return False


def given_not(step):
    """`the agent model a2 does not conform to the delivery settings form`, as an agent effort, a plugin agent and a
    node setting."""
    if not I.ours(step) or step.term != "conform" or world(step)["kinds"].get(
            step.names[0] if step.names else None) not in ("node setting", *KEYS):
        return False
    world(step)["outside"].add(step.names[0])


def table(w, name):
    """What the agent role or the node setting `name` is written as: an agent role with an agent model alone its
    text."""
    if w["kinds"][name] == "node setting":
        return {**FORMED, **({"effort": OUTSIDE["effort"]} if name in w["outside"] else {})}
    key = KEYS[w["kinds"][w["has"][name]]]
    value = (OUTSIDE if w["has"][name] in w["outside"] else FORMED)[key]
    return value if key == "model" else {**FORMED, key: value}


def runs(step):
    """The settings file written, then shop_handlers_inspect's run."""
    if not I.ours(step) or step.term != "`work inspect`":
        return False
    w, lay = world(step), layout.located(step.repo)
    held = [n for n in w["held"] if w["kinds"][n] == "node setting" or n in w["has"]]
    if held:
        lay.delivery.parent.mkdir(parents=True, exist_ok=True)
        lay.delivery.write_text("".join("%s = %s\n" % (
            toml_edit.name(("nodes", NODE) if w["kinds"][n] == "node setting" else ("agents", ROLE)),
            toml_edit.literal(table(w, n))) for n in held))
        lay.adapter_contracts.mkdir(parents=True, exist_ok=True)
        (lay.adapter_contracts / "graph.toml").write_text('[nodes."%s"]\nagent = "pr-reviewer"\n' % NODE)
    return False


def names(step):
    """`names the agent role a1`, `names the node setting n1`."""
    if not I.ours(step) or step.term != "name":
        return False
    want = {"the agent role ": "agent role:%s" % ROLE, "the node setting ": "node setting:%s" % NODE}
    found = next((v for k, v in want.items() if step.nps[0].startswith(k)), None)
    if found is None:
        return False
    assert [e["names"] for e in I.envelope(step)["errors"]] == [[found]], step.context["result"].stdout


W.local("GivenK")(given_instance)
W.local("GivenDoes")(given_does)
W.local("GivenDoesNot")(given_not)
W.local("WhenRuns")(runs)
W.local("ThenDoes")(names)
