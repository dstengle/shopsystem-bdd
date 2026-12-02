---
id: record/missingmass.io/shopsystem/shopsystem-bdd/2026-12-02-a-shop-of-several-bounded-contexts
kind: design
about: bounded-context/missingmass.io/shopsystem/shopsystem-bdd
date: 2026-12-02
---

# A shop of several bounded contexts

## Goal

Decision 0160 makes this repository a shop of several bounded contexts, one top-level project each: shopfloor
(today's spec/, scripts/, tests/), messaging and execution. The plugin's commands must work per project. A shop
with one context, which is every consumer repository today, must keep working unchanged. The design is kept as
small as can work: the person runs it mainly for themselves.

## Where the code stands

- Every command takes `--root` (default `.`), and reads both `<root>/spec/` and `<root>/.shop/` from it.
- A context's path comes from `<root>/spec/index.md`'s id (`plumbing/shop_files.context_path`, 39 callers). Item,
  requirement, decision and record ids are all built from it.
- `spec/capabilities`, `spec/vocabulary` and `spec/decisions` are joined to `root` in about 80 scripts; backlog_*,
  readiness_bar and batch_warm copy `<root>/spec` to lay an item's lines.
- The spec-side readers (model_facts, model_requests, model_work, model_product, contract_registry_*) read
  `.shop/` under the same root: quotes, requests, records, the product file.
- pytest's `work_items.spec_root` already finds the nearest directory at or above the invocation directory with
  `spec/capabilities/`.
- `.shop/contexts.toml` (`work context keep`) lists the context ids a shop keeps. It does not exist here yet.
- A batch is one branch, one worktree per task under `.shop/worktrees/`, one pull request (0160 keeps "a batch
  stays one commit").

So a project is mostly "a root with its own spec/". What breaks is that the root of the spec and the root of
`.shop/` are taken to be the same directory.

## The calls

### 1. Layout: one `.shop/` per shop, one folder per hosted context

```
<shop>/                      the repository
  .shop/                     the shop's: backlog, batches, worktrees, quotes, directives, records, requests,
                             delivery.toml, product, contexts.toml
  spec/ features/ tests/     the root project: the context a single-context shop has (here shopfloor, for now)
  scripts/ skills/ hooks/ …  shopfloor's code and the plugin's files, as today
  messaging/
    spec/ features/ tests/   the context's own spec, generated features and tests
    src/messaging/           its code, a Python package named for the context
  execution/
    spec/ features/ tests/ src/execution/
```

- **`.shop/` is one per shop.** It holds what the person and the sessions work in: one backlog, one numbering
  b<n>, one set of quotes, directives and records, one batch at a time. The reason: the person works the shop in
  one session. A batch is one commit across the shop, and an item that settles the port contract between
  messaging and execution touches both. Backlogs per context would split one design into two backlogs with
  cross-references. Decisions stay in each context's own `spec/decisions/`, since a decision is the context's.
- **The backlog is per shop.** Each item says which context it is for (call 4).
- **Batches are per shop**, as today: one branch, one pull request. A batch's checks run once for each project
  its items touched.
- **A project is a top-level folder named for the context** (its id's last segment). The folder is recorded in
  `.shop/contexts.toml`, so it can be renamed or moved in one entry, as 0161's domain map names a context's host
  as repository plus project. Its code is a package `src/<name>/`, so that an import names the context
  (`from messaging import port`) and import-linter can keep shopfloor from reaching past a port.
- **The shop's root is itself a project, the root project.** It is the one context a single-context shop has,
  with spec/ at the top, exactly as every consumer repository is laid out today. Nothing in such a shop changes.

### 2. How a command knows its project

- **The project** is the nearest directory at or above `--root` (default the cwd) holding `spec/index.md`. This
  is the rule pytest's `spec_root` already uses. `cd messaging && shop spec check` and
  `shop spec check --root messaging` both act on messaging.
- **The shop** is the nearest directory at or above the project holding `.shop/`. Everything the commands read
  or write under `.shop/` resolves against the shop, and everything under `spec/`, `features/` and `tests/`
  resolves against the project.
- A `work` command acting on an item (line, ready, `spec check --item`, the batch) takes the project from the
  item's `context` (call 4), not from the cwd. One that keeps the shop's records (idea, quote, record, directive)
  acts on the shop wherever it is run.
- **No `--context` option and no shop-wide default project.** The cwd and `--root` already carry the project,
  and the item carries it for the backlog. An option would be a second way to say the same thing.
- **What stays at the shop's root:** `.shop/`, the plugin's files (`.claude-plugin/`, skills/, hooks/, agents/),
  CLAUDE.md, README.md, docs/, the root project's spec/features/tests, and the tools that run on every tracked
  file (`tools size`, `tools check`), which already walk the whole repository.

### 3. `.shop/contexts.toml` names the hosted contexts and their folders

```toml
shop = "missingmass.io/shopsystem/shopsystem-bdd"     # the path item, quote and record ids carry
contexts = [
  "bounded-context/missingmass.io/shopsystem/shopsystem-bdd",   # no folder: the root project
  "bounded-context/missingmass.io/shopsystem/messaging",
  "bounded-context/missingmass.io/shopsystem/execution",
]
[projects]
"bounded-context/missingmass.io/shopsystem/messaging" = "messaging"
"bounded-context/missingmass.io/shopsystem/execution" = "execution"
```

- `work context keep <id> --project <folder>` writes the entry. It founds `<folder>/spec/index.md` (id, title,
  `language: codified-2`, imports) and `<folder>/pytest.ini`, and commits them together.
- A context with no `[projects]` entry is the root project. A shop with no file is one root project, as now.
- The shop's health check (b975) fails when a folder's `spec/index.md` id is not its entry's id.

### 4. Ids carry the context; existing ids stay as they are

- **Context ids are flat under the product** (decision 0129): `bounded-context/missingmass.io/shopsystem/<name>`.
  A project's requirement, group, capability, term and decision ids carry its own context path, because they are
  built from `context_path(project)`. This needs no new code once the project is resolved.
- **Item, quote, directive and record ids carry the shop's path.** That is `shop` of contexts.toml, else the
  root project's context path, which is today's `missingmass.io/shopsystem/shopsystem-bdd`. Every existing id,
  b1 to b1017, quote-1 to quote-151, and every record, stays valid as written, and none is ever renamed. An id is
  a name, not a location: renaming the repository (b1017) does not change `shop`.
- **An item names its context** in a frontmatter field `context: bounded-context/…`. With none, the item is the
  root project's, so every existing item needs no change. `work idea --context <id>` sets it, and it is refused
  when the shop keeps no such context.
- **Renaming the root context to shopfloor** (0160, b1012) changes the path of its requirement ids. Until then
  the root context keeps its id `…/shopsystem-bdd`. When it is renamed, contexts.toml keeps
  `formerly = ["missingmass.io/shopsystem/shopsystem-bdd"]` on its entry, and an id under a former path resolves
  to the context. Requests already resolved to `…/shopsystem-bdd/<cap>#r<n>` in consumer repositories then stay
  readable.

### 5. Shopfloor's content does not move

Shopfloor stays the root project. Its spec/, scripts/ and tests/ stay where they are. The reasons:

- the plugin's install paths, hooks and skills call `${CLAUDE_PLUGIN_ROOT}/scripts/…`;
- a consumer shop of one context has exactly this layout;
- moving shopfloor would rewrite every path in about 80 scripts, the code map and the CLAUDE.md for no gain the
  new contexts need.

A later item, if the person wants the symmetry 0160's words suggest, moves it to `shopfloor/`. It is not on the
path to messaging and execution.

### 6. Tests and features per project

- Each project has its own `pytest.ini` (`testpaths = tests`, `bdd_features_base_dir = features/`), written when
  the project is founded.
- The root's `pytest.ini` keeps `testpaths = tests`, so a shopfloor run never collects another project.
- `features generate --root <project>` writes that project's features/.
- A new project starts with its own scenario world in `<project>/tests/`, importing nothing of shopfloor's
  `tests/scenarios` (the direction of b616, which splits shopfloor's own world later).
- A batch runs, for each project its items touched, `features generate --check` and that project's tests. The
  review checks of delivery.toml take `{project}` and are run once per touched project. A check without
  `{project}` runs once at the shop's root, as today.

### 7. Across contexts

- Execution imports messaging's port as a published contract. That is b613, a published contract per hosted
  context, and 0160 keeps packs as a published language.
- Requests between contexts of one shop stay on the shop's `.shop/requests/` until messaging's GitHub adapter
  takes them (0162). `is_upstream` reads "a context this shop keeps" in place of "this context" then, not before.

## Order

1. **b1011: a context is hosted in a project folder of the shop.**
   - `.shop/contexts.toml` gains `shop` and `[projects]`, and `work context keep --project` founds the folder.
   - Commands resolve the project (nearest `spec/index.md`) and the shop (nearest `.shop/`) separately, and every
     read of `.shop/` goes to the shop.
   - The health check compares index ids.
   - The root project is unchanged.
   - Once done, `messaging/spec/` can be written and checked with `spec check --root messaging`.
2. **An item names the context it is for, and its lines, readiness and batch task act on that project.** This
   covers the `context` field and `work idea --context`; line, ready and `spec check --item` laying lines into
   that project's spec; and the batch generating features, running tests and running `{project}` checks per
   touched project. Once done, a batch can build messaging's lines.
3. **b1013: the messaging context**, founded with `work context keep … --project messaging`, with its spec,
   scenario world and file adapter.
4. **b613: a published contract per hosted context**, so execution's spec imports messaging's port.
5. **b1014: the execution context.** Its port contract with messaging is settled in the same design as 3.
6. **b1012: shopfloor's modules renamed**, with the root context's id renamed to shopfloor, its former path kept
   readable (call 4).
7. Later, optional: **shopfloor moves into `shopfloor/`** (call 5), and b616, shopfloor's scenario world split.

## Left out

- Batches per context.
- Backlogs per context.
- A `--context` option.
- Ids that encode the context in item numbers.
- Moving the plugin's own files.
- Requests between contexts of one shop as their own transport. Messaging's GitHub adapter takes them.
