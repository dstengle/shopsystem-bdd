"""The default adapters of a context run's ports (context-runs, i1688; decision 0219), which context_run gives the steps
its caller leaves out.

`DESIGNERS` and `SHAPERS`, the agent ports: the plugin agent the graph adapter contract binds to designers.design or
shapers.shape (graph.toml, langgraph_target's `contract`), run headless as `claude -p` in the context folder with the
grants of its binding, its prompt naming the transaction (and the design-decision it is shaped from). The designer
keeps the design as a design-decision and ends its reply with `design-decision: <id>`; the shaper (transaction-shaper)
writes and readies each item that serves the transaction and ends its reply with `items: <item>, ...`, each of which
the port then writes serving the transaction. A run that ends in an error, or a reply without its last line, fails the
request (`Refused`).

`CONTEXT`: the upstream use cases of a transaction found in its design-decision (i1692), each named there as
upstream use case `<use case>` of `<context>`, as the designer is asked to write it; the external dependencies it
names that the bounded context does not hold, context_dependencies' (i1720); an upstream port stubbed and a
transaction integrated, context_integration's (i1693), as are `SHAPERS`' remedy and `MEASUREMENT`'s report.
`QUESTIONS`: the person asked about a transaction's design or told of it, context_questions' (i1720).

`BATCHES`: a batch opened as `work batch start` opens one (batch_start), and run by batches.run's graph as `work batch
run` runs it (batch_graph_run's `driven`), refused when the run ends refused, failed or broken.

`BACKLOG`: the items that serve the transaction, each {name, status} (an item's `serves:`), and the transaction's
resolution, the requirement ids of their lines and the version that holds them, the newest tag of the context's
repository (`unreleased` without one): `<capability>#r<n> ... at <version>`."""
import json
import re
import subprocess
from types import SimpleNamespace

from plumbing import plugin_home
from plumbing.shop_refused import Refused

DESIGN, SHAPE, FIND, REMEDY = "designers.design", "shapers.shape", "context.find upstream use cases", "shapers.remedy"
NEEDS = re.compile(r"upstream use case `(?P<use_case>[^`]+)` of `(?P<context>[^`]+)`")
ITEMS = re.compile(r"^items:\s*(.+?)\s*$", re.MULTILINE)
DESIGN_SLICE = "designers.design slice"
DECIDED = re.compile(r"^design-decision:\s*(\S+)\s*$", re.MULTILINE)
LAST = {DESIGN: DECIDED, DESIGN_SLICE: DECIDED, SHAPE: ITEMS, REMEDY: ITEMS}
AGENT_TIMEOUT = 3600
ID = re.compile(r"^(?:- |#### )\[(r\d+)\]", re.MULTILINE)       # of a group, or with its own title (i1760)


def _failed(operation, ident, why, kind="transaction"):
    return Refused("{names}: %s failed: %s" % (operation, why), reason="%s failed" % operation,
                   names=["%s:%s" % (kind, ident)])


def dispatched(root, operation, ident, prompt, run=None, default=None, kind="transaction"):
    """The last line `LAST` holds of the reply of the plugin agent bound to `operation` (`default` where the graph
    adapter contract binds none), run headless for the `kind` `ident`, a transaction by default (by `run`, else
    subprocess.run); refused as failed, naming it (see the module)."""
    import langgraph_target
    run = run or subprocess.run
    binding = langgraph_target.contract(root)["nodes"].get(operation) or default or {}
    if not binding.get("agent"):
        raise _failed(operation, ident, "no plugin agent is bound to it in the graph adapter contract", kind)
    args = ["claude", "-p", prompt, "--output-format", "json", "--plugin-dir", str(plugin_home.HOME),
            "--agent", binding["agent"]]
    if binding.get("permission_mode"):
        args += ["--permission-mode", binding["permission_mode"]]
    if binding.get("allowed_tools"):
        args += ["--allowedTools", *binding["allowed_tools"]]
    try:
        done = run(args, capture_output=True, text=True, cwd=str(root), timeout=AGENT_TIMEOUT)
        result = json.loads(done.stdout or "{}")
    except (OSError, ValueError, subprocess.TimeoutExpired) as e:
        raise _failed(operation, ident, e, kind) from e
    said = str(result.get("result") or "")
    found = LAST[operation].findall(said)
    if done.returncode != 0 or result.get("is_error") or not found:
        raise _failed(operation, ident, said.strip().splitlines()[-1] if said.strip() else done.stderr.strip()
                      or "no reply", kind)
    return found[-1]


def design(root, transaction):
    """The design-decision a designer keeps for the transaction."""
    ident = transaction["id"]
    return dispatched(root, DESIGN, ident, (
        "Design how this bounded context implements the use case %s that the transaction %s asks of it (from %s), "
        "and keep the design call with its reasons as a design-decision (`shop work decision`), naming in it each use "
        "case this bounded context needs of an upstream context as upstream use case `<use case>` of `<context>`, and "
        "each library package or third-party provider the design uses as external dependency `<name>`, each reached "
        "through an adapter so that it can be switched. End your reply with the line `design-decision: <its id>`.") % (transaction.get("use_case"), ident,
                                                                        transaction.get("asker")))


