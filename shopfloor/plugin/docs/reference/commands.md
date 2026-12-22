<!--
Outputs on this page are from real runs on 2026-11-10: plugin 0.33.0, its scripts as at commit 7f60e57de
(branch plan-docs). Read-only commands ran in this repository. Commands that write ran in two scratch clones of it,
each with a local bare remote as `origin` and the suite's stand-in gh (tests/scripts/stub_gh.py as
$SHOPSYSTEM_WORK_GH), so batches, pull requests and request issues were real runs that touched no GitHub. Long scratch
paths are cut with "...", and long output is cut with "...". The `spec` section's parse, lexicon and explain, and the
item lines' ids, are from plugin 0.38.0 (2026-11-19, branch domain-contract).
-->

# Command reference

This page is for looking things up. The plugin has one command, `shop`, and six subcommands under it (`shop work`,
`shop spec`, `shop features`, `shop tools`, `shop measure` and `shop migrate`). The page lists every command under
them, one subsection a command, so you can find what a command does, what it takes, what it writes and what it
prints. The commands are the CLI adapter of the bounded context's services: each command requests one operation of
the domain model, as [`spec/adapters/cli.toml`](https://github.com/dstengle/shopsystem-bdd/blob/main/shopfloor/spec/adapters/cli.toml) maps them
([adapter contracts](adapters.md)).

You will rarely type these yourself: Claude runs them as you work through the session (see [Working with the session](../working-with-claude.md)).
They are here for when you want to look, check or do a step by hand.

> **`--help` is the contract.** Every command prints its own usage and rules with `--help`
> (`shop work batch done --help`, `shop spec --help`, `shop --help`). This page is a friendlier summary. Where the two
> differ, `--help` is right and this page is wrong; please file it.

Commands are written short, `shop work backlog` for `python3 "$SHOP/scripts/shop" work backlog`.
[How the commands are run](#how-the-commands-are-run) shows how to set that up.

## How the commands are run

Every console block on this page is what the session runs for you; you never need to. `shop` and its commands are
scripts in the installed plugin's `scripts/` folder, not commands on your `PATH`, so a shell finds no `shop` of its own.
To run it yourself, keep the plugin's folder in `$SHOP`, from `claude plugin list --json`'s `installPath` (a path
that ends in the version, such as `~/.claude/plugins/cache/shopfloor/shopfloor/0.90.0`; with
`claude --plugin-dir`, the checkout):

```console
$ export SHOP="$(claude plugin list --json | python3 -c 'import json, sys; print(next(p["installPath"] for p in json.load(sys.stdin) if p["id"] == "shopfloor@shopfloor"))')"
```

Then give `shop` its short name:

```console
$ alias shop='python3 "$SHOP/scripts/shop"'
```

`shop <command> <args>` runs the plugin's command of that name with the same arguments, its output and exit
unchanged, so a refusal still starts with the command's own name (`work: ...`). The commands' old names, `work`,
`spec` and the rest, run alone too for now; the docs say `shop`'s.

Put the `export` and the `alias` lines in your shell's profile to keep them. The plugin's test plugin lives in
the same folder: a suite runs with `PYTHONPATH="$SHOP/scripts" pytest -p work_items`.

## A first taste

Here is an idea becoming a ready item, in four commands and four commits:

```console
$ shop work idea "work show prints the status of an item" --note "The person wants to see where an item stands at a glance."
b250 "work show prints the status of an item" idea
$ shop work shape b250
b250 "work show prints the status of an item" shaped
$ shop work line b250 --into items --group "An item shown gives its status" 'While an item is `shaped`, when the person shows the item, the backlog service shall return the status of the item.'
b250 "work show prints the status of an item": items#r31 While an item is `shaped`, when the person shows the item, the backlog service shall return the status of the item.
$ shop work ready b250
b250 "work show prints the status of an item" ready
```

Each command changed one file under `.shop/backlog/` and committed it alone. From there, `shop work batch start` picks
the item up. The rest of this page goes command by command.

## Things every command shares

- **Exit codes.** `0` whenever the command ran to its response, whatever its outcome: `done`, `returned`, `passed`,
  `refused`, `failed` and bad usage alike; `1` only when it crashed (`broken`). No other code is used (from 0.53.0;
  before, a refusal and a failed check exited 1 and bad usage 2). The exit says only whether the program crashed: what
  it did is its outcome. A refusal starts with the tool's name, says why, and changes nothing. A `--hook` command
  answers Claude Code in its protocol, its exit as the hook's.
- **The outcome.** The last line on stderr is `outcome: <word>`: `done`, `returned`, `refused`, `passed`, `failed` or
  `broken`. Bad usage is `refused`, with the reason `bad usage`, and a crash is `broken`, with its traceback; `--help`
  (but for `shop features test`'s) and a `--hook` command say nothing. A shell gate reads that line and so fails
  closed when a command crashes before it answers:

  ```bash
  shop spec check 2>&1 | grep -qx "outcome: passed"
  ```

  Under `--json` it is the envelope's `outcome`. A gate that reads the exit alone (`shop A && grep b`, `if shop A`, a CI
  step `run: shop A`) passes on a refusal and a failed check: `shop migrate upgrade` to 0.53.0 names each such line of a
  tracked file. A chore's check, `[batch] tests` and the tutorial's steps hold when the command exits 0 and leaves no
  `refused`, `failed` or `broken` outcome unread on stderr: `shop A && grep b` does not hold when A is refused. A check that expects a refusal reads it:
  `shop ... 2>&1 | grep -qx "outcome: refused"`.
- **`--root`.** Every subcommand of `shop` takes `--root <dir>`, the context folder it works from, before the subcommand
  or after it (default: the current directory): `shop --root notes spec check` and `shop spec check --root notes` are the
  same. Two different folders given are refused, each named. What follows `--` is another program's and is left as it is.
  `shop features` takes `--dir` for its feature files, `shop tools` takes `--python` for the project's interpreter.
- **Commits.** A `shop work` command that changes a file commits it, alone, with a message that starts with the command
  (`work shape: b250 ... idea -> shaped`), then pushes the branch to its remote. The product commands of `shop spec`
  (`product`, `actor`, `job`, `subdomain`, `context`, `assign`, `reassign`, `plays`, `unassign` and `drop`) do the same
  with the product file (`spec job: keep-notes`). A refused push prints
  `not pushed: <remote>: <reason>` and keeps the commit.
- **`--json`.** Every command takes it and prints the response envelope, one JSON object: `outcome` (`done`,
  `returned`, `refused`, `passed`, `failed` or `broken`), `content` (what the operation returns), `errors` (each a
  reason and the things it names, by business reference: `parameter:tier`, `item:b12`) and `notices`. A command that
  printed a JSON object of its own before 0.38.0 prints it under `content` now (`shop work backlog --json`, `work batch
  status --json`, `spec check --json`, `features list --json` and the rest): read `.content` where you read the
  object. See [the response](adapters.md#the-response).

## shop work: items, batches, requests and records

`shop work` keeps the backlog (`.shop/backlog/`), the batches (`.shop/batches/`), the requests between bounded contexts
(`.shop/requests/`), the person's words (`.shop/quotes/`), decisions (`spec/decisions/`) and records
(`.shop/records/`). The words it uses (item, batch, request) are explained in [Concepts](../concepts.md).

### Items

#### `shop work idea`

Writes a new item in `idea` and commits it.\
Synopsis: `shop work idea [--provenance PROVENANCE] [--note NOTE] [--origin ORIGIN] title`

- `--note`: a line under the item's `## Notes`.
- `--origin`: the one thing the item came from, by its id, as [`shop work link origin`](#shop-work-link-origin) takes it.
- `--provenance`: `self`, for an idea a session raises that came from nothing it can name. Any other is refused: an
  item's provenance is worked out from its origin, and with neither it is `not-known`.

An item's provenance says who raised it:

| provenance | the item came from |
|---|---|
| `human` | a quote or a report |
| `self` | a review finding, a batch or an observation, or a session noted it with `--provenance self` |
| `other-bounded-context` | a context request |
| `product` | a job or a slice |
| `not-known` | nothing its file names |

An item that came from another item has that item's provenance.

Writes `.shop/backlog/i<n>.md`, numbered after the highest item id of either form (`i<n>`, or the `b<n>` an item
noted before keeps). The example is in [A first taste](#a-first-taste).

#### `shop work refine`

Moves an item from `idea` to `refined`: the context the person holds is written into its notes, so that one who never
saw the conversation could write its lines from the item and the spec alone. `--note` says that context and is
required; the question the item was sent back with, if any, goes under `## Answers` with it. An item that is not
`idea` is refused, naming it.\
Synopsis: `shop work refine [--note NOTE] name`

```console
$ shop work refine b250 --note "quote-24: the person wants the status beside the title"
b250 "work show prints the status of an item" refined
```

#### `shop work shape`

Moves an item from `refined` to `shaped`: its lines are written. An idea is refined first: `shop work shape` refuses
an item that is not `refined`, naming it.\
Synopsis: `shop work shape [--note NOTE] name`

```console
$ shop work shape b250
b250 "work show prints the status of an item" shaped
```

#### `shop work send-back`

Moves an item that is `refined` or `shaped` back to `idea`, with the question a session shaping it has for the person
under its `## Question`; `shop work epic flow` then names it `ask the person`, with the question. Any other item is
refused, naming it.\
Synopsis: `shop work send-back [--question QUESTION] name`

```console
$ shop work send-back b250 --question "Beside the title, or in a column of its own?"
b250 "work show prints the status of an item" idea
```

#### `shop work line`

Writes a requirement line into an item's `## Requirements`, under the capability it goes into, and commits it. It
takes an item that is `idea`, `shaped` or `in-batch`; an in-batch item's changed lines reach its batch with
[`shop work batch amend`](#shop-work-batch-amend).\
Synopsis: `shop work line [--into INTO] [--group GROUP | --in IN_GROUP] [--retires CAP#rN] [--retirement-list FILE] [--no-line] [--reword CAP#rN] [--remove CAP#rN|CAP] [--term TERM] [--recodify CAP] [--relation RELATION] [--model MODEL] [--given rN BLOCK] [--universal UNIVERSAL] [--capability CAPABILITY] [--narrator NARRATOR] [--module MODULE] [--port] [--expose TABLES] [--withhold SERVICE.OPERATION] [--pack NAME] [--move-model HEADER] [--move-term TERM] [--import PACK] [--remove-model MODEL] [--reword-model HEADER] [--remove-term TERM] [--reword-term TERM] [--remove-universal U<n>] [--replace-universal U<n>] [--remove-upstream ID] [--replace-upstream ID] [--remove-given CAP#r<n>] [--replace-given CAP#r<n>] [--reinstate-model HEADER] [--reinstate-term TERM] [--remove-import PACK] [--retire-model HEADER] [--retire-term TERM] [--serves CAP#rN JOB [CAP#rN JOB ...]] [--graph CAP#rN SERVICE.OPERATION] [--relied-on-by CAP#rN[,...]] [--shared] [--upstream UPSTREAM] [--json] name [text]`

A run writes one piece: a line, or the piece one of the options below names. An option that piece does not use is
refused, naming it, and the item is left as it was.

- `--into <capability>`: the codified capability the line goes into.
- The line may be given as a line form, the JSON object [`shop spec compose`](#shop-spec-compose) takes, in place of
  the sentence, with `--into`, `--retires` or `--reword`. The item holds the sentence the form composes, which is the
  line printed, and nothing of the form; the item's own model lines and terms count in its slots. A form `shop spec
  compose` refuses is refused the same way, naming the slot and every element it accepts, and the item is left as it
  was.
- `--group "<title>"`: the requirement's title (default: the item's title, numbered when it is taken), which names its
  scenario. The line is kept as a requirement with that title, `### [r<n>] <title>`. Two statements of one trigger and
  condition are one line, `shall A and B`. `--in r<n>` names one of the item's requirements for `--relied-on-by`,
  below. Beside a piece that is no requirement line, both are refused.
- `--retires <cap>#r<n>`: the line replaces a live requirement, whose id goes to `retired:`, and the pair of the
  two to the block's `retires:` line. Ids are never reused. With `--no-line` and no line, the requirement is retired
  with nothing in its place, and no pair is written. Each design-decision whose `enforced_by` names the retired
  requirement is named, with the `shop work decision --amend` that names what holds it now. The line that retires a
  requirement keeps its title (unless `--group` gives another), the jobs it serves and its given block.
- `--retirement-list <file>`: a retirement list, one pair a line, `<cap>#r<n> <line>`: each line retires its live
  requirement as `--retires` does, all in one commit. An id no requirement has refuses the whole list, naming it,
  and the item is left as it was.
- `--reword <cap>#r<n>`: the line takes the place of one of the item's own lines, keeping its id, its title, its job and its given block, and is
  printed after its id (`<cap>#r<n> reworded: <line>`); a line the item holds with that text already is left as it
  is, nothing committed, and printed `<cap>#r<n> unchanged: <line>`.
  `--remove <cap>#r<n>` takes one of them out, its graph line, its job and its given block with it, and the id its
  `retires:` pair names; an id no pair names stays. Either refuses an id that is no line of the item, a live requirement's among them.
  `--remove <cap>` with no `#r<n>` takes the item's whole block of the capability out, a new capability's
  declaration with it, and the item's model lines of its module unless another of its blocks goes to that module.
- `--remove-model "<header>"`: the item's own element (`object label`, `service notes`) taken out of its model
  lines with its members; given with indented member lines, only those members go. `--reword-model "<header>"
  "<lines>"` puts the model lines given (checked as `--model`'s) in place of the element and its members.
  `--remove-term <term>` takes one of the item's terms out, and `--reword-term <term> "<entry>"` puts the entry,
  its bullet as `--term` takes it, in its place, printing `term <term> reworded: <entry>` (`unchanged`, nothing
  committed, when the item holds that entry already); a term is named by its word, by `<word> → <element>` when two
  entries share the word, or by its whole bullet. A model block left empty goes. Each refuses a model line or a term
  the item does not hold, naming it, and `--into <capability>` picks the module of a model line two modules hold, or of
  a term, as `--term` takes it, the capability's module or its own block. A word the item holds no term of, which a layer holds as an entry
  with no arrow, is reworded with `--into`: the item keeps the entry's retirement and the new entry.
- `--remove-universal U<n>`, `--remove-upstream <bounded-context id>`, `--remove-given <cap>#r<n>`: the item's own
  universal condition, upstream entry or given block of its requirement taken out. `--replace-universal U<n> "<statement>"`,
  `--replace-upstream <id> "<entry>"` and `--replace-given <cap>#r<n> "<block>"` put the one given (checked as
  `--universal`'s, `--upstream`'s and `--given`'s are) in its place, a universal condition keeping its id. Each
  refuses a piece the item does not hold, naming it.
- `--term "<bullet>"`: a vocabulary entry (`- **<word>** (<part of speech>) → <element>. ...`) for the vocabulary of
  the capability's module, in place of a line, printed after what was written (`a vocabulary entry of <module>:
  <entry>`).
  Give `--term` more than once to write several entries in one commit, each printed on a line of its own; one that
  does not read refuses them all.
- `--pack <name> --term "<bullet>"`: a term entry of the context's own pack `spec/packs/<name>.md`, kept in the
  item's `### <name> pack` block; `shop work batch start` appends it to the pack's `## Glossary`, makes the pack when it
  is missing and adds its name to `spec/index.md`'s `imports:`. A term the pack has already is refused, naming the
  term, and so is the name of one of the plugin's own packs, which a pack of the context's would shadow whole.
- `--shared --term "<entry>"`: a vocabulary entry for the shared vocabulary `spec/vocabulary/shared.md`, the words
  every module reads (an actor, usually), kept in the item's `### shared model` block; the readiness bar reads the item
  with it laid, and `shop work batch start` appends it to shared.md's `## Terms`. A term shared.md or the item has
  already is refused, naming the term.
- `--model "<lines>"`: model lines for the domain model of the capability's module (`object label`, `item: has → label (many)`); an element the module declares already gets the member lines, and an operation it declares already (same service and name) is restated: applied in place of its own line, with the parameters, outcomes and reasons the model line gives, and put back when the item leaves the batch.
- `--relation "<object>: <phrase> → <object> (<cardinality>)"`, `--given`, `--universal`, `--upstream`: the other
  spec pieces an item can carry: a relation of the model, the given block of a requirement (`--given r<n> "<block>"`), a
  universal condition, an upstream entry.
- `--recodify <cap>`: switch a capability's block to the current language (`codified-2`).
- `--capability <name> --narrator "<who>" [--group service|guarantees] "<purpose>"`: a capability new to the
  context, written as a block of the item (its narrator, group, default `service`, and purpose); refused when
  `spec/capabilities/<name>.md` exists, or when another item holds a block of it, naming that item and the batch
  it is in. `--into <name>` of a capability no file and no block of the item holds names the item that holds it
  and its batch, in place of suggesting `--capability`. Lines and terms go into it with `--into <name>`; `shop work
  batch start` writes its file (with `module:` and `specifies:`) and names it in its module's row under `## Composition` of `spec/index.md`.
- `--module <module>` with `--capability`: the module the new capability is placed in, a module of `spec/modules/` or
  a new one (default: the capability's own name); `--port` with it makes the module named a driven port, of kind
  `port`. `--retire-module <module>` takes a module that holds nothing out once the item is applied.
- `--move-model "<header>"` and `--move-term <term>`: an element another module declares, with its members and
  vocabulary entries, moved into the module of the capability `--into` names, or one vocabulary entry moved into the
  layer of the module that declares its element. `--retire-model "<header>"` and `--retire-term <term>` take an
  element (with the entries that mean it) or an entry (one with no arrow by its word) out once the item is applied;
  `--retire-model "operation <service>.<operation>"` takes one operation out of its service, with its operation
  tables in the adapter contracts and the entries that mean it; and `--import <pack>` adds a pack
  of the plugin to `spec/index.md`'s `imports:`. `--reinstate-model`, `--reinstate-term` and `--remove-import` take
  the item's retirement or import back out. Each refuses an element, a term or a pack it cannot find, naming it.
- `--relied-on-by <cap>#r<n>[,...]`: the core requirements a port line supports, kept as the line's
  `Relied on by: <ids>` line; given with `--into` and the line, or with `--in r<n>` for one the item holds. Each id
  is a live requirement or one of the item's own lines; another is refused naming it.
- `--serves <cap>#r<n> <job> [<cap>#r<n> <job> ...]`: dedicate a requirement (a live one, or one of the item's own) to a job of the
  product (`shop spec job` declares it), kept as the pair under the item's block of the capability; `shop work
  batch start` writes it as the requirement's `serves: <job>` line. Beside a requirement line, `--serves <job>` alone
  dedicates the requirement the line makes, and the line added is printed before the pair; with `--into`, `--serves`
  takes the job alone and the line may follow it, as `shop work line b1 --into bookings --group "Booking a slot"
  --serves book-repair "<line>"`. Only a first word of the form `<cap>#r<n>` makes it take two. A job the product does not
  hold is refused naming it, and so is a pair the requirement serves already or an open item, this one or another, holds.
  [`shop spec trace`](#shop-spec-trace) shows what serves a job.
- `--graph <cap>#r<n> <service>.<operation>`: join a requirement (a live one, or one of the item's own) to the
  graph of an operation, kept as the pair under the item's block of the capability's `graph:` line; `shop work batch
  start` writes it as the requirement's `graph: <service>.<operation>` line, which `shop spec compile
  --operation` compiles. `shop spec check` fails a requirement that joins an operation with no graph declaration
  (`v_graph_undeclared`), an operation whose graph is declared twice (`v_graph_twice`) and a graph declaration of an
  operation no service declares (`v_graph_no_operation`).
- `--expose '<tables>'`: the tables of one operation for the CLI adapter contract, `[operations."<service>.<operation>"]`
  with its `command` and its `[operations."<service>.<operation>".parameters]`, kept in the item's `### cli adapter`
  block in place of that operation's own; refused when the domain model, with the item's model lines, has no such
  operation. `--expose <service>.<operation>`, the operation alone, writes its tables from the domain model's
  operation: its command named after the operation (after the program the contract's other operations of its service
  are requested by, else the service), and each parameter an option named after it with an example of its type (its
  first value, its object's name, a flag `flag = true`). `--withhold <service>.<operation>` keeps an operation no
  command requests instead. `shop work batch start` applies each to `spec/adapters/cli.toml` (the table in place of the
  operation's own, a withheld operation under `[unexposed]` with its table out), the contract made when there is none.

The line gets the next free id of its capability (`items#r31`). It goes into `spec/` only when a batch starts.
`shop work line` does not parse the line; [`shop work ready`](#shop-work-ready) does.

```console
$ shop work line b250 --into items --group "An item shown gives its status" 'While an item is `shaped`, when the person shows the item, the backlog service shall return the status of the item.'
b250 "work show prints the status of an item": items#r31 While an item is `shaped`, when the person shows the item, the backlog service shall return the status of the item.
```

How to write a good line is in [Writing requirements](../writing-requirements.md); the file format is in
[the capability file](capability-file.md).

#### `shop work chore`

Writes a chore into an item in place of requirement lines, and commits the item: the files its work changes and the
command whose exit code 0 shows the work done, with no `refused`, `failed` or `broken`
[outcome](#things-every-command-shares) of a `shop` command left unread. For an item with no behaviour a scenario checks (docs, skill text, a
refactor).\
Synopsis: `shop work chore [--file FILE] --check CHECK name`

- `--file <path>`: a file or a directory the work changes; give it once for each. A path under `spec/`,
  `features/` or `.shop/` is refused.
- `--check "<command>"`: the command that fails now and passes once the work is done.

Run again, it replaces the chore. A chore and requirement lines exclude each other: `shop work chore` refuses an item
that holds a requirement, and `shop work line` an item that holds a chore. [`shop work ready`](#shop-work-ready) readies
a chore item without running its check; [`shop work batch done`](#shop-work-batch-done) runs it.

```console
$ shop work chore b34 --file skills/shaping-items/SKILL.md --check "grep -q 'work chore' skills/shaping-items/SKILL.md"
b34 "The shaping skill names work chore": the chore of b34 "The shaping skill names work chore" (check: `grep -q 'work chore' skills/shaping-items/SKILL.md`)
```

#### `shop work rate`

Sets an item's value, urgency or size; the backlog ranks items by the score they make.\
Synopsis: `shop work rate [--value VALUE] [--urgency URGENCY] [--size SIZE] name`

- `--value`: `low-value`, `medium-value` or `high-value`.
- `--urgency`: `low-urgency`, `medium-urgency` or `high-urgency`.
- `--size`: `small`, `medium` or `large`.

```console
$ shop work rate b250 --value medium-value --urgency medium-urgency --size small
b250 "work show prints the status of an item" shaped
```

#### `shop work depend`

Writes that an item depends on another (`--on`), or drops a dependency (`--drop`). A dependency that would close a
cycle is refused.\
Synopsis: `shop work depend (--on ON | --drop DROP) name`

```console
$ shop work depend b251 --on b250
b251 "work show prints an item's dependencies" depends on b250 "work show prints the status of an item"
$ shop work depend b251 --drop b250
b251 "work show prints an item's dependencies" no longer depends on b250 "work show prints the status of an item"
```

#### `shop work ready`

Moves a `shaped` item to `ready` when it passes the readiness bar, and otherwise names every reason it does not. A
`ready` item is checked again: it stays `ready` when it still passes, and every reason is named when it does not.
Any other item is refused, named.\
Synopsis: `shop work ready name`

The bar applies the item's lines to a temporary copy of `spec/` and the construct catalogue and checks that they
parse (using no construct the catalogue has no entry of), that `shop spec logic` finds
no clash naming them, and that `shop features generate` writes their scenarios. A line from a request must be settled.
Last, the item's lines are applied in a temporary worktree and the scenarios of its new lines are run there: a line
that retires no other and has a scenario that passes before the item is built is refused, the line and the scenario
named.
A ready item goes into the next batch once the person gives it the go-ahead (`shop work go-ahead`).

```console
$ shop work ready b250
b250 "work show prints the status of an item" ready
$ shop work ready b253
work ready: b253 "work names prints every item" is not passing:
  items#r32: refused: the verb ready takes a subject, which a passive leaves out: agent readies item
```

What each reason means is in [Troubleshooting](../troubleshooting.md).

#### `shop work reopen`

Moves a `ready` item back to `shaped`, so that `shop work line` can change its lines; `shop work ready` readies it
again. An item that is not `ready` is refused, named.\
Synopsis: `shop work reopen name`

```console
$ shop work reopen b250
b250 "work show prints the status of an item" shaped
```

#### `shop work allocate`

Tracking's operation that gives a `ready` item to a batch's work: the item `in-batch`. `shop work batch start` requests
it of each item it picks; by hand it mends an item a batch command left behind. Each of tracking's operations is one
commit of the item, and an item in another status is refused, named.\
Synopsis: `shop work allocate name`

```console
$ shop work allocate b252
b252 "work show prints the batch of an item" in-batch
```

#### `shop work deliver`

Tracking's operation that moves an `in-batch` item to `delivered`: its change is in the product. `shop work batch
merged` requests it of each item of the batch.\
Synopsis: `shop work deliver name`

```console
$ shop work deliver b252
b252 "work show prints the batch of an item" delivered
```

#### `shop work restore`

Tracking's operation that moves an `in-batch` item back to `ready`, to wait for a batch. `shop work batch abandon`
requests it of each item of the batch.\
Synopsis: `shop work restore name`

```console
$ shop work restore b252
b252 "work show prints the batch of an item" ready
```

#### `shop work suspend`

Tracking's operation that moves an `in-batch` item to `needs-input`, its question under `## Question`; `shop work
answer` answers it. `shop work batch park` requests it.\
Synopsis: `shop work suspend name --question QUESTION`

```console
$ shop work suspend b252 --question "Which reading holds?"
b252 "work show prints the batch of an item" needs-input
```

#### `shop work refuse`

Moves an item that is `idea` or `shaped` to `refused`, with the reason.\
Synopsis: `shop work refuse name reason`

```console
$ shop work refuse b251 "work show prints the dependencies already"
b251 "work show prints an item's dependencies" refused
```

#### `shop work withdraw`

Moves an item to `withdrawn`: nobody wants it any more, writing why under its `## Withdrawn`.\
Synopsis: `shop work withdraw name --reason REASON`

```console
$ shop work withdraw b252 --reason "work backlog's tables are read in a terminal's own colours"
b252 "A colour theme for work backlog" withdrawn
```

#### `shop work go-ahead`

Gives an item the person's own go-ahead to be built, kept as `go_ahead: granted` in its file, in one commit of the
item. `shop work batch start` builds a ready item only with its go-ahead, and names each ready item it leaves out for
having none.\
Synopsis: `shop work go-ahead <item>`

```console
$ shop work go-ahead i250
i250 "work show prints the status of an item" has the go-ahead
```

#### `shop work withdraw go-ahead`

Takes back the go-ahead of an item, kept as `go_ahead: withheld` in its file, in one commit of the item: `shop work
batch start` then leaves it out.\
Synopsis: `shop work withdraw go-ahead <item>`

```console
$ shop work withdraw go-ahead i250
i250 "work show prints the status of an item" has its go-ahead withheld
```

#### `shop work merge`

Moves an item that is `idea`, `shaped`, `ready` or `needs-input` to `withdrawn` because another item takes its
place, writing which and why under its `## Withdrawn`. A closed item is refused, named.\
Synopsis: `shop work merge name --into INTO --reason REASON`

```console
$ shop work merge b252 --into b250 --reason "b250 prints the theme too"
b252 "A colour theme for work backlog" withdrawn
```

#### `shop work annotate`

Adds a line to the `## Notes` of an item that is `idea`, `shaped`, `ready` or `needs-input` (a rating's reason, a
finding while shaping), in one commit of the item; a closed item is refused, named.\
Synopsis: `shop work annotate name note`

```console
$ shop work annotate b250 "value high: every session reads the status"
b250 "work show prints the status of an item": a note
```

#### `shop work place`

Puts an item that is not `delivered`, `refused` or `withdrawn` in the capability it belongs to, the part of the
product it is for, kept as `capability:` in its file, in one commit of the item. A capability that has no capability
file is refused, named, and so is a closed item. `shop work show` gives the item's `capability:` line, and `shop work
backlog` a capability column once any item belongs to one.\
Synopsis: `shop work place --item ITEM --capability CAPABILITY`

```console
$ shop work place --item b250 --capability items
b250 "work show prints the status of an item" belongs to items
```

#### `shop work link report`

Links an item to a report, a fault or a wish a user filed as an issue of the plugin's repository: the item names the
report under `reports:`, in one commit of the item, and a comment on the issue names the item. A side that names the
other already is left as it is; an item or a report that does not exist is refused, named. The report is its issue's
URL, or its number on the plugin's repository.\
Synopsis: `shop work link report --item ITEM --report REPORT`

```console
$ shop work link report --item b250 --report 12
b250 "work show prints the status of an item" refers to the report https://github.com/dstengle/shopfloor/issues/12
```

#### `shop work link quote`

Links an item to a quote: the item's header names it under `quotes:`, in one commit of the item. A quote the item names
already is left as it is; an item or a quote that does not exist is refused, named.\
Synopsis: `shop work link quote --item ITEM --quote QUOTE`

```console
$ shop work link quote --item b250 --quote quote-20
b250 "work show prints the status of an item" refers to the quote quote-20
```

#### `shop work link decision`

Links an item to a design-decision, given by its short name, its number or its id: the item's header names it under
`decisions:`, by its short name, in one commit of the item. The batch brief and the review brief of the item's batch
hold the whole text of each decision it names. An item or a design-decision that does not exist is refused, named.\
Synopsis: `shop work link decision --item ITEM --decision DECISION`

```console
$ shop work link decision --item b250 --decision final-layout
b250 "work show prints the status of an item" refers to the design-decision design-decision/final-layout
```

#### `shop work link origin`

Gives an item its origin, the one thing it came from, in place of any it had: the item's header names it under
`origin:`, in one commit of the item. The origin is a quote (`quote-<n>`), a report (its issue's URL), a review finding
(`batch-<n>/f<m>`), a batch (`batch-<n>`), an observation (`observation/<id>`), a request (`q<n>`), a job or a slice of the
product (`job/<id>`, `slice/<id>`) or another item (`i<n>`); a record is none. An item that is `in-batch`, `delivered`,
`refused` or `withdrawn` is refused, named, and so is an item or an origin that does not exist. A split, a follow-up, a
report taken in and an accepted request give the item they write its origin themselves.\
Synopsis: `shop work link origin --item ITEM --origin ORIGIN`

```console
$ shop work link origin --item b250 --origin quote-20
b250 "work show prints the status of an item" has the origin quote-20
```

#### `shop work link request`

Names the job-thread a request kept with none is part of: the request's record names it under `part_of:`, in one
commit of the request, so `spec check` finds the request part of a job-thread.\
Synopsis: `shop work link request REQUEST --thread THREAD`

```console
$ shop work link request q12 --thread job-thread/evals
q12 is part of job-thread/evals
```

#### `shop work unlink`

Takes the link between an item and a report back out of both: the item no longer names the report, in one commit of
the item, and a comment on the issue says the item is unlinked. With `--quote` or `--decision`, takes the item's link to
that quote or design-decision out of the item's header, in one commit of the item.\
Synopsis: `shop work unlink --item ITEM (--report REPORT | --quote QUOTE | --decision DECISION)`

```console
$ shop work unlink --item b250 --report 12
b250 "work show prints the status of an item" no longer refers to the report https://github.com/dstengle/shopfloor/issues/12
```

#### `shop work decline report`

Declines a report, a fault or a wish a user filed as an issue of the plugin's repository: an entry on the issue holds
the reason, then the issue is closed. With `--original`, the report is declined as a duplicate, and the entry names
the report it repeats. A closed report is refused, named.\
Synopsis: `shop work decline report --report REPORT --reason REASON [--original ORIGINAL]`

```console
$ shop work decline report --report 14 --reason "Reported already: the fix is under way." --original 12
the report https://github.com/dstengle/shopfloor/issues/14 is declined as a duplicate of https://github.com/dstengle/shopfloor/issues/12 and closed
```

#### `shop work take in`

Takes a report into the backlog as a new item, `idea`, titled as the report, in one commit; the item and the report
are then linked as [`shop work link report`](#shop-work-link-report) links them.\
Synopsis: `shop work take in --report REPORT`

```console
$ shop work take in --report 12
b254 "work show crashes on an empty backlog" refers to the report https://github.com/dstengle/shopfloor/issues/12
```

#### `shop work take in to`

Takes a report into the backlog to an item, whatever its status: the shaping note goes under the item's `## Notes`, in
one commit, and the item and the report are then linked as `shop work link report` links them. An item that does not
exist is refused, named.\
Synopsis: `shop work take in to --report REPORT --item ITEM --shaping-note NOTE`

```console
$ shop work take in to --report 13 --item b250 --shaping-note "A user asks for the batch beside the status."
b250 "work show prints the status of an item" refers to the report https://github.com/dstengle/shopfloor/issues/13
```

#### `shop work retitle`

Gives an item that is not `delivered`, `refused` or `withdrawn` a new title, keeping its id, in one commit of the
item; a closed item is refused, named.\
Synopsis: `shop work retitle name title`

```console
$ shop work retitle b250 "work show prints the status and the batch of an item"
b250 "work show prints the status and the batch of an item"
```

#### `shop work describe`

Gives an item a plain title, a few words the pages show in place of its title, and a benefit, one sentence of what it
gives the person, each in place of any before, in one commit of the item; `shop work show` gives both. A plain title
longer than the plain title limit, 60 characters, is refused, naming it and the limit, and nothing is written.\
Synopsis: `shop work describe item [--plain PLAIN] [--benefit BENEFIT]`

```console
$ shop work describe b250 --plain "An item's status" --benefit "You see where an item stands without opening it."
b250 "work show prints the status and the batch of an item" is described
  plain title: An item's status
  benefit: You see where an item stands without opening it.
```

#### `shop work split`

Moves requirement lines of an item that is `idea` or `shaped` to a new item, numbered next, whose origin is
the old one: each line with its id, title and given block, the id it retires and its entries in the
`serves:` and `graph:` lists, which the old item no longer holds, and the item's status, ratings,
dependencies and request copied; both items in one commit. An item in another state is refused,
named, and so is a line the item does not hold. The new item is titled after the old one; `shop work retitle` names it.\
Synopsis: `shop work split name --requirement CAPABILITY#rN [--requirement ...]`

```console
$ shop work split b250 --requirement items#r12
b251 "work show prints the status of an item (split from b250)" split from b250 "work show prints the status of an item"
```

#### `shop work retire capability`

Keeps on an item the retirement of a capability whose behaviour is no longer the context's, with the design-decision
that retires it, as `- capability `<capability>` by design-decision/<slug>` in the item's `### retirements` block, in
one commit of the item. Once the item is applied, its batch keeps the capability's file, which holds the record of its
retired ids, and writes `status: retired` and `retired_by: design-decision/<slug>` into its frontmatter; a
`replaced_by: [<capability>, ...]` beside them names the capabilities that took its behaviour. A capability that holds
a live requirement is refused, naming the requirement (retire its ids in the item first); with no `--design-decision`
the request is refused naming the capability. `shop spec check` fails on a retired capability whose `retired_by:` names no design-decision, on a live
requirement it holds and on a `replaced_by:` naming a capability the specification does not hold.\
Synopsis: `shop work retire capability --capability CAPABILITY --item ITEM --design-decision DECISION`

```console
$ shop work retire capability --capability work-queue --item b250 --design-decision design-decision/the-batch-replaces-the-queue
b250 "The work queue is retired": retires the capability work-queue by design-decision/the-batch-replaces-the-queue
```

#### `shop work answer`

Answers the question of an item that is `needs-input` (parked mid-batch), and moves it back to `shaped`.\
Synopsis: `shop work answer name answer`

```console
$ shop work answer b253 "Yes, every item, whatever its status."
b253 "work names prints every item" shaped
```

#### `shop work answer report`

Answers a report, a fault or a wish a user filed as an issue of the plugin's repository: an entry on the issue holds
the answer, and the report stays open (a question to the reporter, say). A closed report is refused, named.\
Synopsis: `shop work answer report --report REPORT --answer ANSWER`

```console
$ shop work answer report --report 12 --answer "Which version of the plugin runs, as shop tools probe prints it?"
the report https://github.com/dstengle/shopfloor/issues/12 is answered and stays open
```

#### `shop work backlog`

Prints every item, one table a state, in rank order, with what each waits on; an idea with no shaping note waits on
`shop work shape --note`. Writes nothing.\
Synopsis: `shop work backlog [--json]`

```console
$ shop work backlog
...
## shaped (29)

| rank | item | title | provenance | value | urgency | size | score | waiting on |
|---|---|---|---|---|---|---|---|---|
| 1 | b65 | An item with no notes is groomed before it is shaped | not-known | high-value | medium-urgency | small | 5.00 | - |
| 2 | b66 | A scenario's Given with an unknown condition word is refused | not-known | high-value | medium-urgency | small | 5.00 | - |
...
```

#### `shop work show`

Prints where an item, a request, a quote or a directive stands. With no target it prints what `shop work list` prints.
Of an item it gives every link by type: those its header holds, and, when there is one, `depended on by`, `merged into`,
`epic` and `batches`, each worked out from what holds the item; `--json` gives them under `links`. It gives the item's
origin too, and when that origin leads back to others, a `chain` line: an item leads to its own origin, a review finding
to the item it is about, back to where the work began.

Of any other artifact of the shop it prints the whole text, by the name `shop work open` opens it by: `epic-<n>`,
`batch-<n>`, a review `batch-<n>/review-<k>`, `handoff-<n>`, a record by its date and slug or by its id, or the measurement of a
batch, such as `2026-12-22-batch-543`. A name of nothing is refused, naming it.\
Synopsis: `shop work show [--json] [--part N] [target]`, where the target is `i<n>` (or `b<n>`), `q<n>`, `quote-<n>`,
`directive-<n>` or one of those names.

- `--part`: the part to give of an answer of more than 30,000 characters, the most an agent is shown whole. Such an
  answer is given in parts, the first when none is named, and each but the last ends with the command that gives the
  next. With `--json` the content holds the `text` of the part, its number (`part`), how many there are (`parts`) and
  that command (`next`), and the whole response is within the limit too, so a text that fits only without `--json` is
  given in parts with it. An item, a request, a quote or a directive is given as its fields instead when no part is
  named; where they pass the limit their long texts and lists are cut, and a notice, `shortened to the answer limit`,
  names the command that gives the first part of the whole.

```console
$ shop work show b250
b250 "work show prints the status of an item"
  status: ready
  provenance: human
  value: medium-value
  urgency: medium-urgency
  size: small
  capability: -
  origin: quote-20
  depends on: -
  quotes: quote-20
  decisions: -
  reports: -
  requests: -

## Notes

The person wants to see where an item stands at a glance.

## Requirements

### items

#### [r31] An item shown gives its status
While an item is `shaped`, when the person shows the item, the backlog service shall return the status of the item.
```

#### `shop work listing`

Lists the quotes, the handoffs or the records of the shop, the newest first: a line for each, with the name `shop work
show` takes, its date and its first words. The measurements of batches are among the records. Writes nothing.\
Synopsis: `shop work listing [--search PHRASE] [--part N] [--json] listing`, where the listing is `quotes`, `handoffs`,
`records` or `shop`.

The listing `shop` is of every artifact of the shop: items, epics, batches, reviews, quotes, directives, handoffs,
decisions, records, capabilities, requirements and Python files, each with its name, its kind and its title. With
`--search` it is the search of `shop work open --search` answered in the terminal: the best match first (what the phrase
names, then what it titles, then those whose name and title hold the words, then the others), each with the words around
the first place where one stands in its text, or `no matches`.

- `--search`: list only those whose name, title and text hold all of these words, in any order, in capitals or not.
- `--part`: the part to give of a listing too long for one answer, as for `shop work show`.

```console
$ shop work listing quotes --search "open the epic"
quote-466  2026-12-22  yes, open the epic
...
```

#### `shop work names`

Prints every item and batch with its name beside its id, one table. Writes nothing.\
Synopsis: `shop work names [--hook]`

- `--hook`: the SessionStart hook's form: under one line telling the session to name things, a table of at most 50
  open items (not delivered, refused or withdrawn) in the backlog's rank order and of the batches not merged or
  abandoned, then, when more items are open, a line naming `shop work names` for the rest; nothing when there is
  nothing to show. See [Hooks](#hooks).

```console
$ shop work names
| id | name | status |
|---|---|---|
| b1 | Requests between repositories over GitHub issues | withdrawn |
| b2 | Request lines into an upstream in the downstream's own terms | idea |
...
```

#### `shop work display`

Prints a message with each item's short title beside its id at its first mention (a title over 60 characters cut to
59 and an ellipsis) and each batch's number of items and their ids beside its id. A batch named with a context name
(`messaging/batch-3`, `messaging's batch-3`) is that context's; one named alone is that of the context folder the
session works in, and in a shop folder stays as written. Writes nothing.\
Synopsis: `shop work display (--message <text> | --hook)`

- `--message`: the message, as a session would show it. A later mention of an id, an id no item or batch has, one
  already followed by its title (a double quote or a parenthesis) and one inside a longer word (a branch, a path)
  stay as written.
- `--hook`: the MessageDisplay hook's form: the `delta` of the JSON on stdin given back as
  `hookSpecificOutput.displayContent`, shown in its place; nothing when nothing changes. See [Hooks](#hooks).

```console
$ shop work display --message "b1 is in batch-3; b1 is next."
b1 "Fix the parser" is in batch-3 (2 items: b1, b2); b1 is next.
```

### Batches

A batch builds ready items together: one branch `batch-<n>`, one task (and worktree) an item, one pull request.
These are the commands the batch's driver runs; [Concepts](../concepts.md) draws the states.

#### `shop work batch start`

Picks the ready, unblocked items that pass the bar, in rank order, and starts a batch of them.\
Synopsis: `shop work batch start`

It makes the branch `batch-<n>` in its own worktree, applies the items' lines to `spec/` (their ids into `unbuilt:`),
regenerates the features and commits that, citing each item. On the base branch it commits
`.shop/batches/<n>/plan.md` with the items moved to `in-batch`. It writes the batch brief for the driver (never
committed). It is refused while `spec/` or `features/` has uncommitted changes, and while another batch is `building`
or `in-review`, naming it; a batch `awaiting-merge` holds no other back. The batch size comes from
`batch_size` in `.shop/delivery.toml`. It stops short of the review limit (`[review] size`, 1000 changed lines): an
item whose estimated change (from its size rating, its requirement lines and its model lines) would take the batch past
it after the items picked before is left out and stays `ready`; the first item is picked whatever its estimate.

It takes no second item of an epic while a ready item of another epic, or of no epic, that passes and fits is left,
since two items of one epic mostly change the same files; when none is left it takes the items it passed over, in rank
order, so a batch is never smaller for it.

Its driving instruction says how the session runs the batch: by the graph runner, the one driver of a batch, and the
whole request that starts it, the `shop work batch run <batch>` to run in the background and the path of
its node runs' log.

```console
$ shop work batch start
batch-34 building: t1 b250 "work show prints the status of an item"
batch brief: .../repo/.shop/worktrees/batch-34-driver/brief.md
driving instruction: graph-runner: run `... work batch run batch-34` in the background (Bash, run_in_background) and wait for the notice of its end, never polling it; its node runs' log: .../repo/.shop/worktrees/batch-34-driver/node-runs.jsonl
```

With LangGraph missing, a line after the instruction names it, the version the plugin pins and the command that
installs the toolchain; run it, then follow the instruction:

```text
langgraph 1.3.0 is not installed, so the graph runner cannot run this batch until the toolchain is installed: run `python3 .../scripts/shop tools install`
```

#### `shop work batch status`

Prints where a batch stands: its items, its tasks, its reviews. With no batch, the one being built, else one awaiting its
merge, else the last. With `--json` the
envelope's `content.batch` is the batch in the read object form: an object of its `id`, its `kind`, each attribute
of its kind (`status`) and each relation word with the ids it relates (`holds` its items, `has` its tasks,
workspaces, kept changes, proposed change and reviews), its plan's fields beside; and, each in the same form,
under `items`, `tasks`, `workspaces` (each task's worktree, `batch-<n>-t<k>`), `kept changes`
(the commits of a task after its lines commit, by full hash: `cites`, `for`, `touches`, `conflicts with`), `files`,
`proposed changes` (the pull request, by URL), `reviews` (`review-<k>`), `review findings` (`grade`, `triage`,
`status`, `on`, `cites`), `refused finishes` (`t<k>-refused-<j>`) and `reasons`. A thing had is `of` what has it,
a thing held `in` what holds it. Writes nothing.\
Synopsis: `shop work batch status [--json] [batch]`

```console
$ shop work batch status batch-34
batch-34 awaiting-merge, base main, pull request https://github.com/ex/ctx/pull/1
plan: .shop/batches/34/plan.md
reviews: 1, last clean
  b250 "work show prints the status of an item" in-batch
  t1 b250 "work show prints the status of an item": done, branch batch-34-b250
```

#### `shop work batch run`

Runs a batch to its end, agents and all, by the batch's own graph (`batches.run`): that is the only way a batch is
run. A batch awaiting its merge needs no graph: the run is done at once, naming its pull request. One abandoned is
refused, `batch abandoned`.\
Synopsis: `shop work batch run [--json] batch`

One run at a time drives a batch. The run holds it while its graph runs, and the response names it, its driving run:
the batch, the graph runner that drives it, and the session. While another run holds the batch it is refused with
`batch held by another run`, naming that driving run. A run that was killed does not keep the batch: the next run
takes it over once the holder's process is gone.

batches.run's graph is compiled from the specification at the batch's base revision, kept in the batch's driver folder as `graph-<base revision>.py`, and run
on the batch. Where that specification declares no such graph, which is every context but one that writes its own, the
graph the plugin ships is run instead, kept as `graph-shipped.py` and named as the `shipped graph`: nothing is compiled,
and it takes your context's folders, settings and `CLAUDE.md` as they are there. It answers when the graph ends, hours later on a large batch, with the graph's outcome (`done`,
`refused` with its reason, or `broken`) and the batch's pull request; `node-runs.jsonl` in the same folder says
meanwhile what has run. It needs LangGraph at the version the plugin pins, which `shop tools install` installs, and is
refused without it. The batch is held while the graph runs, and let go when it ends.

A run of the graph that ends `refused` or `broken` leaves the batch where it stands, held by no run: once what it
names is settled, run the same command again to carry the batch on.

```console
$ shop work batch run batch-34
batch-34 awaiting-merge: done
compiled graph: /repo/.shop/worktrees/batch-34-driver/graph-6ff8a6be0385.py
graph run: /repo/.shop/worktrees/batch-34-driver/graph-run-1.json
driving run: batch-34-graph-runner-1-6f1c2a9e-0b7d-4c55-9a53-2f1f3d8c7e10
named: proposed change:https://github.com/example/repo/pull/34
```

#### `shop work batch end`

Ends a driving run, whatever it ended with, so that another run may drive its batch. `shop work batch run` ends its
own; run it yourself for a run you stopped by hand. The name is the one `shop work batch run` gave or its refusal
named.\
Synopsis: `shop work batch end driving-run`

```console
$ shop work batch end batch-34-graph-runner-1-6f1c2a9e-0b7d-4c55-9a53-2f1f3d8c7e10
batch-34-graph-runner-1-6f1c2a9e-0b7d-4c55-9a53-2f1f3d8c7e10 ended
```

#### `shop work batch route`

Routes a node run of the batch's own graph (`batches.run`): given the operation the node ran (`--from`), the outcome
it ended with (`--outcome`: `done`, `returned` or `refused`) and the file holding its reply (`--reply`), it returns the
next requests the routing decisions make, each naming every thing its operation takes, from the same queries `shop
work batch next` reads. `--task`, `--item` and `--finding` name what the node run was about, and `--open-question` gives
the question a settler was asked, on a task or, with `--finding`, on a review finding: one it settled is kept on the item, under its notes, with the answer. Each correction of a review
finding it requests is kept as under way until the batch is resumed: after a task is finished or an item parked, an open
finding to fix now is corrected before the batch is submitted, and one whose correction is under way is not asked for
twice. Once a finding is corrected, the batch is submitted, or, where an amendment of its item set the task running
again, that task is finished first. Routing the run's entry (`--from batches.run`) holds the batch for the compiled graph that asked, and ends the
run refused while another run holds it. With `--lines` it lists every routing decision with its requirement id instead.\
Synopsis: `shop work batch route [--from NODE] [--outcome OUTCOME] [--reply REPLY] [--task TASK] [--item ITEM]
[--finding FINDING] [--open-question OPEN_QUESTION] [--lines] [--json] [batch]`

#### `shop work batch resume`

Gives each pending task its worktree, `batch-<n>-t<k>` on the branch `batch-<n>-i<j>` (`batch-<n>-b<j>` for an item `b<j>`), and prints what each running
task builds. It also gives back a lost worktree, and one for each open review finding, and forgets the corrections of
review findings `shop work batch route` kept as under way.\
Synopsis: `shop work batch resume batch`

```console
$ shop work batch resume batch-34
batch-34 building: plan .shop/batches/34/plan.md
t1 b250 "work show prints the status of an item": running in .shop/worktrees/batch-34-t1 on batch-34-b250: build items#r31; then work batch done batch-34 t1, or work batch park batch-34 b250 --question <text>
```

#### `shop work batch done`

Sets a running task done, once its worktree is clean, its commits cite the item (`Item: i<n>`, or `Item: b<n>`), its ids have left
`unbuilt:` and the tests pass.\
Synopsis: `shop work batch done batch task`

The tests are `[batch] tests` of `.shop/delivery.toml` (default `python3 -m pytest -q -p work_items`), run in the
task's worktree, only the ones the task's change reaches: a capability's `tests/scenarios/test_<capability>.py` when
the item holds one of its ids or a commit of the task touches its feature, and a `tests/scripts/` test that names a
Python file the task touches; the pytest plugin `work_items` leaves the others out. `shop work batch review` runs them all.
The worktree holds no virtual environment, so `python3` is the `.venv/bin/python`, else `venv/bin/python`, of the
worktree, else of the base checkout; a path under `.venv/` or `venv/` is the base checkout's, and a leading
`NAME=value` goes into the tests' environment. A chore's check and a check of `[review] checks` are read the same way
(`python3` left as it is before a script of the plugin's own in a review's check).
Where `.shop/delivery.toml` holds the code rule `layout` (`[code] rules`), it refuses a change of the task that adds a
layout path to a Python file, naming it as `<path>:<line>: layout path <text>`; a context that holds no such rule may
locate its files as it likes. There it also runs [`shop tools check`](#shop-tools-check) on the change against the
batch's base, and refuses a finding of ruff, vulture or import-linter the change adds to a Python file it touches
(`Python file adding a finding`); one the file already had at the base is not refused, whatever line it is on now.
Where the context keeps a step vocabulary (`vocab.py` among its scenario tests), it audits the steps of the item's own
scenarios, as [`shop features vocab --check`](#shop-features-vocab) does, and refuses one with no handler (`step with no
handler`), or an audit that could not run, as when a handler file fails to import, with its traceback (`audit check
breaking`); a context bound with plain pytest-bdd is not audited.
For an item that holds a chore, it then runs the chore's check there and refuses while it exits non-zero or leaves a `refused`, `failed` or `broken`
[outcome](#things-every-command-shares) unread (the tests are read the same way), and refuses a commit of the task that touches a path the chore does not name other than the task's own changelog entry (`changelog.d/batch-<n>-t<k>.md` beside the changelog). Once the worktree is
clean and on its branch, every check is run before it refuses, and the refusal names each that failed with its output
(under `--json`, one error each):

```console
$ shop work batch done batch-34 t1
work batch done: t1 b250 "work show prints the status of an item": the tests `python3 -m pytest -q -p work_items` failed in .shop/worktrees/batch-34-t1 (exit 1):
...
$ shop work batch done batch-34 t1
batch-34 t1 b250 "work show prints the status of an item": done
```

#### `shop work batch amend`

Applies an in-batch item's lines again on `batch-<n>` and on its task's branch, after `shop work line` changed them: the
lines it last applied are taken out and its lines as they now read applied, one commit on each branch citing the item. A new id
is renumbered past the other items' lines on the batch branch (the item committed again on the base), a line applied
before with the same text keeps its place in `unbuilt:`, and a `done` task is set `running` again. Refused for an item
that is not `in-batch`, and while the task's worktree has uncommitted changes.\
Synopsis: `shop work batch amend item`

```console
$ shop work batch amend b253
batch-35 b253 "work names prints every item" amended: applied on batch-35, batch-35-b253
```

#### `shop work batch park`

Sets an item of the batch `needs-input` with a question, and takes its lines out of `batch-<n>`; the rest of the
batch carries on. You answer with [`shop work answer`](#shop-work-answer).\
Synopsis: `shop work batch park --question QUESTION [--discard] batch item`

- `--question`: what the person is asked; `shop work backlog` shows it.
- `--discard`: throw away the uncommitted changes in the item's worktree (refused without it while there are any).

```console
$ shop work batch park batch-35 b253 --question "Should work names print withdrawn items too?"
batch-35 b253 "work names prints every item" -> needs-input: Should work names print withdrawn items too?
```

#### `shop work batch review`

Merges the in-batch items' branches into `batch-<n>`, writes each task's changelog entry
(`changelog.d/batch-<n>-t<k>.md` beside the changelog, `plugin/changelog.d/` in shopfloor) at the end of the
changelog's `## Unreleased` heading and removes the entries, runs the tests, pushes, and opens the batch's draft pull
request. The batch goes `in-review`. A merged specification that has a requirement with no scenario (`shop spec check`'s
`v_s3`) is refused before the tests run, naming each one and `v_s3`.\
Synopsis: `shop work batch review batch`

In a shop of several bounded contexts, each may say in its settings file which paths of the others its tests check (the
setting `context_checks.<name>`, below). Where the batch changes a file under such a path, that check's tests run after
the batch's own, in the batch's worktree. The tests that break are run again once, alone: when they all pass, the
submit goes on and prints each as `succeeded alone: <test>`; one that breaks again refuses it with the
`breaking scenario` reason, naming the context, the files and each such test. Every test that broke is kept
(`shop measure list failures`). With no such file changed nothing more runs.

On a second round it also checks that each fix commit cites an open finding (`Finding: f<k>`) and each open finding
has one.

```console
$ shop work batch review batch-34
next: work batch brief batch-34, the pr-reviewer on it, then work batch reviewed batch-34
https://github.com/ex/ctx/pull/1
```

#### `shop work batch brief`

Writes the brief of the next review of a batch's pull request, for the `pr-reviewer` agent: the range, the items'
lines, the whole text of each design-decision an item refers to (`shop work link decision`), the summary of each accepted
`judgement` decision for any code (`shop work decision --audience`), the rules and the `[review] checks` runs (with
none given, the default checks, `shop tools size` only with the code rule `size`), each with its outcome beside the one at the batch's
base (`Outcome: failed (base: passed)`), or its exit code when it says no outcome. A `shop tools check` among the checks is
left out: `shop work batch done` ran it already. Nothing is committed.\
Synopsis: `shop work batch brief batch`

```console
$ shop work batch brief batch-34
.shop/worktrees/batch-34-review-1/brief.md
```

#### `shop work batch reviewed`

Records the reviewer's reply, read from the `pr-reviewer` dispatch's transcript (`--reply <transcript>`, else the
newest `pr-reviewer` transcript of the session's store whose prompt names the brief; the reply relayed to the session
has `<`, `>` and `&` escaped), or from the findings file saved where the brief says when no transcript is found: writes
`.shop/batches/<n>/review-<k>.md`, posts it on the pull request, and moves the batch back to `building` while a
finding is open, or to `awaiting-merge` (the pull request marked ready) when none is. A reply is refused with the
`reply outside the findings form` reason, naming every slip in it at once: a line the findings file does not have, a
`fix now` finding with no item of the batch, an earlier finding left unanswered, or a `- where:` place, a file and a
line, that is in no hunk of the batch's whole change (a finding about anything else has `- where: -`).\
Synopsis: `shop work batch reviewed batch [--reply transcript]`

```console
$ shop work batch reviewed batch-34
batch-34 review 1: 1 finding -> awaiting-merge; the pull request https://github.com/ex/ctx/pull/1 is ready for the person's merge
```

#### `shop work batch findings`

Reads a reviewer's reply on its own, with no batch to check it against: a reply in the findings form (the one `shop
work batch reviewed` reads) prints each finding as `<triage>: <title> (<place>)`, and with `--json` returns each
finding's grade, triage, title, item and place, with the verdict and the earlier findings' statuses. A reply outside
the form is refused with the `reply outside the findings form` reason, naming the reply and every slip in it at once;
a reply file that cannot be read is refused naming it.\
Synopsis: `shop work batch findings --reply REPLY`

```console
$ shop work batch findings --reply reply.md
fix now: abandon leaves the initiative started (src/b1.txt:1)
observation: the message could name the initiative (-)
```

#### `shop work batch read-findings`

Reads the review findings of a batch whole, for the one who fixes them: each finding whose status is `open`, whatever
its triage, or with `--finding` the one named, open or not. A finding is given with its grade, triage, title, status, item, place, the
review that raised it, its text, and the lines at its place with three on each side, as the batch's branch holds the
file (none for a finding with no place, or a line the branch does not hold). With `--json` each is in the read object
form, with its `place`, `finding text` and `excerpt`. A batch with no open finding says so; a finding the batch does
not hold is refused with the `review finding outside the batch` reason, naming it. Nothing is changed.\
Synopsis: `shop work batch read-findings batch [--finding f<n>]`

```console
$ shop work batch read-findings batch-34 --finding f1
### f1 Important fix now: abandon leaves the initiative started
- status: open
- item: b1 "Abandon"
- where: src/b1.txt:1
- review: review-1
The line says `abandoned`; the code writes `started`.

src/b1.txt on batch-34:
1: abandoned
```

#### `shop work batch node`

Runs one graph node of a batch's graph alone for the batch: the graph `shop work batch run` would run, kept in the
batch's driver folder, run with `--node <operation>`. The node runs once, on the agent, agent model and agent effort
its settings give it, and its node run is kept in the run log `node-runs.jsonl` of the driver folder. It is never
routed, so nothing runs after it and the batch is not taken from a run that drives it. The response is `done` with the
node run; an operation no node of the graph runs is refused, naming it. It needs LangGraph installed.\
Synopsis: `shop work batch node --node NODE --request REQUEST`

```console
$ shop work batch node --node reviews.review --request batch-34
batch-34 reviews.review: done
node run reviews.review-3f9a1c2e: done, agent model opus, agent effort high
run log: /home/me/notes/.shop/worktrees/batch-34-driver/node-runs.jsonl
```

#### `shop work batch reopen`

Takes a batch that is `awaiting-merge` back to `building` with the person's comment on its pull request, saved as a
findings file (the form `shop work batch reviewed` reads, with at least one `fix now` finding): writes it as
`.shop/batches/<n>/review-<k>.md`, puts the pull request back to a draft, and commits both. A batch in any other
state is refused, naming it, as is any while another batch is `building`, naming that one.\
Synopsis: `shop work batch reopen batch --finding file`

```console
$ shop work batch reopen batch-34 --finding findings.md
batch-34 review 2: 1 finding, 1 fix now -> building
  open f2 Important b12 "Recover a post whose URL was never committed" src/request_post.py: the post is lost
```

#### `shop work batch merged`

Records the merge of the batch's pull request once GitHub says it is merged and its merge commit is in the base: the
in-batch items become `delivered`, and the batch's worktrees, review folders, brief folder and item branches are
removed.\
Synopsis: `shop work batch merged batch`

```console
$ shop work batch merged batch-34
batch-34 merged
```

#### `shop work batch abandon`

Abandons a batch: its pull request is closed, its in-batch items are `ready` again, and its worktrees are removed.\
Synopsis: `shop work batch abandon [--discard] batch`

- `--discard`: throw away uncommitted changes in its task worktrees (refused without it while there are any).

```console
$ shop work batch abandon batch-35
batch-35 abandoned
```

#### `shop work settings set`

Sets one setting of `.shop/delivery.toml` in its own table, every comment and other key kept, and commits it. The
settings are `base`, `batch_size`, `batch.push`, `batch.tests`, `batch.worktrees`, `batch.rules`,
`review.size`, `review.checks`, `code.rules`, `prices.<model>`, `agents.<role>` (the agent model of an agent role: `implementer`, `fixer`, `reviewer`, `shaper`, `judge`, `settler` or `runner`, one of `haiku`, `sonnet`, `opus`, or a table of any of `model`, `effort` and `agent`), `nodes.<service>.<operation>` (such a table for one node of a compiled graph) and `context_checks.<name>` (a check of other bounded contexts of the shop, a table of `watches` and `tests`); a setting the plugin does not read, or a value not of its type, is refused, naming it.\
Synopsis: `shop work settings set setting value`

- `value`: a TOML value (`7`, `["a", "b"]`, `{ input = 3.0, output = 15.0, cache_read = 0.3 }`); a text setting's may
  be the bare text.

```console
$ shop work settings set review.size 1500
.shop/delivery.toml: review.size = 1500
```

A context check's `watches` lists folders or file globs from the top level of the repository (`*` stays within one
folder, `**/` goes below), and its `tests` is the command that runs the tests that check them, from the context's own
folder. The command prints pytest's short summary, which names each test that broke:

```toml
[context_checks]
pages = { watches = ["shopfloor/plugin/scripts/spec_page*.py"], tests = "python3 -m pytest -q tests/scenarios/test_pages.py" }
```

#### `shop work context keep`

Keeps a bounded context in this shop under its context id, in `.shop/contexts.toml`, and commits it. An id
that is not of the context id form, `bounded-context/<domain>/<path>`, is refused, naming it. The shop's product id is
its product's id, read off `.shop/product/product.toml`; while the product has an id, an id outside it is refused,
naming it, and with none any id of the form is kept. An id the shop keeps already is refused, naming it. With
`--project`, the bounded context is founded in a project folder of its own too, in the same commit: the shop file
`shop.toml` of the shop folder (the top level of the repository) lists the folder under the context's name, the last
part of its id, and the folder gets each of these it does not hold already: `spec/index.md` naming the id, a layout
file `context.toml` of the default layout, `.shop/contexts.toml` keeping its own id, and `pytest.ini`.\
Synopsis: `shop work context keep id [--project PROJECT]`

- `--project`: the project folder, relative to the shop folder.

```console
$ shop work context keep bounded-context/missingmass.io/shopsystem/language
kept bounded-context/missingmass.io/shopsystem/language
$ shop work context keep bounded-context/missingmass.io/shopsystem/messaging --project messaging
kept bounded-context/missingmass.io/shopsystem/messaging in messaging
```

#### `shop work context list`

Prints the id of each bounded context this shop keeps, one a line; while it keeps none, this bounded context's id
alone.\
Synopsis: `shop work context list`

```console
$ shop work context list
bounded-context/missingmass.io/shopsystem/shopsystem-bdd
```

#### `shop work context paths`

Prints where the bounded context of a context folder keeps its spec, features, tests, code and shop folder, one a
line, each a path in the context folder: the folders its layout file `context.toml` names, and for each entry it
leaves out, or when the folder holds no layout file, the default layout's: `spec`, `features`, `tests`, `scripts` as
its code and `.shop`. A layout file is TOML in UTF-8 whose optional `spec`, `features`, `tests` and `shop` are each a
relative folder and `code` a list of relative folders; one out of that form is refused, naming it. The context folder
is the one `--context-folder` names, else the nearest folder at or above `--root` that holds a layout file or
`spec/index.md`; every command's `--root` defaults to that folder of the current directory. A shop folder whose shop
file `shop.toml` lists context folders while it holds no layout file and no `spec/index.md` is refused, naming the shop
file: its bounded contexts are in the folders `shop work locate contexts` prints. After them come four paths of the
shop folder: its backlog, its delivery settings file `delivery.toml`, the file of the plugin version it was last
upgraded to, and the scratch folder the plugin keeps files in only while it works.\
Synopsis: `shop work context paths [--context-folder FOLDER]`

```console
$ shop work context paths
spec: /home/me/notes/spec
features: /home/me/notes/features
tests: /home/me/notes/tests
code: /home/me/notes/scripts
shop: /home/me/notes/.shop
backlog: /home/me/notes/.shop/backlog
delivery: /home/me/notes/.shop/delivery.toml
plugin-version: /home/me/notes/.shop/plugin-version
scratch: /home/me/notes/.shop/scratch
```

#### `shop work locate contexts`

Prints the context folder of each bounded context of the shop, one a line: every folder the shop file `shop.toml` of
the shop folder lists, else, while it lists none or there is no shop file, the shop folder itself, its one context
folder. A shop file is TOML in UTF-8 whose optional `contexts` table holds each context's folder, relative to the shop
folder, by the context's name, and whose optional `record` names the one of them whose shop folder keeps what is said
at the shop folder (`shop work quote` and `shop work directive` run there write to it); one out of that form is
refused, naming it, and so is a `record` that names no bounded context the file lists. The shop folder is the one
`--shop-folder` names, else the top level of the git repository of `--root`. The layout file and the shop file are
described in [the layout reference](layout.md).\
Synopsis: `shop work locate contexts [--shop-folder SHOP_FOLDER]`

```console
$ shop work locate contexts
/home/me/shop/shopfloor
/home/me/shop/messaging
```

#### `shop work inspect`

Inspects the shop: whether it keeps every part of its configuration. The check fails naming every part that is missing
or wrong at once, each with what mends it: the context configuration `.shop/contexts.toml` while it keeps no bounded
context or is out of its form (TOML in UTF-8 whose `contexts` is a list of ids), each id it keeps that is not of the
context id form, this repository while it has no plugin version file `.shop/plugin-version`, and that file while it
holds no version (a file that is not UTF-8 holds none), and, of `.shop/delivery.toml`, each agent role, each node
setting and the driver setting out of the delivery settings form. Either fault of the plugin version file is mended by writing the
release the repository is on in it, one line, committing the file and running `shop migrate upgrade`; only a repository
of 0.23.1 or before, which never had the file, runs the upgrade without one. The product file is not inspected. It
changes nothing, and no other command, batch or hook runs it.\
Synopsis: `shop work inspect`

In a shop whose context configuration and plugin version file are in place, as the notes example's:

```console
$ shop work --root docs/examples/notes-cli inspect
the shop keeps every part of its configuration
```

#### `shop work open`

Opens an artifact of the shop as a readable page in the browser: its kind, its title, its status where it has one and
its whole text, with a link for every artifact its text or a field of it names, on a requirement's page for the
capability it is in, and on the page of an item in a batch or delivered for each requirement it brought. Below the text,
under "Named by", the page links back to every other artifact that names the one you opened, by kind, each with its
title; the item that brought a requirement is there on the requirement's page. So you follow the work from a review to
its batch, its item and the words it came from, or from a requirement to the item that says why it exists, without
leaving the pages. The page of a capability starts with its purpose, then says how many of its requirements are built
and holds its other details folded; each requirement's id is a link to its page, one that is not built is marked so, and
a job a requirement serves is said with its job statement where the product holds it. The page of a requirement says below its line which
requirement it replaced and which one is in its place, then, under "Why it is here", the job statement of each job it
serves, which item brought it and in which merged batch, each quote and each design-decision that item's notes or lines
name, with its title, and each review of that batch; it shows its scenario with a link for the test module that runs
it and a link for each Python file its item's commits changed. A tracked Python file opens by its path as its numbered lines, and beside each block of them stands a
link for each item the last commit of those lines cites in its `Item:` line; a block whose commits cite no item, or that
is not committed yet, has none. The page of an item links each Python file its commits changed, where the file is now.

The page of an item, a batch, a review, an epic, a quote, a directive, a handoff, a design-decision or a record is an
app, as the work page is. From the top it has its kind, its name and its status, its title,
and all its fields when `All fields` is opened; of an item, the chain of what it came from, the first origin first; what
it is connected to, by kind (an item's quotes, design-decisions, epics, batches and requirements, what it waits for and
what waits for it, and last what only names it); and its text. An epic says how many of its items are delivered of how
many, and shows those still to deliver first, then the delivered, and last the refused and the withdrawn, which are not
counted. A batch says which of its items wait on the person, each with its questions, or `nothing waits on the person`. A link chosen there opens beside the page, which stays as it was,
or from the bottom of a narrow screen, with the same header and its own connections, one thing at a time; `Open its
page` leads to the thing's own page. The page's address keeps what is open beside it, so the back button and a copied
link work.

The first page takes a few seconds in a large shop, as every artifact is read once. The command starts a server on this machine (127.0.0.1) alone, prints the page's address and answers
until you interrupt it; each page is made from the files when it is asked for, and nothing is written. A name of
nothing the shop holds is no link, and opening one is refused, naming it; in the browser the page then holds the name in
its search box, with a link for the front page.

The shop's name at the top left of every page is a link for the front page, and beside it every page has a search box.
Write the words you remember, or a name, and the page of the search links each artifact,
the Python files too, whose name, title and text hold between them all of those words, with its kind and its title. The
words are whole ones, in any order, in capitals or not. The artifact whose name you wrote comes first, then those whose
name and title hold the words, then those that hold them in their text; when nothing does, the page says `no matches`.
`--search` opens the page of a search from the terminal.

With no name it opens the front page, at the server's address `/`: what the product is for, who it is for and each of its
jobs, beside each job a link for every capability that serves it; each live capability beside its purpose, with how many of its
requirements are built and how many are not, those with no requirement folded; what is in flight, the started epics,
the open batch and the ready items, each a link; and what changed recently, the last five merged batches, newest first,
each with the date it was merged, as git has it, and a link for each item it delivered with its title. A shop with no
product is told that no product is described yet, and has the rest there.

The server also gives what the work page shows as one JSON object, with none of its layout, at the address `/work.json`:
the prioritized items, the started epics with their items still to deliver, the batches being built, the work completed
and the batches merged last, each list in the page's order. A program that shows the work reads it there. What the page of any artifact shows is
at `/artifact.json?name=<artifact name>`: its kind, title, status, fields and text, the chain an item came from, its
connections, and each place its text names another artifact; a name of nothing is answered 404, naming it.\
Synopsis: `shop work open [--search SEARCH] [--json] [name]`

- `--search`: the search phrase, the words or the name to look for in every artifact, in place of a name to open.

The name is an item `i<n>` (or `b<n>`), `batch-<n>`, a review `batch-<n>/review-<k>` (or `"review <k> of batch-<n>"`),
`quote-<n>`, `epic-<n>`, `directive-<n>`, `handoff-<n>`, a record or a batch's measurement by its id or its
`<date>-<slug>`, a design-decision `design-decision/<slug>` or
`"decision <nnnn>"`, a capability such as `batches`, a requirement `batches#r446` (or `"batches r446"`), or the path of
a Python file from the context folder or from the top of the repository; a retired requirement's name opens
it in its last words, those of the item that wrote it or else those its capability's file last held in git, or, where
they are found nowhere, the capability that retires it. With `--json` the page's parts are printed and no server starts.

```
$ shop work open "review 1 of batch-34"
http://127.0.0.1:41873/batch-34/review-1
Open it in a browser; interrupt (Ctrl-C) to stop.
```

### Requests

A request is one bounded context asking another (its upstream, or itself) for behaviour, carried on a GitHub issue.
Each step below commits the request file `.shop/requests/q<n>.md`, then posts the step on the issue and commits its
URL. The examples follow one request, `q48`, that this repository raised to itself.

#### `shop work request`

Asks an upstream (or this context): writes the request, opens its issue, and commits both.\
Synopsis: `shop work request [--from ASKER] [--ask ASK] [--to TO] [--source SOURCE] [--thread THREAD] [--raised-for RAISED_FOR] title`

- `--from`: the asker: this bounded context's id, or `internal` for a request this context raises to itself
  (optional; default: this context).
- `--ask`: what the asker needs, in its own words (default: the title).
- `--to`: the upstream, one of `spec/index.md`'s `## Upstreams` (default: the one upstream, or this context).
- `--source`: the origin of a request this context asks itself; `--thread` or `--raised-for` for one another
  context asks.

```console
$ shop work request "Show an item's status in work show" --from bounded-context/missingmass.io/shopsystem/shopsystem-bdd --source observation/missingmass.io/shopsystem/shopsystem-bdd/2026-10-25-probe-repositories-again --ask "When I run work show on an item, I want to see its status."
q48 https://github.com/ex/ctx/issues/1
```

#### `shop work offer`

The upstream's offer, under `## Offer`: each capability that may serve the request quoted by its requirements,
each under its title, with only the terms they mention, so the asker can write lines in the upstream's words. With no
`--capability` the offer is the note alone, no vocabulary. It passes the turn to the asker and prints the request, its
status and its turn.\
Synopsis: `shop work offer [--capability CAPABILITY] [--note NOTE] request`

```console
$ shop work offer q48 --capability backlog --note "work show prints an item's title and rating today; the backlog capability would hold the status too."
q48 awaiting-asker asker
```

#### `shop work fits`

The asker's answer to an offer when existing behaviour already serves it: the request is `delivered` and its issue
closed.\
Synopsis: `shop work fits [--serves SERVES] request`

```console
$ shop work fits q49 --serves items#r12
$ shop work show q49
q49 delivered asker
it is the asker's turn, on https://github.com/ex/ctx/issues/2
  resolution line 1: items#r12
```

#### `shop work propose`

The asker's lines, one `--line` each, in the upstream's words; it prints the request, its status and its turn.\
Synopsis: `shop work propose [--line LINES] request`

```console
$ shop work propose q48 --line 'When the person shows an item, the backlog service shall return the status of the item.'
q48 awaiting-asker asker
```

#### `shop work suggest`

The asker's term proposal: terms for the upstream to take into its own vocabulary, each a vocabulary entry
`- **<word>** (<part of speech>) → <model element>. <definition>`. It is kept as the request's next line, posted on
its issue, and settled with `shop work outcome` like any line; `shop work accept` writes the terms of an accepted one
into the item. It prints the request, its status and its turn.\
Synopsis: `shop work suggest --term-proposal TERM_PROPOSAL request`

```console
$ shop work suggest q48 --term-proposal='- **shelf** (noun) → object shelf. A place the person keeps books on.'
q48 awaiting-asker asker
```

#### `shop work turn`

Passes a request's turn to the other side, posts it, and prints the request, its status and its turn.\
Synopsis: `shop work turn request`

```console
$ shop work turn q48
q48 awaiting-upstream upstream
```

#### `shop work ask`

The upstream's question on one line of a request.\
Synopsis: `shop work ask request line question`

```console
$ shop work ask q48 1 "Should the status be the item's state, such as ready?"
```

#### `shop work reply`

The asker's answer to a question of a request; it prints the request, its status and its turn.\
Synopsis: `shop work reply request question answer`

```console
$ shop work reply q48 1 "Yes: the state the backlog shows it under."
$ shop work show q48
q48 awaiting-upstream upstream
it is the upstream's turn, on https://github.com/ex/ctx/issues/1
  line 1: unsettled - When the person shows an item, the backlog service shall return the status of the item.
  question 1: line 1: Should the status be the item's state, such as ready?
  answer 1: Yes: the state the backlog shows it under.
```

#### `shop work outcome`

The upstream's outcome of one line: `accepted`, `rewritten`, `refused`, `question` or `withdrawn`. An accepted line
is parsed in this context's grammar first.\
Synopsis: `shop work outcome [--into INTO] [--group GROUP] [--reason REASON] [--line TEXT] request line outcome`

- `--into <capability>`: where an accepted line goes; `--group "<title>"`: the title its requirement takes.
- `--reason`: why, under the request's `## Reasons` (needed for `refused`).
- `--line`: the counter-proposal of a `rewritten` line.

```console
$ shop work outcome q48 1 accepted --into backlog
```

#### `shop work accept`

Accepts a request whose lines are settled: it becomes a `shaped` item with each accepted line under its capability,
and the request is `accepted`.\
Synopsis: `shop work accept request`

```console
$ shop work accept q48
b250 "Show an item's status in work show" shaped
```

#### `shop work resolve`

Writes which requirement holds each accepted line, and in which version; the request is `delivered`.\
Synopsis: `shop work resolve [--line N REQUIREMENT VERSION] request`

```console
$ shop work resolve q48 --line 1 items#r31 0.38.0
```

#### `shop work list`

Prints each request with its status, and each observation no source cites. Writes nothing.\
Synopsis: `shop work list [--json]`

```console
$ shop work list
request q14 accepted
request q48 delivered
request q49 open
observation observation/missingmass.io/shopsystem/shopsystem-bdd/2026-10-15-proposal-argues-many 2026-10-15
...
```

#### `shop work list reports`

Prints each open report of the plugin's repository that no item refers to, its issue's URL and title: the reports a
session reviews, each then taken in, answered or declined. Writes nothing.\
Synopsis: `shop work list reports`

```console
$ shop work list reports
https://github.com/dstengle/shopfloor/issues/12 work show crashes on an empty backlog
```

#### `shop work sync`

Brings the requests up to date with their issues: each comment a record does not hold is applied and recorded, a new
ask on this context's own repository becomes a request, and every request is printed with whose move it waits on.\
Synopsis: `shop work sync`

```console
$ shop work sync
q14 "Requests go through one shared tool" accepted: the upstream's turn, waiting on this side
q48 "Show an item's status in work show" delivered
q49 "Print the item's title in work show" open: the upstream's turn, waiting on this side
```

#### `shop work watch`

Watches the open requests' issues and prints each new comment or ask once, then ends. Nothing is committed.\
Synopsis: `shop work watch [--every EVERY] [--polls POLLS] [--forward] [--hook]`

- `--every`: seconds between polls (default 60).
- `--polls`: give up, refused, after this many empty polls (default: never).
- `--forward`: wake on GitHub's events through `gh webhook forward`, polling notifications where it cannot. Claude
  runs this one with the Monitor tool.
- `--hook`: the SessionStart hook's form. See [Hooks](#hooks).

```console
$ shop work watch --every 1 --polls 1
work watch: nothing new after 1 poll
```

### The person's words, decisions and records

#### `shop work quote`

Copies the person's message holding these words, with the two messages before and after it, into
`.shop/quotes/<n>.md`, and commits it. Later, `shop work show quote-<n>` prints it.\
Synopsis: `shop work quote [--session SESSION] [--transcript TRANSCRIPT] [--hook] [words]`

- `--session`, `--transcript`: where to look (default: the session the prompt hook kept).
- `--hook`: the UserPromptSubmit hook's form. See [Hooks](#hooks).

```console
$ shop work quote --transcript ~/.claude/projects/-home-vscode-shopsystem-bdd/72e23fa5-6dee-49f3-a1d1-7e79096a0501.jsonl "I trust you to make some delightful docs."
quote-24 "I trust you to make some delightful docs."
$ shop work show quote-20
quote-20 "Once 4.0 is done, take a new backlog item to make some nice …"
  session: 72e23fa5-6dee-49f3-a1d1-7e79096a0501
  date: 2026-11-10
...
```

#### `shop work directive`

Keeps a short-term direction of the person in the repository, never in a session's memory: their words as a quote
(found as `shop work quote` finds them) and a `live` directive citing it, `.shop/directives/<n>.md`, in one commit. With
`--quote`, a directive of a quote already kept.\
Synopsis: `shop work directive [--session SESSION] [--transcript TRANSCRIPT] [--quote QUOTE] [words]`

```console
$ shop work directive --quote quote-42
directive-1 "Merge and release while I am away." citing quote-42
```

#### `shop work directives`

Prints the live directives, each with its id, date, age and words. Writes nothing.\
Synopsis: `shop work directives [--all] [--hook]`

- `--all`: every directive, with its status.
- `--hook`: the SessionStart hook's form: the live directives' words under one line telling the session to follow
  them and pass them on in every brief, then their number for the session to tell the person, and an offer of the
  directive review (the skill `shopfloor:reviewing-directives`) when more than ten are live or one is older than
  7 days, naming those; nothing when none is live. The review is offered once a day at most: the day is kept under
  `${XDG_CACHE_HOME:-~/.cache}/shopsystem-bdd/directive-reviews/`, outside the repository. A session that answers a
  message of a conversation (`shop work converse`) is told to offer it only when the message asks about the
  directives, whatever was offered that day. With `--json` the offer is left out and no day is kept. See
  [Hooks](#hooks).

#### `shop work promote`

Promotes a live directive to what it became, once the session has written it: an item, a design-decision or a
line of `CLAUDE.md`. A directive that is not live, or a target that does not exist, is refused, naming it.\
Synopsis: `shop work promote --to TO name`

```console
$ shop work promote directive-1 --to b20
directive-1 "Merge and release while I am away." promoted to b20
```

#### `shop work drop`

Drops a live directive, with the reason. A directive that is not live is refused, naming it.\
Synopsis: `shop work drop --why WHY name`

#### `shop work handoff`

Hands off to the next session, before a restart or near a session's context limit: the session's summary (what it was
doing, what was settled, its next step and what it asked the person) kept with what is in flight, gathered by itself:
the batches neither merged nor abandoned, the items waiting on the person, each started epic with its items not
delivered, the number of live directives, and the plugin the session runs beside the one Claude Code has installed.
It is written as `.shop/handoffs/<n>.md`, named `handoff-<n>`, `open`, in one commit that marks each earlier open
handoff `superseded`. The SessionStart hook shows the newest open handoff until a session takes it up with `--taken`;
a handoff that is not open, or that does not exist, is refused, naming it.\
Synopsis: `shop work handoff [--taken HANDOFF] [--hook] [summary]`

- `--taken`: take up the open handoff `handoff-<n>` this session started from: it becomes `taken`.
- `--hook`: the SessionStart hook's form: the newest open handoff under one line; nothing when none is open. See
  [Hooks](#hooks).

```console
$ shop work handoff "batch-278 is awaiting merge; next, merge it and release 0.60.0."
handoff-1 kept in .shop/handoffs/1.md
$ shop work handoff --taken handoff-1
handoff-1 taken
```

#### `shop work converse`

Takes forward a message the person wrote in a conversation with the shop, which messaging's shop agent port hands it:
the shop's conversation graph runs on the message with the conversation's handoff. The message is routed first: rules
settle the clear ones by their words, or by the question the handoff leaves open, and a fresh
`shopfloor:message-router`, which reads only, judges the rest. The route is one of `recall`, `keep`, `discuss`,
`decide`, `shape`, `build`, `investigate`, `reports`, `release`, `session` and `ask`, or `answer` when it cannot be
told; `--json` gives it as `conversation route`. Each run is kept in a folder of its own under
`.shop/scratch/conversation-runs/`, never committed: `run.json` holds the message, its handoff and its route, written
before the message is taken further, and `node-runs.jsonl` a line for each agent run.

What happens next depends on the route:

- `build`: a fresh `shopfloor:item-picker`, which reads only, names the items the message asks to be built, or asks
  which. The command gives each its go-ahead, opens a batch, starts the batch's run and answers with the batch and its
  items, without waiting for the run; it never merges a batch. The run's output is kept as `batch-run.txt` in the
  folder above. The batch holds every ready item with a go-ahead, not only the ones named. While another batch is
  being built or in review, the answer names that batch and none is started; when no batch can be opened, it gives the
  reason. No batch is opened when none of the items named is `ready`: the answer gives the status of each and asks what
  to do. Nor is one when the graph library, LangGraph, is missing: the answer names it and the command that installs it.
  `--json` gives the `batch`, its items as `names`, and the `reason`; when no batch is opened for either of these two,
  `names` holds the items asked for, and the graph library when it is missing.
- Any other: a fresh agent answers the message, told what its route does and permitted only what its route permits;
  every other tool call is denied. `recall` answers from the shop's reading commands and changes nothing; `keep`
  keeps your words as a quote, then as an idea, a directive or a note on the item you speak of, and says what it kept;
  `discuss` and `ask` answer with a recommendation and at most one question, writing at most the quote; `decide` reads
  your reply against the question or proposal that was open and writes your choice where it belongs; `session` tells
  what is in flight and what waits on you; `release` releases nothing from a conversation and says why;
  `investigate` ends in a record and its ideas. These run as `shopfloor:shop-conversant`, which edits no file, but
  `investigate`; `shape` (which shapes the items the message is about and answers with what became ready, or its one
  question), `reports` and `answer` run as `shopfloor:shop-agent`, bypassing permissions, as before.

Each agent runs headless in the shop's repository with the grants the graph adapter contract gives it (the plugin's
own where the contract binds none), and an answer with its route's. The command prints the conversation answer,
which messaging posts in the conversation. When an agent fails to answer, to shape or to pick, the command fails,
naming the conversation message.\
Synopsis: `shop work converse --message MESSAGE [--handoff HANDOFF]`

- `--message`: the conversation message, as the person wrote it.
- `--handoff`: the conversation handoff, what the run reads first of the conversation.

#### `shop work epic open`

Opens an epic: a goal with a finish that the person states, with its title, its goal in their words and the quotes it
rests on, kept as `.shop/epics/<n>.md`, named `epic-<n>`, and committed. An epic is `draft` when opened: it groups
ideas and its items do not flow until the person starts it. One without a title or a goal is refused, naming it.\
Synopsis: `shop work epic open [--goal GOAL] [--quote QUOTE] [title]`

- `--quote`: a quote `quote-<n>` the epic rests on; give it once for each.

```console
$ shop work epic open "Epics flow end to end" --goal "Work flows through the epics I state." --quote quote-197
epic-1 "Epics flow end to end" opened, draft
```

#### `shop work epic start`

Gives a draft epic the person's go-ahead: it becomes `started`. Only the person starts an epic; one that is not a
draft is refused, naming it.\
Synopsis: `shop work epic start epic`

#### `shop work epic join`

Puts an item into an epic that is not closed. An item is in one epic at most: an item in another epic, a closed epic
and an epic that does not exist are refused, naming the epic.\
Synopsis: `shop work epic join --to EPIC item`

```console
$ shop work epic join b1208 --to epic-1
b1208 joins epic-1 "Epics flow end to end"
```

#### `shop work epic remove`

Takes an item back out of an epic; an item the epic does not hold is refused, naming it.\
Synopsis: `shop work epic remove --from EPIC item`

#### `shop work epic close`

Closes an epic once its goal is met or given up; a closed epic is refused, naming it.\
Synopsis: `shop work epic close epic`

#### `shop work epic show`

Prints an epic: its title, status, goal and quotes, and a table of its items with their statuses, each item after the
items of the epic it depends on. Writes nothing; an epic that does not exist is refused, naming it.\
Synopsis: `shop work epic show [--json] epic`

#### `shop work epic rank`

Gives an epic that is not closed its place among the epics that are not closed, `1` the first, kept as `rank:` in its
file and committed; when another epic holds that place, it and each epic after it move one place on, in the same
commit. A closed epic, or one that does not exist, is refused, naming it.\
Synopsis: `shop work epic rank epic rank`

```
$ shop work epic rank epic-1 1
epic-1 "Epics flow end to end" ranked 1
```

#### `shop work epic roadmap`

Prints the roadmap: each epic that is not closed, in rank order (an epic with no rank after the ranked ones), with its
status, its rank and a table of its items with their statuses and values, each item after the items of the epic it
depends on and otherwise by value, the highest first; then the open items in no epic, in the same order. A closed
epic is left out. Writes nothing.\
Synopsis: `shop work epic roadmap [--json]`

#### `shop work epic note`

Drafts the release note for the next release's CHANGELOG section: the items delivered since the newest release tag
(an item `delivered` now that was not at the tag; every delivered item where no tag is reachable), each epic that holds
one of them in rank order as a heading with its status, `closed` or not, and its delivered items under it, then the
delivered items in no epic. An epic that holds no delivered item is left out. `--since <tag or commit>` drafts from
another release; one git does not know is refused, naming it. Writes nothing.\
Synopsis: `shop work epic note [--since SINCE] [--json]`

#### `shop work epic flow`

Prints the flow: for each `started` epic in rank order it names each of its items that is `idea`, `refined`, `shaped`
or `ready` with its next step: `refine item`, `shape item`, `ready item` or `batch item`, and `ask the person` with the
question of an idea a question is on, those first, together, so the person answers them at once. An item in no started epic (a draft or
closed epic's, or one in no epic) is not in it; `shop work batch start` fills a batch from the highest-ranked started
epic first, a second item of an epic only after the other epics' and the loose items, but builds an item only with its own go-ahead: starting an epic is no go-ahead. Writes nothing.\
Synopsis: `shop work epic flow [--json]`

#### `shop work epic follow-up`

Writes a follow-up a session notes while delivering an item (a bug, a review finding, a needed follow-up) as an idea
whose note names that item and, when an epic
that is not closed holds the item, joins it to that epic; each change
committed alone. An item that does not exist is refused, naming it.\
Synopsis: `shop work epic follow-up --from ITEM title`

```
$ shop work epic follow-up "Fix the parser's error on an empty line" --from b1210
b1220 "Fix the parser's error on an empty line" idea, a follow-up of b1210, joins epic-1 "Epics flow end to end"
```

#### `shop work epic clusters`

Prints the ideas in no epic grouped by their dependency graph, for a session to propose candidate epics to the person:
an idea and an idea it depends on share a cluster, so each cluster is a connected component of the dependencies
between those ideas and a lone idea a cluster of its own, the largest cluster first. Each idea's row gives the
capability it belongs to (`shop work place`), the hint for its part of the product; clusters are linked by
dependencies only, never by capability. An item in an epic, or one that is not an idea, is left out, so the clusters
shrink as epics take ideas. Writes nothing and opens no epic.\
Synopsis: `shop work epic clusters [--json]`

#### `shop work decision`

Writes a design-decision, `spec/decisions/<nnnn>-<slug>.md`, rewrites `spec/decisions/index.md`, and commits both.\
Synopsis: `shop work decision [--amend DECISION] [--summary SUMMARY] [--tier {check,requirement,judgement}] [--decision DECISION] [--context CONTEXT] [--alternatives ALTERNATIVES] [--enforced-by ENFORCED_BY] [--verified-by {scenario,check,judgement,monitor}] [--rests-on RESTS_ON] [--audience {any code}] [--supersedes SUPERSEDES] [--source SOURCE] [--by BY] [--slug SLUG] [--date DATE] [title]`

- `--summary`, `--tier`, `--decision`: required; it is refused, naming each one missing.
- `--context`, `--alternatives`: the other sections. These three take text, or `@<file>`.
- `--enforced-by`: a test (`check` tier) or a requirement (`requirement` tier); repeatable.
- `--rests-on`, `--verified-by`: for a decision that routes a universal condition. `--rests-on` names only a
  universal condition (`U<n>` or its id, a live condition of `spec/universal.md`); any other id is refused, naming it.
- `--audience "any code"`: the decision bears on whatever code a task writes, so every review brief gives its summary
  (of a `judgement` decision in force), whether or not an item refers to it.
- `--source`: where the decision came from (a quote, a request, another decision); repeatable.
- `--supersedes <id>`: an accepted decision this one replaces (its id, path or number); it is set `superseded`
  and committed with the new one. A decision not accepted, or an id that names none, is refused, naming it; repeatable.
- `--amend <id>`: in place of a title, adds each `--enforced-by` and `--rests-on` an accepted decision (its id, path
  or number) does not name yet, sets its `--audience`, changes nothing else of it, and commits it with the index. When
  it says all of it already, it completes and changes no file. A decision not accepted is refused, naming it.

```console
$ shop work decision "The command reference defers to --help" --summary "Where the command reference and --help differ, --help wins." --tier judgement --decision "Each command's --help is its contract; the reference page links to it and never overrides it."
spec/decisions/0093-the-command-reference-defers-to-help.md
```

#### `shop work record`

Writes a record, `.shop/records/<date>-<slug>.md`, adds its row to `.shop/records/README.md`, and commits both. A
record that exists is refused: a committed record is never edited.\
Synopsis: `shop work record [--kind {analysis,design,measurement,review-finding,decision-argument}] [--summary SUMMARY] --body BODY [--about ABOUT] [--slug SLUG] [--date DATE] [--design [DESIGN]] [--plan] title`

- `--body <file>`: the record's text, under its title.
- `--summary`: its row in the index, one line.
- `--about <id>`: the node, item or batch it is about, one this repository holds (default: the bounded context).

```console
$ shop work record "Command reference layout" --kind analysis --summary "Why the command reference has one section a tool" --body body.md
.shop/records/2026-11-10-command-reference-layout.md
```

With `--design` it files a design: the folder `.shop/records/<date>-<slug>/` with its `design.md` and its row in the
index. With `--plan --design <design>` it files a plan, `plan-<k>.md`, in the folder of that design (its folder's
name, path or id); a design that does not exist is refused, naming it.

```console
$ shop work record "Notes app" --design --summary "How the notes app is built" --body design.md
.shop/records/2026-11-21-notes-app/design.md
$ shop work record "Plan 1: the store" --plan --design 2026-11-21-notes-app --body plan.md
.shop/records/2026-11-21-notes-app/plan-1.md
```

#### `shop work observe`

Files an observation: an entry of `.shop/records/observations.md`, its heading the id
`observation/<context path>/<date>-<slug>`, with `about:`, `by:` and `date:` over its text, and commits it.\
Synopsis: `shop work observe [--about ABOUT] [--by BY] [--slug SLUG] [--date DATE] text`

```console
$ shop work observe "The batch brief names no test command when [batch] tests is unset."
observation/example.com/shop/ctx/2026-11-21-the-batch-brief-names-no-test
```

## shop spec: the spec, checked

`shop spec` reads `spec/` and `.shop/`, checks them, and parses lines. It was called `model` before 0.38.0; `model`
still works in 0.38 and prints a notice that it goes in the next release. `decisions`, `rules --write`,
`constructs --write`, `annotate` and `catalogue entry` write files and commit nothing. The product's commands
(`product`, `actor`, `job`, `subdomain`, `context`, `assign`, `reassign`, `plays`, `unassign`, `drop`), `publish` and
`obtain` commit what they keep.

### `shop spec parse`

Parses a line in the context's grammar and prints its tree, or its refusal with a hint.\
Synopsis: `shop spec parse [--file FILE] [--form] [--item b<n>] [line]`

- `--form`: print the line's meaning (its logical form) instead of its tree. Read this one.
- `--file`: parse every line of a file, numbered. A relative path is read under `--root` (default: the current
  directory), an absolute one as given. A file that does not exist, a folder and a file that is no text are refused.
- `--item b<n>`: read the line as it reads once the terms, relation rows, lines and model lines the item holds are
  applied to the specification, on a copy, as `shop work ready` applies them; nothing in `spec/` changes. Use it to see why
  a line of an item is refused without running `shop work ready`.

```console
$ shop spec parse --form 'When the person shows an item, the backlog service shall return the status of the item.'
shall [x1: agent the person (constant), x3: service the backlog service (constant)]
  when [x2: item]
    request(e1, backlog.show, subject: x1, object: x2)
  response [x4: status]
    status(x2) = x4
    return(e2, subject: x3, object: x4)
$ shop spec parse 'When an item is readied, the backlog service shall return the status of the item.'
refused: the verb ready takes a subject, which a passive leaves out: agent readies item
  parsed up to: When an
  nearest words: item, items, `item`, term, stem
  may follow: (none)
```

The second line is a counter-example: the grammar has no "an item is readied", so it is refused. How to read a
refusal is in [Writing requirements](../writing-requirements.md).

### `shop spec lexicon`

Lists the context's words by category: actors, kinds, attributes, events, conditions.\
Synopsis: `shop spec lexicon [--check]`

- `--check`: report problems with the terms (`v_t4` to `v_t17`), the outcome `failed` when there is any.

```console
$ shop spec lexicon
actor (45)
  the person
  ...
  the backlog service
...
event (138)
  refuse  [pack request]
  ...
  return  [pack request]
...
```

### `shop spec explain`

Prints a requirement, what it also means because of other requirements, and what takes precedence over it.\
Synopsis: `shop spec explain requirement`

```console
$ shop spec explain items#r15
items#r15  While the status of an item is not `idea`, if the person shapes the item, then the backlog service shall refuse the request and name the item.
which also means:
  the backlog service shall change nothing (by U17)
  the backlog service shall name a reason (by U17)
```

### `shop spec check`

Solves the facts of the repository against the design model's rules and prints every violation (`v_...`), then
warnings (`w_...`), unresolved references and file problems. Its outcome is `failed` on any violation. A warning a
new bounded context expects at its stage (a job nothing serves yet, a product actor no actor plays yet) has a
`remedy:` line under its heading saying what clears it, and `--json` gives each under `remedies`. Without clingo, gf, gf-rgl or
pgf it could not run: it is refused, naming the missing one.\
Synopsis: `shop spec check [--json] [--limit LIMIT] [--item b<n>]`

- `--limit`: rows shown for each rule (the rest are counted).
- `--item b<n>`: check the specification as it reads once the item's lines, terms, model lines and `serves:` pairs
  are applied to it, on a copy, as `shop spec parse --item` reads a line; nothing in `spec/` changes. A job the item's
  requirements serve is then no `w_unserved_job`, before any batch applies them. What only a batch's apply writes is not
  reported: no `v_s3` of a requirement it applies (its scenario), no `v_a5` of one (the adapter
  contract's annotations); every other violation of its lines is, and fails the check.

In a context with a domain model it warns of a vocabulary drifting from the rest of the spec: an object of the model
no noun entry means (`w_unnamed_object`), a definition that says only where a file lives (`w_location_definition`),
a definition naming an id form, as `i<n>`, that no id of the context follows (`w_unseen_id_form`), and a term a
design-decision lists under its `revises:` field whose entry was last committed before the design-decision was
(`w_unrevised_term`): write the entry again to clear it.

There it also warns of each requirement whose nouns or verbs use an interface word, as `page`, `button` or `click`,
naming the requirement and the word (`w_interface_word`); those of a capability that specifies the pages service are
given as one number (`w_pages_interface_words`). The words are listed in the plugin's `grammar/interface-words.toml`.
A word the context's own domain model declares, as an object, an attribute or an operation, is a word of its domain and
neither named nor counted; a word only an imported pack brings still is.
With `--item`, only the item's own requirements are named.

```console
$ shop spec check
warning w_example  a requirement holds example data: a code or quoted string that names no declared constant  (41)
    capability/missingmass.io/shopsystem/shopsystem-bdd/analysis-tools#r37, .venv/bin/python
...
0 violations, 57 warnings, 0 unresolved references, 0 file problems
```

What each rule guards is in [the design model reference](design-model.md).

### `shop spec logic`

The temporal and entailment check of the codified lines: clashes between requirements (L1 to L8), and a warning of
each requirement that relates a thing to itself or compares a value with itself, with the words (L9). Give a capability,
or a requirement id for the findings that name it. A requirement it has no translation of is printed
`unread <id>: <what it cannot read>`, and the count says how many are unread in place of `no findings`; the exit is
the findings' alone.\
Synopsis: `shop spec logic [--json] [capability]`

```console
$ shop spec logic backlog
no findings
```

### `shop spec rules`

Prints every rule's code and plain label, violations first.\
Synopsis: `shop spec rules [--json] [--write] [--check]`

- `--write`: write the rule catalogue `grammar/rules.md`; `--check` says whether it is current. The catalogue is
  part of the plugin's specification: each entry's purpose, `Since:` and `Changed:` (items, or a release for the oldest), and its fact sets,
  the entry's test ([the catalogues](design-model.md#the-catalogues-are-specification)).

```console
$ shop spec rules
v2  a standing edge touches something that is not standing
v3  a request's resolution names something that is not a requirement of the spec
...
```

### `shop spec forms`

Prints every file form a context keeps: its name, its path, the command that writes it (or the plugin's item
that will give it one) and, of a form with frontmatter, the kinds its `kind:` may say (`kind: <a> | <b>`).\
Synopsis: `shop spec forms [--json] [--check]`

- `--json`: print `{"forms": [{"name", "path", "writer", "kind"}], "frontmatter": [{"form", "kinds", "required"}]}`,
  each form's `kind` the kind of its writer: `command`, `item` (a plugin item that will give it one) or `hand`; and of
  each form with frontmatter, by its name, the kinds its `kind:` may say, each with the type of its `id:`, and the
  fields it requires besides the two.
- `--check`: print nothing and pass unless a form is written by hand; each such form is named on stderr and the
  outcome is `failed`.

```console
$ shop spec forms
item                             .shop/backlog/b<n>.md                                                  work idea                          kind: item
item's requirement line          .shop/backlog/b<n>.md ## Requirements                                  work line
...
capability                       spec/capabilities/<name>.md                                            work line --capability             kind: capability
...
```

### `shop spec annotate`

Writes, under each operation of each adapter contract (`spec/adapters/cli.toml`), the requirements that govern it:
each requirement whose trigger requests the operation, its refusals among them, as
`requirements = ["<capability>#r<n>: <line>", ...]`
([adapter contracts](adapters.md)), then each requirement the structure of an aggregate gives for it, by its own name
(`shop spec derive`). It prints each contract it wrote (`annotated`) or found
current (`current`) and exits 0.\
Synopsis: `shop spec annotate [<adapter contract> ...] [--check]`

- `--check`: write nothing; each stale contract is named on stderr and the outcome is `failed`. `shop spec check` fails the same
  contract too, naming each operation and requirement (`v_a5`, `v_a6`).

```console
$ shop spec annotate
annotated spec/adapters/cli.toml
$ shop spec annotate --check
```

### `shop spec prepare`

Prints this bounded context's contract at a version, in the contract form (`contract.toml`): `context` and `version`,
then a table of each object, of each operation (its parameters, outcomes, reasons, the requirements that govern it as
`shop spec annotate` gathers them, and its properties) and of each event (the operation that raises it and its
properties). It writes nothing and exits 0. A property is written on the operation's or the event's model line:
`idempotent by <parameter>`, `compensated by <operation>`, `followed by <event>`, and an event's `; delivery: <text>`
and `; when: <text>`; `shop spec check` fails one that refers to a parameter, an operation or an event the model does
not declare (`v_m8`).\
Synopsis: `shop spec prepare --contract <version>`

```console
$ shop spec prepare --contract 1.0.0
context = "bounded-context/example.org/fixture/domain-model"
version = "1.0.0"
...
```

### `shop spec publish`

Keeps this bounded context's contract at a version as `.shop/contracts/<version>/contract.toml`, in the contract
form with `status = "published"`, and sets every contract kept as published before it `superseded`, in one commit.
The contract holds what `shop spec prepare` prints, every requirement of the context and every term of its own. With no
`--version` it is kept at the latest kept version's last number one more, else at `1.0.0`. A version a contract is
kept at already is refused, naming the version, and so is a context with a requirement that does not conform to the
language reference, naming the requirement.\
Synopsis: `shop spec publish [--version <version>]`

```console
$ shop spec publish --version 1.2.0
published .shop/contracts/1.2.0/contract.toml
```

### `shop spec fetch`

Prints the contract kept as published, or with `--version` the one kept at that version, as a downstream context
reads it; it writes nothing. A version no contract is kept at is refused, naming the version.\
Synopsis: `shop spec fetch [--version <version>]`

```console
$ shop spec fetch --version 1.2.0
context = "bounded-context/example.org/fixture/domain-model"
version = "1.2.0"
status = "published"
...
```

### `shop spec obtain`

Keeps an upstream's contract, the one it keeps as published or with `--version` the one kept at that version, in
each adapter spec `adapters/<name>/` whose `providers:` name it, at the version the adapter spec pins the provider at
when it pins one: it asks the contract registry to register the contract for each such adapter spec. The shop-folder
adapter keeps it as `provider/<id's path>/<version>/contract.toml` under the adapter spec's folder (its id after
`bounded-context/`, so two upstreams whose ids end alike keep their own), where the adapter spec's provider check
reads it, byte for byte, one commit for each adapter spec; nothing is kept at the repository root, and it keeps no
context request and changes no other contract. The
upstream is a bounded context under `## Upstreams` of `spec/index.md`, read off the GitHub repository its `github:`
names. An id out of the context id form `bounded-context/<domain>/<path>` is refused, naming the id and
`id not in the context id form`; a repository GitHub does not serve (missing, private or not answering), naming the
bounded context and `bounded context unreachable`; an upstream with no contract, naming the bounded context; an
upstream no adapter spec has as its provider, naming the bounded context and `no adapter spec has the provider`; a
registration the registry refuses, naming the adapter spec and `contract not registered`. Obtained again, a contract
kept already is written again with the upstream's bytes, or left as it is when they are the same (`kept already`).\
Synopsis: `shop spec obtain <bounded context> [--version <version>]`

```console
$ shop spec obtain bounded-context/example.org/fixture/inventory
obtained adapters/stock-inventory/provider/example.org/fixture/inventory/1.2.0/contract.toml
```

### `shop spec product`

Declares the product this bounded context belongs to, its id and its purpose, kept in the product file
`.shop/product/product.toml` of the shop with its actors and jobs, in one commit. Declared again with its own id, the
purpose is replaced and the actors and jobs kept. An id not of the product id form, a dotted domain then a path (as
`example.org/notes`), is refused naming the id, and so is an id other than the one the product was declared with.\
Synopsis: `shop spec product <id> --purpose <text>`

```console
$ shop spec product missingmass.io/shopsystem --purpose "Specify, build and run bounded contexts."
declared the product missingmass.io/shopsystem
```

### `shop spec actor`

Declares an actor of the product, one it serves, kept among the product's actors in the product file, in one commit.
While the product has no id (no `shop spec product` yet) it is refused naming the product file; an actor not of the
product actor form, `the` and a noun (as `the writer`), is refused naming the actor.\
Synopsis: `shop spec actor <actor>`

```console
$ shop spec actor "the developer"
declared the product actor the developer
```

### `shop spec job`

Declares a job to be done of the product with its id, its actors, its job statement and the jobs it needs first,
kept in the product file in one commit; a job declared again replaces the one of its id and keeps its earlier
assignments (`shop spec reassign`). An id not of the job id form, lower-case words joined by hyphens (as
`keep-notes`), is refused naming the id, before anything else; a job kept already under another id can still be
assigned and dropped, and only its declaration again is refused. The product actor is checked
next: a job with no `--actor`, or with an actor the product does not hold, is refused naming `--actor`. The job
statement is checked for the job statement form only, `When <situation>, <actor> wants <motivation>, so they can
<outcome>.`; a statement of another form is refused naming `--statement`, a statement whose actor the product does
not hold naming the actor and `--actor`, a statement whose actor is not one of the job's `--actor`s naming
`--statement`, a need that is no job of the product naming `--needs`, and a need that depends on the job, directly or through the jobs it needs, so
that the needs would close a cycle, naming `--needs`.\
Synopsis: `shop spec job <id> --actor <actor> [--actor ...] --statement <text> [--needs <job> ...]`

```console
$ shop spec job j1 --actor "the developer" --statement "When a change is wanted, the developer wants it specified, so they can build it."
declared the job j1
```

### `shop spec slice`

Declares a slice of a job of the product with its id, the name of its entry use case (a command or a query, its
service and operation joined by a dot) and the bounded context that holds that use case, kept in the product file
`unmarked` in one commit; a slice declared again replaces the one of its id, `unmarked` too. An id missing or not
of the slice id form, lower-case words joined by hyphens (as `add-a-note`), is refused naming the id, before anything
else; a slice with no `--job`, or with a job that is no job of the product, is refused naming `--job`; one with no
`--use-case` naming `--use-case`; and one with no `--context`, or with a bounded context that is not in the product,
naming `--context`.\
Synopsis: `shop spec slice <id> --job <job> --use-case <use case> --context <bounded context>`

```console
$ shop spec slice add-a-note --job keep-notes --use-case backlog.idea --context bounded-context/example.org/notes
declared the slice add-a-note of the job keep-notes, entered by backlog.idea in bounded-context/example.org/notes, unmarked
```

### `shop spec subdomain`

Declares a subdomain of the product's domain map with its id, its subdomain type and the jobs it serves, kept in the
product file in one commit; a subdomain declared again replaces the one of its id. While the product has no id (no
`shop spec product` yet) it is refused naming the product file, before anything else. An id not of the subdomain id
form, lower-case words joined by hyphens (as `note-keeping`), is refused naming the id. A type other than `core`,
`supporting` or `generic` is refused naming `--type`, and a job that is no job of the product naming `--serves`.\
Synopsis: `shop spec subdomain <id> --type <type> [--serves <job> ...]`

```console
$ shop spec subdomain specification --type core --serves j1
declared the subdomain specification
```

### `shop spec context`

Declares a bounded context of the product's domain map with its id, the subdomains it addresses and the shop that
keeps it, kept in the product file in one commit; with no `--shop` it is a third-party provider. While the product has
no id (no `shop spec product` yet) it is refused naming the product file, before anything else. The id is of the
context id form `shop migrate init` and `shop work context` take, `bounded-context/<domain>/<path>`: one of another form is
refused naming it, so one bounded context is never kept under two ids. An id that does not lie under the product's id
is refused naming the id, a bounded context given no subdomain naming the bounded context and `--addresses`, and a
subdomain that is no subdomain of the product naming `--addresses`.\
Synopsis: `shop spec context <id> --addresses <subdomain> ... [--shop <shop>]`

```console
$ shop spec context bounded-context/missingmass.io/shopsystem/shopsystem-bdd --addresses specification --shop missingmass.io/shopsystem/shop
declared the bounded context bounded-context/missingmass.io/shopsystem/shopsystem-bdd kept by missingmass.io/shopsystem/shop
```

### `shop spec trace`

Prints a job's trace, writing nothing: the requirements that serve the job (by their `serves:` line),
every requirement the requests of a requirement in the trace reach (a line triggered on a request it
covers, followed up to three hops), each adapter spec whose `realises:` names a port line in the trace, and the
traces of the jobs it needs (its needs in the product file), each requirement and adapter spec once with why it is
in the trace. A job no requirement serves is refused naming it, as a job outside the product when it is no job
of the product and no open item's requirement serves it either; a job a requirement serves is traced, declared or not.\
Synopsis: `shop spec trace [--json] [--item b<n>] <job>`

- `--item b<n>`: trace the job as the specification reads once the item's lines and `serves:` pairs are applied
  to it, on a copy, as `shop spec parse --item` does; nothing in `spec/` changes. Without it a requirement the item
  dedicates to the job (`shop work line --serves`) is in no trace until a batch applies the item, and a job only such
  requirements serve is refused.

```console
$ shop spec trace j1 --json
```

Each requirement is printed as `<capability>#r<n> (<why>): <its text>`, the why one of
`serves the job by its own line`, `governs the operation <capability>#r<n> uses` and `needed job <job>: ...`, and each adapter spec as
`adapter spec <id> (realises the port line <capability>#r<n>)`. A provider's requirement, which a contract an adapter
spec in the trace holds lists under a provider operation it uses, is printed by its provider and its id,
`<provider id less bounded-context/>:<capability>#r<n> (governs the operation <operation> of <provider>@<version>,
which <adapter spec> uses for <port operation>): <its text>`, so that an id equal to one of this bounded context's
requirements, or of another provider's, is a requirement of its own.

The trace also says the job's coordination (decision 0134), derived from its lines and the domain model, never
declared: `saga` when it requests two operations of a driven port or more that have a `compensated by` property,
`long-running process` when a requirement on the outcome of a port operation it requests uses an operation that
performs a lifecycle transition, `port request` when it requests a port operation whose outcomes no requirement
handles. It is printed as the line `coordination: <kind>` under the trace's heading, and is the content's
`coordination`; a trace that requests no port operation has no coordination, prints no such line, and its content's
`coordination` is null.

### `shop spec show work`

Prints the work structure of the bounded context, drawn from its domain model and its vocabulary as markdown with
Mermaid: a flowchart of the work objects (product, job, slice, use case, bounded context, epic, item, batch, task,
context request, quote, directive, design-decision, record, handoff, report and question, those the model declares)
with an arrow for each relation of one to another that is not derived, a state diagram of each lifecycle of a work
object, and a table of each noun of the vocabulary with its meaning. It writes nothing unless asked to.\
Synopsis: `shop spec show work [--write | --check] [--json]`

- `--write`: keep it as the work structure page, the plugin's [work-structure.md](../work-structure.md).
- `--check`: write nothing; fail, naming the work structure page, when the page differs from it.
- `--json`: print it as JSON, `{"work objects", "arrows", "derived relations", "state diagrams", "terms", "text"}`.

```console
$ shop spec show work --check
current plugin/docs/work-structure.md
```

### `shop spec coupling`

Prints the coupling between the modules of the domain model (`spec/modules/`), writing nothing, each module a bounded
context the disentangling of a shop will make. A coupling is of the module depended on, by another module, and holds
each word the other module's vocabulary borrows (an entry of it meaning an element of the module's model), each element of the module the
other's model refers to, and each requirement of a capability of the other module that uses a word only the module
defines, and each Python file of the other module that imports one of the module's, the modules' Python files declared
in `.shop/modules.toml` (a table `[<module>]` with `files`, path patterns from the repository's root, `**` across
folders; a file two tables match is the first's, a file none matches no module's). A word two modules' vocabularies
each define for an element of their own is a homonym, no reliance: held apart (of the module of the word's second
entry) and counted in no figure, so a coupling of homonyms only is listed with none.\
Synopsis: `shop spec coupling`

```console
$ shop spec coupling --json
```

Each coupling is printed as `<module> by <other module>: <n> words, <n> elements, <n> requirements, <n> imports`,
then a line of its words, its elements (`object note`), its requirement ids and its imports
(`src/binder_shelf.py -> src/notes_store.py`) and its homonyms, the couplings with the most first. Under `--json` the
content is `{"couplings": [{"module", "by", "words", "elements", "requirements", "imports", "homonyms"}]}`; a context with no domain model
has no coupling.

### `shop spec derive`

Prints the requirements the structure of an aggregate gives, writing nothing: for each use case that adds or removes a
part of the aggregate, what the domain model says of the part, as a requirement in the grammar (a part refers only to
what the aggregate holds, has as many as its relation says, has its form, and is there to be removed). [The domain
model](domain-model.md#the-syntax) has the model line each comes from. An aggregate no domain model declares is refused,
naming it.

`--use-case <service>.<operation>` prints those of one use case instead. Of a query, a use case that reads an element, they
are what its operation line says: the element returned, a part of it returned, and each thing or part that is not there
refused by its name. A use case no domain model declares is refused, naming it.\
Synopsis: `shop spec derive (<aggregate> | --use-case <service>.<operation>)`

```console
$ shop spec derive product
$ shop spec derive --use-case 'product.drop job'
```

Each is printed on a line as `<name> (<basis>): <requirement>`, its name `<aggregate>/<basis>/<service>.<operation>` and
what it is derived from (`product/reference/product.declare-job/product-actor`); one of a query begins
with the element it reads (`note/whole/notes.read`). An aggregate whose structure gives none
says so. Under `--json` the content is `{"aggregate", "derived requirements": [{"name", "basis", "operation", "text"}]}`,
with `"use case"` in place of `"aggregate"` under `--use-case`.

### `shop spec compose`

Composes a requirement line from a line form, writing nothing: a JSON object of flat slots, each holding the words of
one element of the domain model. The line is printed as the grammar writes it, with its logical form under it, and
reads back as the same tree.\
Synopsis: `shop spec compose <line form>`

```console
$ shop spec compose '{"condition thing": "item", "condition value": "ready", "trigger actor": "the person", "trigger verb": "show", "trigger object": "item", "response service": "the backlog service", "response verb": "return", "response object": "item"}'
```

gives "While the status of an item is `ready`, when the person shows the item, the backlog service shall return the
item." A thing is "a" thing where the line first names it and "the" thing after.

| Slot | What it accepts |
|---|---|
| `condition thing` | a thing with an attribute that has values, with a state, or that holds or is held by another; left out with the other condition slots, the line has no While |
| `condition value` | a value of an attribute of the thing, with or without its backticks |
| `condition attribute` | the attribute the value is of, needed only where two attributes of the thing have the value |
| `condition state` | in place of a value, a state verb of the thing that takes no object (`break`) |
| `condition member` | in place of a value, a thing the condition's thing holds, by a `holds` relation of the domain model ("while an epic holds an item") |
| `condition container` | in place of a value, a thing that holds the condition's thing ("while an item is in an epic") |
| `condition container determiner` | which container: a determiner, as a thing slot's below ("while an item is in no epic"); left out, "an epic", or "the epic" where the line has named it |
| `trigger actor` | an actor the domain model declares, or an object of it that is a kind of agent, by its noun (`session`, "when a session shows the item") |
| `trigger verb` | an operation's verb, in its base form, that the actor is a subject of, or a verb of no operation that takes nothing after it (the request pack's `start`, "when a session starts") |
| `trigger object` | a thing the verb's frame takes; left out where the verb takes none |
| `response service` | a service the domain model declares |
| `response verb` | an operation's verb, or one of the request pack's (`return`, `keep`), that the service is a subject of; `refuse` is refused, naming `refusal object`, the slot that gives a refusal |
| `response object` | a thing the verb's frame takes; left out where the verb takes none |

More slots, all optional, give the constructs a line may use beside these:

| Slot | What it accepts | What the line then says |
|---|---|---|
| `condition owner`, `second condition owner`, `trigger owner`, `response owner`, `setting owner`, `second owner`, `refusal owner` | a thing that has the thing of the slot it goes with, by a `has` relation of the domain model | "the epic of the roadmap" in the thing's place |
| `condition negation`, `second condition negation` | `not` | "while the status of an item is not `ready`"; with a member or a container, that thing is then one the line has already named ("while an item is in an epic and a shelf does not hold the epic"), since "an item is not in an epic" reads two ways; say "an item is in no epic" by the container's determiner |
| `condition comparison` `one of` or `none of`, with a list of two values or more in `condition value` | values of one attribute of the thing | "while the status of an item is one of `idea` or `ready`"; "is not `idea` or `ready`" |
| `condition comparison` `after` or `before`, with `condition compared thing` in place of a value, and `condition attribute` where the two share several | a thing with the same attribute in the same value order; one of the condition thing's own kind is "another" | "while the size of an item is after the size of another item" |
| `condition comparison` `more than`, `fewer than`, `at most`, `at least` or `exactly`, with `condition count` | any thing, with no determiner, and a count, `one` to `ten`; with no state, member or container, any code too (`12`, `limit`) | "while the number of items whose status is `ready` is more than ten" (`fewer than` is then said "less than"); with a state, a member or a container, "while at least two items are in an epic" |
| `second condition thing`, then `second condition` with `attribute`, `comparison`, `value`, `compared thing`, `count`, `state`, `member`, `container` or `container determiner` | as the condition's, beside a first condition | "while the status of an item is `ready` and the item is in an epic" |
| `trigger second object`, `response second object` | a thing the verb's frame takes after a fixed word, beside its object; required where every frame of the verb that takes the object takes one | "joins the item to the epic", "shall notify the session of the handoff" |
| `parameter` | a parameter of the trigger's operation | "with a heading"; a flag, "with the draft" |
| `parameter value` | a value of the parameter, a thing its type names, or any text of a parameter of text | "with the heading `This autumn`" |
| `parameter owner` | in place of a value, a thing with the attribute the parameter names; of a thing for a value, that thing's owner | "with the heading of the roadmap" |
| `second parameter`, `third parameter`, `fourth parameter`, each with its `value` and its `owner` (`second parameter value`) | as the parameter's, of the same operation and none of the parameters before it | "with the heading `This autumn` and the size `wide`" |
| `missing parameter` | a parameter of the trigger's operation that the form does not give, or a list of them | "without a heading"; beside a parameter given, "with the size `wide` and without a heading" |
| `response negation` | `not` | "shall not return the item" |
| `setting thing`, `setting attribute`, `setting value` | in place of the response's verb and object, as the condition's thing, attribute and value | "shall set the status of the item to `ready`" |
| `second verb`, `second object` | as the response's verb and object | "shall return the item and keep the note"; the negation is of the first act only |
| `<thing slot> determiner` | `a`, `the`, `no`, `every`, `another`, `different`, `one` or `two`; `the` only of a thing the line has named or one with an owner, `another` and `different` only of one it has named, never `every` or `two` of the trigger's object or second object, nor `two` of an owner | "while no item is in an epic", "shall return every item", "joins the item to a different epic" |
| `<thing slot> whose value`, with `<thing slot> whose attribute` where two attributes of the thing have the value | a value of an attribute of the thing | "every item whose status is `ready`" |
| `<thing slot> relation` and `<thing slot> related thing`, in place of the two above | a state verb or a relation of the thing (`cite`, `have`, `hold`, `in`), or one of the other thing with it (`cited by`, `had by`, `held by`), and the other thing | "an epic that holds an item", "every item that the note cites" |
| `response object order attribute` and `response object order direction` | an attribute with a value order, of the thing with the determiner `every`, or of what the thing holds by a `holds` relation with `a`, `the` or none; and `ascending` or `descending`. None in an act with `response negation`, nor by an attribute that would read of both | "shall return every item, ordered by size, in ascending order"; "an epic, ordered by size, in descending order", of the items it holds |
| `refusal object`, `refusal reason` | in place of every act of the response, the thing, the actor or the parameter of the trigger the refusal names, and the reason in any words, which may be left out | "If ..., then the backlog service shall refuse the request and name the item and the `item not ready` reason"; with no reason, "... and name the item" |

```console
$ shop spec compose '{"trigger actor": "the person", "trigger verb": "show", "trigger object": "item", "response service": "the backlog service", "refusal object": "item", "refusal reason": "item not ready"}'
```

A thing slot is `condition thing`, `second condition thing`, `trigger object`, `response object`, `setting thing`,
`refusal object`, or the owner slot of one of them: `condition thing determiner`, `response owner relation`. The two second
object slots take the same slots beside them (`trigger second object determiner`), but no owner. A thing with
no determiner is said "a" or "the" as the line has named it. What `no`, `every` or `one` picks out is named in its own
clause alone, so the same thing after it is "a" thing again. A thing with an owner takes no clause, since "the item of an
epic whose status is ..." reads of the epic: the owner takes it, where the thing could not take the same one.

```console
$ shop spec compose '{"condition thing": "item", "condition thing determiner": "no", "condition container": "epic", "trigger actor": "the person", "trigger verb": "show", "trigger object": "epic", "response service": "the backlog service", "response verb": "return", "response object": "item", "response object determiner": "every", "response object whose value": "ready"}'
```

gives "While no item is in an epic, when the person shows an epic, the backlog service shall return every item whose
status is `ready`."

`response object`, `second object`, `refusal object` and `missing parameter` take a JSON list where the line says several
things: `"response object": ["epic", "item"]` gives "shall return an epic and an item". The owner slot beside such a list
takes a list too, the owner of each thing in its place and `null` for a thing with none (`"response owner": [null,
"epic"]`, "an epic and the item of the epic"); one owner alone is the first thing's. The determiner and the clause slots
beside `response object` and `refusal object`, and beside their owners, take a list in the same way, and so do the order
slots. `condition value` and `second condition value` take one where the comparison is `one of` or `none of`. No other
slot takes a list.

A slot that holds nothing it accepts is refused, naming the slot and every element it accepts given the slots before
it, the first such slot of the line alone. A slot is left out when the form does not name it or gives it `null`; a
blank one (`""`) is not left out, and is refused as holding nothing. A `response verb` beside a setting is refused naming
`second verb`, the slot that adds an act to the setting ("shall set the status of the epic to `started` and keep the
epic"). The second act has no slot for a second object, so
`second verb` is offered no frame that takes one. Under `--json` the content is `{"requirement", "tree", "logical form"}`.

### `shop spec slots`

Lists the slots of a line form, writing nothing: each slot of `shop spec compose`, in the line's order, with whether it
is optional or required and every element of the domain model it accepts. The form is given as far as it is filled, `{}`
for an empty one.\
Synopsis: `shop spec slots <line form>`

```console
$ shop spec slots '{"condition thing": "item", "trigger verb": "show"}'
```

prints a line a slot, `<slot> (<optional or required>): <element>, <element>`, or `nothing` where it accepts none.

A slot the form fills narrows the slots after it: a thing to its attributes, their values and its states, an attribute
to its values, an actor to its verbs, a service to the verbs of its own operations and those of no operation (`return`),
a verb to the things its frame takes. `shop spec compose` takes the verb of another service's operation too. A slot that
is blank or holds an element it does not accept narrows nothing (`shop spec compose` refuses it). With a
`condition state`, a `condition member` or a `condition container` the attribute and the value accept nothing and are
optional, and those of the three after the one given accept nothing. The determiner of a container accepts
nothing until the container is held. The compared thing and the count accept nothing until the comparison holds one
that takes them, and a negated condition takes no comparison but `after` and `before`. A second condition's slots are narrowed by its own thing, and but for its
negation accept nothing until the form holds it. An owner slot, the determiner, the clause and the order slots of a thing, the setting's attribute and value and the parameter's value and owner
accept nothing until the form holds the thing or the parameter they are of. A setting slot leaves the response's verb,
object and owner nothing to accept, and a refusal slot every response slot but `response service`. A parameter slot does
not accept a parameter an earlier one names. A slot that holds a list is listed with what it accepts of the first element
it does not accept, or of the last.

A slot is `required` where `shop spec compose` would refuse the form, the other slots as they are, for leaving it out.
The condition slots are all optional until the form names one; then its thing and its value are required, or its state,
member or container where the form names one in the value's place or the thing has no attribute with values, and its attribute where two
attributes of the thing have the value. The comparison is required once the form gives a compared thing, a count or
several values. The second condition's are the same, and require a first condition. The
parameter, setting, second act and refusal slots are optional the same way
until the form names one of their own; the `refusal reason` stays optional then too. An object is optional while a verb that takes none may still fill the verb's
slot. Under `--json` the content is `{"form slots": [{"form slot", "necessity", "accepts": [...]}]}`.

### `shop spec compile`

Compiles the requirement lines of the specification, or of one capability's with `--capability <capability>`, into a
graph of the operations they name and the transitions between them, read from each line's logical form (the form
`shop spec parse --form` prints), writing nothing. A node is each operation a line's trigger requests or replies to, or
its response requests, with every outcome the domain model declares of it (`refused: <reason>` once for each reason).
A transition is each request a line with a trigger makes in its response: for the requirement, from the node of the
operation its trigger requests or replies to (from `start` for another trigger) to the node of the operation it
requests, with the outcome its trigger is on, the refusal reason and the line's While clause. The graph also names
what the lines leave unsaid: each outcome of a node that no line handles, and each operation a line triggered by a
service governs that no line requests, each also a notice under `--json`. `--specification <folder>` compiles another
context folder.\
Synopsis: `shop spec compile [--target graph|gherkin|langgraph] [--capability <capability>] [--operation <service>.<operation>] [--Mermaid-format] [--specification <folder>]`

```console
$ shop spec compile --capability batches --Mermaid-format
```

It prints the nodes, the transitions (`<requirement>: <operation> -> <operation> [<outcome> / while <clause>]`) and
the two gaps; under `--json` the content is `{"nodes": [{"operation", "outcomes"}], "transitions": [{"requirement",
"leaves", "reaches", "outcome", "reason", "precondition"}], "gaps": {"unhandled": [{"operation", "outcome"}],
"unreached": [<operation>]}}`. With `--Mermaid-format` it prints a Mermaid flowchart (`flowchart TD`), the content its
text: a node of each operation labelled with its outcomes, an edge of each transition labelled with its requirement,
outcome and guard, each unhandled outcome a dotted edge to the `unhandled` node, each unreached node of the `gap` class.

`--target` names the compile target the compiler writes from the same parsed lines: `graph`, the graph above and the
one written when no target is named, and `gherkin`, the feature of each capability (or of `--capability`'s) as
`shop features generate` writes it, printing `wrote <feature>` for each, the content under `--json` the features
written. A target the compiler does not have is refused, naming it and every target the compiler has.

`--target langgraph --operation <service>.<operation>` writes that operation's graph as the LangGraph adapter runs it,
a LangGraph state graph of wiring only, which `shop work batch run` runs. It prints the Python source (`python3 <file> --inputs <json> [--run-folder <folder>]` runs it,
with `langgraph` installed); under `--json` the content is `{"entry", "nodes", "route", "takes", "source"}`. Each node
but the entry runs what the graph adapter contract `spec/adapters/graph.toml` binds its operation to:
`[nodes."<service>.<operation>"]` with `command = "<script command>"`, run as the CLI adapter runs it, or `agent =
"<plugin agent>"`, run as `claude -p` with `--plugin-dir` and `--agent` and the `permission_mode` and `allowed_tools`
the binding grants, its outcome the JSON reply its final result ends with. A refusal reason of the operation that ends
the run by intent, no routing decision taking it, is named with why in `[nodes."<service>.<operation>".endings]`, as
`"<reason>" = "<why>"`: `shop spec check` fails a reason with neither and an ending with no why. A run reads
nothing and evaluates no condition: each node run is routed by the route command of the operation's service (`work batch route` of the batches
service), which returns its next requests and its exit node, and a next request is run with the things it holds and
the reply it follows. A line of the contract out of its form is refused, naming it as `<path>:<line>`, and a node of
an operation with no node binding is refused, naming every operation the line that requests it requests. A run whose
`--inputs '{"<parameter>": "<value>"}'` lack a thing the entry operation takes is refused before any node runs,
printing `{"outcome": "refused", "errors": [{"reason": "shared referent the request does not name", "names": [...]}]}`.

`--operation <service>.<operation>` compiles the graph that operation's graph declaration (`graph <service>.<operation>`
in a module's model block) puts behind its port: its lines are the requirements whose `graph:` line
names the operation, no other, and its entry (`entry` in the content, the `entry` class in the flowchart) is the
operation's node, whose outcomes are the graph's exits. An operation a member line requests is one node, also when
a graph is declared behind it. An operation with no graph declaration is refused, naming it and every declared graph.

### `shop spec assign`

Assigns a job of the product to the one bounded context whose capabilities serve it, kept among the bounded
context's jobs in the product file, in one commit. The bounded context is named by its id in the context id form,
`bounded-context/<domain>/<path>`, and is one the product holds (`shop spec context` declares it): an id of another
form is refused naming the id, and a bounded context the product does not hold naming it. A job is assigned once: a job a bounded context holds already is
refused naming the job, and `shop spec reassign` moves it.\
Synopsis: `shop spec assign <job> --to <bounded context>`

```console
$ shop spec assign j1 --to bounded-context/missingmass.io/shopsystem/shopsystem-bdd
assigned the job j1 to the bounded context bounded-context/missingmass.io/shopsystem/shopsystem-bdd
```

### `shop spec reassign`

Moves a job from the bounded context that holds it to another, which holds it from then on, in one commit of the
product file. The bounded context it leaves is kept as an earlier assignment of the job, after those before it, in the
`earlier` list of the job's table; it is history only, which no check reads, and a bounded context it names is dropped
as any other. A job no bounded context holds is refused naming the job (`shop spec assign` assigns it), and the bounded
context that holds the job already naming it. An id not in the context id form is refused naming the id, a bounded
context the product does not hold naming it, and a job the product does not hold naming it. The requirements that
serve the job are not moved: `shop spec check` reports a requirement here that serves a job assigned elsewhere
(`v_job_elsewhere`).\
Synopsis: `shop spec reassign <job> --to <bounded context>`

```console
$ shop spec reassign j1 --to bounded-context/missingmass.io/shopsystem/shopsystem-bdd
reassigned the job j1 to the bounded context bounded-context/missingmass.io/shopsystem/shopsystem-bdd
```

### `shop spec plays`

Maps a product actor to the actor a bounded context's model calls it by, kept among the bounded context's actors in
the product file, in one commit. A product actor the product does not hold is refused naming it before the actor is
checked, a bounded context whose id is not of the context id form naming the id, one the product does not declare
(`shop spec context` declares it) naming the bounded context, and, in this bounded context, an actor its domain model
does not declare naming `--as`.\
Synopsis: `shop spec plays <product actor> --in <bounded context> --as <actor>`

```console
$ shop spec plays "the developer" --in bounded-context/missingmass.io/shopsystem/shopsystem-bdd --as "the person"
mapped the product actor the developer to the person in the bounded context bounded-context/missingmass.io/shopsystem/shopsystem-bdd
```

### `shop spec unassign`

Takes a job back from the bounded context it is assigned to, in one commit of the product file, so it can be assigned
again with `shop spec assign`; it is kept as no earlier assignment, since it takes back a wrong declaration (`shop spec
reassign` moves a job and keeps one). A job the bounded context holds is taken back by the id it is held
under, whether or not the product declares it. One it does not hold is refused naming it, as a job outside the product
when it is no job of the product.\
Synopsis: `shop spec unassign <job> --from <bounded context>`

```console
$ shop spec unassign j1 --from bounded-context/missingmass.io/shopsystem/shopsystem-bdd
unassigned the job j1 from the bounded context bounded-context/missingmass.io/shopsystem/shopsystem-bdd
```

### `shop spec drop job`

Takes a job out of the product file, in one commit. A job still referred to is refused naming everything that
refers to it at once, each with what to do of it: every job that needs it, the bounded context that holds it (`shop spec
unassign` it first), every subdomain that serves it and every slice of it (declare it again under another job
first). A job the product does not hold is refused naming it.\
Synopsis: `shop spec drop job <job>`

```console
$ shop spec drop job j1
dropped the job j1
```

### `shop spec mark slice`

Marks a slice for building, kept as `mark = "marked"` in its table of the product file with its run's mode, `mode =
"delegated"` unless `--mode involved` is given, in one commit, then runs the slice: a delegated one first has the
behaviour of its entry use case decided by the slice designer, kept as a design-decision, and then a transaction for
that use case is opened to the bounded context that holds it, each step printed, until the transaction is delivered
and the slice closed. A design that fails ends the run naming the slice, which stays open. A slice the product does
not hold is refused naming it.\
Synopsis: `shop spec mark slice <slice> [--mode involved|delegated]`

```console
$ shop spec mark slice add-a-note --mode involved
the slice add-a-note is marked, involved
```

### `shop spec mark requirement`

Marks a requirement as built: takes its id out of the `unbuilt:` line of its capability's file, in the context folder
the command runs in (`shop spec --root <folder>` for another working tree), and commits nothing, so the change goes
into the commit that makes its scenario pass. A requirement built already, and an id no requirement has, are each
refused naming the id.\
Synopsis: `shop spec mark requirement <capability>#r<n>`

```console
$ shop spec mark requirement notes#r3
the requirement notes#r3 is built
```

### `shop spec unmark slice`

Takes back the mark of a slice, kept as `mark = "unmarked"`, in one commit. A slice the product does not hold is
refused naming it.\
Synopsis: `shop spec unmark slice <slice>`

```console
$ shop spec unmark slice add-a-note
the slice add-a-note is unmarked
```

### `shop spec order slice`

Orders a slice of a job after an earlier slice of the same job, kept as the slice's `after` in its table of the
product file, in one commit: the goal run of the job runs the slice only once the earlier slice is closed. An earlier
slice of another job, or one that would make a ring of slices each after the other, is refused naming it.\
Synopsis: `shop spec order slice --slice <slice> --after <earlier slice>`

```console
$ shop spec order slice --slice list-the-notes --after add-a-note
the slice list-the-notes comes after the earlier slice add-a-note
```

### `shop spec pursue`

Runs the goal run of a job, so that it can run overnight: the job and each open slice of it set to the mode given,
`delegated` unless `--mode involved` is given, in one commit, then a slice run (as `shop spec mark slice` runs a
slice it marks) for each open slice of the job, those that wait for no open earlier slice at once and
each other one once its earlier slices are closed, each step printed. It ends done once no slice
of the job is open, at once for a job with none; a slice whose run ends open ends it refused naming that slice, and
a slice after it never runs. A job the product does not hold is refused naming it.\
Synopsis: `shop spec pursue --job <job> [--mode involved|delegated]`

```console
$ shop spec pursue --job take-notes
the goal run of take-notes is delegated, and each open slice of it
the goal run of take-notes runs the slice add-a-note
the goal run of take-notes: the slice add-a-note is closed
the goal run of take-notes runs the slice list-the-notes
the goal run of take-notes: the slice list-the-notes is closed
the goal run of take-notes is done: no slice of it is open
```

### `shop spec mode job`

Makes the goal run of a job involved or delegated while it runs: the job's `mode` and that of each open slice of it
kept in the product file, in one commit. A job the product does not hold is refused naming it.\
Synopsis: `shop spec mode job <job> --mode involved|delegated`

```console
$ shop spec mode job take-notes --mode involved
the job take-notes is involved, and each open slice of it
```

### `shop spec mode slice`

Makes the run of a slice involved or delegated while it runs: the slice's `mode` kept in the product file, in one
commit. A slice the product does not hold is refused naming it.\
Synopsis: `shop spec mode slice <slice> --mode involved|delegated`

```console
$ shop spec mode slice add-a-note --mode delegated
the slice add-a-note is delegated
```

### `shop spec mode transaction`

Makes the context run of a transaction this bounded context received involved or delegated while it runs: the
transaction's `mode` kept with its context run in the context's scratch folder, never committed. A transaction the
mailbox watcher receives is `delegated` unless it is received with the mode `involved`; a delegated one has its
technical design made by the designers and kept as a design-decision.\
Synopsis: `shop spec mode transaction <transaction> --mode involved|delegated`

```console
$ shop spec mode transaction s1-1 --mode involved
the transaction s1-1 is involved
```

### `shop spec drop actor`

Takes a product actor out of the product file, in one commit. One still referred to is refused naming every job
that has it (among its actors or in its job statement) and every bounded context that maps it at once, each with what
to do of it, and one the product does not hold naming it.\
Synopsis: `shop spec drop actor <product actor>`

```console
$ shop spec drop actor "the developer"
dropped the product actor the developer
```

### `shop spec drop subdomain`

Takes a subdomain out of the product's domain map, in one commit. One a bounded context addresses is refused naming
every bounded context that does, each to be declared again without it, or with another subdomain when it addresses no other, or
dropped; one the product does not hold is refused naming it.\
Synopsis: `shop spec drop subdomain <subdomain>`

```console
$ shop spec drop subdomain specification
dropped the subdomain specification
```

### `shop spec drop context`

Takes a bounded context out of the product's domain map, in one commit, with the product actors it maps. One that
holds a job is refused naming every job it holds, each to be unassigned first, one a slice has naming the slice, one the product does not hold naming it, and an id not of the context id
form `bounded-context/<domain>/<path>` naming the id.\
Synopsis: `shop spec drop context <bounded context>`

```console
$ shop spec drop context bounded-context/missingmass.io/shopsystem/shopsystem-bdd
dropped the bounded context bounded-context/missingmass.io/shopsystem/shopsystem-bdd
```

### `shop spec decisions`

Writes `spec/decisions/index.md` from the decision files. Not committed.\
Synopsis: `shop spec decisions [--check]`

- `--check`: write nothing; say whether the index is current, then run the tests of each `check`-tier decision and
  print `holds` or `failing` for each. A test that the whole test run of `shop work batch review` passed at this commit
  is not run again while no change is uncommitted: its decision `holds ... (passed at commit <commit>)`.

```console
$ shop spec decisions --check
spec/decisions/index.md is current
holds    spec/decisions/0018-measure-refuses-unknown-shapes.md (design-decision/missingmass.io/shopsystem/shopsystem-bdd/measure-refuses-unknown-shapes): ...
...
9 check decisions: 6 hold, 3 failing
```

### `shop spec list decisions`

Prints each design-decision in force held by judgement (`tier: judgement`, `status: accepted`) as `<short name>: <summary>`,
in the order of their numbers, writing nothing: a short name is the last part of its id. A superseded or rejected one is left out.\
Synopsis: `shop spec list decisions`

```console
$ shop spec list decisions
```

Under `--json` the content is `{"decisions": [{"short_name", "summary"}]}`.

### `shop spec read decision`

Prints the whole text of each design-decision named, writing nothing. One that does not exist is refused, naming it, and
none is printed.\
Synopsis: `shop spec read decision <design-decision>...`

- `<design-decision>`: its short name (the last part of its id), its id, its path or its number.

```console
$ shop spec read decision measure-refuses-unknown-shapes
```

Under `--json` the content is `{"decisions": [{"id", "text"}]}`.

### `shop spec read capability`

Prints a capability as its file writes it, whole or the part asked for, writing nothing. A capability or a section that
does not exist is refused, naming it.\
Synopsis: `shop spec read capability <capability> [--section <heading> | --words <search phrase>]`

- `<capability>`: its name, as the name of its file.
- `--section <heading>`: the section under this heading alone, as `Purpose`; what the heading says before a comma is enough.
- `--words <search phrase>`: each requirement that holds all of these words, in its id, its title or its text, and no other.
  A word matches its other forms too: `read` matches `reads`.

```console
$ shop spec read capability decisions --words "judgement list"
```

Under `--json` the content is `{"text"}`, or with `--words` `{"requirements": [{"id", "title", "text"}]}`.

### `shop spec read module`

Prints a module of the domain model as its file writes it, whole or the part asked for, writing nothing. A module, a
section or an element that does not exist is refused, naming it.\
Synopsis: `shop spec read module <module> [--section <heading> | --element <name>]`

- `<module>`: its name, as the name of its file.
- `--section <heading>`: the section under this heading alone, the model block left out.
- `--element <name>`: the object or the service of this name with its members; where there is none, each relation,
  attribute, value or operation of this name. `item.holds` is the relation `holds` of the object `item` alone, and a kind
  before the name (`attribute item.status`) picks one of several.

```console
$ shop spec read module tracking --element item
```

Under `--json` the content is `{"text"}`.

### `shop spec read terms`

Prints the vocabulary entry of each term of a module, whole, writing nothing. A module that does not exist is refused,
naming it.\
Synopsis: `shop spec read terms <module>`

```console
$ shop spec read terms tracking
```

Under `--json` the content is `{"terms": [{"term", "text"}]}`.

### `shop spec read adapter-contract`

Prints an adapter contract as its file writes it, whole or one table of it, writing nothing. An adapter contract or a table
that does not exist is refused, naming it.\
Synopsis: `shop spec read adapter-contract <adapter contract> [--table <contract table>]`

- `<adapter contract>`: its name, as the name of its file: `cli`.
- `--table <contract table>`: this table alone, with the tables under it, its keys joined by dots.

```console
$ shop spec read adapter-contract cli --table operations.decisions.read
```

Under `--json` the content is `{"text"}`.

### `shop spec read product`

Prints the product file whole, writing nothing. Where there is none it is refused, naming the file.\
Synopsis: `shop spec read product`

```console
$ shop spec read product
```

Under `--json` the content is `{"text"}`.

### `shop spec read settings`

Prints the settings file, `.shop/delivery.toml`, whole, writing nothing. Where there is none it is refused, naming the file.\
Synopsis: `shop spec read settings`

```console
$ shop spec read settings
```

Under `--json` the content is `{"text"}`.

### `shop spec read index`

Prints the index file, `spec/index.md`, whole, writing nothing.\
Synopsis: `shop spec read index`

```console
$ shop spec read index
```

Under `--json` the content is `{"text"}`.

### `shop spec facts`

Prints the facts `shop spec check` reads, one a line, in clingo's syntax. For debugging a rule.\
Synopsis: `shop spec facts`

```console
$ shop spec facts
node("bounded-context/missingmass.io/shopsystem/shopsystem-bdd", "bounded-context").
...
```

### `shop spec constructs`

Writes or checks the construct catalogue `grammar/constructs.md`, each example parsed first. Each entry is a
construct a line may use, with its purpose, the item it came by (`Since: b<n>`), those that changed it (`Changed:`) and its example, the
entry's test; a line using a construct with no entry is refused
([the catalogues](design-model.md#the-catalogues-are-specification)).\
Synopsis: `shop spec constructs [--write] [--check]`

```console
$ shop spec constructs --check
grammar/constructs.md is current
```

### `shop spec shipped graph`

Writes or checks the graph the plugin ships for an operation, `graphs/<service>.<operation>.json`: the nodes, what runs
each, and the routing of the graph the specification declares for it, which `shop work batch run` runs
on a batch in a context whose own specification declares none. It is a command of the repository the plugin is
developed in; a specification that declares no graph for the operation is refused.\
Synopsis: `shop spec shipped graph (--write | --check) shipped-graph`

- `--write`: write it again from the specification's graph declaration.
- `--check`: write nothing and fail, naming the file, when it holds another graph than that declaration gives now.

```console
$ shop spec shipped graph batches.run --check
plugin/graphs/batches.run.json is current
```

### `shop spec catalogue entry`

Writes what an entry of the rule or the construct catalogue says into `grammar/catalogue-entries.toml`, and its
`- Purpose:`, `- Since:` and `- Changed:` lines into the catalogue when it holds the entry: its purpose, and the item
it came by, or, once it has one, an item that changed it. An entry of no rule or no construct is refused, naming it.\
Synopsis: `shop spec catalogue entry [--purpose P] [--item b<n>] entry`

- `entry`: `rules#<code>` or `constructs#<code>`.

```console
$ shop spec catalogue entry rules#v_c2 --item b462
wrote grammar/catalogue-entries.toml
wrote grammar/rules.md
```

### `shop spec restates`

For a repository that came from plugin 0.29: whether every old id is restated by a requirement, dropped or moved.\
Synopsis: `shop spec restates [--json] [capability]`

```console
$ shop spec restates backlog
spec/restated.json has no id of backlog
```

## shop features: the Gherkin

`shop features` writes the feature files from the codified capabilities and reads them back without the test runner. It
reads `features/` (or `--dir`).

### `shop features generate`

Writes `features/<capability>.feature` from each codified capability (all of them when none is named): one scenario a
requirement, tagged `@r<n>`, then one for each requirement the structure of an aggregate gives for an operation the
capability specifies, tagged with its name ([the domain model](domain-model.md#the-syntax)). Feature files are never edited by hand.\
Synopsis: `shop features generate [--check] [--preview FILE] [--root ROOT] [CAPABILITY ...]`

- `--check`: write nothing; fail naming each file that differs from what it would write. A feature that held at this
  commit is not generated again while no change is uncommitted: `held at commit <commit> when audited before: items`.
- `--preview <file>`: print the feature of a draft capability file.

```console
$ shop features generate items
wrote features/items.feature
$ shop features generate --check
```

### `shop features vocab`

Prints the step vocabulary: each function of the step grammar with its type. With `--check`, it checks that every
generated step parses and has exactly one handler registered with the plugin's `handler` (`from vocab import
handler`), loading the `world_*.py` and `*_handlers*.py` files under `--tests`. Steps bound with plain pytest-bdd
are not seen, so every one is reported: run your suite instead. Where there is no step vocabulary at all (no
`vocab.py` beside the handlers, which is so of a repository whose steps are all plain pytest-bdd), nothing is checked:
the request is refused, naming the context and `bounded context with no step vocabulary`.\
Synopsis: `shop features vocab [--check] [--tests TESTS] [--root ROOT] [FEATURE ...]`

- `--tests <dir>`: where the step handlers are (default `tests/scenarios`).
- `--root <dir>`: the context whose features and handlers are read, given before `vocab` or after it: a task's
  worktree is audited with its own handlers from the base checkout, `shop features --root <worktree> vocab --check`.
  `shop work batch done` runs this audit itself, of the steps of the task's item alone, so no batch brief gives it.

```console
$ shop features vocab --check features/items.feature
every step has one handler
```

### `shop features bindings`

Reports each test that binds a scenario title no feature has (it would stop its Python file collecting), and with
`--unbound` each scenario no test binds.\
Synopsis: `shop features bindings [--tests TESTS] [--unbound [FEATURE ...]] [--json]`

```console
$ shop features bindings
every binding names a scenario
```

### `shop features list`

Lists the scenarios with a tag or a title.\
Synopsis: `shop features list (--tag TAG | --title TITLE) [--json]`

```console
$ shop features list --tag r15
features/checking.feature: Two glossary entries with one term
features/consistency.feature: `model logic` translates only over a relation in a response
features/context-requests.feature: A context request inspected gives its status and request lines
...
```

### `shop features count`

Counts the scenarios under each tag.\
Synopsis: `shop features count --by-tag`

```console
$ shop features count --by-tag
r1 24
r2 27
...
```

### `shop features deprecated`

Lists each deprecated scenario, a leftover of plugin 0.30, and what replaces it.\
Synopsis: `shop features deprecated [--json]`

```console
$ shop features deprecated
none deprecated
```

### `shop features test`

Runs the scenarios by pytest with the plugin's pytest plugin (`-p work_items`, so a scenario of an `unbuilt:` id is a
strict xfail) and the plugin's scripts on `PYTHONPATH`, by the interpreter that runs `shop`; every argument after `test`
is pytest's (`-q`, `-m "r1 or r2"`). It prints how many tests passed and nothing else; when tests broke, it prints each
one's name, the step of its scenario it broke at and its error, then how many failed and passed and the file that keeps
all that pytest printed: `.shop/scratch/features-test/output.txt` of the context, which the next run there replaces.
When pytest itself could not run, or was asked only to list the tests (`--collect-only`), it prints what pytest printed.
Its outcome is `passed`, `failed` when a test failed
or none was collected, or `broken` when pytest itself could not run (an interruption, an internal or a usage error);
like every command it exits 0 but for `broken`. `--root <folder>`, given before any `--`, runs pytest in that folder, so a
relative test path is the folder's. The batch brief gives each task's acceptance tests as this command, which holds no
variable and names the task's worktree as its `--root`, so it runs as given from any folder.
`--help` runs nothing and prints the command's own guide, a few lines, its outcome `returned`; pytest's whole help is
printed only when asked for after `--`: `shop features test -- --help`.\
Synopsis: `shop features test [--root <folder>] [<pytest argument>...]`

```console
$ shop features test tests/scenarios/test_notes.py
3 passed
outcome: passed
```

A run with a test that breaks:

```text
tests/scenarios/test_notes.py::test_a_note_is_kept
  step: Then the note n1 is kept
  error: AssertionError: no note n1
1 failed, 2 passed
output: /home/me/notes/.shop/scratch/features-test/output.txt
outcome: failed
```

## shop tools: the grammar tools and code analysis

`shop tools` installs and checks the grammar tools the plugin needs, and gives agents a few code-analysis commands. It
works in the project's own interpreter (`--python`, else the first there is of `.venv` and `venv` under the current
directory, `$VIRTUAL_ENV`, and in a git worktree `.venv` and `venv` of the main checkout).

### `shop tools install`

Installs any missing analysis tool into the project's virtualenv, then, every time, the grammar tools: GF 3.12, the
pinned `pgf` and `clingo` wheels, and the resource grammar library `gf-rgl`. Linux x86_64 and
macOS on Apple silicon only; elsewhere, set `$SHOPSYSTEM_GF` to a GF you built. In a project with no Python file yet (a
virtualenv's own files are not the project's) it installs no analysis tool and still installs the grammar tools.

Last it installs the graph library, LangGraph at the version the plugin pins, which
`shop work batch run <batch>` needs. LangGraph and the packages it brings go into a folder of their own
under `~/.local/share/shopsystem-bdd/` (or `$XDG_DATA_HOME`), never into your project's environment; an interpreter
that has that version already is left as it is. When LangGraph alone cannot be installed, everything else is, and the
outcome is `failed`, naming it and its version.\
Synopsis: `shop tools install [--python PYTHON]`

```console
$ shop tools install
every tool is present
pgf 1.1 already installed
clingo 5.8.2 already installed
gf 3.12 already installed
gf-rgl 20250812 already installed
langgraph 1.3.0 already installed
```

### `shop tools probe`

Prints one line a tool, its version or what is missing, then the grammar block and the graph library. Its outcome is
`failed` when any is missing. In a project with no Python file yet it probes the grammar tools and the graph library alone.\
Synopsis: `shop tools probe [--python PYTHON] [--log] [--json]`

```console
$ shop tools probe
coverage 7.16.2
...
grammar:
  gf 3.12.0 (/home/vscode/.local/share/shopsystem-bdd/gf-3.12/bin/gf)
  pgf 1.1
  clingo 5.8.2
  gf-rgl 20250812 (/home/vscode/.local/share/shopsystem-bdd/gf-rgl-20250812)
graph library:
  langgraph 1.3.0
```

### `shop tools check`

Runs ruff, vulture and import-linter over the paths given, or the Python files changed since `--base`; with neither,
the Python files changed since the base branch, `base` of `.shop/delivery.toml` or else `main`, and when none was
changed the check is refused, naming the base branch, since it would check nothing. While one of the three is
missing the others still run, then the check is refused, naming the missing one: its outcome is `refused`, where a
check that found something is `failed`. Over the Python files changed, the layout rule runs first under `== layout ==`:
each layout path a line of the change adds to a Python file under `scripts`, `hooks` or `tests` fails the check, printed
as `<path>:<line>: layout path <text>`; a layout path is a layout folder's name used as a path segment or opening a path
text, `__file__`, `Path.cwd()`, `os.getcwd()` or `--show-toplevel`, and the two path modules, `plumbing/layout.py` and
`plumbing/plugin_home.py`, are left out (decision 0169).\
Synopsis: `shop tools check [--python PYTHON] [--base BASE] [paths ...]`

```console
$ shop tools check scripts/tools_size.py
== ruff ==
All checks passed!
== vulture ==
clean
== import-linter ==
the project states no import contracts
```

### `shop tools size`

Prints each tracked Python file over a line limit (300 by default), the outcome `failed` when there is any.\
Synopsis: `shop tools size [--python PYTHON] [--limit LIMIT]`

```console
$ shop tools size --limit 300
```

### `shop tools code-map`

Prints each row of the context's code map, `docs/reference/code-map.md` in the context folder, that contains any of the
texts given, as written: a file name, part of one, or words of a concern. Each row is whole, in the map's order. Then
each Python file whose path or file name is one of the texts and that no row describes, as `<path>: no row`. It prints
`no row` when there is neither, and is refused, naming the map, where the context keeps none.\
Synopsis: `shop tools code-map [--python PYTHON] [--root ROOT] lookup [lookup ...]`

```console
$ shop tools code-map tools_refs.py
| `scripts/tools_refs.py` | `refs` |
```

### `shop tools refs`

Prints every reference to a name defined in the project, as `path:line`, following imports and aliases a text
search would miss.\
Synopsis: `shop tools refs [--python PYTHON] [--json] name`

```console
$ shop tools refs gf_binary
scripts/spec_gf.py:81
scripts/tools_grammar.py:115
...
10 references to gf_binary, in 2 production and 3 test files; defined at scripts/tools_grammar.py:81
```

### `shop tools map`

Runs the suite once under coverage, with a context a test, and keeps the map in `.shop/scratch/tools/coverage` for
`tests-of` and `untested`. Arguments after `--` go to pytest.\
Synopsis: `shop tools map [--python PYTHON] [--json] [pytest ...]`

### `shop tools tests-of`

Prints the tests that executed a file, function or line range in the last map.\
Synopsis: `shop tools tests-of [--python PYTHON] [--by-file] [--json] target`, the target `<file>[:<function>|:<line>-<line>]`.

```console
$ shop tools tests-of scripts/tools_size.py
tools: no map: make one with tools map
```

### `shop tools untested`

Prints each function of the files given that no test executed in the last map.\
Synopsis: `shop tools untested [--python PYTHON] [--json] files [files ...]`

## shop measure: what a batch cost

`shop measure` reads git and the sessions' transcripts. See the analyzing-a-batch skill for how Claude uses it.

### `shop measure batch`

Writes a batch's measurement, `.shop/records/measurements/<date>-<batch>.md`: its wall time, session time, tokens and
cost by role, review findings, defects and knobs. It is not committed, and not written over without `--replace`.\
Synopsis: `shop measure batch [--sessions SESSIONS] [--replace] batch`

- `--sessions <dir>`: the transcripts to read (default: Claude Code's store for this directory).

```console
$ shop measure batch batch-34
.shop/records/measurements/2026-11-10-batch-34.md
```

### `shop measure show`

Prints a measurement's figures as tables.\
Synopsis: `shop measure show record`

```console
$ shop measure show .shop/records/measurements/2026-11-10-batch-32.md
totals
total             | value
------------------+----------------------
wall time         | 18 minutes 41 seconds
...
...
```

### `shop measure compare`

Prints two measurements' totals side by side, with the ratio of the second to the first. Each is a record path or
`batch-<n>` (its newest measurement).\
Synopsis: `shop measure compare a b`

```console
$ shop measure compare batch-31 batch-32
total              | batch-31                   | batch-32              | ratio
-------------------+----------------------------+-----------------------+------
wall time          | 21 minutes 6 seconds       | 18 minutes 41 seconds | 0.89
...
cost               | 13.93                      | 8.45                  | 0.61
...
```

### `shop measure review batches`

Prints the operational review of the measured batches from one batch on, each batch's newest measurement: the trend
of each figure batch by batch with how far it moved from the first batch to the last (the cost and agent time of every
role, the agent time of every agent type, wall time, session time, the duration of a run of each test run kind,
opening time and each opening phase, the time of each tool run, and the signals: findings per item by grade, fix
rounds, parked items, refused done runs, defects after merge, changed lines, digressions), then each batch whose figure
stands apart from its trend as an outlier. Kept as `.shop/records/measurements/<date>-operational-review-<first>-to-<last>.md`,
its path printed last.\
Synopsis: `shop measure review batches --batch BATCH`

```console
$ shop measure review batches --batch batch-240
trends
figure               | batch-240 | batch-241 | ... | batch-247 | moved
---------------------+-----------+-----------+-----+-----------+------
cost of implementing | 4.82      | 1.05      | ... | 3.08      | -36%
...

outliers
figure        | batch     | value | median
--------------+-----------+-------+-------
digressions   | batch-246 | 6     | 0.50
...
.shop/records/measurements/2026-12-06-operational-review-batch-240-to-batch-247.md
```

### `shop measure list failures`

Lists each test that broke in the test run of a batch's `shop work batch done` (`finish`) or `shop work batch review`
(`submit`), kept though a later run passed: its id, the batch and the commit it ran on, the first line of its error, and
where it passed later: `same commit` (a failure that is no fault; a commit of the same content counts as the same),
`another commit` only, or `no commit`. A test passed later only where the run's own report says so: one skipped, one that
failed as expected and a run that wrote no report (`[batch] tests` without `-p work_items`) count as no pass. They are
kept in this clone's git directory, never committed.\
Synopsis: `shop measure list failures`

```console
$ shop measure list failures
tests/scenarios/test_work_queue.py::test_an_item_is_kept
  submit of batch-34 on commit 5f0c2a91be47
  error: AssertionError: the server did not answer
  later pass: same commit
```

### `shop measure defect`

Records a fault found after the merge against its delivered item, `.shop/batches/<n>/defect-<k>.md`, and commits it
alone. `shop measure batch` counts it.\
Synopsis: `shop measure defect --says SAYS item`

```console
$ shop measure defect b250 --says "work show prints the status under the notes when the item has a long title; run work show on b250."
.shop/batches/34/defect-1.md
```

## shop migrate: moving between releases

`shop migrate` founds a new bounded context, and takes a repository from an older plugin release to this one.
[Upgrading](../upgrading.md) walks through it.

### `shop migrate init`

Founds a new bounded context in the repository it is run in: writes its scaffold and commits it in one commit.
`spec/index.md` (the id given, its last part the title, `language: codified-2`, `imports: [base, request]`, and the
`--purpose` given, if any, under its `## Purpose`), `spec/universal.md` (no condition), `spec/modules/`, `spec/vocabulary/`, `spec/capabilities/`, `.shop/backlog/`,
`.shop/records/README.md` (an empty records index), `.shop/plugin-version` (the plugin's release),
`.shop/delivery.toml` (every key commented out at its default), `features/` and `tests/scenarios/conftest.py`, each
empty folder with a `.gitkeep`, and `.gitignore` naming `.venv/`, `__pycache__/`, `.pytest_cache/` and
`.ruff_cache/` (an existing one given the names it lacks, a name it holds with or without a leading or a trailing
`/` not lacked; one that lacks none left alone, out of the commit and of what it prints). An existing `features/` or conftest is left as it is. It refuses, changing nothing,
without `--id`, with an id that is not `bounded-context/<domain>/<path>` (its `<domain>` a domain name with a dot,
`example.org`, and its `<path>` one part or more), and in a repository that has a
`spec/index.md` or a `.shop/` already.\
Synopsis: `shop migrate init --id ID [--purpose PURPOSE]`

- `--purpose`: the context purpose, what the bounded context is for in a sentence or two, written under the index
  file's `## Purpose`; with none the section is left empty.

```console
$ shop migrate init --id bounded-context/example.org/notes/notes-cli
wrote .gitignore
wrote .shop/backlog/.gitkeep
...
wrote tests/scenarios/conftest.py
```

### `shop migrate status`

Prints the repository's plugin version, the plugin's, and each pending upgrade step.\
Synopsis: `shop migrate status [--hook]`

- `--hook`: what a session and you are told at its start; always exits 0. See [Hooks](#hooks).

```console
$ shop migrate status
the repository's plugin version: 0.33.0
the plugin's version: 0.33.0
```

### `shop migrate upgrade`

Applies each pending upgrade step in order (for 0.33.0, the `codified-2` marker, the CLI pack import, verbs'
aspects), commits it all, and reports what is left for you to reword, by file and id. With no step pending and
the repository behind the plugin, it records the plugin's release in `.shop/plugin-version` and commits it. While a
batch is open in a repository before 0.47.0 it is refused, naming the batch and its ways out, and changes nothing.\
Synopsis: `shop migrate upgrade`

```console
$ shop migrate upgrade
no upgrade step is pending
```

### `shop migrate run`

Moves a repository from the old system's layout (before 0.21) to the current one, every mechanical change or none. It is for
repositories on the old system only; nothing is committed.\
Synopsis: `shop migrate run --context CONTEXT`, the context written `<owner>/<product>/<context>`.

## Hooks

The plugin installs seven hooks (`hooks/hooks.json`). Each runs at a fixed moment, prints little or nothing, and never
fails a session: any error exits 0 silently.

| when | hook | what it does |
|---|---|---|
| a session starts | `shop migrate status --hook` | tells you, by a message of its own, of each context of the shop on a release before the plugin's, wherever in the shop the session starts: that an upgrade is needed, at each start until it is run, or, once for each release, that nothing is to be done; tells the session of each pending `shop migrate upgrade`; nothing when every context is current |
| a session starts | `conversation_hook names` | prints the `shop work names --hook` table of at most 50 open items in rank order and the open batches, with a line naming `shop work names` for the rest, so the session names items as `b3 "Fix the parser"`, never by id alone |
| a session starts | `conversation_hook directives` | prints the live directives' words (`shop work directives --hook`), to be followed and passed on in every brief, their number told the person, the directive review offered past ten live or for one older than 7 days, once a day at most, and in a conversation only when the message asks about the directives; nothing with none |
| a session starts | `conversation_hook handoff` | prints the newest open handoff (`shop work handoff --hook`), with a line telling the session to start from it and take it up with `shop work handoff --taken handoff-<n>`; nothing with none open |
| a session starts | `request_hook watch` | prints each request waiting on the other side, and the line to start `shop work watch --forward` with the Monitor tool; nothing with none |
| Claude shows a message | `conversation_hook display` | gives each item id the message mentions its short title and each batch id its number of items and their ids, at the id's first mention (`shop work display --hook`), on the screen only: the transcript and what Claude reads keep the message as written; nothing when no id is known |
| you send a prompt | `conversation_hook quote` | keeps the session and its transcript in the git dir for `shop work quote`; prints nothing, commits nothing |

`conversation_hook` and `request_hook` are small scripts beside `work` that import only the standard library and their
own Python files, so a session starts fast. The names hook's start looks like this:

```console
$ shop work names --hook
The names of this repository's items and batches: tell the person each by its name beside its id (b3 "Fix the parser"), never by its id alone.
| id | name | status |
|---|---|---|
| b1 | Requests between repositories over GitHub issues | withdrawn |
...
```

What you see from them, and why, is in [Working with the session](../working-with-claude.md#what-you-see-when-a-session-starts).

Next: [Recipes](../recipes.md) for common tasks, [Concepts](../concepts.md) for the words,
[Troubleshooting](../troubleshooting.md) when something refuses.
