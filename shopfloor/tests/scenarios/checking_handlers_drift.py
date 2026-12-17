"""Handlers of checking's scenarios of drift between the vocabulary and the rest of the spec (r227-r230, i1682,
i1699), each a `work_queue_world.local` that takes only a step of its groups (`group`). The world is the domain-model
fixture's spec and features (the notes service) less its CLI contract, written at the When with the object `shelf`
added to the notes module and, by group:

- g230: no vocabulary entry of the shelf (the model object m1), and no noun of the one pack the index imports (the
  request pack, which the fixture's lines need) names it;
- g227: the shelf's noun entry, whose definition (l1) is only where a file lives;
- g228: the shelf's noun entry, whose definition (d1) names the id form `z<n>` (i1), which no id follows;
- g229: the shelf's noun entry (the term t1) committed, then the design-decision 0001-shelves (d1), whose `revises:`
  names it, committed after it.

The Givens say only what the world is; the When runs `spec check`; the Thens read its exit (0: a warning completes the
request) and the rows it printed under the group's rule (`RULES`): each thing named, bound by `NAMES`, is in one."""
import shutil
import sys
from pathlib import Path

from plumbing import layout, plugin_home

W = sys.modules["shop_work_queue_world"]
FIXTURE = layout.located(layout.located(plugin_home.PLACE).script_tests / "fixtures" / "domain-model")
FENCE, SHELF = "```model\n", "object shelf\n  attributes: name (text)\n\n"
RULES = {"g230": "w_unnamed_object", "g227": "w_location_definition", "g228": "w_unseen_id_form",
         "g229": "w_unrevised_term"}
NAMES = {"g230": {"m1": "shelf"}, "g227": {"t1": "shelf"}, "g228": {"t1": "shelf", "i1": "z<n>"},
         "g229": {"t1": "shelf", "d1": "0001-shelves"}}
GLOSS = {"g227": "A file under `.shop/shelves/`.",
         "g228": "A place notes are put away on, named by its id `z<n>`.",
         "g229": "A place notes are put away on."}
DECISION = ("---\nid: design-decision/example.org/fixture/domain-model/shelves\nkind: design-decision\n"
            "summary: \"A shelf holds notes put away.\"\ndate: 2026-12-16\nstatus: accepted\ntier: judgement\n"
            "revises: [shelf]\n---\n\n# Shelves hold notes put away\n\n## Decision\n\nA shelf holds notes put away.\n")


def group(step):
    found = sys.modules["vocab"].vocab4.requested.scenario(step.request.node)
    if found is None or Path(found.feature.filename).stem != "checking":
        return None
    return next((t for t in found.tags if t in RULES), None)


def given(step):
    """Each Given of the groups: the world the When writes says it."""
    return None if group(step) else False


def build(step, which):
    """The fixture's spec and features, the shelf in the notes module, its entry by the group; g229's decision
    committed after the entry."""
    lay = layout.located(step.repo)
    shutil.copytree(FIXTURE.spec, lay.spec, dirs_exist_ok=True)
    shutil.copytree(FIXTURE.features, lay.features, dirs_exist_ok=True)
    (lay.adapter_contracts / "cli.toml").unlink()     # no program here: the adapter rules do not apply
    import spec_modules
    model = next(p for p in spec_modules.files(step.repo) if p.stem == "notes")
    assert FENCE in model.read_text(), model.read_text()
    model.write_text(model.read_text().replace(FENCE, FENCE + SHELF, 1))
    if which in GLOSS:
        vocabulary = lay.vocabulary / "notes.md"
        vocabulary.write_text(vocabulary.read_text().rstrip("\n") + "\n- **shelf** (noun) → object shelf. %s\n" % (
            GLOSS[which]))
    if which == "g229":
        W.init(step.repo)
        lay.decisions.mkdir(parents=True, exist_ok=True)
        (lay.decisions / "0001-shelves.md").write_text(DECISION)
        W.init(step.repo)


def runs(step):
    if group(step) is None or step.term != "`spec check`":
        return False
    build(step, group(step))
    step.context["result"] = step.run("spec", "check")


def rows(step):
    """The rows `spec check` printed under the group's rule: the lines indented below its heading."""
    found, inside = [], False
    for line in step.context["result"].stdout.splitlines():
        if not line.startswith(" "):
            inside = line.removeprefix("warning ").split("  ")[0] == RULES[group(step)]
        elif inside:
            found.append(line.strip())
    return found


def ran(step):
    return group(step) is not None and "result" in step.context


def then_completes(step):
    """`the specification service completes this request`: `spec check` exits 0, the warning printed."""
    if not ran(step):
        return False
    done = step.context["result"]
    assert done.returncode == 0 and rows(step), (done.stdout, done.stderr)


def then_names(step):
    """`the specification service names the term t1` (the model object m1, the id form i1, the design-decision d1):
    a row under the group's rule holds what the name is bound to."""
    if not ran(step) or step.term not in ("name", "names"):
        return False
    wanted = NAMES[group(step)][step.names[-1]]
    assert any(wanted in row for row in rows(step)), (wanted, step.context["result"].stdout)


for _template in ("GivenK", "GivenDoes", "GivenDoesNot", "GivenNo", "GivenK_A"):
    W.local(_template)(given)
W.local("WhenRuns")(runs)
W.local("ThenExitsOk")(then_completes)
W.local("ThenDoes")(then_names)