def shape(root, transaction, decision):
    """[each item] a shaper writes and readies for the transaction from its design-decision, each then written
    serving the transaction (its `serves:`); an item it names that is not there fails the request."""
    import backlog_items
    import shop_writes
    ident = transaction["id"]
    said = dispatched(root, SHAPE, ident, (
        "Write, shape and ready the items that serve the transaction %s, the use case %s, from the design-decision %s. "
        "End your reply with the line `items: <item>, ...`.") % (ident, transaction.get("use_case"), decision))
    names = [x.strip() for x in said.split(",") if x.strip()]
    try:
        with shop_writes.held(root):
            for item in [backlog_items.find(root, name) for name in names]:
                if item.serves != ident:
                    item.serves = ident
                    backlog_items.commit(root, item, "context run: %s serves %s" % (item.name, ident))
    except Refused as e:
        raise _failed(SHAPE, ident, e) from e
    return names


def decision_file(root, decision):
    """The file of the design-decision `decision`: its path, its file name, its number or its id; else None."""
    from pathlib import PurePath

    from plumbing import layout
    want = str(decision).strip()
    name, slug = PurePath(want).name, want.rsplit("/", 1)[-1]
    for path in sorted(layout.located(root).decisions.glob("*.md")):
        number, _, rest = path.stem.partition("-")
        if name in (path.name, path.stem) or slug == rest or want.isdigit() and number.isdigit() and int(want) == int(
                number):
            return path
    return None


def find(root, transaction, decision):
    """[{use_case, context}] of each upstream use case `NEEDS` finds in the design-decision of the transaction, once
    each; a design-decision that is not there fails the request."""
    path = decision_file(root, decision)
    if path is None:
        raise _failed(FIND, transaction["id"], "no design-decision %s" % decision)
    found = []
    for m in NEEDS.finditer(path.read_text(encoding="utf-8")):
        need = {"use_case": m.group("use_case"), "context": m.group("context")}
        if need not in found:
            found.append(need)
    return found


def open_batch(root):
    """The id of the batch `work batch start` opens; refused where it opens none."""
    import batch_start
    batch, _pick = batch_start.start(root)
    if batch is None:
        raise Refused("no batch is opened: no item is ready to build", reason="no batch opened")
    return batch.name


def run_batch(root, batch):
    """The batch `batch` run by its graph; refused naming it when the run ends refused, failed or broken."""
    import batch_graph_run
    from plumbing.domain_envelope import ERRING
    response = batch_graph_run.driven(root, batch)
    if response.outcome in ERRING:
        why = "; ".join(e["reason"] for e in response.errors) or response.outcome
        raise Refused("{names}: its run ends %s: %s" % (response.outcome, why), reason="batch run %s" % response.outcome,
                      names=["batch:%s" % batch])
    return response


def _serving(root, ident):
    import backlog_items
    return [i for i in backlog_items.items(root) if i.serves == ident]


def serving(root, ident):
    """[{name, status}] of each item that serves the transaction `ident`."""
    return [{"name": i.name, "status": i.status} for i in _serving(root, ident)]


def ids(item):
    """[`<capability>#r<n>`] of the lines of the item's `## Requirements`, each under its capability's heading."""
    out, capability = [], None
    for line in (item.sections.get("Requirements") or "").splitlines():
        if line.startswith("### "):
            capability = line[4:].strip() if re.fullmatch(r"[a-z0-9]+(?:-[a-z0-9]+)*", line[4:].strip()) else None
        found = ID.match(line)
        if found and capability:
            out.append("%s#%s" % (capability, found.group(1)))
    return out


def version(root):
    """The newest tag of the context's repository, else `unreleased`."""
    done = subprocess.run(["git", "-C", str(root), "describe", "--tags", "--abbrev=0"], capture_output=True, text=True)
    return done.stdout.strip() if done.returncode == 0 and done.stdout.strip() else "unreleased"


def resolution(root, ident):
    """The resolution of the transaction `ident`: the requirement ids that hold its use case and their version."""
    held = [x for i in _serving(root, ident) for x in ids(i)]
    return "%s at %s" % (" ".join(held) or "no requirement", version(root))


def _later(name, module="context_integration"):
    """`module`'s adapter `name`, context_integration's by default, imported when the run asks it (each of those
    modules imports this one)."""
    def asked(*args, **kwargs):
        import importlib
        return getattr(importlib.import_module(module), name)(*args, **kwargs)
    return asked


DESIGNERS = SimpleNamespace(design=design)
SHAPERS = SimpleNamespace(shape=shape, remedy=_later("remedy"))
BATCHES = SimpleNamespace(open=open_batch, run=run_batch)
BACKLOG = SimpleNamespace(serving=serving, resolution=resolution)
CONTEXT = SimpleNamespace(find=find, stub=_later("stub"), integrate=_later("integrate"),
                          unheld=_later("unheld", "context_dependencies"))
MEASUREMENT = SimpleNamespace(report=_later("report"))
QUESTIONS = SimpleNamespace(ask=_later("ask_about_transaction", "context_questions"),
                            tell=_later("tell_about_transaction", "context_questions"))
