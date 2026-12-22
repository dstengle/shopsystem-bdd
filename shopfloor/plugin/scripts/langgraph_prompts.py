"""The prompt of each agent operation of batches.run in a graph `spec compile --target langgraph` writes (decision 0193,
i1388): a template per operation, first copied from the texts of the batch workflow that work batch advance drove
(retired with it, i1630). Embedded in the graph's source before langgraph_nodes' by langgraph_source, so that it
imports no module of the plugin.

implementers.build is asked as its build brief; implementers.repair as its `repair` after a refused
finish and as its `settle` after a refused submit (a branch to merge and its files, a kept change citing no item, held
through a merge of another task's branch to merge again, or failed tests, by the refusal's reason), failed tests of no
item with each one's failure and the batch brief (batches r460), those the tasks break together in words of its own
(`PROMPT_TOGETHER`, r461, i1560), and the tests of another context's context check as its `watched` (r566, i1840);
implementers.correct as its `fix` of the finding, which says how a lost worktree is
made again; settlers.settle as its `question` and the repair that follows it as its `answered`, with the question and
its answer (batches r536, r548, r549, i1815), the settler's own ending `PROMPT_SETTLER`, one on a review finding naming
it (`PROMPT_ON`, r557) and the correction that follows its `fix` with both (`PROMPT_ANSWERED`, r537, i1820); each its
worktree with git, for a batch resumed forgets the corrections under way (r399); reviews.review with the review
brief's path, the read-only tools its node grants and, its role the reviewer's, the slice rule (`prompt_slices`,
graph-runner r29), where a reviewer is asked again, with the brief its next request names; reviews.mend with the slips
of the reply it mends alone. Each is filled with the things of its next request (the batch, the task, the item, the branch, the
files, the kept change, the review finding, a repair's refused finishes in a row and the batch brief, its failed tests
only the scenarios and tests the refusal or the request names, i1407), the refusal, errors included, of the node run
it follows, the context folder and the person's live directives (`PROMPT_RULES`) and what the node's
grants allow (`PROMPT_TOOLS`, i1419: one python3 or git command a call, no cd, files through Read, Grep and Glob, Edit
and Write, files read in slices, i1444; each read-only tool granted, Read, Grep, Glob, grep, sed -n or head, named as
one to combine with others in one call, `prompt_lookups`, decision 0199), and ends by asking for the reply in prose
and for its outcome, reason and question (`PROMPT_REPLY`), which the agent's run holds to a schema (langgraph_reply). An operation with no template is prompted by the runtime's own text."""
import json

PROMPT_RULES = (
    "Work from the base checkout {root} unless told a worktree. Run `unset GH_TOKEN` before any git push or gh call. "
    "Never use git stash or Claude Code's memory. Run only your own scenarios and the tests your change reaches, never "
    "the whole suite: work batch done runs the tests a change reaches and work batch review the whole suite, and several "
    "agents run at once on one machine. The person's live directives apply to you:\n{directives}")
PROMPT_SLICES = (     # the slice rule (graph-runner r29), an implementer's in PROMPT_TOOLS
    "Keep your context small, reading files in slices: find the place with Grep (output_mode content with -n and -A, "
    "-B or -C context, or files_with_matches first), then Read only those lines with offset and limit; never Read a "
    "whole file over a few hundred lines.")     # i1444: whole-file Reads doubled a build's prompt
PROMPT_TOOLS = (     # what an implementer node's grants in the adapter's graph settings allow (i1419)
    "\n\nYour tools are granted narrowly, and any other call is denied: Bash only for one python3, git or npm command a "
    "call, or the read-only lookups your grants name below; no compound command (no &&, ;, | or a subshell) but one "
    "joining those lookups, and no cd (give absolute paths, and git -C <folder>); files read with the Read, Grep and "
    "Glob tools or those lookups and written with Edit and Write, never ls, cat, cp or another shell command your "
    "grants do not name. An argument holding a backtick or a dollar sign, as a specification line often does, is given "
    "in single quotes (a single quote inside it as '\\''), never double quotes, which the grant denies as a command "
    "substitution (i1442). python3 is the context's virtual environment's interpreter, first on your PATH. "
    "npm runs as `npm ci --ignore-scripts --prefix <folder>` and `npm run <script> --prefix <folder>` alone: never add a package or change a "
    "version, a package you miss is your open question. "
    + PROMPT_SLICES)
