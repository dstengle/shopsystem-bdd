"""The prompt of each agent operation of batches.run (decision 0193, i1388): a template per operation whose fixed words
are the batch workflow's (workflows/batch.js), so that a change to one shows, each filled with the things of its next
request and the refusal, errors included, of the node run it follows, and ending by asking for the reply in
prose and for its outcome, reason and question."""
import re
import string

import langgraph_prompts as lp
from plumbing import plugin_home

WORKFLOW = plugin_home.HOME / "workflows" / "batch.js"
RUN = {"batch": "batch-7", "task": "t2", "item": "i9", "branch": "batch-7-i9"}


def workflow_text():
    """batch.js's source as its template literals read: escaped backticks and newlines unescaped."""
    return WORKFLOW.read_text(encoding="utf-8").replace("\\`", "`").replace("\\n", "\n")


def test_every_template_s_fixed_words_are_the_batch_workflow_s():
    text = workflow_text()
    for name, template in {**lp.PROMPTS, "rules": lp.PROMPT_RULES, "brief": lp.PROMPT_BRIEF,
                           "lint": lp.PROMPT_LINT, "features": lp.PROMPT_FEATURES}.items():
        for fixed, *_ in string.Formatter().parse(template):
            for part in re.split(r"\n\n", fixed):
                assert part in text, "%s: %r is not batch.js's text" % (name, part)


def filled(operation, request, because=None, **given):
    return lp.prompt_of(operation, dict(RUN, operation=operation, **request), because, "/ctx", "python3 /s/shop",
                        "- directive-1: go on", **given)


def test_a_build_is_asked_as_the_workflow_s_implementer_brief():
    said = filled("implementers.build", {"batch brief": "/b/brief.md"})
    assert said.startswith("You build task t2 of batch-7: item i9, branch batch-7-i9. Your brief is the batch brief "
                           "at /b/brief.md: read it")
    assert "Work from the base checkout /ctx unless told a worktree." in said and "- directive-1: go on" in said
    assert "Every commit ends with `Item: i9`." in said and said.endswith(lp.PROMPT_REPLY)


def test_a_build_runs_the_brief_s_lint_command_in_its_worktree():
    """The build runs its task's lint command as the brief gives it, rooted at its worktree, never in the base
    checkout (i1432)."""
    said = filled("implementers.build", {"batch brief": "/b/brief.md"})
    assert "run your task's lint command as the brief gives it" in said
    assert "--root <your worktree> --base <the batch's base>" in said and "never the base checkout" in said


def test_a_repair_a_settle_and_a_correction_run_the_lint_command_against_the_batch_s_base():
    """i1438: a repair after a refused finish, a settle after a refused submit and a correction run the task's lint
    command as the build's does, against the batch's base, not the task's lay commit, and never the base checkout."""
    finish = {"node": "batches.finish", "outcome": "refused", "reason": "chore breaking", "errors": []}
    submit = dict(finish, node="batches.submit", reason="breaking scenario")
    for operation, because in (("implementers.repair", finish), ("implementers.repair", submit),
                               ("implementers.correct", None)):
        said = filled(operation, {"review finding": "f3", "batch brief": "/b/brief.md"}, because)
        assert "run your task's lint command as the brief gives it" in said, (operation, because)
        assert "--root <your worktree> --base <the batch's base>" in said, (operation, because)
        assert "not the task's lay commit, and never the base checkout" in said, (operation, because)


def test_a_repair_after_a_refused_finish_names_the_refusal_and_its_errors():
    because = {"node": "batches.finish", "outcome": "refused", "reason": "chore breaking",
               "errors": [{"reason": "chore breaking", "names": ["check:make lint", "test:tests/a.py::t"]}]}
    said = filled("implementers.repair", {"file": ["a.py"], "kept change": "abc1234"}, because)
    assert said.startswith("Task t2 of batch-7 (item i9, branch batch-7-i9) was built, but `work batch done` refused "
                           "it:\n\nchore breaking\n- chore breaking: check:make lint, test:tests/a.py::t")
    assert 'Failed tests: ["tests/a.py::t"]' in said and "The batch brief is" not in said


def test_a_repair_says_its_refused_finishes_and_names_failed_tests_only_as_tests():
    because = {"node": "batches.finish", "outcome": "refused", "reason": "chore breaking",
               "errors": [{"reason": "chore breaking", "names": ["check:make lint"]}]}
    said = filled("implementers.repair", {"file": ["chore/a.py"], "refused finish": 2, "batch brief": "/b/brief.md"},
                  because)
    assert "refused it (2 times in a row for this reason; a third parks the item):" in said
    assert "Failed tests: []" in said and "The batch brief is /b/brief.md." in said
    broke = dict(because, reason="breaking scenario", errors=[{"reason": "breaking scenario", "names": [
        "scenario:t.py::s", "failure:E  assert 1 == 2"]}])
    said = filled("implementers.repair", {"file": [], "scenario": ["t.py::s"], "refused finish": 1}, broke)
    assert 'Failed tests: ["t.py::s"]' in said and "E  assert 1 == 2" in said and "times in a row" not in said


