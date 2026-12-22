"""Handlers of checking's scenarios of the aggregates and the use cases the domain model declares (r204-r216, r246,
r264, r265; i1598-i1600, i1604, i1607, i1884), each a `work_queue_world.local` that takes only a step of a scenario of one of their groups (`group`). The world is the
domain-model fixture's spec (tests/scripts/fixtures/domain-model/: the notes service, its objects note and tag), the
notes module holding the group's model lines too (`WORLDS`), written at the When: an aggregate a1 (the note) that holds
the element e1, a shelf no model declares in g204 and the tag elsewhere; a second one, a2 (a shelf), that holds the tag
in g205; a use case u1 of an operation o1, `notes.shelve`, which the notes service does not declare, in g206 and
`notes.label` elsewhere, with a second one of it in g207; in g208 and g209 no aggregate at all; in g211 an
aggregate named after a shelf (the root) no model declares; and in g212 the aggregate's use case `notes.archive`, which
removes the tag, and the requirement r1 the When writes into the notebook (`RESTATING`), which says what its
derived requirement d1 says; in g213 a link the operation `notes.label` takes none of, which the vocabulary has no word
for, so that its derived requirement d1 has no parse; in g214 a reason r1 of `notes.archive`, "note outside the tag",
which the derived requirement d1 alone gives; and in g215 a relation of the note to the note, marked derived, that the
vocabulary has no word for, so that a requirement it gave would have no parse; in g216 and g217 (i1607) the feature f1
is notebook's as `features generate` writes it, the scenario of the derived requirement d1 in it (`TAGGED`), and in g217
the scenario s1 too (`STALE`), tagged with a name no derived requirement has; in r264 and r265 (i1884) the use case u1 is a query, of `notes.read`, an
operation written with its word at the When (`READ`) that no requirement written requests, and in r265 the requirement r1 says what d1, the refusal of a note that
does not exist, says. The file's name
comes after checking_handlers_annotate's, which takes a Given of an operation and is tried after it.

The Givens say only what the world is; the When runs `spec check`; the Thens read its exit and the rows it printed
under the group's rule (`RULES`): each thing named, bound by `NAMES`, is in one of its rows."""
import shutil
import sys
from pathlib import Path

from plumbing import layout, plugin_home

W = sys.modules["shop_work_queue_world"]
FIXTURE = layout.located(layout.located(plugin_home.PLACE).script_tests / "fixtures" / "domain-model")
FENCE = "```model\n"
HOLDS = "aggregate note\n  holds: tag\n"
WORLDS = {"r204": "aggregate note\n  holds: tag; shelf\n",
          "r205": HOLDS + "object shelf\naggregate shelf\n  holds: tag\n",
          "r206": HOLDS + "use case notes.shelve: adds tag\n",
          "r207": HOLDS + "use case notes.label: adds tag\nuse case notes.label: removes tag\n",
          "r208": "use case notes.label: adds tag\n",
          "r209": "use case notes.label: removes tag\n",
          "r210": "aggregate tag\n  holds: note\nuse case notes.add: adds note\n",
          "r211": "aggregate shelf\n  holds: tag\n",
          "r212": "aggregate tag\n  holds: note\nuse case notes.archive: removes note\n",
          "r213": "object link\n" + HOLDS.replace("tag", "link") + "use case notes.label: removes link\n",
          "r214": "aggregate tag\n  holds: note\nuse case notes.archive: removes note\n",
          "r215": "aggregate tag\n  holds: note\nuse case notes.archive: removes note\n",
          "r216": "aggregate tag\n  holds: note\nuse case notes.archive: removes note\n",
          "r246": "aggregate tag\n  holds: note\nuse case notes.archive: removes note\n",
          "r264": "use case notes.read: reads note\n",
          "r265": "use case notes.read: reads note\n"}
TAGGED = "  @tag/presence/notes.archive\n"     # what the feature of notebook holds of d1 in g216 and g217
STALE = """
  @tag/presence/notes.label
  Scenario: Refused when the person labels a note that no tag holds
    Given a note n1
    When the person labels the note n1
    Then the notes service refuses this request
"""
ARCHIVE = "  operation archive(note)  outcomes: done\n"
CARRIES = "  relations: carries → tag (many)\n"
READ = ARCHIVE + "  operation read(note, tag)  outcomes: returned → the note | " \
                 "refused: note that does not exist, tag outside the note\n"
READ_WORD = "- **read** (verb, action) → operation notes.read. Forms: reads, read. Frame: <actor> reads <note>.\n"
REWRITTEN = {"r264": (ARCHIVE, READ), "r265": (ARCHIVE, READ),
             "r214": (ARCHIVE, ARCHIVE.replace("done", "done | refused: note outside the tag")),      # r1
             "r215": (CARRIES, CARRIES.replace("\n", "; follows → note (many, derived)\n"))}
