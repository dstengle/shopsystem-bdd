---
id: record/missingmass.io/shopsystem/shopsystem-bdd/2026-12-02-a-shop-whose-contexts-are-projects-of-their-own
kind: design
about: bounded-context/missingmass.io/shopsystem/shopsystem-bdd
date: 2026-12-02
---

# A shop whose contexts are projects of their own

## Goal

Decision 0165 overrules 0164: every bounded context of this shop, shopfloor included, is a folder of its own
holding its spec, features, code, tests and its own .shop (backlog, batches, records, quotes, directives). A batch
belongs to one context, and batches of different contexts run at once. An item depends on another context's item
across backlogs. The shop's root holds no context, only the list of its contexts and the plugin's packaging. The
first step is decoupling the plugin from a fixed layout: every file of a context is found from the context's
configuration, whose defaults are today's layout, so that a consumer repository is unchanged. No context moves
before that is done.

## Where the code stands (inventory, main at c95698c9b)

Two roots are mixed today: the **plugin's home** (where its scripts, grammar, packs and docs are installed) and
the **context's root** (the consumer's spec/, features/, tests/, .shop/). Both are written as fixed paths.

- **scripts/: 146 of 321 Python files name a layout folder as a string literal** (about 420 occurrences):
  - spec/ and its parts (capabilities, vocabulary, decisions, modules, adapters, index.md): 105 files.
    `root / "spec"` alone occurs 51 times, `root / "spec" / "capabilities"` 12 times.
  - .shop/ and its parts (backlog, quotes, records, requests, work, modules.toml): 41 files.
  - features/: 19 files. tests/: 11. scripts/ as the code's own folder (batch_reach, batch_generator,
    tools_check, model_rules, readiness_before): 9.
  - By prefix: upgrades 21 files (123 occurrences), model 17 (119), spec 25 (86), batch 15 (60),
    backlog 18 (46), the rest of the specification module (adapter, contract, product, decision, domain,
    features, record) about 21 (51), the rest of tracking and execution (request, readiness, conversation,
    directive, shop, tools, measure, work, delivery) about 25 (40), plumbing 3 (21).
- **Where a root is passed in:** `work`, `spec` and `features` take `--root` (default `.`), and the functions
  below them take `root` and join it themselves. `plumbing/shop_files.context_path(root)` (39 callers) reads
  `root/spec/index.md`. pytest's `work_items.spec_root` finds the nearest directory with `spec/capabilities/`.
- **Where a root is assumed:** `Path.cwd()` or `os.getcwd()` in 10 scripts: the three hooks (conversation_hook,
  request_hook, tutorial_hook), conversation_cli, directive_cli, decision_write, measure, migrate,
  migrate_init, migrate_upgrade. `git rev-parse --show-toplevel` in migrate_write, migrate (through it),
  contract_registry_folder and batch_git.
- **The plugin's home** is found from `__file__` in 30 scripts: `parents[1] / "grammar"` (spec_gf, spec_held,
  spec_context, spec_entail, spec_solve, spec_packs), `PLUGIN = parents[1]` (model_rules, model_constructs,
  model_catalogue_entries, readiness_before), `parents[1] / "docs"` (tutorial_hook), `parents[1] / "spec"`
  (migrate_layout loading the command file scripts/spec), `$CLAUDE_PLUGIN_ROOT / "scripts"` (migrate_init).
