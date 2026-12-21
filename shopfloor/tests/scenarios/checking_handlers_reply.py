"""Handlers of checking's scenario of a port outcome a reply trigger is on (r125, b724), each a
`work_queue_world.local` that takes only a step of a scenario of its group (`mine`). The world is the domain-model
fixture (tests/scripts/fixtures/domain-model/: the notes service, its CLI contract and the notebook capability's core
lines) with the driven port `stock` beside it, written at the When: its operation `stock.reserve`, whose outcomes are
`done → the reservation` and `refused: no stock`; the notes module importing it; the core line notebook#r10 that asks the
stock service to reserve a note (`response-request`), and the core lines that handle each outcome by a reply trigger
(`reply-trigger`): notebook#r11 triggered on the stock service's completion of the request to reserve a note, and
notebook#r12 on its refusal of it. Its features are written by `features generate`.

Of a refusal's reason (`reply-reason`, r193-r194, i1229) `stock.reserve` is refused for two reasons, `no stock` and
`no quantity`, and notebook#r12 is on the refusal for `no stock` alone: with notebook#r13 on the one for `no quantity`
(g193) each refusal outcome is handled; without it (g194) the refusal for `no quantity` is not, which v_pb2 names.

The Givens say only what the world is. The When runs `spec check` (v_pb2 finds no outcome unhandled, v_m4 no reason
unstated); the Thens read its exit and what it names."""
import shutil
import sys
from pathlib import Path

from plumbing import plugin_home

W = sys.modules["shop_work_queue_world"]
ROOT = Path(__file__).resolve().parents[2]
FIXTURE = ROOT / "tests" / "scripts" / "fixtures" / "domain-model"
GROUPS = {"r125", "r193", "r194"}
REASONS = ("no stock", "no stock, no quantity")     # the refusal's reasons: g125's, those of a reply-reason group
SAYS = {"operation outcome": "stock.reserve refused: no quantity"}     # g194's outcome no line handles

MODEL = """---
id: module/example.org/fixture/stock
kind: port
imports: [notes]
---

# Stock

## Purpose

The stock the notes service reserves for a note through a driven port.

```model
object reservation kind of request
  relations: for → note (one)

service stock
  operation reserve(note, quantity)  outcomes: done → the reservation | refused: no stock
```
"""

VOCABULARY = """---
id: vocabulary/example.org/fixture/stock
kind: vocabulary
module: stock
---

# The words of stock

## Terms

- **reservation** (noun) → object reservation. Stock set aside for a note.
- **reserve** (verb, action) → operation stock.reserve. Forms: reserves, reserved. Frame: <actor> reserves <note>.
- **the stock service** (proper noun) → service stock.
"""

LINES = """
### [r10] A person who starts has a note reserved
When the person starts, the notes service shall reserve a note with the quantity `2`.

### [r11] A note whose reservation is completed is kept
When the stock service completes the request to reserve a note, the notes service shall keep the note.

### [r12] A note whose reservation is refused is kept
If the stock service refuses the request to reserve a note, then the notes service shall keep the note.
"""
STOCK = ("### [r12] A note whose reservation is refused is kept\nIf the stock service refuses the request to reserve a note with the `no stock` reason, then the notes "
         "service shall keep the note.\n")
QUANTITY = """
### [r13] A note whose reservation is refused for no quantity is kept
If the stock service refuses the request to reserve a note with the `no quantity` reason, then the notes service \
shall keep the note.
"""


def group(step):
    found = sys.modules["vocab"].vocab4.requested.scenario(step.request.node)
    if found is None or Path(found.feature.filename).stem != "checking":
        return None
    return next(iter(GROUPS & set(found.tags)), None)


def mine(step):
    return group(step) is not None


def given(step):
    """Each Given of the group: the world below says it; an outcome's name kept with what the output names it by."""
    if not mine(step):
        return False
    step.context["replied"] = True
    if step.kind in SAYS:
        step.context.setdefault("says", {}).update({name: SAYS[step.kind] for name in step.names})


def lines(step):
    """The notebook's lines of the group's world: g125's on the refusal, a reply-reason group's on its reasons."""
    if group(step) == "r125":
        return LINES
    said = LINES.replace(LINES[LINES.index("### [r12]"):], STOCK)
    return said + (QUANTITY if group(step) == "r193" else "")


def build(step):
    """The fixture copied into the repository, the port and the notebook's lines beside it, its features generated."""
    repo = step.repo
    if (repo / "spec" / "modules" / "stock.md").is_file():     # the second When's: built by the first
        return
    for part in ("spec", "features"):
        shutil.copytree(FIXTURE / part, repo / part, dirs_exist_ok=True)
    program = (FIXTURE / "notes_cli.py").read_text()
    (repo / "notes_cli.py").write_text(program.replace('Path(__file__).resolve().parents[4] / "scripts"',
                                                       repr(str(plugin_home.SCRIPTS))))
    spec = repo / "spec"
    (spec / "modules" / "stock.md").write_text(MODEL)
    (spec / "vocabulary" / "stock.md").write_text(VOCABULARY)
    notes = spec / "modules" / "notes.md"
    assert "imports: []\n" in notes.read_text(), notes.read_text()
    notes.write_text(notes.read_text().replace("imports: []\n", "imports: [stock]\n"))
    stock = notes.with_name("stock.md")     # the refusal's reasons of the group's world
    stock.write_text(stock.read_text().replace("refused: no stock", "refused: " + REASONS[group(step) != "r125"]))
    notebook = spec / "capabilities" / "notebook.md"
    notebook.write_text(notebook.read_text() + lines(step))
    index = spec / "index.md"
    row = "| notes | core | notebook |\n"
    assert row in index.read_text(), index.read_text()
    index.write_text(index.read_text().replace(row, row + "| stock | port | |\n"))
    step.context["generated"] = step.run("features", "generate")


def runs(step):
    if not mine(step) or step.term != "`spec check`":
        return False
    build(step)
    step.context["result"] = step.run("spec", "check")


def then_completes(step):
    """`the specification service completes this request`: `spec check` finds nothing, the features written."""
    if not mine(step) or "replied" not in step.context:
        return False
    done, generated = step.context["result"], step.context["generated"]
    assert done.returncode == 0, done.stdout + done.stderr
    assert generated.returncode == 0, generated.stdout + generated.stderr


for _template in ("GivenK", "GivenDoes", "GivenDoesNot", "GivenNo", "GivenK_A"):
    W.local(_template)(given)
W.local("WhenRuns")(runs)
W.local("ThenExitsOk")(then_completes)


def then_fails(step):
    """`the specification service fails this check` (g194)."""
    if not mine(step) or "replied" not in step.context:
        return False
    done = step.context["result"]
    assert done.returncode == 1, done.stdout + done.stderr


def then_names(step):
    """`the specification service names the operation outcome o2` (g194): a line of `spec check`'s output names it."""
    if not mine(step) or "replied" not in step.context or step.term != "name":
        return False
    done, said = step.context["result"], step.context["says"][step.names[0]]
    assert any(said in line for line in done.stdout.splitlines()), (said, done.stdout + done.stderr)


W.local("ThenExitsErr")(then_fails)
W.local("ThenDoes")(then_names)