READ_ONLY = {"Read": "Read", "Grep": "Grep", "Glob": "Glob", "Bash(grep:*)": "grep", "Bash(sed -n:*)": "sed -n",
             "Bash(head:*)": "head"}     # each agent tool the runtime knows to only read files (decision 0199, f1):
#   each, granted, named in the prompt as a lookup to combine
SHELL = ("grep", "sed -n", "head")     # the shell lookups among them, joined by && in one Bash command
PROMPT_LOOKUPS = (
    "\n\nRead-only tools your grants allow: {names}. Combine several lookups in one call where several are known, so "
    "that one request covers them: {how}; never one lookup a call where several are known.")
PROMPT_TOOL_CALLS = "{tools} called side by side in one reply"
PROMPT_SHELL = ("{shell} joined by && in one Bash command (as grep -n 'def run' /abs/a.py && sed -n '120,160p' "
                "/abs/a.py && head -40 /abs/b.py)")


def said_all(names):
    """`names` as a list said in words: a, b and c."""
    return ", ".join(names[:-1]) + (" and " if len(names) > 1 else "") + names[-1]


def prompt_lookups(grants):
    """The text naming each read-only tool `grants` (a node's: {"allowed tools": [...]}) allows, the Read, Grep and
    Glob tools and the shell lookups grep, sed -n and head alike, as lookups to combine in one call (graph-runner r27,
    decision 0199); empty where it allows none."""
    names = [READ_ONLY[t] for t in (grants or {}).get("allowed tools") or [] if t in READ_ONLY]
    if not names:
        return ""
    tools, shell = [n for n in names if n not in SHELL], [n for n in names if n in SHELL]
    how = ([PROMPT_TOOL_CALLS.format(tools=said_all(tools))] if tools else []) + (
        [PROMPT_SHELL.format(shell=said_all(shell))] if shell else [])
    return PROMPT_LOOKUPS.format(names=said_all(names), how=", and ".join(how))


def prompt_slices(role):
    """The slice rule of a node whose binding has the reviewer role (graph-runner r29, i1469); empty for another's, an
    implementer's being in PROMPT_TOOLS."""
    return "\n\n" + PROMPT_SLICES if role == "reviewer" else ""