- **hooks/hooks.json**: six commands, each `python3 "${CLAUDE_PLUGIN_ROOT}/scripts/<command>"`.
- **skills/ and agents/**: `<scripts>` is the plugin's scripts folder in 7 skills and 1 agent. The prose names
  context paths as fixed: `spec/decisions/`, `spec/index.md`, `.shop/records/`, `spec/adapters/cli.toml`
  (6 skills, 4 agents).
- **The plugin's own configuration** fixes paths relative to the repository's root:
  - `.shop/delivery.toml`'s review checks (`python3 scripts/tools …`);
  - `.shop/modules.toml`'s file patterns (`scripts/backlog_*.py`);
  - `pytest.ini`, `conftest.py`, `ruff.toml` and `.importlinter` at the root.
- **tests/: 697 files.** Most build a temporary consumer laid out by default (spec/, .shop/), and stay valid
  because the defaults are today's layout. Tests that reach the plugin's own scripts or the live spec go through
  `__file__` parents relative to tests/, and stay valid as long as tests/, scripts/ and spec/ move together.

## The calls

### 1. A context's configuration: `context.toml` in the context's folder, every field optional

```toml
# <context folder>/context.toml — paths relative to this folder; each shown with its default
spec = "spec"
features = "features"
tests = "tests"
code = ["scripts"]        # the folders holding the context's code (size, coupling, reach of a batch)
shop = ".shop"            # its backlog, batches, worktrees, records, quotes, directives, requests, settings
```

- **The file sits in the context's folder.** It cannot sit under spec/ or .shop/, since it says where those
  are. A context with no file has every default, which is the layout of every consumer today.
- **The shop lists its contexts in `shop.toml` at the shop's root:**

  ```toml
  [contexts]                # name = folder, relative to the shop's root
  shopfloor = "shopfloor"
  messaging = "messaging"
  ```

  A repository with no shop.toml is a shop of one context, whose folder is the repository's root. That is
  every consumer, and this repository until shopfloor moves.
- **Nothing else goes into either file.** The spec's sub-folders (capabilities, vocabulary, decisions, modules,
  adapters, packs) stay fixed within the spec folder, since they are the spec's own form (`spec forms`). The same
  holds for .shop's sub-folders.

### 2. The resolver: `plumbing/layout.py`, the one module that knows a context's layout

- **`layout.of(start)`** returns a `Context` for the nearest context folder at or above `start`, or for the
  context a shop.toml lists `start` under. It is cached per resolved path. A context folder is one holding
  context.toml or spec/index.md, or one shop.toml lists. With neither, it is the git top level, for
  `migrate init` in an empty repository.
- **A `Context` gives paths, never strings to join:**
  - `root`, `spec`, `index` (spec/index.md), `capabilities`, `vocabulary`, `decisions`, `modules`, `adapters`;
  - `features`, `tests`, `code` (a list);
  - `shop` and its parts `backlog`, `batches`, `worktrees`, `records`, `quotes`, `directives`, `requests`;
  - `rel(path)`: a path as written in a file or a message, relative to the context's root;
  - `path` (`<owner>/<product>/<context>`): `shop_files.context_path` becomes a call of it.
- **`layout.shop(start)`** returns the `Shop` (`root`, `contexts`: name to `Context`). It refuses, naming the
  contexts, when a context command is run at a shop's root that holds none.
- **A command's start** is its `--root`, else the current directory. That holds for the hooks too.
  `cd messaging && shop spec check` and `shop spec check --root messaging` act on messaging. No `--context`
  option: the folder already names the context.
- **Moving a call site is one line**: `Path(root) / "spec" / "capabilities"` becomes
  `layout.of(root).capabilities`. Functions keep taking `root`, so no signature changes across 146 files.
- `shop work context paths` prints the resolved paths. A skill or an agent reads them there, not from a fixed
  layout.

### 3. The plugin's home kept apart: `plumbing/plugin_home.py`

- **`code`** is the plugin's scripts folder, its parent being where the plugin's code, its packs and the language
  toolchain are installed. It is found from `__file__` here and nowhere else.
  - `grammar` and `packs` are found from it: the language toolchain is a module of shopfloor (0160), so it moves
    with shopfloor's code.
- **`package`** is the plugin's packaging root: `$CLAUDE_PLUGIN_ROOT`, else the nearest ancestor of `code` that
  holds `.claude-plugin/`. `docs` (the tutorial steps, getting-started) is found from it.
- **The two roots never mix.** A path of the plugin's home is never resolved through `layout`, and a context's
  path never through `plugin_home`. In this repository the plugin's code is shopfloor's code. While shopfloor is
  at the root, both happen to be the same folder.

### 4. The check that refuses a new hard-coded path

- `tools check` gains a layout rule. It covers the Python files of the context's `code` folders, except
  `plumbing/layout.py` and `plumbing/plugin_home.py`. It parses them (ast) and refuses:
  - a string constant used as a path segment (an operand of `/` on a path, an argument of `Path(...)` or
    `os.path.join`) that is a layout folder (`spec`, `features`, `tests`, `.shop`, `capabilities`,
    `vocabulary`, `decisions`, `modules`, `adapters`, `backlog`, `records`, `quotes`, `scripts`, `grammar`);
  - a constant that begins with one of these followed by `/`;
  - `__file__`;
  - `Path.cwd()` / `os.getcwd()` / `--show-toplevel` outside the entry points that pass a start to `layout`.
- **It runs on the lines a change adds**, as `tools check --base {forked_from}` already does in every batch's
  review. So it is in force from the item after the resolver, and while the call sites move, no new literal
  comes in.
- A command name (`"spec"` as a subcommand) is not a path segment and passes.

### 5. Shopfloor moves into `shopfloor/`, with all of today's `.shop`

- **What moves** (`git mv`, history kept): spec/, features/, tests/, scripts/, grammar/, the root's
  pytest.ini, conftest.py, ruff.toml, .importlinter, and .shop/ into `shopfloor/`.
  - `shopfloor/context.toml` is written with the defaults.
  - `shop.toml` at the root lists `shopfloor = "shopfloor"`.
  - Paths inside shopfloor are relative to it and so unchanged: `__file__` parents in tests,
    delivery.toml's `python3 scripts/tools …` run in the context's folder, modules.toml's `scripts/…`
    patterns, resolved against the context's root.
- **Today's .shop is all shopfloor's.** The backlog b1 to b1021, quotes, directives, records, requests,
  batches, delivery.toml, modules.toml and plugin-version all move into shopfloor/.shop. The person's words so
  far are about shopfloor's work, and 0163 makes quotes and directives artifacts of shopfloor's record. The shop
  keeps nothing of its own under .shop/; its root keeps shop.toml.
- **What stays at the root:** the plugin's packaging.
  - `.claude-plugin/`, hooks/ and skills/: hooks.json's commands become
    `${CLAUDE_PLUGIN_ROOT}/shopfloor/scripts/…`, and the skills' `<scripts>` is defined as that folder.
  - agents/, docs/, README.md, CHANGELOG.md, LICENSE, THIRD_PARTY_NOTICES.md.
  - CLAUDE.md: the shop's working rules. Its size limit and code map name shopfloor's paths.
- **A consumer is untouched.** It has no shop.toml, so its repository's root is its one context, laid out by
  default. Its plugin cache gains a `shopfloor/` level that only `plugin_home` and hooks.json know.

### 6. Batches per context, at the same time

- A batch is started, built and closed from its context's folder. Its worktrees are under the context's
  `.shop/worktrees/`, and its checks run in the context's folder of each worktree.
- **Branch names carry the context** when the shop lists several: `<context>/batch-<n>` and
  `<context>/batch-<n>-t<k>`, so that batches of two contexts never collide. With no shop.toml they stay
  `batch-<n>`, and `TASK_BRANCH` reads both forms.
- Each context numbers its own batches and items. One pull request per batch, as today.

### 7. Across backlogs

- **An item names another context's item by its full id**, `item/<owner>/<product>/<context>/b<n>`, in
  `depends_on`. `work depend b5 --on messaging/b3` takes the short form `<context name>/b<n>` and writes the full
  id. An item of its own backlog stays `b<n>`.
- **An item waiting on another backlog's item is not ready** until that item is delivered. The readiness bar
  reads the other context's backlog through `layout.shop`.
- **The session at the shop's root works several backlogs:**
  - SessionStart lists each context with its ready and in-batch items and its live directives.
  - `shop work backlog` at the root shows every context's backlog, an item that waits on another context's item
    shown with it.
  - A command acting on one context takes its folder (cwd or `--root`).
- **The person's words at the root:** the quote hook keeps a quote said at the shop's root in the context
  shop.toml names as `record = "<name>"` (here shopfloor). Within a context's folder, it keeps the quote in
  that context's own .shop.
- **Requests between contexts of one shop** stay requests (`.shop/requests/` of the asking context, the
  upstream's id naming the other context). Messaging's GitHub adapter takes them later (0162).

### 8. Ids

- An id carries its context's path, from its spec/index.md, as today.
- Shopfloor's index id stays `bounded-context/missingmass.io/shopsystem/shopsystem-bdd` when it moves. So
  b1 to b1021, quote-1 to quote-155, every record, requirement and decision id keeps its form, and none is ever
  renamed.
- Messaging's and execution's ids carry their own paths: `item/missingmass.io/shopsystem/messaging/b1`.
- When shopfloor's id is renamed (b1012), its context.toml keeps `formerly = ["…/shopsystem-bdd"]`, and an id
  under a former path resolves to it (b1019). That covers cross-backlog `depends_on` and consumers' resolved
  requests.

## Order

1. **The resolver and the context's configuration.**
   - plumbing/layout.py, context.toml with its defaults, and plugin_home.py with every `__file__` of scripts
     moved onto it.
   - `context_path` and the command entry points (work, spec, features, measure, migrate, the three hooks)
     resolve through it.
   - `work context paths`.
2. **The layout check:** `tools check` refuses a new hard-coded path, from then on.
3. **The specification module's scripts onto the resolver:** spec, model, domain, adapter, contract, product,
   decision, record, features (about 70 files, 270 occurrences).
4. **The tracking and execution modules' scripts onto the resolver:** backlog, request, conversation,
   directive, readiness, batch, work, shop, tools, measure, delivery (about 60 files, 170 occurrences).
5. **The upgrades and plumbing onto the resolver:** migrate and its upgrades (about 25 files, 145 occurrences).
6. **The skills, agents and hooks say a context's paths from the resolver** (`work context paths`), and
   `<scripts>` is the plugin's home.
7. **b1011: a shop lists its contexts**, and `work context keep --project` founds a context's folder with its
   index, context.toml, .shop and pytest.ini.
8. **b1020: shopfloor moves into shopfloor/** with all of today's .shop (call 5).
9. **Batches of several contexts at once**: branches named by context (call 6).
10. **An item depends on another context's item, and the session at the shop's root works every backlog**
    (call 7).
11. **b1013: messaging.** Then **b613: a published contract per context.** Then **b1014: execution.**
12. **b1019: a renamed context keeps its former path readable.** Then **b1012: shopfloor's modules renamed.**

## Left out

- One .shop and one batch for the shop (0164).
- Configurable sub-folders of spec/ and .shop/.
- A `--context` option.
- A context's id renamed by the move.
- b616 (shopfloor's scenario world split), which stays later and optional.