# a requirement of the same logical form as the derived `tag/presence/notes.archive`, in the notebook's last group
RESTATING = """### [r10] A note no tag holds is not archived
If the person archives a note that no tag holds, then the notes service shall refuse the request and name the
  note.
"""
# r1 of r265, of the logical form of the derived `note/absence/notes.read/note`
RESTATING_READ = """### [r10] A note that does not exist is not read
If the person reads a note that does not exist, then the notes service shall refuse the request and name the
  note.
"""
RULES = {"r204": "v_aggregate_undeclared", "r205": "v_aggregate_shared", "r206": "v_use_case_no_operation",
         "r207": "v_use_case_twice", "r208": "v_use_case_adds_unheld", "r209": "v_use_case_removes_unheld",
         "r211": "v_aggregate_rootless", "r212": "v_restates_derived",
         "r213": "v_derived_unparsed", "r246": "v_s1", "r265": "v_restates_derived"}
NAMES = {"r204": {"a1": "aggregate note", "e1": "shelf"},
         "r205": {"e1": "tag"},
         "r206": {"u1": "use case notes.shelve", "o1": ", notes.shelve"},
         "r207": {"o1": "notes.label"},
         "r208": {"u1": "use case notes.label", "e1": "tag"},
         "r209": {"u1": "use case notes.label", "e1": "tag"},
         "r211": {"a1": "aggregate shelf"},
         "r212": {"r1": "notebook#r10", "d1": "tag/presence/notes.archive"},
         "r213": {"d1": "note/presence/notes.label"},
         "r246": {"s1": "Refused when the person labels a note that no tag holds"},
         "r265": {"r1": "notebook#r10", "d1": "note/absence/notes.read/note"}}


def group(step):
    found = sys.modules["vocab"].vocab4.requested.scenario(step.request.node)
    if found is None or Path(found.feature.filename).stem != "checking":
        return None
    return next((t for t in found.tags if t in WORLDS), None)


def given(step):
    """Each Given of the groups: the world the When writes says it."""
    if group(step) is None:
        return False
    step.context["aggregates"] = group(step)


def runs(step):
    """`the person validates this specification`: `spec check` in the fixture's spec and features, the group's lines in
    its notes module, and no CLI contract (its program is not here), so that the lines alone can fail it."""
    if group(step) is None or step.term != "`spec check`":
        return False
    import spec_modules
    lay = layout.located(step.repo)
    shutil.copytree(FIXTURE.spec, lay.spec, dirs_exist_ok=True)
    shutil.copytree(FIXTURE.features, lay.features, dirs_exist_ok=True)
    shutil.rmtree(lay.adapter_contracts)
    model = next(p for p in spec_modules.files(step.repo) if p.stem == "notes")
    assert FENCE in model.read_text(), model.read_text()
    model.write_text(model.read_text().replace(FENCE, FENCE + WORLDS[group(step)], 1))
    if group(step) in REWRITTEN:
        written, rewritten = REWRITTEN[group(step)]
        assert written in model.read_text(), model.read_text()
        model.write_text(model.read_text().replace(written, rewritten, 1))
    more = {"r212": RESTATING, "r265": RESTATING_READ}.get(group(step))
    if more:
        notebook = lay.capability("notebook")
        notebook.write_text(notebook.read_text().rstrip("\n") + "\n" + more)
    if group(step) in ("r264", "r265"):
        words = lay.vocabulary / "notes.md"
        words.write_text(words.read_text() + READ_WORD)
    if group(step) in ("r216", "r246"):
        import features_generate
        text = features_generate.generate(step.repo, lay.capability("notebook"))
        assert text.count(TAGGED) == 1, text
        lay.feature("notebook").write_text(text + (STALE if group(step) == "r246" else ""))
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


def then_fails(step):
    """`the specification service fails this check`: `spec check` exits with an error, one row under the rule."""
    if not ran(step):
        return False
    done = step.context["result"]
    assert done.returncode != 0 and len(rows(step)) == 1, (done.stdout, done.stderr)


def then_names(step):
    """`the specification service names the aggregate a1` (and the element e1, the use case u1, the operation o1): the
    row under the rule holds what the name is bound to."""
    if not ran(step) or step.term not in ("name", "names"):
        return False
    wanted = NAMES[group(step)][step.names[-1]]
    assert any(wanted in row for row in rows(step)), (wanted, step.context["result"].stdout)


def then_completes(step):
    """`the specification service completes this request`: `spec check` finds nothing."""
    if not ran(step):
        return False
    done = step.context["result"]
    assert done.returncode == 0, (done.stdout, done.stderr)


for _template in ("GivenK", "GivenDoes", "GivenDoesNot", "GivenNo", "GivenK_A"):
    W.local(_template)(given)
W.local("WhenRuns")(runs)
W.local("ThenExitsOk")(then_completes)
W.local("ThenExitsErr")(then_fails)
W.local("ThenDoes")(then_names)
