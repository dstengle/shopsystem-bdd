"""items r210-r239 (i1878, i1880): an item's origin, each handler taking only a step of these scenarios (`mine`), first
in its key's chain. An origin is what it names, a quote of its own number (`quote-4<n>`) when no Given says what. The Givens
are kept as facts and written just before the run: the thing each origin names, `origin:` in the header of the item
that has it, and, of an origin that leads back to others, the items between (`THROUGH`), each with the next origin.
The Thens read the header of the item's file back, or the `origin:` and `chain:` lines of `work show`."""
import re
import sys
from pathlib import Path

import batch_findings
import product_store
from plumbing import layout

W, B, F = (sys.modules[n] for n in ("shop_work_queue_world", "shop_backlog_world", "shop_world_four"))
four, parts = F.four, F.parts
IDS = {"r%d" % n for n in range(210, 240)}
CONTEXT = "ex.com/prod/ctx"
THROUGH = 70     # the items an origin leads back through, past the scenario's own


def _module(stem):
    """A handler module the glob loaded, looked up when a step first uses it."""
    return next(m for m in list(sys.modules.values())
                if (getattr(m, "__file__", None) or "").endswith("/%s.py" % stem))


def mine(step):
    found = sys.modules["vocab"].vocab4.requested.scenario(step.request.node)
    return found is not None and Path(found.feature.filename).stem == "items" and bool(IDS & set(found.tags))


def first(template, *terms):
    """`four`, the handler put first in the chain of each term's key, taking the steps of these scenarios alone."""
    def mark(fn):
        def run(step):
            return fn(step) if mine(step) else False
        for term in terms:
            four(template, term, "backlog")(run)
            chain = F.CHAINS[(template, term)]
            chain.insert(0, chain.pop())
        return fn
    return mark


def facts(step):
    return step.context.setdefault("origins", {"names": {}, "of": {}, "leads": {}, "cites": {}, "absent": set(),
                                               "given": [], "written": set()})


def ident(step, origin):
    """The id a header names the origin by."""
    return id_of(step, *facts(step)["names"].get(origin, ("quote", "q4%s" % origin[1:])))


def id_of(step, k, name):
    if k == "report":
        return _module("backlog_handlers_reports").url_of(step, name)
    if k in ("item", "successor", "source item"):
        return B.ident(name)
    n = name[1:]
    return {"quote": "quote-%s" % n, "review finding": "batch-9/f%s" % n, "batch": "batch-%s" % n,
            "observation": "observation/%s/%s" % (CONTEXT, name), "context request": "q%s" % n,
            "job": "job/job-%s" % name, "slice": "slice/slice-%s" % name}[k]


def _write(path, text):
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(text)


def _batch(step, n):
    links = _module("backlog_handlers_links")
    _write(layout.located(step.repo).batches / n / "plan.md", links._plan(step, "b%s" % n))


def write_thing(step, k, name):
    """The thing an origin names, there before the run; an item or a report is written by its own Given."""
    lay, n = layout.located(step.repo), name[1:]
    if (k, name) in facts(step)["written"]:
        return
    facts(step)["written"].add((k, name))
    if k == "quote":
        _write(lay.quotes / ("%s.md" % n), _module("backlog_handlers_links").QUOTE % (CONTEXT, n, n))
    elif k == "batch":
        _batch(step, n)
    elif k == "review finding":
        _batch(step, "9")
        cited = facts(step)["cites"].get(name)
        finding = batch_findings.Finding("f%s" % n, "Minor", "observation", "A fault", B.ident(cited) if cited else None,
                                         None, "What is wrong.")
        review = batch_findings.Review(1, "batch-9", "review/%s/batch-9/review-1" % CONTEXT, "none", "a" * 40, "a..b",
                                       "clean", "Good.", [finding])
        _write(lay.batches / "9" / "review-1.md", batch_findings.render(review))
    elif k == "observation":
        W.observation(step.repo, name)
    elif k == "context request":
        _write(lay.requests / ("q%s.md" % n), _module("world_nodes").node_text("request", "q%s" % n, "open", None))
    elif k in ("job", "slice"):
        job = "job-%s" % name
        product = {"id": "ex.com/prod", "purpose": "Notes kept.", "actors": ["the writer"], "jobs": {job: {
            "actors": ["the writer"], "statement": "When a note is due, the writer wants to keep it, so they can read it.",
            "needs": []}}}
        if k == "slice":
            product["slices"] = {"slice-%s" % name: {"job": job, "use_case": "notes.add", "context": CONTEXT}}
        _write(lay.product, product_store.render(product))


