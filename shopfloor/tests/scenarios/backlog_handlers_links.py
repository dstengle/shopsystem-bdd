"""items r194-r209 and r245 (i1858, i1880): the links of an item by type, each handler taking only a step of these
scenarios (`mine`), first in its key's chain. The Givens are kept as facts and written at the When: a quote `quote-<n>`, a design-decision
`decided-<name>`, a report an issue of the stand-in gh (backlog_handlers_reports), a context request `q<n>`, a
prerequisite or the item a dependency is on an item of its own number (`ALIAS`), a batch its plan. What an item holds
is in its header; what holds an item is written in the epic, the plan, the item that depends on it or, of a merged
item, by `work merge` itself. The Thens read the header back, or the field of `work show` of the link's type."""
import re
import sys
from pathlib import Path

import batch_plan
from plumbing import layout

W, B, F = (sys.modules[n] for n in ("shop_work_queue_world", "shop_backlog_world", "shop_world_four"))
four, parts = F.four, F.parts
GROUPS = {"r%d" % n for n in (*range(194, 210), 245)}
CONTEXT = "ex.com/prod/ctx"
ALIAS = {"prerequisite": 50, "dependency": 60}     # past the scenario's own items
QUOTE = ("---\nid: quote/%s/quote-%s\nkind: quote\nsession: s1\nmessage: m1\ndate: 2026-10-20\n---\n\n# quote-%s\n\n"
         "> The words.\n\n## Messages\n\n### the person, 2026-10-20T10:00:00+00:00, m1, cited\n\n```text\nThe words.\n"
         "```\n")
DECISION = ("---\nid: design-decision/%s/%s\nstatus: accepted\ntier: judgement\nsummary: What it decides.\n---\n\n# %s\n\n"
            "## Decision\n\nIt is decided.\n")
HEADER = {"quote": "quotes", "design-decision": "decisions", "report": "reports"}
FIELD = {**HEADER, "context request": "requests", "dependency": "depends on", "successor": "merged into",
         "epic": "epic", "batch": "batches"}


def mine(step):
    found = sys.modules["vocab"].vocab4.requested.scenario(step.request.node)
    return found is not None and Path(found.feature.filename).stem == "items" and bool(GROUPS & set(found.tags))


def first(template, *terms):
    """`four`, the handler put first in the chain of each term's key, taking the steps of these scenarios alone."""
    def mark(fn):
        def run(step):
            return fn(step) if mine(step) else False
        for term in terms:
            four(template, term, "items")(run)
            chain = F.CHAINS[(template, term)]
            chain.insert(0, chain.pop())
        return fn
    return mark


def reports():
    """backlog_handlers_reports.py, loaded after this module: looked up when a step first uses it."""
    return next(m for m in list(sys.modules.values()) if (getattr(m, "__file__", None) or "").endswith(
        "/backlog_handlers_reports.py"))


def facts(step):
    """{"things": [(kind, name)], "absent": {(kind, name)}, "held": [(verb, (kind, name), (kind, name))]}."""
    return step.context.setdefault("item_links", {"things": [], "absent": set(), "held": []})


def item_name(k, name):
    """The scenario item a thing is kept as: a prerequisite `p1` the item i51, a dependency `d4` the item i64."""
    return "i%d" % (ALIAS[k] + int(name[1:])) if k in ALIAS else name


def ident(step, k, name):
    """What the item's header, or `work`, names the thing by."""
    if k == "report":
        return reports().url_of(step, name)
    if k in ("item", "successor", *ALIAS):
        return B.ident(item_name(k, name))
    form = {"quote": "quote-%s", "context request": "q%s", "epic": "epic-%s", "batch": "batch-%s"}
    return form[k] % name[1:] if k in form else "design-decision/decided-%s" % name


@first("GivenK", "item", "title", "quote", "design-decision", "report", "dependency", "prerequisite", "successor",
       "epic", "batch")
def given_thing(step):
    """A thing of the scenario; a context request is written by the requests' own handler, which every feature shares."""
    facts(step)["things"].append((step.term, step.names[0]))


@first("GivenDoesNot", "exist")
def given_absent(step):
    facts(step)["absent"].add(parts(step)[0])


@first("GivenDoes", "has", "have", "on", "refer", "refers", "hold", "holds", "replace", "replaces")
def given_holds(step):
    """What the things hold of each other, written at the When."""
    subject, thing = parts(step)
    facts(step)["held"].append((step.term.rstrip("s"), subject, thing))


@first("GivenDoesNot", "has", "have", "refer", "refers", "hold", "holds")
def given_not_held(step):
    """A counter-example: the thing is there, and the item (the batch) does not hold it."""


