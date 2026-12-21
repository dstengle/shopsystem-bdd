"""`work batch brief` (capability pr-review r3, r4; workflow simplification plan 5, D3-D8): what `pr-reviewer` reads
of a batch's pull request, written as `brief.md` and `change.diff` in the review's scratch directory under the ignored
worktrees directory, with nothing committed.

The first review (the pull request is unreviewed) reads the range `forked_from..head`: every commit of the batch and
no other, every requirement line of its in-batch items, the `tier: judgement` design-decisions in force, the rules
(the nearest `CLAUDE.md` from the context folder up to the git top), the size of the change and the runs of `[review] checks`, else of the default checks whose code rule the settings
hold (`[code] rules`, b1206), never the lint check, which a task's finish ran (r512) (a script of the plugin's named where the
context keeps it, b1076), each with its command, its outcome
(outcome_read's, of one that says it; else its exit code) and output. A re-review reads the range from the last review's head: the open findings, each with the commits for it, in place of
the items (r3 binds the first review only). Each check is also run once a batch at `forked_from`, and its outcome or
exit there given beside the one at the head (review S5). A check `work batch review` ran at this head beside its tests
is read, not run again (batch_check_runs, i1736)."""
import json
import re
import shlex
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

import backlog_chore
import backlog_items
import backlog_lines
import batch_base_merge
import batch_brief_change
import batch_check_runs
import batch_command
import batch_findings
import batch_fix
import batch_plan
import decision_read
import delivery_settings
import outcome_read
from batch_git import (
    SCRIPTS,
    current_branch,
    delivery,
    git,
    remote,
    remote_head,
    remove_tree,
    top_of,
    tree_for,
    tree_path,
)
from plumbing import layout
from plumbing.shop_files import Refused

COMMAND = "work batch brief"
SIZE = 1000
CHECKS = ("python3 {scripts}/shop tools size --limit 300",
          "python3 {scripts}/shop features generate --check", "python3 {scripts}/shop features bindings --unbound",
          "python3 {scripts}/shop spec decisions --check")
RULED = {CHECKS[0]: "size"}    # a default check run only where the settings hold its code rule (r240)
LINT = re.compile(r"\btools(\.py)? check(?!\S)")    # `shop tools check`, which work batch done ran on the same head (r512)
TESTED = re.compile(r"\bspec(\.py)? decisions --check(?!\S)")    # takes the verdicts of the submit's tests (b1198)
TAIL = 40


def judgement(root):
    """(rel, summary) of each `spec/decisions/*.md` in force whose frontmatter has `tier: judgement` (D6): its
    `status:` `accepted`, a superseded or rejected one left out (review-guarantees r11, r12, b597), as `shop spec
    list decisions` reads them (decision_read, i1782)."""
    return [(one.rel, one.summary) for one in decision_read.judgement(root)]


def commits(root, rng, patches=None, first_parent=False):
    """`<short sha> "<subject>" Item: b1 Finding: f1` of each commit of `rng`, oldest first, with `; patch: <path>`
    when `patches` has its own (review S4); a missing trailer is left out of its line."""
    out = git(root, "log", "--reverse", *(["--first-parent"] if first_parent else []), "--format=%h%x00%s%x00%(trailers:key=Item,valueonly,separator=%x2c)%x00"
              "%(trailers:key=Finding,valueonly,separator=%x2c)%x1e", rng).stdout
    lines = []
    for entry in filter(str.strip, out.split("\x1e")):
        sha, subject, item, finding = entry.strip("\n").split("\x00")
        line = "%s %s" % (sha, batch_findings.quoted(subject))
        for key, value in (("Item", item), ("Finding", finding)):
            if value.strip():
                line += " %s: %s" % (key, ", ".join(v.strip() for v in value.split(",") if v.strip()))
        lines.append(line + ("; patch: %s" % patches[sha] if sha in (patches or {}) else ""))
    return lines


