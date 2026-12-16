"""Handlers of features/work-structure.feature (i1680), each a `work_queue_world.local` that takes only a step of the
capability's scenarios (`mine`). The world is written at the When: a domain model of one module, `work`, whose work
objects are the item and the batch, the item with the lifecycle of its status (`open → closed`), the work relation
`holds → batch` and the derived relation `cites → batch`, beside the object `note`, no work object, that relates to
the item; and its vocabulary, the noun `item` with its meaning. The Givens name those (an instance stands for the
world's one of its kind: `THINGS`); this work structure page differs once a Given says so, the page holding another
text. The When runs `spec show work --json` with the options the request gives (`--write`, `--check`); the Thens
read what it returned, its text and the page it kept."""
import json
import sys

import spec_modules
from plumbing import layout, plugin_home

W = sys.modules["shop_work_queue_world"]
MEANING = "A piece of work kept as one file of the backlog."
MODEL = """---
id: module/example.org/fixture/work
kind: module
imports: []
---

# Work

## Purpose

The work a person keeps.

```model
object item
  attributes: title (text)
  lifecycle status: open → closed
  relations: holds → batch (many); cites → batch (many, derived)

object batch
  attributes: name (text)

object note
  relations: about → item (many)
```
"""
VOCABULARY = """---
id: vocabulary/example.org/fixture/work
kind: vocabulary
module: work
---

# The words of work

## Terms

- **item** (noun) → object item. %s Plural: items.
- **batch** (noun) → object batch. Items built together. Plural: batches.
- **hold** (verb, state) → relation item.holds. Forms: holds, held. Frame: <from> holds <to>.
""" % MEANING
STALE = "# The work structure\n\nAn older text.\n"
# what each instance of a kind stands for in the world
ARROW, DERIVED, DIAGRAM = ("item", "holds", "batch"), ("item", "cites", "batch"), ("item", "status")


def mine(step):
    return sys.modules["vocab"].vocab4.requested.capability(step.request.node) == "work-structure"


def page(repo):
    return plugin_home.in_tree(repo, plugin_home.DOCS / "work-structure.md")


def given(step):
    """The world holds what a Given says; this work structure page differs: written with another text at the When."""
    if not mine(step):
        return False
    if step.term == "differ":
        step.context["stale"] = True
    return None


def write(repo, stale):
    spec_modules.path(repo, "work").parent.mkdir(parents=True, exist_ok=True)
    spec_modules.path(repo, "work").write_text(MODEL, encoding="utf-8")
    words = layout.located(repo).vocabulary
    words.mkdir(parents=True, exist_ok=True)
    (words / "work.md").write_text(VOCABULARY, encoding="utf-8")
    if stale:
        page(repo).parent.mkdir(parents=True, exist_ok=True)
        page(repo).write_text(STALE, encoding="utf-8")


def when(step):
    if not mine(step) or not step.term.startswith("`spec show work"):
        return False
    write(step.repo, step.context.get("stale"))
    options = [o.strip("`") for o, _ in step.options]
    step.context["result"] = step.run("spec", "show", "work", *options, "--json")
    return None


def shown(step):
    """What `spec show work --json` returned."""
    done = step.context["result"]
    assert done.gave("returned") and "Traceback" not in done.stderr, done.stdout + done.stderr
    return json.loads(done.stdout)["content"]


def arrow(got, which):
    return {"from": which[0], "relation": which[1], "to": which[2]} in got["arrows"]


def drawn(got, which):
    return '  %s -->|"%s"| %s' % which in got["text"].splitlines()


def diagram(got):
    found = [d for d in got["state diagrams"] if (d["object"], d["lifecycle"]) == DIAGRAM]
    assert len(found) == 1 and "### The status of item" in got["text"], got
    return found[0]


def holds(got, kind):
    """The flowchart holds the work object or the arrow, the state diagram the transition, the term table the term."""
    if kind == "work object":
        assert got["work objects"] == ["item", "batch"], got["work objects"]
        assert '  item["item"]' in got["text"].splitlines() and "note" not in got["text"].split("## The lifecycles")[0]
    elif kind == "arrow":
        assert arrow(got, ARROW) and drawn(got, ARROW), got
    elif kind == "transition":
        assert diagram(got)["transitions"] == [["open", "closed"]], got
        assert '  state "open" as s0' in got["text"] and "  s0 --> s1" in got["text"], got["text"]
    elif kind == "term":
        assert {"term": "item", "meaning": MEANING} in got["terms"], got["terms"]
        assert "| item | %s |" % MEANING in got["text"].splitlines(), got["text"]
    else:
        return False


def then(step):
    """has, holds, is for: read off the work structure returned."""
    if not mine(step) or step.term not in ("has", "holds", "for", "write", "name") or "result" not in step.context:
        return False
    if step.term == "write":
        done = step.context["result"]
        assert done.gave("done"), done.stdout + done.stderr
        assert page(step.repo).is_file(), page(step.repo)
        return None
    if step.term == "name":
        done = step.context["result"]
        assert layout.located(step.repo).relative(page(step.repo)) in done.stderr, done.stderr
        return None
    got, kind = shown(step), sys.modules["shop_world_four"].kind(step.nps[-1])[0]
    if step.term == "holds":
        return holds(got, kind)
    if step.term == "for":
        if kind == "work relation":
            assert arrow(got, ARROW) and drawn(got, ARROW), got
        else:
            diagram(got)
        return None
    marks = {"flowchart": "```mermaid\nflowchart LR\n", "state diagram": "```mermaid\nstateDiagram-v2\n",
             "term table": "| term | meaning |\n| --- | --- |\n"}
    assert marks[kind] in got["text"], (kind, got["text"])
    return None


def prints(step):
    """`spec` prints the work structure: its text returned; does not return the arrow of the derived relation."""
    if not mine(step):
        return False
    got = shown(step)
    if step.template == "ThenPrintsNot":
        assert {"from": "item", "relation": "cites", "to": "batch"} in got["derived relations"], got
        assert not arrow(got, DERIVED) and not drawn(got, DERIVED) and "cites" not in got["text"], got["text"]
    else:
        assert got["text"].startswith("# The work structure\n"), got["text"]
    return None


def differs(step):
    """The work structure page does not differ from this work structure: the page as `spec show work` gives it now."""
    if not mine(step) or step.term != "differ":
        return False
    now = step.run("spec", "show", "work", "--json")
    assert now.gave("returned"), now.stderr
    assert page(step.repo).read_text(encoding="utf-8") == json.loads(now.stdout)["content"]["text"]
    return None


def failed(step):
    if not mine(step):
        return False
    done = step.context["result"]
    assert done.gave("failed") and page(step.repo).read_text(encoding="utf-8") == STALE, done.stderr
    return None


for template in ("GivenK", "GivenDoes", "GivenK_A"):
    W.local(template)(given)
W.local("WhenRuns")(when)
W.local("ThenDoes")(then)
W.local("ThenPrints")(prints)
W.local("ThenPrintsNot")(prints)
W.local("ThenDoesNot")(differs)
W.local("ThenExitsErr")(failed)