PROMPTS = {
    "build": (
        "You build task {task} of {batch}: item {item}, branch {branch}. Your brief is the batch brief at {brief}: read "
        "it and build your task as its step 4 and your agent definition say (its worktree, its requirement ids or chore "
        "files and check, and its acceptance command are there; `git worktree list`, run from {root}, "
        "prints each running task's worktree). Notes on the item may name an earlier branch to cherry-pick from. Every "
        "commit ends with `Item: {item}`. A mismatch your own change made (a contract test such as "
        "test_adapter_cli_check failing) you fix on your task's branch before you reply done.\n\n{rules}\n\n"
        "Reply with what you built and your commits, or with one question."),
    "repair": (
        "Task {task} of {batch} (item {item}, branch {branch}) was built, but `work batch done` refused it{times}:\n\n"
        "{refused}\n\nFailed tests: {failed}\n\nFix what the refusal names on the task's branch, in its worktree "
        "(`git worktree list`, run from {root}, prints it), commits ending with `Item: {item}`.{brief}"
        "\n\n{rules}\n\nReply with what you fixed and your commits, or with one question."),
    "settle": (
        "You fix task {task} of {batch} (item {item}, branch {branch}) in its worktree (`git worktree list`, "
        "run from {root}, prints it). {what} Run only the tests your change reaches; never work batch review, never "
        "the whole suite: the run submits the batch once you are done.\n\n{rules}\n\n"
        "Reply with what you did and your commits, or with one question."),
    "merge": (
        "Its branch conflicts with {merge} in {files}: merge {merge} into {branch} and settle each file but a feature file "
        "so both items' changes hold, the merge commit ending with `Item: {item}`. {features}"),
    "kept": (
        "The commit {kept} on {branch} cites no item of the batch: amend it (or reword it in a rebase of the task's own "
        "commits) so its message ends with the trailer `Item: {item}` as its last paragraph."),
    "remerge": (
        "The commit {kept} on {branch} cites no item of the batch and came in through its merge of {merge}, whose task "
        "has repaired it since: take that merge out of {branch} (a rebase of the task's own commits without it, or a "
        "reset to before it with the task's own commits applied again) and merge {merge} as it now stands, so {kept} is "
        "no longer on {branch}, the merge commit ending with `Item: {item}`. {features}"),
    "failed": (
        "The whole-suite run of work batch review failed on {branch}: fix the failed tests {failed}, commits ending "
        "with `Item: {item}`."),
    "watched": (     # a test of another bounded context's (batches r566, i1840)
        "The change on {branch} touches {files}, which another bounded context of this shop checks, and breaks its tests "
        "{tests}, each named from the top level of the repository. See them fail in your worktree: run them from that "
        "context's folder, as `[context_checks]` of its settings file says. Fix your own change so that they hold, "
        "changing nothing in that context's folder, commits ending with `Item: {item}`; where the tests themselves must "
        "change, ask that as your question."),
    "correct": (
        "A review of {batch}'s pull request left finding {finding} open on item {item}{about}. Its full text is in the "
        "newest review record under {root}/.shop/batches/{n}/ (review-<k>.md). One call reads it whole, "
        "with the lines at its place on the batch's branch: `{shop} work --root {root} batch read-findings {batch} "
        "--finding {finding}`. Fix only what the finding says, red first where a test can show it, on item {item}'s task branch in its worktree (`git worktree list`, "
        "run from {root}, prints it). When it is not listed, or is listed as prunable, its folder is lost and its "
        "branch {batch}-{item} still holds its commits: make it again from {root} with `git worktree prune`, then "
        "`git worktree add <its folder> {batch}-{item}`, its folder {batch}-t<k> beside the batch's other worktrees "
        "(.shop/worktrees under {root} unless the settings name another), t<k> the item's task in "
        "{root}/.shop/batches/{n}/plan.md. End each commit with the two trailers as its last paragraph: git commit -m "
        "\"<subject>\" --trailer \"Item: {item}\" --trailer \"Finding: {finding}\". {lint}{settled}\n\n{rules}\n\n"
        "Reply with what you fixed and your commits, or with one question."),
    "review": "{brief}",
    "question": (     # settlers.settle's (batches r548, r549, r557, i1815, i1820)
        "The implementer of task {task} of {batch} (item {item}, branch {branch}){on} cannot go on without an answer to "
        "this open question:\n\n{asked}\n\nSettle it as your agent definition says. The item is "
        "`{shop} work --root {root} show {item}`, the batch brief {brief}, and the task's workspace the worktree of "
        "{branch} (`git worktree list`, run from {root}, prints it). You touch item {item} alone, through `{shop} "
        "work --root {root} ...`, and amend it once you changed it: `{shop} work --root {root} batch amend {item}`. "
        "You have neither Edit nor Write: change no other item, no specification and no file of the workspace."
        "\n\n{rules}"),
    "answered": (     # a repair's that follows a question settled (batches r536, i1815)
        "Task {task} of {batch} (item {item}, branch {branch}) stopped on an open question, which is settled now:\n\n"
        "Question: {asked}\n\nAnswer: {answer}\n\nCarry the task on with that answer, in its worktree (`git worktree "
        "list`, run from {root}, prints it), whose work so far is kept: look at its commits and its uncommitted "
        "changes first. The answer may have changed the item and its requirement ids: read it again with `{shop} work "
        "--root {root} show {item}`, which is right where the batch brief differs. Commits end with `Item: {item}`."
        "{brief} A second open question parks the item.\n\n{rules}\n\n"
        "Reply with what you built and your commits, or with one question."),
}
PROMPT_ON = (     # the question's, of one on a review finding (batches r557, i1820)
    ", correcting review finding {finding} of its pull request (`{shop} work --root {root} batch read-findings {batch} "
    "--finding {finding}` reads it whole),")
PROMPT_ANSWERED = (     # a correction's that follows a question settled (batches r537, i1820)
    "\n\nThe correction stopped on an open question, which is settled now:\n\nQuestion: {asked}\n\nAnswer: {answer}\n\n"
    "Correct the finding with that answer. The worktree keeps the work so far: look at its commits and its uncommitted "
    "changes first. The answer may have changed the item and its requirement ids: read it again with `{shop} work --root "
    "{root} show {item}`. A second open question parks the item.")