def patches(tree, rng, where):
    """{short sha: path} of each non-merge commit of `rng`, its own change less `.shop/` written to
    `<where>/commits/<short sha>.patch` (review S4)."""
    folder = Path(where) / "commits"
    folder.mkdir(parents=True, exist_ok=True)
    for old in folder.glob("*.patch"):
        old.unlink()
    found = {}
    for sha in git(tree, "log", "--reverse", "--no-merges", "--format=%h", rng).stdout.split():
        found[sha] = folder / ("%s.patch" % sha)
        found[sha].write_text(git(tree, "show", "-s", "--format=commit %H%nAuthor: %an%n%n%B", sha).stdout + "\n"
                              + batch_brief_change.text(tree, "show", "--format=", sha), encoding="utf-8")
    return found


def size(root, rng):
    """(files, insertions, deletions) of the range, `.shop/` left out."""
    out = git(root, "diff", "--shortstat", rng, "--", ".", ":(exclude).shop").stdout
    counts = [int((re.search(r"(\d+) %s" % word, out) or [0, 0])[1]) for word in ("files? changed", "insertion",
                                                                                     "deletion")]
    return tuple(counts)


def head_of(brief_path, command=COMMAND):
    """The `Head:` the brief was written at."""
    for line in Path(brief_path).read_text(encoding="utf-8").splitlines():
        if line.startswith("Head: "):
            return line[len("Head: "):].strip()
    raise Refused("%s: %s has no Head: line; run shop work batch brief again" % (command, brief_path))


def _run(command, *places):
    """The completed run of a check in the first of `places`, its words read over them all (batch_command, b940)."""
    ran, env = batch_command.read_check(shlex.split(command), *places)
    return batch_command.run(ran, places[0], env)


def _all(commands, *places, after=None):
    """{command: its completed run in the first of `places`}, every command started at once (b457), but a `TESTED`
    one, run once `after`, the wait for the test run beside them, returns (b1198)."""
    if not commands:
        return {}

    def ran(command):
        if after and TESTED.search(command):
            after()
        return _run(command, *places)
    with ThreadPoolExecutor(max_workers=len(commands)) as pool:
        return dict(zip(commands, pool.map(ran, commands)))


def base_runs(root, batch, commands):
    """{command: the outcome it said, else its exit code} of each check run at the batch's `forked_from`, in a
    throwaway worktree, once a batch: kept in the first review's scratch directory as `base-runs.json` (review S5, plan 5 rulings Q2)."""
    cache = batch_findings.scratch(root, batch.name, 1) / batch_check_runs.BASE
    found = json.loads(cache.read_text(encoding="utf-8")) if cache.is_file() else {}
    missing = [c for c in commands if c not in found]
    if missing:
        tree = tree_path(root, "%s-base" % batch.name)
        remove_tree(root, top_of(root, tree))
        git(root, "worktree", "add", "-q", "--detach", str(top_of(root, tree)), batch.forked_from)
        try:
            runs = _all(missing, tree, tree_path(root, batch.name), root)
            found.update({c: _result(done) for c, done in runs.items()})
        finally:
            remove_tree(root, tree)
        cache.parent.mkdir(parents=True, exist_ok=True)
        cache.write_text(json.dumps(found, indent=1, sort_keys=True) + "\n", encoding="utf-8")
    return found


def _result(done):
    """The outcome a check's run said, else its exit code."""
    return outcome_read.said(done) or done.returncode


def checks(root, tree, forked_from):
    """The commands of `[review] checks` as the brief runs them in the context folder `tree`: `{scripts}` the plugin's
    scripts, `{forked_from}` the batch's fork, a script of the plugin's named where the tree keeps it (b1076); with no
    `[review] checks`, the default checks that hold no code rule the settings do not hold (r240); no lint check (r512)."""
    data = delivery(root)
    rules = delivery_settings.code_rules(data)
    given = data.get("review", {}).get("checks", [c for c in CHECKS if c not in RULED or RULED[c] in rules])
    if not isinstance(given, list) or not all(isinstance(c, str) for c in given):
        raise Refused("%s: .shop/delivery.toml: [review] checks is not a list of strings" % COMMAND)
    return [batch_command.kept(c.replace("{scripts}", str(SCRIPTS)).replace("{forked_from}", forked_from), tree)
            for c in given if not LINT.search(c)]


