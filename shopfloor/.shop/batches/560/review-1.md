---
id: review/missingmass.io/shopsystem/shopsystem-bdd/batch-560/review-1
kind: review
batch: batch-560
pull_request: https://github.com/dstengle/shopsystem-bdd/pull/614
head: 44ef1b34588f9553b571ba39e759e18643c2df0b
range: 95a8eda4dd857fc53945b54dbd0903303426252a..44ef1b34588f9553b571ba39e759e18643c2df0b
result: fix-now
---

# batch-560 review 1

## Verdict

The batch builds r30 and r31. Every answer except one on `build` runs with its route's grants and is told its route, and the scenarios check that an unpermitted call is denied. One finding needs a fix: the conversant agent is never told the absolute shop command path that its Bash grants require. Without that path, the shop commands the routes permit are denied too.

## Findings

### f1 Important fix now: the routes' Bash grants name an absolute shop path the agent is never told
- item: i1872
- where: -
In `plugin/scripts/conversation_grants.py` (line 14, the `SHOP` constant), `SHOP` is `"python3 %s" % (plugin_home.SCRIPTS / "shop")`, so each permitted shop command is granted only as a prefix of that absolute path. An example is `Bash(python3 /…/plugin/scripts/shop work show:*)`. The node runs `dontAsk`, so any other spelling is denied.

The prompt that `shop_converse.answer` builds holds the route, the route's instructions, the handoff and the message. It never holds that path. `shop-conversant.md` and `shop-agent.md` only say `python3 <scripts>/shop ...`, with `<scripts>` "the plugin's scripts folder". The agent runs with `cwd` at the context folder. A call like `python3 plugin/scripts/shop work show i7`, or any spelling other than the exact absolute one, is a call of a command its route permits, yet the run denies it.

So on `recall`, `release` and `session`, the agent may be unable to read the shop at all. On `keep`, `discuss`, `ask` and `decide`, it may be unable to keep the person's words. r30 and r31 say the node run denies only what the route does not permit, and that is not met. The earlier shop agent ran bypassing permissions, so the path never mattered before.

What I verified: I read `dispatched` (shop_converse.py lines 68-99), which passes the allow-list as `--allowedTools` with nothing more. I also read the agent's text, which gives no path. The scenarios use a stand-in agent, so no test makes a permitted call.

Fix: tell the agent the exact command in the prompt, for example a line in `PROMPT` or in each row's instructions giving `conversation_grants.SHOP`. Add a test that the prompt holds the exact prefix its grants allow.

### f2 Minor observation: the `decide` route may give an item its go-ahead
- item: i1872
- where: -
In `plugin/scripts/conversation_grants.py` (the `decide` row, line 46), the route permits `work go-ahead`. Decision 0221 lets only the build node start a batch run from a go-ahead. A go-ahead does not start a run by itself, so this does not go against the decision. But a go-ahead given on `decide` reaches the backlog without the build node's pick or its answer naming the batch. Check that the route rules send every go-ahead to a building proposal to `build`, not to `decide`.

### f3 Minor observation: the `investigate` route permits Write anywhere
- item: i1872
- where: -
In `plugin/scripts/conversation_grants.py` (the `investigate` row, line 55), the module's docstring says investigate is permitted "the record's file". The row grants an unscoped `Write`, so the run can write any file in the repository. Scoping it (for example `Write(.shop/records/**)`, or a temporary body file) would match the docstring.