def _related(step, k1, k2):
    return [(one, other) for _, one, other in facts(step)["held"] if (one[0], other[0]) == (k1, k2)]


def _on(step, dependency):
    """The item the dependency is on: the prerequisite a Given said, else one of its own."""
    return next((there for one, there in _related(step, "dependency", "prerequisite") if one == dependency), dependency)


def _write_files(step):
    """The files of the quotes, design-decisions, epics and batches that exist, and the reports' issues."""
    lay, absent = layout.located(step.repo), facts(step)["absent"]
    for k, name in facts(step)["things"]:
        n = name[1:]
        if k == "report":
            reports().url_of(step, name)
            if (k, name) in absent:
                issues = reports().R.issues(step)
                del issues[ident(step, k, name)]
                reports().R.write_issues(step, issues)
        elif k == "quote" and (k, name) not in absent:
            _write(lay.quotes / ("%s.md" % n), QUOTE % (CONTEXT, n, n))
        elif k == "design-decision" and (k, name) not in absent:
            said = "decided-%s" % name
            _write(lay.decisions / ("000%s-%s.md" % (n, said)), DECISION % (CONTEXT, said, said))
        elif k == "epic":
            _write(lay.epics / ("%s.md" % n), _epic(step, name))
        elif k == "batch":
            _write(lay.batches / n / "plan.md", _plan(step, name))


def _write(path, text):
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(text)


def _epic(step, name):
    import epic
    items = [ident(step, *thing) for one, thing in _related(step, "epic", "item") if one == ("epic", name)]
    return epic.render(epic.Epic("epic-%s" % name[1:], "epic/%s/epic-%s" % (CONTEXT, name[1:]), "started",
                                 "Title of %s" % name, "Goal of %s." % name, [], items))


def _plan(step, name):
    """The plan of the merged batch `name`: a task of each item it holds and one of an item of no scenario."""
    batch = "batch-%s" % name[1:]
    items = [ident(step, *thing) for one, thing in _related(step, "batch", "item") if one == ("batch", name)]
    tasks = [batch_plan.Task("t%d" % n, item, "done", "%s-%s" % (batch, item)) for n, item in enumerate(["b99", *items], 1)]
    return batch_plan.render(batch_plan.Batch(batch, "batch/%s/%s" % (CONTEXT, batch), "merged", "main", "a" * 40, batch,
                                              None, tasks))


def _write_items(step):
    """Each item the Givens name, its header holding the links they gave it; one absent has its name and no file."""
    held, absent = facts(step)["held"], facts(step)["absent"]
    for k, name in facts(step)["things"]:
        if k not in ("item", "successor", *ALIAS):
            continue
        if (k, name) in absent:
            step.context.setdefault("items", {})[item_name(k, name)] = "%s/%s.md" % (B.BACKLOG, ident(step, k, name))
            continue
        fields = {}
        for verb, one, thing in held:
            if one == (k, name) and k == "item" and verb in ("refer", "ha"):
                key = "depends_on" if verb == "ha" else {**HEADER, "context request": "request"}[thing[0]]
                if thing[0] == "title":
                    continue
                fields.setdefault(key, []).append(ident(step, *(_on(step, thing) if verb == "ha" else thing)))
        if "request" in fields:
            fields["request"] = "[%s]" % ", ".join(fields["request"])
        B.write_item(step, item_name(k, name), **fields)


def world(step, *args):
    """The Givens written, a name the Thens alone give an item bound to the one the When names, then `work` run."""
    _write_files(step)
    _write_items(step)
    target = item_name(*next(thing for thing in _named(step) if thing[0] in ("item", "prerequisite")))
    items = step.context["items"]
    for text in W.scenario_texts(step):
        for name in re.findall(r"\bthe item (i\d+)\b", text):
            items.setdefault(name, items[target])
    for one, thing in _related(step, "successor", "item"):     # merged as the person merges it
        merge = (ident(step, *thing), "--into", ident(step, *one), "--reason", "one item does both")
        step.context.setdefault("before_run", []).append(lambda s, m=merge: s.run("work", "merge", *m))
    step.context["texts_before"] = {rel: (step.repo / rel).read_text() for rel in items.values() if (step.repo / rel).is_file()}
    B.run_work(step, *args, env=reports().R.env(step))


def _named(step):
    """[(kind, name)] of the things the When's text names, in order."""
    return re.findall(r"\bthe (item|quote|design-decision|report|prerequisite) ([a-z]\d+)\b", step.text)


def _option(k):
    return "--decision" if k == "design-decision" else "--%s" % k