def runs(root, tree, batch, kept=None, after=None):
    """(the checks' commands, {command: [its outcome or exit code, the end of its output]} at the head, {command: its
    outcome or exit code} at the base); a check `kept` has from beside the submit's tests (batch_check_runs) not run again.
    The check of each kind of generated file the batch changed is among them (batch_brief_change, i1781). `after` is
    `_all`'s wait, for the checks at the head alone."""
    commands, kept = checks(root, tree, batch.forked_from), kept or {}
    commands += batch_brief_change.checks(tree, batch.forked_from, commands)
    with ThreadPoolExecutor(max_workers=1) as pool:     # the base's runs beside the head's
        later = pool.submit(base_runs, root, batch, commands)
        ran = _all([c for c in commands if c not in kept], tree, None, root, after=after)
        base = later.result()
    here = {c: [_result(done), "\n".join((done.stdout + done.stderr).splitlines()[-TAIL:])] for c, done in ran.items()}
    return commands, dict(kept, **here), base


def _runs(root, tree, batch, kept=None):
    return batch_check_runs.section(*runs(root, tree, batch, kept))


def _items(root, batch):
    out = []
    for task in batch.tasks:
        item = backlog_items.find(root, task.item)
        if item.status != "in-batch":
            continue
        out.append("- %s: %s" % (backlog_items.label(item), backlog_items.rel_of(root, item.name)))
        out += ["  - %s" % said for said in backlog_chore.said(item)]       # a chore in place of lines (b316)
        for block in backlog_lines.read(item, backlog_items.rel_of(root, item.name)):
            for group in block.groups:
                out += ["  - %s#%s: %s" % (block.capability, rid, text) for rid, text in group.requirements]
    return "\n".join(out)


def _size(root, tree, rng):
    files, plus, minus = size(tree, rng)
    limit = delivery(root).get("review", {}).get("size", SIZE)
    said = "%d files, +%d -%d (limit %d changed lines)" % (files, plus, minus, limit)
    return said + ("; over the limit" if plus + minus > limit else "")


def _rules(tree):
    """The repository's rules: the nearest CLAUDE.md from the context folder `tree` up to the git top (b1076)."""
    top = layout.top_level(tree)
    here = Path(tree).resolve()
    up = [here] + ([p for p in here.parents if p.is_relative_to(top.resolve())] if top is not None else [])
    found = next((p / "CLAUDE.md" for p in up if (p / "CLAUDE.md").is_file()), None)
    if found is None:
        return "none: the repository has no CLAUDE.md"
    said = "`CLAUDE.md`: the repository's rules, at %s" % found
    code_map = Path(tree) / "docs" / "reference" / "code-map.md"
    return said + ("; its code map at %s" % code_map if code_map.is_file() else "")


def published(root, name, command=COMMAND):
    """The batch `name`, refused unless it is `in-review` with its pull request, `root` is on its base and its branch
    is at the remote's head of it."""
    batch = batch_plan.find(root, name)
    branch = current_branch(root)
    if branch != batch.base:
        raise Refused("%s: %s is built from %s; run it on %s, not %s" % (
            command, batch.name, batch.base, batch.base, branch or "a detached HEAD"))
    if batch.status != "in-review" or not batch.pull_request:
        raise Refused("%s: %s is %s; %s takes a batch that is in-review, with its pull request" % (
            command, batch.name, batch.status, command))
    head = git(root, "rev-parse", batch.branch).stdout.strip()
    if remote_head(root, remote(root, batch.base), batch.branch) != head:
        raise Refused("%s: %s is not at the remote's head of it; run shop work batch review %s, which pushes it" % (
            command, batch.branch, batch.name))
    return batch, head