PROMPT_SETTLER = (     # how a settler's reply ends (langgraph_reply's PARTS)
    "\n\nWrite what you settled and why as text, for the person to read, then give your outcome: `done` with your "
    "answer, whole in itself, for the implementer who has read nothing of yours; `refused` with the reason `prior "
    "change` and as prior_change the change outside the item that must be made first; `refused` with the reason "
    "`answer for the person to give` when only they can answer; `refused` with the reason `uncommitted change in a "
    "dependent workspace` when the amendment was refused with it; or `failed` when you could not settle it.")
PROMPT_MEND = (     # the slips alone, in the session that gave the reply (review-guarantees r22, i1494)
    "Your reply was refused: it slips from the findings form or from the change it reviews. Each slip in it:\n\n"
    "{slips}\n\nReply once more with the whole findings file, starting at `## Verdict` and nothing before or after it: "
    "every finding you gave, each slip mended. Read nothing again and run nothing. A finding about a file or a line the "
    "change does not touch has `- where: -` and names the file in its text.")
PROMPT_LINT = ("Before you reply, where [code] rules of {root}/.shop/delivery.toml holds `layout`, lint your change: run "
               "`{shop} tools check --root <the context folder in your worktree> --base <forked_from of "
               "{root}/.shop/batches/{n}/plan.md>`, the batch's base, not the task's lay commit, and never the base "
               "checkout.")    # correct's alone: no finish follows one whose task is done (r555), and a finish lints itself (i1464)
PROMPT_FEATURES = (     # merge's and remerge's: a merge that changes one is refused again (batches r379, i1504)
    "A feature file (a path under the features folder) is never part of the merge: do not settle, edit or generate "
    "one. Merge with `git merge --no-commit` and, before the merge commit, run `git checkout HEAD -- <the feature "
    "file>` for each one the merge changed or left in conflict, so it keeps your branch's version as it stood before "
    "the merge; one your branch does not hold stays as the merge brings it. The shop writes the features again from "
    "the specification when it submits the batch.")
PROMPT_BRIEF = " The batch brief is {brief}."     # repair's, where the request names the batch brief
PROMPT_TIMES = " ({count} times in a row for this reason; a third parks the item)"     # repair's `refused finish`
PROMPT_REPLY = ("\n\nWrite that reply as text, for the person to read, then give your outcome: `done` when you are "
                "done, or `refused` with the reason `open question` and your one open question as its question.")
PROMPT_TOGETHER = (     # a repair's, of tests the tasks break together (batches r461, i1560)
    "The whole-suite run of work batch review failed on {merge}, the batch's branch with every task's branch merged: "
    "fix the failed tests {failed}. Run alone on each task's own branch, one of them or more failed on none, so the "
    "tasks' changes break it together, and its repair is yours, the last task's: run each on {branch} first, where one "
    "that fails is your own change's. See the others fail in the batch's worktree, kept as the submit tested it "
    "(`git worktree list` prints it on {merge}), running only those tests. Commit your fix on {branch}, in your task's "
    "worktree, merging another task's branch into it where the fix needs that task's change, never only in the batch's "
    "worktree: the next submit rebuilds it from the tasks' branches, and an edit left there is discarded. Each commit "
    "ends with `Item: {item}`. {features}")
PROMPT_FAILURES = "\n\nEach one's failure:\n\n{failures}\n\n"     # a settle's, where the request holds any (r460, r461)
PROMPT_SETTLED = {"conflicting kept change": "merge", "kept change citing no item": "kept",
                  "breaking scenario": "failed"}     # a refused submit's reason: what settles it (batch_route_review's)


def prompt_refusal(because):
    """The refusal of the node run `because`: its reason, then each error's reason and the names it names."""
    lines = [str((because or {}).get("reason") or "refused")]
    for e in (because or {}).get("errors") or []:
        lines.append("- %s: %s" % (e.get("reason"), ", ".join(str(n) for n in e.get("names") or [])))
    return "\n".join(lines)


def prompt_failed(because, request):
    """The failed tests of a refusal: the scenarios or tests its errors name, else the scenarios the request holds;
    never its files, so a chore's file is never given as a failed test (i1407)."""
    named = [str(n).split(":", 1)[1] for e in (because or {}).get("errors") or [] for n in e.get("names") or []
             if str(n).startswith(("scenario:", "test:"))]
    return named or list(request.get("scenario") or [])


def prompt_times(request):
    """The count of a repair's refused finishes in a row, said from the second (the request's `refused
    finish`)."""
    count = request.get("refused finish") or 0
    return PROMPT_TIMES.format(count=count) if isinstance(count, int) and count > 1 else ""