@first("WhenRuns", "`work link quote`", "`work link decision`", "`work link report`", "`work unlink`")
def work_link(step):
    (_, item), (k, name) = sorted(_named(step), key=lambda thing: thing[0] != "item")
    given = ident(step, k, name).replace("design-decision/", "")     # by its short name, as `spec list decisions` gives it
    world(step, *step.term.strip("`").split()[1:], "--item", B.ident(item), _option(k), given)


@first("WhenRuns", "`work depend`")
def work_depend(step):
    (_, item), (k, name) = _named(step)
    world(step, "depend", B.ident(item), "--on", ident(step, k, name))


@first("WhenRuns", "`work show`")
def work_show(step):
    world(step, "show", ident(step, *_named(step)[0]))


def _done(step):
    done = step.context["result"]
    assert done.returncode == 0, (step.text, done.stdout, done.stderr)
    return done.stdout


@first("ThenDoes", "refer", "refers")
@first("ThenDoesNot", "refer", "refers")
def refers(step):
    """The item's header names the thing under the field of its type (or not)."""
    (_, item), (k, name) = parts(step)
    _done(step)
    got = W.field(B.item_file(step, item), HEADER[k]) or ""
    held = ident(step, k, name) in re.split(r"[\[\], ]+", got)
    assert held == (step.template == "ThenDoes"), (step.text, got)


@first("ThenDoes", "write")
def keeps_item(step):
    """`the backlog service keeps the item i1`: the run wrote the item's file and committed it."""
    k, name = parts(step)[-1]
    _done(step)
    assert k == "item", step.text
    rel = B.item_rel(step.context, name)
    assert rel in B.changed(step), (step.text, B.changed(step))
    B.in_commits(step, rel)


@first("ThenDoesNot", "change")
def unchanged(step):
    """The dependency is written, in the item that has it alone: the prerequisite's file is as it was."""
    k, name = parts(step)[-1]
    _done(step)
    rel = B.item_rel(step.context, item_name(k, name))
    assert (step.repo / rel).read_text() == step.context["texts_before"][rel], step.text
    had = [r for r in B.changed(step) if B.is_item_file(r)]
    assert had and rel not in had and ident(step, k, name) in B.depends_on(step.repo / had[0]), (step.text, had)


@first("ThenDoes", "name")
def names_absent(step):
    """The refusal names the thing that does not exist, and no item was written."""
    k, name = parts(step)[-1]
    done, wanted = step.context["result"], ident(step, k, name).replace("design-decision/", "")
    said = done.stdout + done.stderr
    assert done.returncode == 1 and "Traceback" not in said, (step.text, said)
    assert re.search(r"(there is no \w+ %s\b|\b%s names no )" % (re.escape(wanted), re.escape(wanted)), said), (step.text, said)
    assert not B.changed(step), (step.text, B.changed(step))


@first("ThenDoes", "hold", "holds")
def epic_holds(step):
    """The epic holds the item still: the epic's file is the one place that says so."""
    (_, name), (_, item) = parts(step)
    _done(step)
    text = (layout.located(step.repo).epics / ("%s.md" % name[1:])).read_text()
    assert B.ident(item) in re.findall(r"\bb\d+\b", text), (step.text, text)
    assert "epic" not in B.item_file(step, item).read_text(), step.text


def shown(step):
    """{field: its words} of the lines `work show` printed under the item's label."""
    return dict(re.findall(r"(?m)^  ([a-z ]+): (.*)$", _done(step)))


@first("ThenPrints", "`work`")
@first("ThenPrintsNot", "`work`")
def returns(step):
    """The title on the first line; a link in the field of its type, one the item does not have nowhere."""
    k, name = F.kind(step.nps[0])
    if k == "title":
        item = next(one[1] for one, thing in _related(step, "item", "title") if thing[1] == name)
        assert _done(step).splitlines()[0] == '%s "%s"' % (B.ident(item), B.title_of(step, item)), step.text
        return
    if step.nps[0].startswith("the provenance of "):     # of an item that came from nothing, not known
        assert shown(step).get("provenance") == "not-known", (step.text, _done(step))
        return
    key = "depended on by" if k == "item" else FIELD[k]
    wanted = ident(step, *(_on(step, (k, name)) if k == "dependency" else (k, name)))
    at = r"(?<![\w-])%s(?![\w-])" % re.escape(wanted)
    if step.template == "ThenPrintsNot":
        assert not re.search(at, _done(step)), (step.text, wanted, _done(step))
        return
    assert re.search(at, shown(step).get(key, "")), (step.text, key, wanted, _done(step))
