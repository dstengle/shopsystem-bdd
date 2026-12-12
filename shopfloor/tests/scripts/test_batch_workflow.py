"""The batch workflow, plugin/workflows/batch.js (decision 0177, b1158): a Workflow tool script that drives a batch by
`work batch advance --json` in place of a driver agent; checked by reading it, as the skills' tests read their skills,
and building-a-batch starts it."""
import re

from batch_findings import OUTSIDE
from plumbing import plugin_home

SCRIPT = plugin_home.HOME / "workflows" / "batch.js"
SKILL = plugin_home.SKILLS / "building-a-batch" / "SKILL.md"


def text():
    return SCRIPT.read_text(encoding="utf-8")


def test_it_begins_with_a_pure_literal_meta():
    source = text()
    assert source.startswith("export const meta = {"), source[:80]
    meta = source[:source.index("\n}\n") + 2]
    assert re.search(r"(?m)^  name: '[a-z-]+',$", meta), meta
    assert re.search(r"(?m)^  description: '[^']+',$", meta), meta
    assert "${" not in meta and "`" not in meta and "args." not in meta, meta


def test_it_runs_advance_as_json_through_a_runner():
    source = text()
    assert "work batch advance ${B} --json" in source, "no advance command"
    assert re.search(r"await agent\(\s*`Run this from", source), "no runner agent"
    assert "JSON.parse(" in source and ".content" in source, "the advance envelope is not unwrapped"


def test_it_names_the_shipped_agent_types():
    source = text()
    for name in ("shopfloor:batch-implementer", "shopfloor:pr-reviewer"):
        assert name in source, name
        assert (plugin_home.AGENTS / (name.split(":")[1] + ".md")).is_file(), name


def test_it_branches_on_the_steps_advance_returns():
    source = text()
    for instruction in ("build task", "review change", "fix finding", "stop"):
        assert re.search(r"step\.instruction (?:===|!==) '%s'" % instruction, source), instruction


def test_it_stays_deterministic_on_resume():
    source = text()
    assert "Date.now" not in source and "Math.random" not in source


def test_building_a_batch_starts_it():
    skill = SKILL.read_text(encoding="utf-8")
    assert "workflows/batch.js" in skill and "Workflow tool" in skill, "building-a-batch does not start the workflow"


def test_it_concludes_a_review_from_the_reviewers_transcript_found_by_its_meta_file():
    source = text()
    review = source[source.index("async function review("):source.index("async function fix(")]
    assert "meta.json" in review and "'shopfloor:pr-reviewer'" in review, "the reviewer's meta file is not looked up"
    assert "work batch reviewed ${B} --reply" in review, "the review is not concluded from the transcript"
    assert "${B} review ${k} ${TAG}" in review, "the reviewer's description does not carry the run's tag"


def test_a_reply_outside_the_findings_form_has_a_fresh_reviewer_at_most_twice():
    """i1494 (batches r452, r454): the workflow cannot mend a reply in its reviewer's session, so it reviews afresh,
    each reviewer's description its own, and throws at a third refusal in a row or at one for another reason."""
    source = text()
    assert "const OUTSIDE = '%s'" % OUTSIDE in source
    body = source[source.index("async function review("):source.index("async function reviewOnce(")]
    assert "await reviewOnce(step, refused ? `${k} again ${refused}` : `${k}`)" in body, body
    assert "if (refused >= 2 || !why.includes(OUTSIDE)) throw new Error(" in body, body


def test_it_takes_a_run_tag():
    source = text()
    assert re.search(r"(?m)^const TAG = args\.tag\b", source), "no run tag"
    assert "tag}" in source[:source.index("\n}\n")], "the meta's whenToUse does not name the tag"


def test_it_writes_no_findings_file():
    source = text()
    assert "step['findings file']" not in source and "Write tool" not in source, "the script still saves a findings file"


def test_building_a_batch_passes_a_run_tag():
    skill = SKILL.read_text(encoding="utf-8")
    assert re.search(r"directives: <[^>]*>, tag: <[^>]*date and time>", skill), "building-a-batch passes no tag"


def test_it_runs_each_agent_on_the_model_its_step_names():
    """i1224: every agent a step dispatches runs on the step's `agent model`, the runner on the settings' runner."""
    source = text()
    for fn in ("build", "repair", "reviewOnce", "fix", "judge"):
        body = source[source.index("async function %s(" % fn):]
        body = body[:body.index("\n}\n")]
        assert "model: step['agent model']" in body, fn
    assert "model: RUNNER" in source and "['agent models']" in source, "the runner's model is not the settings'"
    assert "model: 'haiku'" not in source, "a runner's model is fixed"