def test_a_repair_after_a_refused_submit_settles_by_its_reason():
    conflict = {"node": "batches.submit", "outcome": "refused", "reason": "conflicting kept change", "errors": []}
    said = filled("implementers.repair", {"branch": "batch-7-i3", "file": ["x.py", "y.py"]}, conflict)
    assert said.startswith("You fix task t2 of batch-7 (item i9, branch batch-7-i9) in its worktree")
    assert "Its branch conflicts with batch-7-i3 in x.py, y.py: merge batch-7-i3 into batch-7-i9" in said
    uncited = dict(conflict, reason="kept change citing no item")
    said = filled("implementers.repair", {"kept change": "abc1234", "file": []}, uncited)
    assert "The commit abc1234 on batch-7-i9 cites no item of the batch" in said
    said = filled("implementers.repair", {"kept change": "abc1234", "file": [], "branch": "batch-7-i3"}, uncited)
    assert said.startswith("You fix task t2 of batch-7 (item i9, branch batch-7-i9) in its worktree")     # r359
    assert ("The commit abc1234 on batch-7-i9 cites no item of the batch and came in through its merge of batch-7-i3"
            in said and "merge batch-7-i3 as it now stands" in said)
    breaking = dict(conflict, reason="breaking scenario",
                    errors=[{"reason": "breaking scenario", "names": ["scenario:pkg/f.py::s"]}])
    said = filled("implementers.repair", {"file": ["pkg/f.py"]}, breaking)
    assert 'fix the failed tests ["pkg/f.py::s"]' in said


def test_a_repair_that_merges_a_branch_says_a_feature_file_is_never_part_of_the_merge():
    """i1504: a merge that settles or regenerates a feature file is refused a second time (batches r379), so both
    prompts that merge a branch say to keep the own branch's version, and how; no other repair's does."""
    conflict = {"node": "batches.submit", "outcome": "refused", "reason": "conflicting kept change", "errors": []}
    uncited = dict(conflict, reason="kept change citing no item")
    merged = {"branch": "batch-7-i3", "file": ["x.py"], "kept change": "abc1234"}
    for because in (conflict, uncited):
        said = filled("implementers.repair", merged, because)
        assert "A feature file (a path under the features folder) is never part of the merge" in said, because
        assert "do not settle, edit or generate one" in said and "`git merge --no-commit`" in said, because
        assert "`git checkout HEAD -- <the feature file>`" in said, because
    assert "settle each file but a feature file so both" in filled("implementers.repair", merged, conflict)
    for because in (uncited, dict(conflict, reason="breaking scenario")):
        assert "feature file" not in filled("implementers.repair", {"kept change": "abc1234"}, because), because


def test_a_correction_names_its_finding_and_a_review_its_brief_alone():
    said = filled("implementers.correct", {"review finding": "f3"})
    assert said.startswith("A review of batch-7's pull request left finding f3 open on item i9. Its full text is in "
                           "the newest review record under /ctx/.shop/batches/7/ (review-<k>.md).")
    assert '--trailer "Item: i9" --trailer "Finding: f3"' in said
    assert "`git worktree list`, run from /ctx, prints it" in said
    assert "work batch resume" not in said      # it would forget the corrections under way (batches r399, i1486)
    assert filled("reviews.review", {}, brief="/ctx/review/brief.md") == "/ctx/review/brief.md"
    assert filled("reviews.review", {}) is None and filled("measurement.conduct", {}) is None


def test_no_implementer_prompt_resumes_the_batch_to_find_its_worktree():
    """i1491: a batch resumed forgets the corrections under way (batches r399), so every implementer prompt finds its
    worktree with git worktree list, run from the base checkout."""
    finish = {"node": "batches.finish", "outcome": "refused", "reason": "chore breaking", "errors": []}
    submit = dict(finish, node="batches.submit", reason="breaking scenario")
    for operation, because in (("implementers.build", None), ("implementers.repair", finish),
                               ("implementers.repair", submit), ("implementers.correct", None),
                               ("implementers.look at", submit)):
        said = filled(operation, {"review finding": "f3", "batch brief": "/b/brief.md"}, because)
        assert "work batch resume" not in said, (operation, because)
        assert "`git worktree list`, run from /ctx, prints" in said, (operation, because)


def test_a_correction_says_how_a_lost_worktree_is_made_again():
    """i1491: a correction whose worktree is not listed makes it again at its folder, on its item's branch."""
    said = filled("implementers.correct", {"review finding": "f3"})
    assert "When it is not listed, or is listed as prunable" in said and "its branch batch-7-i9 still holds" in said
    assert "`git worktree prune`, then `git worktree add <its folder> batch-7-i9`" in said
    assert "its folder batch-7-t<k> beside the batch's other worktrees" in said
    assert "t<k> the item's task in /ctx/.shop/batches/7/plan.md" in said