def prompt_kind(operation, because):
    """The template of `operation` following the node run `because`; None for an operation with none."""
    if operation == "implementers.build":
        return "build"
    if operation == "implementers.repair":
        return {"batches.submit": "settle", "settlers.settle": "answered"}.get((because or {}).get("node"), "repair")
    if operation == "settlers.settle":
        return "question"
    if operation == "implementers.correct":
        return "correct"
    if operation in ("reviews.review", "reviews.mend"):
        return operation.split(".")[1]
    return None


def prompt_settled(things, request, reason):
    """(the branch a settle's task is fixed on, what settles it) of a submit refused with `reason`: its template filled
    with `things`, the branch the request names the one to merge, or the batch's, where it is not the task's own; of
    failed tests, with each one's failure and the batch brief, where the request holds them (r460, r461)."""
    settled, own, named = PROMPT_SETTLED.get(reason, "failed"), "%s-%s" % (things["batch"], things["item"]), things["branch"]
    if settled == "kept" and named and named != own:     # another task's branch (r359)
        settled = "remerge"
    if settled == "failed" and request.get("test"):     # a context check's (r566)
        settled = "watched"
    together = settled == "failed" and named and named == things["batch"]     # the batch's branch, its name (r461)
    branch = own if settled in ("merge", "remerge") or together else named
    if settled == "failed":     # the request's own tests: its task is asked for no other task's
        things = dict(things, failed=json.dumps(list(request.get("scenario") or [])) if request.get("scenario")
                      else things["failed"])
    what = (PROMPT_TOGETHER if together else PROMPTS[settled]).format(**dict(
        things, merge=named, branch=branch, files=", ".join(request.get("file") or []),
        kept=request.get("kept change", ""), tests=json.dumps(list(request.get("test") or []))))
    if settled in ("failed", "watched") and request.get("failure"):
        what += PROMPT_BRIEF.format(brief=request["batch brief"]) if request.get("batch brief") else ""
        what += PROMPT_FAILURES.format(failures="\n\n".join(request["failure"]))
    return branch, what


def prompt_of(operation, request, because, root=".", shop="shop", directives="", brief=None, grants=None,
              role=None):
    """The prompt of an agent node run of `operation` taking `request` after the node run `because` (its reply, errors
    included), from its operation's template, its rules naming the read-only lookups its node's `grants` allow, a
    review's the slice rule where its node's `role` is the reviewer; None when the operation has none, or, for a
    review, no brief is named."""
    kind = prompt_kind(operation, because)
    if kind is None or (kind == "review" and not brief):
        return None
    request = request or {}
    if kind == "mend":
        return PROMPT_MEND.format(slips="\n".join("- %s" % s for s in request.get("slip") or []))
    batch, item = request.get("batch", ""), request.get("item", "")
    things = {"batch": batch, "task": request.get("task", ""), "item": item, "branch": request.get("branch", ""),
              "root": root, "shop": shop, "brief": brief or request.get("batch brief", ""),
              "finding": request.get("review finding", ""), "n": str(batch).replace("batch-", ""), "about": "",
              "times": prompt_times(request),
              "lint": PROMPT_LINT.format(root=root, shop=shop, n=str(batch).replace("batch-", "")),
              "features": PROMPT_FEATURES, "asked": request.get("open question", ""), "answer": request.get("answer", ""),
              "refused": prompt_refusal(because), "failed": json.dumps(prompt_failed(because, request)),
              "rules": PROMPT_RULES.format(root=root, directives=directives or "(none given)") + PROMPT_TOOLS
              + prompt_lookups(grants)}
    things["on"] = PROMPT_ON.format(**things) if things["finding"] else ""
    things["settled"] = PROMPT_ANSWERED.format(**things) if things["asked"] else ""
    if kind in ("repair", "answered"):
        things["brief"] = PROMPT_BRIEF.format(brief=request["batch brief"]) if request.get("batch brief") else ""
    if kind == "settle":
        things["branch"], things["what"] = prompt_settled(things, request, (because or {}).get("reason"))
    said = PROMPTS[kind].format(**things)
    if kind == "review":     # the brief's path, the read-only tools its node grants (r27, f1), the slice rule (r29)
        return said + prompt_lookups(grants) + prompt_slices(role)
    return said + (PROMPT_SETTLER if kind == "question" else PROMPT_REPLY)
