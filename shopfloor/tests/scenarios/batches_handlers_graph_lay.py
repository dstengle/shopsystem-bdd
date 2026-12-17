"""A ready item whose new line's scenario passes on the lay, of no graph or a member of one (batches r501, r502,
i1708): beside the ready item's line and its scenario that passes in the task's worktree (batches_handlers_xpass),
"no graph declaration holds the requirement r1" leaves the line of none (r501, readiness_world's line of work-queue);
"the graph declaration g1 holds the requirement r1" lays the domain-model fixture's specification, its module notes
declaring the graph of `notes.archive`, and gives the item a line of notebook whose group joins it (`graph: [g10
notes.archive]`, as `work line --graph` writes it), its scenario the one the batch's tests run (r502). r501's Thens
are r446's (the item reopened, the scenario named); r502's read the task's branch: the line laid, its id not in the
capability's `unbuilt:`, and the output naming it as built by the lay. The handlers are put first in their keys'
chains and take only the steps of these two scenarios."""
import re
import shutil
import sys

import backlog_items
import backlog_lines
import spec_modules
from plumbing import layout, plugin_home

B, T, F = (sys.modules[n] for n in ("shop_backlog_world", "shop_batches_world", "shop_world_four"))
four, parts = F.four, F.parts
BOTH = ("backlog", "batches")
TAGS = ("r501", "r502")
FIXTURE = layout.located(layout.located(plugin_home.PLACE).script_tests / "fixtures" / "domain-model").spec
OPERATION, CAPABILITY = "notes.archive", "notebook"
TITLE = "An active note archived is kept"
BLOCK = ("### %s\n\ngraph: [g10 %s]\n\n#### [g10] %s\n- [r10] While a note is `active`, when the person archives the "
         "note, the notes service shall keep the note." % (CAPABILITY, OPERATION, TITLE))


def first(template, term):
    """`four`, the handler put first in its key's chain."""
    def mark(fn):
        four(template, term, *BOTH)(fn)
        chain = F.CHAINS[(template, term)]
        chain.insert(0, chain.pop())
        return fn
    return mark


def mine(step):
    """r501 or r502, the tag of the step's scenario, else None."""
    found = sys.modules["vocab"].vocab4.requested.scenario(step.request.node)
    return next((t for t in TAGS if found is not None and t in found.tags), None)


@first("GivenK", "graph declaration")
def given_graph(step):
    """a graph declaration g1: the graph of `queue.run`, which the Given after it joins the requirement's group to."""
    return None if mine(step) == "r502" else False


@first("GivenDoes", "holds")
@first("GivenDoes", "hold")
def graph_holds(step):
    """the graph declaration g1 holds the requirement r1: the item's group joined to its operation once the world gives
    the item its line (`joined`); no graph declaration holds the requirement r1: nothing joined."""
    if not mine(step):
        return False
    if step.text.startswith("no graph declaration "):
        return None
    if [k for k, _ in parts(step)] != ["graph declaration", "requirement"]:
        return False
    step.context["graph_joined"] = True
    return None


def joined(step):
    """Under `work batch start`, the domain-model fixture's specification over the repository's, its module notes
    declaring the graph of `notes.archive`; the passing item given its line of notebook, its group joined to it; and,
    after every other hook, the batch's tests bound to that line's scenario of notebook's feature (`bound`)."""
    item = step.context.get("passing")
    if not item or not step.context.get("graph_joined"):
        return
    spec = layout.located(step.repo).spec
    shutil.copytree(FIXTURE, spec, dirs_exist_ok=True)
    path = spec_modules.path(step.repo, "notes")
    path.write_text(path.read_text().replace("\n```", "\ngraph %s\n```" % OPERATION))
    B.write_item(step, item, sections={"Requirements": BLOCK})
    if bound not in T.BEFORE_START:
        T.BEFORE_START.append(bound)


def bound(step):
    """The batch's tests, run in the task's worktree, bound to the item's scenario of notebook's feature."""
    if not step.context.get("graph_joined"):
        return
    parked = next(m for m in list(sys.modules.values())
                  if getattr(m, "__file__", None) and m.__file__.endswith("/batches_handlers_parked.py"))
    step.context["delivery"] = parked.bound_tests(step, None, TITLE)
    test = T.outside(step) / "passing" / "test_passing.py"
    test.write_text(test.read_text().replace("work-queue.feature", "%s.feature" % CAPABILITY))


T.BEFORE_START.append(joined)


def _laid(step):
    """(the task branch of the passing item, its ids as the lay gave them `<capability>#r<n>`)."""
    done = step.context["result"]
    assert done.returncode == 0, (step.text, done.stdout, done.stderr)
    item = step.context["passing"]
    found = backlog_items.find(step.repo, B.ident(item))
    ids = backlog_lines.ids(backlog_lines.read(found, found.name))
    assert ids, (step.text, "the item has no lines")
    branch = "%s-%s" % (T.batch_name(step, "b1"), B.ident(item))
    assert T.git(step, "branch", "--list", branch).strip(), (step.text, "no task of the item", done.stdout)
    return branch, ids


@first("ThenDoes", "set")
def sets_built(step):
    """the batches service sets the progress of the requirement r1 to `built`: the task's branch holds the line, its id
    not in its capability's `unbuilt:`, and the item is not given back."""
    if mine(step) != "r502":
        return False
    branch, ids = _laid(step)
    assert B.bare(step.values[-1]) == "built", step.text
    for ident in ids:
        capability, rid = ident.split("#")
        found = layout.located(step.repo)
        spec = T.git(step, "show", "%s:%s" % (branch, found.relative(found.capability(capability))))
        unbuilt = next((line for line in spec.splitlines() if line.startswith("unbuilt:")), "")
        assert "[%s]" % rid in spec, (step.text, branch, rid, spec)
        assert rid not in re.split(r"[\s\[\],]+", unbuilt), (step.text, branch, rid, unbuilt)


@first("ThenDoes", "name")
def names_requirement(step):
    """the batches service names the requirement r1: the opening names the line's id as built by the lay."""
    if mine(step) != "r502" or parts(step)[-1][0] != "requirement":
        return False
    _, ids = _laid(step)
    said = step.context["result"].stdout
    for ident in ids:
        assert re.search(r"%s\b.*built" % re.escape(ident), said), (step.text, ident, said)