def write_all(step):
    """What the Givens said, written: each origin's thing and each item's header."""
    known = facts(step)
    after = THROUGH
    for origin, others in known["leads"].items():     # o2 names i70, which has o3, which names i71, which has o4
        for at, other in zip([origin, *others], others):
            known["names"][at] = ("item", "i%d" % after)
            known["of"][("item", "i%d" % after)] = other
            B.write_item(step, "i%d" % after)
            after += 1
    for origin in known["given"]:
        if origin not in known["absent"]:
            write_thing(step, *known["names"].get(origin, ("quote", "q4%s" % origin[1:])))
    for (_, name), origin in known["of"].items():
        B.write_item(step, name, origin=ident(step, origin))


def run(step, *args):
    write_all(step)
    step.context["texts_before"] = {rel: (step.repo / rel).read_text() for rel in step.context.get("items", {}).values()
                                    if (step.repo / rel).is_file()}
    B.run_work(step, *args)


@first("GivenK", "origin")
def given_origin(step):
    facts(step)["given"].append(step.names[0])


@first("GivenK", "quote", "review finding", "batch", "observation", "job", "slice")
def given_thing(step):
    """A thing by its name, written once an origin names it."""


@first("GivenDoesNot", "exist")
def given_absent(step):
    """An origin whose thing is written nowhere; an item with no file."""
    (k, name), = parts(step)
    if k == "origin":
        facts(step)["absent"].add(name)
        return
    rel = step.context.setdefault("items", {}).setdefault(name, "%s/%s.md" % (B.BACKLOG, B.ident(name)))
    (step.repo / rel).unlink(missing_ok=True)


@first("GivenDoes", "name", "names")
def given_names(step):
    (_, origin), thing = parts(step)
    facts(step)["names"][origin] = thing


@first("GivenDoes", "has", "have")
def given_has(step):
    """`the item i1 has the origin o2`: the last one said is the item's."""
    thing, (k, origin) = parts(step)
    if k != "origin":
        return False
    facts(step)["of"][thing] = origin


@first("GivenDoes", "cite", "cites")
def given_cites(step):
    (_, finding), (_, item) = parts(step)
    facts(step)["cites"][finding] = item


@first("GivenDoes", "lead back", "leads back", "lead back to", "leads back to")
def given_leads(step):
    (_, origin), (_, other) = parts(step)
    facts(step)["leads"].setdefault(origin, []).append(other)


@first("GivenDoesNot", "lead back", "leads back", "lead back to", "leads back to")
def given_not_leading(step):
    """A counter-example: the thing is there, and nothing leads to it."""


@first("WhenRuns", "`work idea`")
def work_idea(step):
    given = F.kind(dict(step.options)["`--origin`"])[1]
    run(step, "idea", "A new idea", "--origin", ident(step, given))


@first("WhenRuns", "`work link origin`")
def work_link_origin(step):
    (item,), (origin,) = (re.findall(r"\bthe %s ([a-z]\d+)\b" % k, step.text) for k in ("item", "origin"))
    for text in W.scenario_texts(step):     # a name the Thens alone give the item
        for later in re.findall(r"\bthe item (i\d+)\b", text):
            step.context["items"].setdefault(later, step.context["items"][item])
    step.context["linked"] = origin
    run(step, "link", "origin", "--item", B.ident(item), "--origin", ident(step, origin))