def test_every_implementer_prompt_names_what_its_node_s_grants_allow():
    """i1419: one python3 or git command a call, no compound command, no cd, files through Read, Grep, Glob, Edit and
    Write; a review's prompt is its brief alone."""
    refused = {"node": "batches.finish", "outcome": "refused", "reason": "chore breaking", "errors": []}
    submit = dict(refused, node="batches.submit", reason="breaking scenario")
    for operation, because in (("implementers.build", None), ("implementers.repair", refused),
                               ("implementers.repair", submit), ("implementers.correct", None),
                               ("implementers.look at", submit)):
        said = filled(operation, {"review finding": "f3"}, because)
        assert lp.PROMPT_TOOLS in said, operation
    assert "one python3 or git command a call" in lp.PROMPT_TOOLS and "no cd" in lp.PROMPT_TOOLS
    assert "Read, Grep and Glob" in lp.PROMPT_TOOLS and "Edit and Write" in lp.PROMPT_TOOLS
    assert filled("reviews.review", {}, brief="/ctx/review/brief.md") == "/ctx/review/brief.md"


def test_an_implementer_prompt_says_an_argument_with_a_backtick_or_a_dollar_is_single_quoted():
    """i1442: the python3 grant denies a double-quoted argument holding a backtick or $( as a command substitution,
    so the prompt teaches single quotes, a single quote inside as '\\''."""
    assert "backtick or a dollar sign" in lp.PROMPT_TOOLS and "in single quotes" in lp.PROMPT_TOOLS
    assert "'\\''" in lp.PROMPT_TOOLS and "never double quotes" in lp.PROMPT_TOOLS
    assert lp.PROMPT_TOOLS in filled("implementers.build", {})


def test_a_look_at_is_asked_as_the_workflow_s_judge_of_its_look_at_failure_step():
    """r374 (i1417): the failed tests of no item, each one's failure, the batch's workspace and the batch brief, as
    work batch advance's `look at failure` step gives them to batch.js's judge; its reply done or failed."""
    submit = {"node": "batches.submit", "outcome": "refused", "reason": "breaking scenario", "errors": []}
    said = filled("implementers.look at", {"scenario": ["t.py::s"], "failure": ["E  assert 1 == 2"],
                                           "workspace": "/w/batch-7", "batch brief": "/b/brief.md"}, submit)
    assert said.startswith("You settle one step of batch-7 that needs a judgement: you fix the failed tests it names "
                           "in the workspace it gives")
    assert '"instruction": "look at failure"' in said and '"failed tests": [\n    "t.py::s"' in said
    assert "E  assert 1 == 2" in said and '"workspace": "/w/batch-7"' in said and "/b/brief.md" in said
    assert said.endswith(lp.PROMPT_LOOKED) and "give your outcome" in lp.PROMPT_LOOKED and "`failed`" in lp.PROMPT_LOOKED


def test_a_look_at_never_submits_and_replies_done_or_failed():
    """i1422: the look at fixes the failed tests in the workspace it is given and runs only those, never work batch
    review nor the whole suite, never submits (the driver submits again, r371), and replies done or failed; it no
    longer points at building-a-batch's steps 5-7, which lead to work batch review."""
    submit = {"node": "batches.submit", "outcome": "refused", "reason": "breaking scenario", "errors": []}
    said = filled("implementers.look at", {"scenario": ["t.py::s"], "workspace": "/w/batch-7"}, submit)
    assert "never work batch review, never the whole suite" in said and "never submit the batch" in said
    assert "steps 5-7" not in said and "building-a-batch" not in said and "work batch park" not in said
    assert "the driver submits it again" in said and said.endswith(lp.PROMPT_LOOKED)


def test_a_look_at_commits_its_fix_on_the_branch_of_a_task():
    """i1433: the look at commits its fix on the branch of the task whose change it fixes (the first task's when
    none), in that task's worktree, never only in the batch's workspace, over which the next submit rebuilds and merges
    the tasks' branches; i1434: an edit left uncommitted there is discarded."""
    submit = {"node": "batches.submit", "outcome": "refused", "reason": "breaking scenario", "errors": []}
    said = filled("implementers.look at", {"scenario": ["t.py::s"], "workspace": "/w/batch-7"}, submit)
    assert "commit your fix on the branch of the task whose change it fixes (the first task's when none)" in said
    assert "in that task's worktree (`git worktree list`, run from /ctx, prints it)" in said
    assert "never only in the batch's workspace" in said and "rebuilds over the batch's workspace and merges the tasks' branches into it" in said
    assert "any edit you leave uncommitted in the batch's workspace is discarded" in said      # i1434


def test_a_build_fixes_a_mismatch_its_change_made_on_its_branch_before_done():
    """i1433: a builder that sees a mismatch its own change made (a contract test such as test_adapter_cli_check)
    fixes it on its branch before replying done, as batch.js's implementerBrief says."""
    said = filled("implementers.build", {"batch brief": "/b/brief.md"})
    fix = ("A mismatch your own change made (a contract test such as test_adapter_cli_check failing) you fix on your "
           "task's branch before you reply done.")
    assert fix in said and fix in workflow_text()