def _header(batch, k, rng, head, tree, where, first, merged=False):
    kind = ("first; the pull request is unreviewed" if first else
            "re-review of the base merge" if merged else "re-review of the fix")
    return ["# The review of %s's pull request" % batch.name, "", "Review: %d (%s)" % (k, kind),
            "Batch: %s" % batch.name, "Pull request: %s" % batch.pull_request, "Base: %s" % batch.base,
            "Range: %s" % rng, "Head: %s" % head, "Tree: %s" % tree, "Findings file: %s" % (where / "findings.md"),
            ("Reply: the findings file's content and nothing else, starting at ## Verdict; shop work batch reviewed "
             "--reply reads it from this dispatch's transcript, and the findings file the batch session saves byte for "
             "byte at Findings file: only when no transcript is found")]


def _earlier(root, batch, own):
    """Each open finding with its text, its item's file and the commits for it, each with its patch (D5, S4)."""
    found, out = batch_fix.for_finding(root, batch), []
    for f in batch_findings.open_findings(root, batch.name):
        item = backlog_items.find(root, f.item)
        listed = ["  - %s%s" % (c, "; patch: %s" % own[c.split()[0]] if c.split()[0] in own else "")
                  for c in found.get(f.fid, [])]
        out.append("### %s %s %s: %s\n\n- item: %s, %s\n- where: %s\n- commits for it:\n%s%s" % (
            f.fid, f.grade, f.triage, f.title, backlog_items.label(item), backlog_items.rel_of(root, item.name),
            f.where or "-", "\n".join(listed) or "  - none",
            "\n\n%s" % f.body if f.body else ""))
    return "\n\n".join(out) or "none: no finding is open"


def brief(root, name):
    """(the brief's path, what was removed): `brief.md` and `change.diff` written for the batch's next review (D3)."""
    batch, head = published(root, name)
    done = batch_findings.reviews(root, batch.name)
    k, first = len(done) + 1, not done
    rng = "%s..%s" % (batch.forked_from if first else done[-1].head, head)
    tree = tree_path(root, batch.name)
    tree_for(root, tree, batch.branch, COMMAND)
    where = batch_findings.scratch(root, batch.name, k)
    where.mkdir(parents=True, exist_ok=True)
    removed = []
    if (where / "findings.md").exists():
        (where / "findings.md").unlink()
        removed.append("findings.md")
    (where / "change.diff").write_text(batch_brief_change.text(tree, "diff", rng), encoding="utf-8")
    merged = None if first else batch_base_merge.section(root, tree, batch, head, where)    # b492
    own = {} if merged else patches(tree, rng, where)
    decisions = judgement(root)
    sections = [("Items", _items(root, batch)) if first else ("Base merges", merged) if merged else (
                    "Earlier findings", _earlier(root, batch, own)),
                ("Judgement decisions", "\n".join("- %s: %s" % d for d in decisions)
                 or "none: no design-decision is tier: judgement"),
                ("Rules", _rules(tree)), ("Size", _size(root, tree, rng)), ("Runs", _runs(root, tree, batch, batch_check_runs.kept(root, batch, head))),
                ("Commits", "\n".join("- %s" % c for c in commits(tree, rng, own, bool(merged))) or "none"),
                ("Change", "%s: `git diff %s -- . ':(exclude).shop'`, a generated file named with its line counts and a "
                           "Markdown file of long lines shown by its changed words" % (where / "change.diff", rng))]
    text = "\n".join(_header(batch, k, rng, head, tree, where, first, bool(merged))) + "".join(
        "\n\n## %s\n\n%s" % s for s in sections) + "\n"
    (where / "brief.md").write_text(text, encoding="utf-8")
    return where / "brief.md", removed
