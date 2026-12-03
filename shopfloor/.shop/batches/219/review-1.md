---
id: review/missingmass.io/shopsystem/shopsystem-bdd/batch-219/review-1
kind: review
batch: batch-219
pull_request: https://github.com/dstengle/shopsystem-bdd/pull/240
head: f5840b65c699d6db5162543ececbc90441b88bc6
range: 104263ed410604711e515d5f84149530fda2af3b..f5840b65c699d6db5162543ececbc90441b88bc6
result: fix-now
---

# batch-219 review 1

## Verdict

The batch builds all five items. One check fails at `Head:` and passed at the base: `tools check`'s layout check flags six new lines, which belong to b1042 and b1047. Two findings to fix now and two observations.

## Findings

### f1 Important fix now: b1042's scenario handlers fail the layout check with fixed paths and `__file__`
- item: b1042
- where: tests/scenarios/conversation_handlers_record.py:14
At `Head:` the check `python3 scripts/tools check --base 104263ed4...` gives `outcome: failed`. At the base it gave `passed`. The layout section of its output names four lines that b1042 added:
```
tests/scenarios/conversation_handlers_directives.py:37: layout path .shop/directives/%d.md
tests/scenarios/conversation_handlers_record.py:14: layout path __file__
tests/scenarios/conversation_handlers_record.py:63: layout path spec
tests/scenarios/conversation_handlers_record.py:64: layout path spec
```
Decision 0165 says the plugin finds a context's files from configuration, never from a fixed layout. The code-map row for `plumbing/plugin_home.py` says every Python file asks `plugin_home`, never `__file__`. Line 14 sets `HERE = Path(__file__)...`. Lines 63-64 build the record context's `spec/index.md` by hand. The new `rel(name, step)` in conversation_handlers_directives.py:37 rewrites the line that holds `".shop/directives/%d.md"`, so the check now reports it. Fix: take the handler's own folder from `plugin_home`/`vocab` as the other handlers do. Build the record context's index file and directives file from the layout (`layout.default(folder).index`, `layout.located(...).directives`), not from literal `spec` and `.shop/directives` paths.

### f2 Important fix now: b1047's new test fails the layout check with a literal `tests` folder
- item: b1047
- where: tests/scripts/test_work_items.py:92
The same failed run of `tools check` (base: passed) names two lines that b1047 added:
```
tests/scripts/test_work_items.py:92: layout path tests
tests/scripts/test_work_items.py:94: layout path tests
```
The test `test_a_shop_folder_that_lists_contexts_and_holds_none_is_passed_over_for_the_spec_root` hard-codes `shop / "tests"` twice. The batch's check fails until this is fixed. Fix: write the test file at a path the layout check accepts, for example straight under the shop folder (pytest collects `test_one.py` there too), or take the folder name from `layout.default()`. The test still has to show the shop folder passed over and `1 passed`.

### f3 Minor observation: `recorded` adds a refusal no line names, and the SessionStart hook hides it
- item: b1042
- where: scripts/plumbing/shop_layout.py:82
`recorded` refuses a shop file whose `record` names a context that its `[contexts]` does not list (`RECORD`). No line of b1042 asks for this refusal, and no scenario covers it: it is hardening for a shop file that no `work` command writes today. In `directive.hook_text` (scripts/directive.py:213-214) the call to `recorded` sits outside the `try`. So this refusal, and a malformed shop file, never print `work directives: <why>` as the docstring promises. The callers' catch-all handlers (directive_cli.py:61, conversation_hook:39) swallow it and the hook prints nothing. I checked that the hook still never fails a session (decision 0103 holds). Reproduction: write `record = "x"` with `[contexts] a = "a"` in `shop.toml` and start a session at the shop folder. No directives are shown and no reason is given.

### f4 Minor observation: the directives hook reads the record context's directives from inside another context's folder
- item: b1042
- where: scripts/directive.py:212
`hook_text` resolves the cwd to the git top level and then to `recorded(top)`. A session that starts inside a bounded context's own folder of a multi-context shop is therefore shown the record context's directives, not that context's. Decision 0167 says words said inside a context's folder stay in that context's record. Taking the top level was already there before this batch, and no line of the batch names the hook. If the hook should follow decision 0167, the fix is to resolve the cwd's context folder first and call `recorded` only when that folder is the shop folder.