@first("WhenRuns", "`work merge`", "`work show`")
def work_other(step):
    """The Givens written, then the command run by the handler these share with the other scenarios."""
    write_all(step)
    step.context["texts_before"] = {rel: (step.repo / rel).read_text() for rel in step.context["items"].values()}
    return False


def _done(step):
    done = step.context["result"]
    assert done.returncode == 0, (step.text, done.stdout, done.stderr)
    return done.stdout


def _origins(step, name):
    """Every `origin:` line of the item's header."""
    return re.findall(r"(?m)^origin: (.+)$", B.item_file(step, name).read_text().split("\n---\n")[0])


def _written(step):
    """The origins of the items the run wrote."""
    return [found for rel in B.changed(step) if B.is_item_file(rel)
            for found in re.findall(r"(?m)^origin: (.+)$", (step.repo / rel).read_text())]


@first("ThenDoes", "name", "names")
def then_names(step):
    """`the origin o1 names the item i1`: of an item the run wrote; a refusal names the origin that does not exist, and
    nothing was written."""
    said = parts(step)
    if said[0][0] == "origin":
        _done(step)
        facts(step)["names"][said[0][1]] = said[1]
        assert ident(step, said[0][1]) in _written(step), (step.text, _written(step))
        return None
    if said[-1][0] != "origin":
        return False
    done, wanted = step.context["result"], ident(step, said[-1][1])
    assert done.returncode == 1 and re.search(r"there is no \w+ %s\b" % wanted, done.stderr), (step.text, done.stderr)
    assert not B.changed(step), (step.text, B.changed(step))
    return None


@first("ThenDoes", "has", "have")
def then_has(step):
    """The item's header has the origin, and no other; `one origin`, the one the person linked."""
    said = parts(step)
    _done(step)
    k, origin = said[-1]
    if k != "origin":
        return False
    wanted = ident(step, origin or step.context["linked"])
    if B.item_rel(step.context, said[0][1]) is None:
        B.bind_written(step, said[0][1])
    assert _origins(step, said[0][1]) == [wanted], (step.text, wanted, _origins(step, said[0][1]))
    return None


@first("ThenDoesNot", "change")
def then_unchanged(step):
    """The origin of the successor is what it was: no Given names the origin the Thens do, which is that one."""
    _done(step)
    (thing, origin), = facts(step)["of"].items()
    rel = B.item_rel(step.context, thing[1])
    assert (step.repo / rel).read_text() == step.context["texts_before"][rel], step.text
    assert any(r != rel and B.is_item_file(r) for r in B.changed(step)), (step.text, B.changed(step))
    facts(step)["names"][parts(step)[-1][1]] = ("quote", "q4%s" % origin[1:])


@first("ThenDoes", "cite", "cites")
def then_cites(step):
    """The finding's record names the item still."""
    (_, finding), (_, item) = parts(step)
    _done(step)
    found = batch_findings.reviews(step.repo, "batch-9")[0].findings
    assert [f.item for f in found if f.fid == "f%s" % finding[1:]] == [B.ident(item)], (step.text, found)


@first("ThenPrints", "`work`")
@first("ThenPrintsNot", "`work`")
def then_returns(step):
    """The item on the first line; its origin under `origin:`, each it leads back to under `chain:`, in order."""
    k, name = F.kind(step.nps[0])
    out = _done(step)
    if k == "item":
        assert out.splitlines()[0] == step.context["says"][name], (step.text, out)
        return
    said, wanted = dict(re.findall(r"(?m)^  ([a-z ]+): (.*)$", out)), ident(step, name)
    if step.template == "ThenPrintsNot":
        assert not re.search(r"(?<![\w-])%s(?![\w-])" % wanted, out), (step.text, wanted, out)
        return
    chain = [each.split(' "')[0] for each in said.get("chain", said["origin"]).split(" <- ")]
    leads = [ident(step, o) for others in facts(step)["leads"].values() for o in others]
    assert wanted in chain, (step.text, wanted, out)
    if wanted in leads:
        assert chain[1:] == leads, (step.text, leads, chain)
    else:
        assert said["origin"].split(' "')[0] == wanted, (step.text, wanted, out)
