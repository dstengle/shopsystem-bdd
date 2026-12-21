"""Handlers of checking's rules held of a requirement no requirement group has (r248-r252, i1761), each a
`work_queue_world.local` that takes only a step of a scenario of one of their groups (`group`). The world is
checking_handlers_ungrouped's, written at the When: the domain-model fixture whose notebook (the capability c1) has every
requirement under its own heading and whose feature (f1) is generated from it, in which nothing violates a rule, then one
thing of it changed (`CHANGES`): in g234 a scenario with no tag is added to the feature (s1); in g235 the scenario of r2
(s1) is tagged with r3 too; in g236 the scenario of r6 (the requirement r1) is taken out; in g238 the requirement r1's
`graph:` line joins `notes.add` (the operation o1), whose graph no element declares; in g237 nothing is changed.

The When runs `spec check`; the Thens read its exit, its count and the rows it printed under the group's rule (`RULES`):
each thing named, bound by `NAMES`, is in its one row, and of g237 there is none."""
import re
import sys
from pathlib import Path

from plumbing import layout

W = sys.modules["shop_work_queue_world"]


def _ungrouped():
    """checking_handlers_ungrouped, the loaded handler module of that file, found when a step runs: whichever
    folder the handlers were loaded from (a task's worktree or the base checkout)."""
    return next(m for m in list(sys.modules.values())
                if (getattr(m, "__file__", None) or "").endswith("checking_handlers_ungrouped.py"))
RULES = {"r248": "v_s1", "r249": "v_s2", "r250": "v_s3", "r251": "v_s4", "r252": "v_graph_undeclared"}
ADDED = "A note is kept by hand"
NAMES = {"r248": {"s1": "notebook.feature:%s" % ADDED},
         "r249": {"s1": "notebook.feature:A note that carries a tag is archived when it is filed"},
         "r250": {"r1": "notebook#r6"},
         "r252": {"r1": "notebook#r1", "o1": "notes.add"}}
UNTAGGED = "\n  Scenario: %s\n    Given a note n1\n" % ADDED


def swapped(path, pattern, text):
    """The one match of `pattern` in the file replaced by `text`."""
    found, count = re.subn(pattern, lambda _: text, path.read_text(), flags=re.MULTILINE | re.DOTALL)
    assert count == 1, (pattern, count, path.read_text())
    path.write_text(found)


CHANGES = {"r248": lambda cap, feature: feature.write_text(feature.read_text().rstrip("\n") + "\n" + UNTAGGED),
           "r249": lambda cap, feature: swapped(feature, r"^  @r2$", "  @r2 @r3"),
           "r250": lambda cap, feature: swapped(feature, r"^  @r6\n.*?(?=^  @|\Z)", ""),
           "r251": lambda cap, feature: None,
           "r252": lambda cap, feature: swapped(cap, r"^serves: keep-notes$", "serves: keep-notes\ngraph: notes.add")}


def group(step):
    found = sys.modules["vocab"].vocab4.requested.scenario(step.request.node)
    if found is None or Path(found.feature.filename).stem != "checking":
        return None
    return next((t for t in found.tags if t in RULES), None)


def given(step):
    """Each Given of the groups: the world the When writes says it."""
    if group(step) is None:
        return False
    step.context["ungrouped_rule"] = group(step)


def runs(step):
    if group(step) is None or step.term != "`spec check`":
        return False
    _ungrouped().build(step)
    lay = layout.located(step.repo)
    CHANGES[group(step)](lay.capability(_ungrouped().NAME), lay.feature(_ungrouped().NAME))
    step.context["result"] = step.run("spec", "check")


def rows(step):
    """The rows `spec check` printed under the group's rule: the lines indented below its heading."""
    found, inside = [], False
    for line in step.context["result"].stdout.splitlines():
        if not line.startswith(" "):
            inside = line.split("  ")[0] == RULES[group(step)]
        elif inside:
            found.append(line.strip())
    return found


def ran(step):
    return group(step) is not None and "result" in step.context


def counted(step, count):
    out = step.context["result"].stdout
    assert re.search(r"^%d violations, \d+ warnings, 0 unresolved references, 0 file problems$" % count, out,
                     re.MULTILINE), out


def then_fails(step):
    """`the specification service fails this check`: the outcome `failed`, the one violation a row under the rule."""
    if not ran(step):
        return False
    done = step.context["result"]
    assert done.returncode == 1 and done.gave("failed") and len(rows(step)) == 1, (done.stdout, done.stderr)
    counted(step, 1)


def then_names(step):
    """`names the scenario s1` (the requirement r1, the operation o1): the row holds what the name is bound to;
    `names `v_s1``: the rule the row is under."""
    if not ran(step) or step.term != "name":
        return False
    if not step.names:
        assert step.nps == ["`%s`" % RULES[group(step)]] and rows(step), (step.nps, step.context["result"].stdout)
        return None
    wanted = NAMES[group(step)][step.names[-1]]
    assert any(re.search(re.escape(wanted) + r"(?![\w.])", row) for row in rows(step)), (wanted, rows(step))


def then_returns_none(step):
    """`does not return the requirement r2`, one that violates `v_s4`: no requirement has a row under it, and the check
    of the whole specification ended with nothing found."""
    if not ran(step) or group(step) != "r251":
        return False
    assert rows(step) == [], step.context["result"].stdout
    counted(step, 0)


for _template in ("GivenK", "GivenDoes", "GivenDoesNot", "GivenNo", "GivenK_A"):
    W.local(_template)(given)
W.local("WhenRuns")(runs)
W.local("ThenExitsErr")(then_fails)
W.local("ThenDoes")(then_names)
W.local("ThenPrintsNot")(then_returns_none)