def test_it_sends_a_fix_task_to_the_tasks_implementer():
    """i1239: a fix task goes to a batch-implementer in the task's worktree on the step's model, with the merge or the
    amend to make, never to the judge, and is told never to run work batch review nor the whole suite."""
    source = text()
    assert re.search(r"step\.instruction === 'fix task' && step\.task\) await settle\(step\)", source), "no fix task route"
    body = source[source.index("async function settle("):]
    body = body[:body.index("\n}\n")]
    assert "agentType: 'shopfloor:batch-implementer'" in body and "model: step['agent model']" in body, body
    assert "step['merge branch']" in body and "step['kept change']" in body, "the merge or the amend is not named"
    assert "never work batch review, never the whole suite" in body, "the fix may rerun the review"


def test_a_fix_task_that_merges_a_branch_says_a_feature_file_is_never_part_of_the_merge():
    """i1504: a merge that settles or regenerates a feature file is refused a second time (batches r379), so both
    texts of a fix task that merge a branch say to keep the own branch's version; the amend's and the failed tests'
    do not."""
    source = text()
    said = re.search(r"(?m)^const FEATURES = `(.*)`$", source)
    assert said, "no words on a feature file"
    assert "A feature file (a path under the features folder) is never part of the merge" in said[1], said[1]
    assert "do not settle, edit or generate one" in said[1] and "git merge --no-commit" in said[1], said[1]
    assert "git checkout HEAD -- <the feature file>" in said[1], said[1]
    body = source[source.index("async function settle("):]
    texts = re.findall(r"(?m)^ +[?:] `(.*)`;?$", body[:body.index("\n}\n")])
    assert len(texts) == 4, texts
    assert ["merge ${step['merge branch']}" in t for t in texts] == ["${FEATURES}" in t for t in texts] == [
        True, True, False, False], texts


def test_it_takes_a_question_in_the_implementers_own_words():
    """i1305: a reply whose report asks in its own words, a `QUESTION:` line or a report ending in a question that names
    no commit, is its open question, passed to the advance (`--question`), never dispatched as a build again."""
    source = text()
    asked = source[source.index("function asked("):]
    asked = asked[:asked.index("\n}\n")]
    assert "question(" in asked and "r.question" not in asked, "asked reads only the reply's question field"
    words = source[source.index("function ownQuestion("):]
    words = words[:words.index("\n}\n")]
    assert "QUESTION" in words and ".report" in words, "a QUESTION: line in the report is not read"
    assert "endsWith('?')" in words and "COMMIT.test(" in words, "a closing question with no commit is not read"
    assert re.search(r"(?m)^const COMMIT = /.*\[0-9a-f\]\{7,40\}.*/$", source), "no commit pattern"
    for fn in ("build", "repair", "fix"):
        body = source[source.index("async function %s(" % fn):]
        body = body[:body.index("\n}\n")]
        assert "return asked(" in body, fn


def test_no_agent_is_told_to_resume_the_batch_to_find_its_worktree():
    """i1491: a batch resumed forgets the corrections under way (batches r399), so each implementer finds its worktree
    with git worktree list, and a correction's is told how to make a lost one again on its item's branch."""
    source = text()
    assert "work batch resume" not in source
    for fn in ("function implementerBrief(", "async function repair(", "async function fix(", "async function settle("):
        body = source[source.index(fn):]
        body = body[:body.index("\n}\n")]
        assert "git worktree list\\`, run from ${ROOT}, prints" in body, fn
    fix = source[source.index("async function fix("):source.index("async function settle(")]
    assert "git worktree add <its folder> ${B}-${f.item}" in fix, "a lost worktree has no way back"


def test_it_ends_its_driving_run_whatever_it_stops_with():
    """i1472: the run's response names its driving run, ended once the loop stops or throws (batches r416); a first
    request refused before any step, as while another run holds the batch (r413), drives nothing."""
    source = text()
    assert "DRIVING = content['driving run']" in source, "the driving run is not read"
    assert "if (command && !content.instruction) throw" in source, "a refused run is driven on"
    assert source.index("await advance(round, [], RUN)") < source.index("\ntry {\n  while (step.instruction !== 'stop')")
    assert re.search(r"(?m)^\} finally \{\n  await endRun\(\)\n\}$", source), "the run is not ended when the loop throws"
    ending = source[source.index("async function endRun("):]
    assert "work batch end ${DRIVING}" in ending[:ending.index("\n}\n")], "no end command"
