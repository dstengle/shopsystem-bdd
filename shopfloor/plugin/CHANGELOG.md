# Changelog

What changed in each release of shopfloor (named shopsystem-bdd before 0.51), newest first. Each section is the release's note as it was written
when the release shipped, so older sections use the words of their day: a command or file an old note names may have
been renamed or retired since.

- Upgrading? The steps, and the old and new numbers of the releases renumbered in 0.34.1, are in
  [Upgrading](docs/upgrading.md); `shop migrate upgrade` applies every pending step in order.
- New here? Start at the [README](README.md).

| Line | Releases |
|---|---|
| 0.90 | [0.90.0](#0900-the-shop-searched-from-the-terminal-one-page-for-every-artifact-and-writes-made-at-once-all-kept) |
| 0.89 | [0.89.0](#0890-an-items-page-with-what-it-came-from-and-is-connected-to-requirements-of-a-read-derived-from-the-model-and-conversations-that-shape-and-build) |
| 0.88 | [0.88.0](#0880-a-work-page-built-with-mui-batches-that-open-faster-and-questions-settled-without-stopping-a-batch) |
| 0.87 | [0.87.0](#0870-requirement-groups-removed-each-requirement-stands-alone) |
| 0.86 | [0.86.1](#0861-the-requirement-groups-upgrade-step-keyed-0860) · [0.86.0](#0860-the-requirement-groups-upgrade-step-moves-a-contexts-tests-too) |
| 0.85 | [0.85.2](#0852-the-requirement-groups-upgrade-step-withheld-from-a-repository-of-any-release) · [0.85.1](#0851-the-requirement-groups-upgrade-step-withheld) · [0.85.0](#0850-line-forms-that-say-every-construct-the-trial-needed-and-requirements-that-stand-without-groups) |
| 0.84 | [0.84.0](#0840-requirement-lines-written-as-forms-of-typed-slots-a-work-page-of-three-columns-and-faster-batches) |
| 0.83 | [0.83.1](#0831-a-tasks-spec-violation-sent-back-to-its-implementer-and-an-item-not-readied-while-its-laid-spec-violates-a-rule) · [0.83.0](#0830-a-jobs-goal-run-a-slice-checked-end-to-end-before-it-closes-and-rework-slices-declared-when-a-decision-is-superseded) |
| 0.82 | [0.82.0](#0820-a-contexts-run-asks-its-upstream-contexts-for-what-it-needs-builds-against-what-they-accept-and-integrates-once-they-deliver) |
| 0.81 | [0.81.0](#0810-slices-of-a-job-run-through-transactions-to-the-context-that-builds-them-the-product-kept-at-the-shops-top-level-and-the-work-structure-drawn-from-the-spec) |
| 0.80 | [0.80.0](#0800-a-go-ahead-before-a-ready-item-is-built-a-refined-step-before-shaping-and-screens-checked-once) |
| 0.79 | [0.79.0](#0790-the-graph-runner-alone-drives-a-batch-product-features-with-their-pages-and-spec-logic-that-finds-a-clash-within-one-line) |
| 0.78 | [0.78.0](#0780-the-domain-model-declares-aggregates-and-use-cases-and-an-aggregates-structural-rules-are-read-tested-and-checked-with-no-requirement-written-for-them) |
| 0.77 | [0.77.0](#0770-the-shops-pages-are-searched-a-requirements-page-says-why-it-is-here-and-what-tests-it-and-a-skill-reviews-an-interface-in-a-browser) |
| 0.76 | [0.76.0](#0760-the-graph-runner-drives-a-batch-by-default-the-shops-pages-open-in-a-browser-and-macs-with-apple-silicon-are-supported) |
| 0.75 | [0.75.1](#0751-a-read-only-sed--n-grant-that-cannot-write) · [0.75.0](#0750-shop---root-before-the-tool-program-agents-with-no-session-start-text-and-read-only-lookups-and-acceptance-tests-runnable-from-any-folder) |
| 0.74 | [0.74.0](#0740-compiled-program-agents-that-run-with-the-project-instructions-and-their-roles-model) |
| 0.73 | [0.73.0](#0730-a-short-form-refusal-that-keeps-the-lines-determiner-the-size-limit-in-the-lint-and-program-builders-that-read-in-slices-with-a-5-minute-cache) |
| 0.72 | [0.72.0](#0720-a-worktrees-features-audited-before-its-finish-every-repair-linted-against-the-batchs-base-and-a-refusals-noun-with-its-own-article) |
| 0.71 | [0.71.0](#0710-an-option-named-twice-refused-a-submit-that-discards-a-look-ats-uncommitted-edit-and-keeps-a-late-changelog-change-and-retired-commands-caught-at-a-tasks-finish) |
| 0.70 | [0.70.0](#0700-an-added-operation-exposed-or-withheld-before-it-is-ready-each-tasks-lint-command-in-its-brief-and-a-graph-line-removed-with-its-groups-last-line) |
| 0.69 | [0.69.0](#0690-readiness-catches-a-group-missing-its-graph-a-findings-item-read-with-its-title-and-tools-check-covering-uncommitted-files) |
| 0.68 | [0.68.0](#0680-failed-tests-run-alone-by-their-collected-id-the-batchs-workspace-kept-for-a-look-at-a-failure-and-undeclared-outcomes-drawn-as-exits) |
| 0.67 | [0.67.0](#0670-a-tasks-next-node-run-without-the-steps-wait-model-only-tasks-finished-without-a-build-and-a-failing-scenario-of-no-item-looked-at) |
| 0.66 | [0.66.0](#0660-the-graph-adapter-contract-checked-in-and-compile-gaps-named-in-one-form) |
| 0.65 | [0.65.0](#0650-batchesrun-compiled-as-wiring-only-routed-by-work-batch-route-with-refusals-repaired-by-their-own-reasons) |
| 0.64 | [0.64.0](#0640-changelog-entries-that-never-conflict-two-whose-clauses-in-a-line-and-graph-runs-that-read-the-shops-own-status) |
| 0.63 | [0.63.0](#0630-batches-that-stop-instead-of-looping-the-graph-runner-port-and-the-first-adapter-specs) |
| 0.62 | [0.62.0](#0620-an-overlap-of-two-lines-on-one-trigger-found-and-execution-graphs-compiled-into-runnable-programs) |
| 0.61 | [0.61.0](#0610-agents-leave-the-whole-suite-to-review-a-branch-conflict-settled-by-the-tasks-implementer-and-a-response-that-names-an-operation-read-as-its-request) |
| 0.60 | [0.60.0](#0600-handoffs-between-sessions-agent-models-as-settings-and-grammar-for-execution-graphs) |
| 0.59 | [0.59.0](#0590-epics-the-roadmap-and-work-that-flows-without-asking) |
| 0.58 | [0.58.0](#0580-the-plugins-code-rules-only-where-a-context-names-them-two-reported-fixes-and-faster-test-runs) |
| 0.57 | [0.57.0](#0570-shop-ci-gates-a-ci-step-on-its-exit) |
| 0.56 | [0.56.0](#0560-a-copyable-ci-job-a-refused-push-that-says-why-and-decisions-resting-on-universal-conditions-only) |
| 0.55 | [0.55.0](#0550-retired-capabilities-taken-in-items-ranked-first-and-request-titles-beside-their-ids) |
| 0.54 | [0.54.0](#0540-live-directives-counted-and-reviewed-and-an-operational-review-of-batches) |
| 0.53 | [0.53.0](#0530-every-command-of-shop-exits-0-but-on-a-crash) |
| 0.52 | [0.52.4](#0524-a-batch-runs-as-a-workflow-not-a-driver-agent) · [0.52.3](#0523-you-type-the-session-replies) · [0.52.2](#0522-reviewing-users-reports-and-the-first-run-story-in-every-doc) · [0.52.1](#0521-the-launch-polish-and-reports-linked-to-items) · [0.52.0](#0520-the-launch-for-new-users-setup-is-one-ask-and-the-docs-are-a-conversation) |
| 0.51 | [0.51.0](#0510-the-plugin-is-named-shopfloor-and-published-from-its-own-repository) |
| 0.50 | [0.50.0](#0500-the-plugin-installs-only-what-it-runs-and-a-context-below-the-top-of-its-repository) |
| 0.49 | [0.49.0](#0490-a-contexts-layout-file-a-shop-of-several-contexts-and-the-batch-carried-on-by-one-command) |
| 0.48 | [0.48.0](#0480-files-checked-against-their-forms-the-products-commands-and-the-old-layout-refused) |
| 0.47 | [0.47.0](#0470-every-artifact-file-says-its-kind-the-modules-folder-and-a-brainstorming-skill) |
| 0.46 | [0.46.1](#0461-a-worktree-uses-the-main-checkouts-virtualenv), [0.46.0](#0460-a-part-of-the-domain-model-is-a-module) |
| 0.45 | [0.45.0](#0450-the-product-layer-contracts-between-bounded-contexts-and-one-command-shop) |
| 0.44 | [0.44.0](#0440-commands-for-what-was-edited-by-hand) |
| 0.43 | [0.43.0](#0430-the-readiness-bar-answers-in-seconds-and-grammar-4-builds-and-parses-faster) |
| 0.42 | [0.42.0](#0420-a-request-acts-on-one-thing-one-verb-for-several-operations-and-a-made-thing-introduced-by-the-when) |
| 0.41 | [0.41.0](#0410-a-fresh-contexts-scenarios-run-with-plain-pytest-and-a-responses-owned-thing-given-before-the-when) |
| 0.40 | [0.40.0](#0400-a-new-context-built-by-command-and-the-docs-as-prompts-to-the-session) |
| 0.39 | [0.39.0](#0390-each-operation-carries-its-lines-the-catalogues-as-specification-migrate-init-and-the-docs-revised) |
| 0.38 | [0.38.0](#0380-the-domain-contract) |
| 0.37 | [0.37.0](#0370-whole-spec-faults-caught-before-a-batch-chores-new-capabilities-by-command-and-model-logics-precision) |
| 0.36 | [0.36.0](#0360-migrate-records-the-version-orders-after-any-act-line-commands-groomed-ideas-and-requests-resolved-offered-and-confirmed) |
| 0.35 | [0.35.1](#0351-collections-on-any-responses-object) · [0.35.0](#0350-collections-comparisons-and-orders) |
| 0.34 | [0.34.1](#0341-the-version-reset-and-the-givens-of-a-triggers-referents) · [0.34.0](#0340-released-as-410-value-kinds-adjective-or-noun-and-gherkin-in-the-full-form) |
| 0.33 | [0.33.0](#0330-released-as-400-the-controlled-language-4) |
| 0.32 | [0.32.1](#0321-released-as-301-features-generate-writes-the-scenario-of-a-negated-response-with-a-recipient) · [0.32.0](#0320-released-as-300-verb-frames-parts-of-speech-in-the-glossary-and-verbs-typed-by-kind) |
| 0.31 | [0.31.5](#0315-released-as-240-the-request-watch-wakes-on-githubs-events-and-starts-with-the-session) · [0.31.4](#0314-released-as-231-a-batch-runs-in-one-fresh-agent-and-a-parked-item-leaves-the-batch-at-once) · [0.31.3](#0313-released-as-230-work-pushes-its-commits-requests-post-after-they-commit-and-work-watch) · [0.31.2](#0312-released-as-220-decisions-and-records-written-by-command) · [0.31.1](#0311-released-as-210-requests-exchanged-through-github-issues) · [0.31.0](#0310-released-as-200-the-workflow-simplified) |
| 0.30 | [0.30.0](#0300-released-as-100-codified-requirements) |
| 0.29 and before | [0.29.0](#0290-glossary-proposals-delegations-given-late-and-fewer-stops-from-outside-a-work-item) · [0.28.3](#0283-a-branch-review-that-runs-nothing) · [0.28.2](#0282-answers-a-round-cannot-hold-go-back-to-integration) · [0.28.1](#0281-work-run-stops-visibly-on-questions-and-spends-less-agent-time) · [0.28.0](#0280-one-set-of-request-commands-work-list-and-work-show-and-answers-that-redraft) · [0.27.0](#0270-transitions-from-how-a-session-ended-and-the-turn-of-an-accepted-request) · [0.26.0](#0260-requests-and-the-context-loop) · [0.25.0](#0250-work-items-side-by-side-answers-and-guarantees) · [0.24.0](#0240-work-items-named-by-ids-and-upgrades-between-plugin-releases) · [0.23.1](#0231---work-item-keeps-tests-that-are-not-scenarios) · [0.23.0](#0230-faults-settled-query-output-as-json-the-session-keeps-the-gate-measurement-on-v3) · [0.22.0](#0220-one-requirement-per-scenario-faults-and-the-lessons-of-a-blind-formulation) · [0.21.0](#0210-the-final-layout-and-delivery-by-work-run) |

## Unreleased

- `shop work ready` no longer refuses an item that retires an operation of a graph for the operation's node binding still in the graph adapter contract (`v_graph_binding_no_operation`, `v_graph_binding_unrequested`): only the batch writes the contract, and the batch's finish check still refuses a binding its implementer leaves in; the binding of any other operation is still refused, naming the rule and the violation detail (items r253 retiring r176, i1898).
- On a narrow screen the keyboard and a screen reader go through the work page in the order it shows, Being built first, no longer through Prioritized work before it (i1876).
- The skill `deciding-a-screen` links the screen's item to the decision of your pick with `shop work link decision`, so the agents that build and review the screen are given it whole; and it shows you a web screen as one runnable page of two ways on real data, kept as a design record (i1881).
- `work converse` answers each message with what its route permits and no more: a question about the shop (`recall`) is answered by the new `shop-conversant` agent from the shop's reading commands and changes nothing, words to keep (`keep`) are kept as a quote and an idea, a directive or a note, a reply to an open question (`decide`) is read against it, and a message asking for a release releases nothing and says why; every other tool call of the route is denied. `shape`, `reports` and `answer` run as before (i1872).

## 0.90.0: the shop searched from the terminal, one page for every artifact, and writes made at once all kept

- `shop work ready` runs the scenarios of an item's new lines on a scratch copy, last of its checks, and refuses the item, naming the line and the scenario, when one passes before the item is built, so the line is reworded while it is shaped and not given back when a batch opens (i1359).
- The page of a batch, a review, an epic, a quote, a directive, a handoff, a design-decision and a record is the app an item's page is: one header that opens to all its fields, what it is connected to by kind, and its text, a connected thing opened beside it. An epic shows its items still to deliver first, with how many are delivered; a batch says which of its items wait on you, each with its questions, which `/artifact.json` gives too, as `questions` of a connection. The page of a batch no longer draws the stages a batch goes through and what happens next; `shop work open batch-<n> --json` still gives them (i1846).
- Two commands that write the shop at the same moment both keep what they wrote: a second `shop work idea` or `shop work annotate`, or any other command that writes the shop, waits until the first has committed, so no two items get one number and no note is lost. It waits for an opening batch too, but not while `shop work batch review` runs its tests (i1893).
- When a session starts, you are told directly, not through the session, of each context of the shop on a release before the plugin's, by name and wherever in the shop the session starts: that an upgrade is needed, from which release to which, and to ask for it, or, once for each release of the plugin, that it changed and nothing is to be done (i1885).
- `shop work listing shop --search "<words>"` searches the whole shop in the terminal, as `shop work open --search` does in the browser: each artifact found with its name, its kind, its title and the words around the first hit, the best match first, or `no matches`. Both searches now find records and measurements too (i1867).
- The test runs, the opening time, the refused finishes and the broken tests kept of a batch are those of its own bounded context: `shop measure batch`, `shop work batch merged`, `shop work batch status` and `shop work batch done` no longer take in those of another context's batch of the same number. A timing kept before this release names no context, so a batch measured from now on leaves it out (i1870).
- `shop work show --json` and `shop work listing --json` keep the whole response within 30,000 characters: a text is given in parts sized by their JSON, and the fields of a long quote, request, item or directive are cut, with a notice that names the command of the whole. On the page of a batch the items that wait on you come first, their questions never folded away and what a question names a link; an item whose raiser is not known says `not known who raised it`, and one connected to nothing but what is under More connections says so. A refused `shop work ready` names a line by the id the item's file holds (i1892).
- A batch named in a message Claude shows is given the items of its own bounded context's batch: `messaging/batch-24` and `messaging's batch-24` those of messaging's, `batch-24` alone those of the context the session works in, and none where neither is plain. The names a session is told at its start are those of the context it starts in.
- The review of your directives is offered once a day at most when a session starts, and an answer in a conversation with the shop offers it only when your message asks about your directives (i1896).
- `shop spec mark requirement <capability>#r<n>` marks a requirement as built: it takes the id out of its capability's `unbuilt:` line in the working tree, committing nothing, and refuses, naming the id, a requirement built already or an id no requirement has; the `batch-implementer` agent now uses it in place of editing the capability file (checking r266-r268, i1869).

## 0.89.0: an item's page with what it came from and is connected to, requirements of a read derived from the model, and conversations that shape and build

- `shop spec list decisions` prints each design-decision by its short name, the last part of its id, in place of the whole id, so that an agent is shown the whole list, and `--json` gives `short_name` in place of `id`; `shop spec read decision` takes a short name beside an id, a path and a number.
- The work page tells the status of a prioritized item by the chip's colour as well as its word (ready to be built, waiting, or needing you; the colours are a trial), and on a narrow screen, where the columns stand one under another, Being built comes first (i1852).
- `--root <folder>` is taken after any subcommand of `shop` as well as before it, with the same meaning (`shop spec explain <id> --root <folder>`), where most subcommands refused it as bad usage; two different folders given are refused, each named, and what follows `--` is still the other program's (i1868, shop r34, r35).
- An item's header holds its links by type: `work link quote` and `work link decision` name a quote or a design-decision in it, `work unlink --quote` and `--decision` take one out, and one that does not exist is refused, named, as is a report by `work link report`; `work show` gives every link of an item, those that depend on it, the item it was merged into, its epic and its batches among them (i1858).
- `work converse` routes a message of a conversation with the shop before it is answered: rules settle a clear message by its words or by the question the conversation leaves open, and the new `message-router` agent, which reads only, judges the rest; `--json` gives the `conversation route`. The shop agent still answers every message, whatever its route (i1871).
- The design-decisions an item is linked to (`shop work link decision`) are given whole in the batch brief and the review brief, in place of the list of every judgement decision; `shop work decision --audience "any code"`, with `--amend` too, marks a decision that bears on whatever code is written, whose summary every review brief gives.
- `shop spec read` reads more than a decision: `capability` (whole, `--section` or `--words`), `module` (whole, `--section` or `--element`), `terms` of a module, `adapter-contract` (whole or `--table`), and the `product`, the `settings` and the `index`, each whole (i1866).
- `shop migrate upgrade` has a step, 0.89.0 "links of items": the header of each item is given its links to the quotes and the design-decisions its notes name (`quote-<n>`, `design-decision/<short name>`, `decision 0001`, a list or a range of numbers), each once and only those the context holds; one named as another context's or an adapter's (`messaging quote-11`) is not taken, the notes stay as they are, and an item that does not read is left and named (i1863, upgrades r88, r89, r94-r97).
- An item has one origin, the thing it came from: `work idea --origin` gives it when the item is noted and `work link origin` while the item is open, a quote, a report, a review finding (`batch-<n>/f<m>`), a batch, an observation, a request, a job, a slice or another item, and one that does not exist is refused, named; a split, a follow-up, a report taken in and an accepted request give it themselves, and `work show` gives the origin with the chain back to where the work began (i1878).
- `work converse` shapes the items a message of a conversation with the shop asks to have shaped, and builds on an ask to build or on your go-ahead to a proposal that names building: the new `item-picker` agent, which reads only, names the items or asks which, and the shop gives them their go-ahead, opens a batch, starts its run without waiting for it and answers with the batch and its items; with another batch being built or in review it says so and starts none (i1874).
- **The requirements of a read are derived from its operation** (i1884). A domain model may declare a query, `use case
  <service>.<operation>: reads <element>`, and `shop spec derive --use-case <service>.<operation>` prints what its operation
  gives: the thing returned whole, a part of it returned, and each thing or part that is not there refused by its name. They
  get no scenario, `shop spec annotate` lists them in the adapter contract, and a requirement that restates one fails
  `shop spec check` (`v_restates_derived`).
- The page of an item is an app built with MUI, as the work page is: one header that opens to all its fields, the chain of what it came from, what it is connected to by kind, with its requirements, its Python files and what names it behind `More connections`, and its text, the notes and the requirements closed at first with their count. A connected thing opens in a panel beside the page, from the bottom on a narrow screen, with the same header and its own connections; the address keeps it, so the back button and a copied link work. The data of any artifact's page is at `/artifact.json?name=<artifact name>` (i1859).
- A message to build, in a conversation with the shop, opens no batch when LangGraph is missing, and is answered with the command that installs it; nor when none of the items it asks for is ready, and is answered with the status of each and a question. A "yes" to an offer to move on to, push through or carry out an item is no longer taken as a mere decision (i1888).
- An item's provenance says who raised it, `human`, `self`, `other-bounded-context`, `product` or `not-known`, worked out from its origin and no longer chosen: `shop work idea --provenance` takes `self` alone, `shop work split` makes the old item the new one's origin, and `shop migrate upgrade` gives the items there are their origin from the item they derived from, their request or the quote, review finding or batch their first note names (i1880).
- The page of an item draws where it came from as steps, says who raised it beside its status, titles a batch by its items and breaks no word of a table; its first page after `shop work open` starts opens in a few seconds in a large shop, what is slow to read being kept from one start to the next, and a file that is not UTF-8 no longer spoils the pages of what names it (i1890).
- `shop work show` prints the whole text of an epic, a batch, a review, a handoff, a record or a batch's measurement by its name, as it does an item or a quote, and `shop work open` opens a record too. `shop work listing quotes`, `handoffs` or `records` lists each with its name, its date and its first words, the newest first, and `--search` keeps those that hold the words. An answer of more than 30,000 characters is given in parts, each saying which command gives the next (`--part`) (i1865).

## 0.88.0: a work page built with MUI, batches that open faster, and questions settled without stopping a batch

- The agents that build, repair and correct a batch's tasks may run `npm ci --ignore-scripts` and `npm run`, so a batch can build a front end; they add no package, and no other agent has npm.
- A task that merges another item's branch to settle a conflict is no longer refused at its finish for the `graph:` lines that branch was opened with; only what its own commits and the merge itself write is judged.
- A refused line is answered sooner: `shop work ready` and the check of a request's lines no longer look for the words that may follow, which they never show, and `shop spec parse` checks them side by side on the machine's cores, printing the same words in the same order (i1780).
- The review's `change.diff` and patches leave out what a reviewer does not read: a generated file (a feature, a spec corpus file, the work structure page) is one line with its line counts, a Markdown file of long lines shows only its changed words, and the brief also runs the check of each kind of generated file the batch changed, whether or not `[review] checks` names it (i1781).
- `shop tools code-map <text>...` prints each row of the context's code map, `docs/reference/code-map.md`, that contains any of the texts, whole and in the map's order, and names a Python file that has no row as `<path>: no row` (i1783).
- `shop features test` answers in short: how many tests passed, alone, and when tests break each one's name, the step it broke at and its error, with the file in the context's scratch folder that keeps all pytest printed, the last run's in place of the one before (i1791, scenarios r96-r99).
- `shop spec list decisions` prints the id and the summary of each design-decision in force held by judgement, in the order of their numbers, and `shop spec read decision <id>...` the whole text of each one named; the batch implementer's definition and the batch brief name them in place of `grep`.
- `shop work ready` and `shop spec logic` no longer break on a line whose request takes two things of one parameter, as "with a tag and another tag" does (i1793).
- `shop work ready` and `shop spec logic` no longer break on two clashing lines that both fail the request, or both change nothing, when only the first of them also keeps a thing: the clash names both lines and says which one keeps it (i1794).
- **A batch's review findings are read whole in one call** (i1792). `shop work batch read-findings <batch>` gives each open review finding with its grade, triage, status, item, place, review and text, and the lines at its place with three on each side, as the batch's branch holds the file; `--finding f<n>` gives that one, open or not, and one the batch does not hold is refused, naming it. The prompt of a correction and the skill `building-a-batch` name it.
- `shop work batch start` opens a batch whose items add to the vocabulary faster: a line keeps its parse when a relation is added before those it reads, the lines of an applied item are parsed side by side, and the grammar states the pick checks are prepared side by side, ahead of the opening once a batch is merged (i1797).
- On the shop's pages, a number that an item renumbered more than once no longer has is no link on the item's page and gives no link back on the page of the requirement that has the number now.
- A line form with `refuse` as its `response verb` is refused, naming the `refusal object` slot, by `shop spec compose` and `shop work line`: a refusal is composed through the refusal slots, to "If ..., then ... shall refuse the request and name ..." (composition r49, i1766).
- `shop work batch start` takes no second item of an epic while a ready item of another epic, or of no epic, that
  passes and fits is left, so the tasks of a batch change different files more often; then it takes the items it passed
  over, in rank order, so a batch is never smaller for it.
- `shop spec check` lets a catalogue entry name an item that is in a batch, not only a delivered one (`v_c4`), so the
  item that adds a rule or a construct can be finished with its entry naming it (i1816).
- `shop spec check` takes `--help` and `-h` as options an adapter contract may name for a command, and still asks for
  them of no contract that does not (i1817).
- `shop work batch start` opens sooner: it reads the check `shop work ready` already made of each item while neither the item nor the specification has changed, and checks the items it picks together once in place of one after another; a go-ahead given, or an item readied that has one, starts that check in the background (i1814).
- `shop work ready` and `shop spec parse --item` lay the undelivered items an item depends on before it, in the order of their dependencies, so an item may use a word or a line one of them brings before that one merges; `shop work ready` refuses an item whose dependency does not itself meet the readiness bar, naming that dependency.
- In a shop of several bounded contexts, a batch command no longer waits while another context's runs its tests: each context has a lock of its own, and the contexts wait for each other only for one commit, push, branch or worktree. The time `shop work batch start` waits for a lock is an opening phase of its own, `wait for a lock` (i1822).
- **spec logic and work ready warn of a line that relates a thing to itself or compares a value with itself** (i1810, consistency r70, r71, items r190, r191, report #22): `shop spec logic` gives an L9 naming the requirement and the words of each such clause, as `L9 <id> relates a thing to itself: "no task of the batch follows the task"`, where "the task" reads as the task that follows; `shop work ready` gives the same warning of the item's lines. It refuses nothing: such a line may be meant.
- `shop work line` refuses an option that the piece it writes does not use, naming each such option, and leaves the item as it was: one check over every kind of piece, where `--group` beside `--pack`, `--retires` or `--term` beside `--serves`, `--module` beside a requirement line and a second piece beside `--remove-model`, `--capability` or `--expose` were dropped without a word (b510, drafting r176).
- `shop spec check` warns of each requirement that uses an interface word, as `page`, `button` or `click`, naming the requirement and the word (`w_interface_word`), and gives those of the pages capability as one number (`w_pages_interface_words`); the words are listed in `grammar/interface-words.toml` (i1803).
- An item that changes the feature generator can be delivered in a batch: before their tests, `shop work batch done` writes the features again with the generator of the task's workspace, and `shop work batch review` with the merged one, each keeping what differs in one commit of the batch's own, which `kept change touching a feature` does not refuse; a refused finish takes its commit back (b893).
- **A test that broke is still known after a later run passes** (b1196): `shop work batch done` and `shop work batch
  review` keep each failed test with its first error line and commit, and `shop measure list failures` lists them with
  where each passed later: on the same commit (a flaky test), only on another, or on none.
- A requirement line that says "only one K" is read with its count: `shop spec parse --form` prints a `count exactly 1` box beside the `only` box, and `shop features generate` writes a Then of the one K beside the counter-example of the "only", so returning two breaks the line (i1807).
- The warming `shop work batch merged` starts reaches the base when it is run from the context folder, so the next `shop work batch start` no longer prepares every state itself; a warming that stops says why in a line of `~/.cache/shopsystem-bdd/warming.log` (i1827).
- **A check that held at a commit is not made again there** (b1198, scenarios r101-r104, reviews r43, decisions r39-r41): `shop features generate --check` keeps each feature that holds for the commit and answers it from there (`held at commit <commit> when audited before: <capability>`), and `shop spec decisions --check` gives the verdict of a decision's test that the whole test run of `shop work batch review` passed at that commit (`(passed at commit <commit>)`) in place of running it. Both make the check again while a change is uncommitted or at another commit, and a check that failed is never kept.
- **A question a batch's task stops on is settled before its item is parked** (i1815). When the agent building or
  repairing a task asks an open question, the batch's run now gives it to a fresh agent, `question-settler`, which
  answers it from the item, the specification and the code, corrects and amends the item where it was wrong, and has
  the same task carry on in its worktree with the answer. The question and its answer are kept in the item's notes. The
  item is parked only when the answer is yours to give, when a change outside the item must come first (the question
  names it), when the settler fails, or when the task asks a second time. `[agents] settler` sets the model it runs on.
- `shop features test --help` prints the command's own guide, a few lines, in place of pytest's whole help, which is
  printed only when asked for after `--`: `shop features test -- --help` (i1462).
- `shop work split` gives each item only the `graph:`, `serves:`, `retired:` and `retires:` entries of the requirements it holds, so `shop work ready` no longer refuses the two items for each other's entries (i1821).
- `shop measure list failures` counts a later pass on a commit of the same content as `same commit`, and counts a test as passed later only where the run's own report says it passed, never one skipped or failed as expected (i1829).
- **A batch submitted again takes off the change of an item parked since its last submit.** `shop work batch review` reverts the merge an earlier review made of the item's branch and takes its changelog entry out of the changelog, before it merges the items still in the batch; the item's own branch is kept for its return. Where another item's change needs the parked one's, the review is refused, naming both items and the files.
- A link on the shop's pages is underlined, so it is told from the text beside it by more than its colour; the links of a menu and of a list of links alone stay as they were (i1828).
- **`shop measure batch` prices each model as itself, and checks its cost against what the agents' runs gave** (i1833).
  Claude Opus 5.6 has its price in the plugin's table (4, 20 and 0.20 dollars per million input, output and cache-read
  tokens); it was priced as Claude Opus 5, about half too much. A model name takes the price of a key it is, or is with
  a date after it; a further version with no price of its own is listed as unpriced and left out of the cost. When the
  cost measured of a batch's agents is over 5 percent from the cost their node runs give, the measurement says so with
  both figures. A `[prices."claude-opus-5-6"]` table in `.shop/delivery.toml` at those prices can be removed.
- **A question the correction of a review finding stops on is settled before its item is parked** (i1820). It goes to
  the `question-settler` agent, as a question on a task does, and the same finding is corrected with the answer; the
  question and its answer are kept in the item's notes. The item is parked only when the answer is yours to give, when
  a change outside the item must come first (the question names it), when the settler fails, or when its task already
  had a question settled in the batch. When the settler amended the item, its task is finished again before the batch is
  submitted, and the amendment's own commit does not count as the finding's correction until that correction completes,
  which may need no further commit.
- **A settled question never stops the batch** (i1834). When the settler of a task's question amends an item, `shop work batch run` finishes again each done task that the amendment set running, once the amended item's own task is finished; before, the run ended with no exit. `shop work batch amend` refused for an uncommitted change in the workspace of an item that depends on the amended one names that item and the `uncommitted change in a dependent workspace` reason, and the question's item is parked with it. A settler that breaks, times out or refuses with no reason has its item parked with the question, and the rest of the batch goes on.
- A bounded context of a shop can say which paths of the shop's other contexts its tests check, with the command that runs those tests (`[context_checks]` of `.shop/delivery.toml`, `shop work settings set context_checks.<name>`). `shop work batch review` runs them when the batch of any context changes such a path, and refuses the submit when one breaks, naming the context and the test; the task whose change touches the path is repaired, and its item parked at the third refusal in a row (i1840, reviews r48-r50, batches r566, r567).
- `shop spec check` no longer warns of an interface word that the context's own domain model declares, as an object, an attribute or an operation (`w_interface_word`), nor counts it (`w_pages_interface_words`); a word only an imported pack brings is still named (i1837).
- A task whose finish is refused with `kept change joining a requirement` is repaired, as one refused with `kept change touching a feature` is, where the batch's run ended with nothing routed. `shop spec check` fails a refusal reason of an operation a graph's node runs that no routing decision takes (`v_graph_reason_unrouted`), unless the graph adapter contract names it as one that ends the run by intent, in the node's `[nodes."<service>.<operation>".endings]` table as `"<reason>" = "<why>"`; one named with no why fails too (`v_graph_ending_unexplained`) (i1841).
- The server `shop work open` starts gives what the work page shows as one JSON object at `/work.json`: the prioritized items with their epics, the started epics with their items still to deliver, the batches being built with their pull requests and items, the work completed and the batches merged last. `shop work open --work --json` gives the same lists, so it now says each prioritized item's epics, and each batch's title and pull request (i1843).
- A batch run no longer stops where an item is parked after its amendment reopened the task of an item that depends on it: that task is finished again, and `shop work batch done` takes the amendment's commit on its branch. A task an amendment set running is finished only once no other correction of its item is under way (i1842).
- The work page `shop work open --work` opens is an app built with MUI, shipped built in the plugin, so it needs no Node: prioritized work and up next, the batch being built and the work completed are three columns of cards, one under another on a narrow screen, light or dark as the browser is set, each item of the batch being built with its whole title. Where its data cannot be read it says `work not read`, with a button to try again. The data at `/work.json`, and `shop work open --work --json`, also give the shop's name as `shop` (i1844).
- `shop work batch review` runs the tests of a context check (`context_checks.<name>`) that broke once more, alone, before they refuse the submit: when they all pass it goes on, printing each as `succeeded alone: <test>` and keeping each as a test failure; else it names only those that broke again. A batch submitted again after its base was merged into it now runs the context checks its change touches too (i1847).
- The plugin ships the licences of the packages its built front end holds, `web/licenses.md`, written by the build with each package's name, version and licence text and named by `THIRD_PARTY_NOTICES.md` (i1850).

## 0.87.0: requirement groups removed: each requirement stands alone

- A capability still in requirement groups (`### [g<n>] <title>`) is no longer checked, readied or built: `shop spec check`, `shop work ready` and `shop work batch start` are refused, naming the capability and `shop migrate upgrade`, which writes each group as its requirements. `shop work line` writes every line as a requirement under its own title, never in a group; `--in g<n>` is refused, and so is `--retires <capability>#r<n>@0.29`. The rules `v15g`, `v15j`, `v15k`, `v15l` and `v15n` are gone, so two requirements of one capability may share their condition and trigger. The rule and construct catalogues list the lines citing each code again: a requirement in no group was left out. (i1769)
- `shop spec check`, `shop work ready`, `shop work batch review` and `shop features generate` name requirements, `<capability>#r<n>`, where they named requirement groups, and a requirement shown in a session's message has its own title (i1777).
- `shop spec trace` speaks of the requirements that serve a job, where it spoke of requirement groups: a job nothing serves is refused as served by no requirement, and a capability's page draws each requirement under its own title (i1778).
- `shop work line` speaks of requirements, where it spoke of requirement groups: `--serves`, `--graph`, `--remove-graph`, `--given`, `--remove-given` and `--replace-given` take a requirement (`<cap>#r<n>`, or `r<n>` for `--given`); `--serves`, `--graph` and `--remove-graph` no longer take a group id `<cap>#g<n>`. `shop work batch done` refuses a hand-written `graph:` line with the reason `kept change joining a requirement` (i1779).
- The docs and the skills show each requirement under its own heading, `### [r<n>] <title>`, with its line, its `serves:` line and its given block, where they spoke of requirement groups (i1762).

## 0.86.1: the requirement groups upgrade step keyed 0.86.0

- The requirement groups upgrade step is keyed 0.86.0, not 0.85.0: `shop migrate status` and `shop migrate upgrade` offer and run it on a plugin of 0.86.0 or later in a repository that recorded 0.85.0, 0.85.1 or 0.85.2, and no 0.85.x plugin offers or runs it; the window that withheld it on 0.85.x is gone (i1774).

## 0.86.0: the requirement groups upgrade step moves a context's tests too

- The "requirement groups" upgrade step rewrites each group id a test module names (a quoted `"g<n>"` key or an `@g<n>` tag) to the id of its group's one requirement, where the module binds the capability's feature; it names and leaves as it is a module holding a group id no capability it binds has, names and keeps a group id whose group has several requirements while the module's others are rewritten, and keeps unnamed a group id of a capability it leaves in groups (i1771, upgrades r82, r83, r85, r86).

## 0.85.2: the requirement groups upgrade step withheld from a repository of any release

- An item's model line that adds a value to an attribute the model already declares with values is laid into the attribute's own line, every value of both kept, not as a second attributes line the first of which wins (i1772).
- The 0.85.0 requirement groups upgrade step is withheld on 0.85.1 and later 0.85.x from a repository of any release, not only one of 0.84.0 or later: `shop migrate upgrade` no longer runs it in a repository upgrading from an older release, and `shop migrate status` no longer offers it to a repository of 0.24.0 or later, while a repository before 0.24.0 or with no plugin version file is still shown every upgrade step (i1773).

## 0.85.1: the requirement groups upgrade step withheld

- `shop migrate status` no longer shows the 0.85.0 upgrade step "requirement groups" as pending, and `shop migrate upgrade` no longer runs it, on a plugin from 0.85.1 to the next minor release: the step dropped the `@g<n>` tags a context's scenario handlers dispatch on, so every scenario of a context it upgraded failed. An upgrade from 0.84 records the plugin's version alone and leaves each requirement group as it is; the Upgrading page says what to do if 0.85.0 already ran the step (upgrades r78, r79, i1770).

## 0.85.0: line forms that say every construct the trial needed, and requirements that stand without groups

- A line form (`shop spec compose`, `shop spec slots`, `shop work line`) says several things: `response object`, `second object` and `refusal object` take a JSON list ("return an epic and the item of the epic", a list in the owner slot giving each thing's owner), `second parameter`, `third parameter` and `fourth parameter`, each with its value and owner, give a request more parameters, and `missing parameter`, one or a list, gives those it is made without ("without a title").
- A line form's `refusal reason` is optional: `shop spec compose` and `shop work line` take a form with a `refusal object` and no reason and compose "shall refuse the request and name the epic", and `shop spec slots` lists the slot as optional (composition r20, i1754).
- `shop spec slots` and `shop spec compose` take a kind of agent the domain model declares as the `trigger actor` of a line form, by its noun, beside the actors: `"trigger actor": "session"` gives "when a session ...".
- A line form (`shop spec compose`, `shop spec slots`, `shop work line`) has the slots `trigger second object` and `response second object`, for the thing a verb's frame takes after a fixed word ("joins the item to the epic", "shall notify the session of the handoff"), so a verb such as `notify` or `join` is now offered.
- A line form says more of its While: a second condition joined by and (`second condition thing` and the slots beside it), a negated one (`condition negation`), and a relation between two things (`condition member`, "an epic holds an item"; `condition container`, "an item is in an epic"), in `shop spec compose`, `shop spec slots` and `shop work line`. A negated relation names only a thing the line has already named; "is in no epic" is still written as a sentence (i1746).
- `shop work batch done` no longer refuses a task for a requirement group with no scenario (`v_s3`) that another item of the batch holds, as a merge of that item's branch brings in: the batch's rebuild writes that group's scenario. A group of the task's own item with no scenario is still refused, named with `v_s3` (batches r516, r517, i1758).
- building-a-batch step 7: the session merges a batch's clean pull request itself whatever the batch changes; a look in a real browser is no longer a condition of the merge for a batch that changes a page or a screen (decision 0226, i1757).
- A line form says how a thing is picked out: beside each thing slot and its owner, `shop spec compose` takes a determiner (`a`, `the`, `no`, `every`, `another`, `different`, `one`, `two`) and a relative clause ("whose status is `ready`", "that holds an item", "that the note cites"), and `shop spec slots` lists both with what the thing admits (i1750).
- A line form says comparisons and order: `shop spec compose` takes a `condition comparison` (`one of` or `none of` several values, `after` or `before` the value of a `condition compared thing`, or `more than`, `fewer than`, `at most`, `at least` or `exactly` a `condition count`), and a `response object order attribute` with its `response object order direction` ("every item, ordered by size, in ascending order"); `shop spec slots` lists each with what the thing admits (i1752).
- A line form says which container a condition's thing is in: `condition container determiner` and `second condition container determiner` take a determiner (`"no"` gives "while an item is in no epic") in `shop spec compose`, `shop spec slots` and `shop work line`. A condition with a `condition member` or a `condition container` needs no `condition value` (i1763).
- A line form says how a second object is picked out: beside `trigger second object` and `response second object`, `shop spec compose` takes a determiner and a relative clause as beside the other things ("joins the item to a different epic"), and `shop spec slots` lists both with what the thing admits (i1764).
- A line form's `trigger verb` takes a verb of no operation that has nothing after it, such as the request pack's `start`: `"trigger actor": "session", "trigger verb": "start"` gives "when a session starts", in `shop spec compose` and `shop work line`, and `shop spec slots` lists each such verb the actor is a subject of (i1765).
- A requirement may stand in a capability file without a group: a heading `### [r<n>] <title>`, its line as the paragraph below it, then its `serves:` line and its given block where it has them. `shop features generate` writes its scenario tagged `@r<n>` alone and titled with the requirement's title, and `shop spec check` holds it to the rules of a group of one; a capability that holds requirements in groups and requirements in none is refused by the one and fails the other, named. The commands that write lines still write groups.
- A line form with a `response verb` beside a setting is refused naming `second verb`, the slot that adds an act to the setting ("shall set the status of the epic to `started` and keep the epic"), in `shop spec compose` and `shop work line` (i1767).
- A capability written without requirement groups is held to the same checks by its requirements: `shop work batch done` no longer refuses a task for a requirement with no scenario (`v_s3`) that another item of the batch holds, `shop work batch review` finds a requirement's scenario by its `@r<n>` tag, `shop spec trace` says a requirement serves the job by its own line, and the labels of `v_s1`, `v_s2` and `v_graph_undeclared` name such a requirement beside a group (checking r234-r238, product r167, batches r519, r520, i1761).
- `shop work line` writes a line as a requirement with its own title, in no group, in a capability new to the context and in one whose requirements no group has; `--group` is the requirement's title. `--given r<n>` and `--serves <cap>#r<n> <job>` name such a requirement. `--reword` keeps its title, job and given block, `--remove` takes them out with it, and a line that `--retires` one keeps them, its title unless `--group` gives another. A capability whose requirements are in groups is written as before. A pair `--serves` gives that the item holds already is refused, naming it. `shop work batch start` lists a capability of requirements in no group in the Composition of `spec/index.md`, `shop work line --retire-module` refuses a module that holds one, and `shop spec check` names one a retired capability still holds.
- `shop work batch done` refuses a task whose step audit could not run, as when a handler file of the task fails to import, with the `audit check breaking` reason, naming the audit and giving its traceback, and `shop work batch run` routes that refusal back to the task's implementer to repair (at most twice in a row) instead of ending the run (i1768).
- `shop migrate upgrade` has a step, 0.85.0 "requirement groups": each requirement group of a capability, and of an item's block of one, becomes its requirement under its own heading, `### [r<n>] <title>`, with the group's title, `serves:` and `graph:` lines and given block; a capability it cannot rewrite is left whole and named. Run `shop features generate` after it: a scenario has no `@g<n>` tag any more, so a step handler or a test selection that reads one must read the `@r<n>` tag.

## 0.84.0: requirement lines written as forms of typed slots, a work page of three columns, and faster batches

- `shop work ready` no longer refuses an item for a `v_graph_unbound` violation of its laid specification, an operation a graph member line requests with no node binding: the binding is the graph adapter contract's, which only the batch writes, and the batch's finish check still refuses a node its implementer leaves unbound; every other violation is still refused, naming the rule and the violation detail (items r176 retiring r175, i1713).
- `work converse --message <text> --handoff <text>` takes a message of a conversation with the shop forward: the shop's conversation graph runs on it, its node the new `shop-agent` answering it in the shop's repository, and the command returns the conversation answer, or fails naming the message, so messaging's shop agent port can hand a message to the shop in place of running Claude Code itself (i1711).
- `work converse` runs the `shop-agent` bypassing permissions, with no allow-list, as every session of the shop runs now, so no tool call a conversation's work needs is denied waiting for an approval no one can give (shop-conversations r4 retiring r1, i1714).
- A slice run and a goal run are involved or delegated: `spec mark slice <slice> --mode involved|delegated` and `spec pursue --job <job> --mode involved|delegated` choose it, `delegated` by default, and `spec mode job <job> --mode ...` (the job and each open slice of it) and `spec mode slice <slice> --mode ...` change it while they run; a delegated slice run first has the behaviour of its entry use case decided by the new `slice-designer` agent and kept as a design-decision, and a design that fails ends the run naming the slice (product r151-r161, transactions r9, i1694).
- A transaction a bounded context receives has a mode, `delegated` unless it is received `involved`, and `spec mode transaction <transaction> --mode involved|delegated` changes it while its context run runs; a delegated one has its technical design made and kept as a design-decision (context-runs r42-r46, i1716).
- An involved slice's run (`spec mark slice <slice> --mode involved`) now puts the behaviour of its entry use case to the person as a question in a conversation, kept in the shop's file mailbox for messaging's questions service, waits for their answer, keeps it as a design-decision and then opens the slice's transaction (i1695).
- `shop spec mark slice <slice>` and `shop spec pursue --job <job>` now run `involved` when no `--mode` is given, so the behaviour of each slice's entry use case is put to the person by default, and run delegated only with `--mode delegated` (product r164-r166 retiring r151, r153, i1717; decision 0220).
- A context run designs every accepted transaction, involved or delegated, and tells the person of its design-decision in a conversation without waiting; a design-decision that names an external dependency (written in it as external dependency `<name>`) the bounded context does not hold, its settings file's `[context] dependencies`, is put to the person instead, in a delegated run too, and the run waits for their answer, kept as a design-decision it finds the upstream use cases from (context-runs r47-r51 retiring r46 and r16, i1720).
- The work page (`shop work open --work`) is a board of three columns of cards: on the left the prioritized work, the ready then the shaped items in the backlog's rank order; in the middle the batches being built; on the right the work completed, each delivered item with the batch that delivered it and its merge date, newest first, past 30 folded. Every page's menu `Work` opens it, and `--json` gives each page a `work` link (i1728).
- The work page's work completed column gives only the items the 5 batches merged last delivered, each with its batch and merge date, so the page answers in a second or two instead of the 30 seconds reading every merged batch's merge date took (pages r89 retiring r85, i1729).
- An item's page shows each note under its Notes as an entry of its own, in the order written, not one paragraph of every note run together (i1731, pages r90).
- building-a-batch step 7: a session merges a batch's clean pull request itself (`gh pr merge`) and then runs `work batch merged`, without waiting for the person; a batch that changes what a page or a screen draws has its look in a real browser (reviewing-an-interface) before the merge, reported with it (decision 0225, i1738).
- `shop work batch start` writes the work structure page (`docs/work-structure.md`) again in an item's lines commit when the item's model or vocabulary lines change it, and `shop work batch done` runs the tests the lines commit's own changes reach, so a generated page left stale is refused at the task's finish, naming the test, not only by the whole suite at review (batches r506, r507, i1733).
- `shop work batch done` now runs its cheap checks first: commits with no `Item:` line, files outside the chore, the size limit, layout paths, lint of what the change adds and the chore's check. It refuses on any of them without running the tests the change reaches, naming every cheap check that failed. The tests run only once all of those pass, so a refused finish no longer waits minutes on tests it throws away (batches r508-r510 retiring r444, i1734).
- **A review's brief is ready sooner** (i1736, batches r511, r512): `shop work batch review` runs the `[review] checks` beside its whole test run, and `shop work batch brief` reads their results instead of running them again at the same head. The brief no longer runs `shop tools check`, which `shop work batch done` already ran, and a refused `shop work batch review` keeps nothing of the brief's runs.
- `shop work batch start` opens a batch while every other open batch is `awaiting-merge`; it is refused, naming the batch, only while one is `building` or `in-review`. The new batch's items are renumbered past the ids of the batches awaiting their merge. `shop work batch reopen` is refused while another batch is `building`, and `shop work batch status` with no batch shows the one being built before one awaiting its merge.
- `shop spec compose '<line form>'` composes a requirement line from a JSON object of flat slots (an optional condition, a trigger's actor, verb and object, a response's service, verb and object) and prints it with its logical form, writing nothing; a slot that holds nothing it accepts is refused, naming the slot and every element it accepts.
- `shop spec slots '<line form>'` lists every slot of a line form (`{}` for an empty one) with whether it is optional or required and every element of the domain model it accepts, writing nothing; a slot the form already fills narrows what the slots after it accept, as a verb to the things its frame takes.
- `shop work line` takes a line form (the JSON object `shop spec compose` takes) in place of a requirement line, to add one (`--into`), retire one (`--retires`) or reword one (`--reword`): the item holds the sentence the form composes, never the form, the item's own model lines and terms count in its slots, and a form `shop spec compose` refuses is refused the same way, the item left as it was.
- A line form (`shop spec compose`, `shop spec slots`, `shop work line`) has slots for a refusal (`refusal object`, `refusal reason`: "If ..., then ... shall refuse the request and name X and the `r` reason"), an attribute set to a value (`setting thing`, `setting attribute`, `setting value`), a negated act (`response negation`), a second act (`second verb`, `second object`), the thing a thing is of (an `owner` slot beside each thing: "the T of X") and a parameter of the trigger's request (`parameter`, `parameter value`, `parameter owner`).
- Shaping writes each requirement line as a line form first: shaping-items, raising-a-request and the item-shaper agent learn the slots with `shop spec slots`, check the form with `shop spec compose` and give it to `shop work line`, and write a sentence, checked with `shop spec parse`, only for a construct the form has no slot for yet (a duration, a default, an order, a format, a count, a given) (i1747).
- `shop spec slots` given a response service lists, for the response verb and the second verb, only the verbs of that service's own operations and those of no operation (`return`, `keep`), and for a verb it holds only the things that service's operation takes; `shop spec compose` still takes another service's verb.

## 0.83.1: a task's spec violation sent back to its implementer, and an item not readied while its laid spec violates a rule

- `shop work batch done` refuses a task whose workspace specification violates a rule with the `specification violating a rule` reason, and `shop work batch run` routes that refusal back to the task's implementer to repair (at most twice in a row) instead of ending the run; `shop work ready` refuses an item whose specification with its lines laid in holds any new violation of a rule, naming the rule and the violation detail even where the violation names none of the item's groups, requirements or model lines (i1709).

## 0.83.0: a job's goal run, a slice checked end to end before it closes, and rework slices declared when a decision is superseded

- A slice's run (`spec mark slice`) now checks the slice end to end through its entry use case once the bounded context that holds it delivers its transaction, running there the scenarios of the requirement ids the delivery names, and closes the slice only once they pass; a check that fails naming an item of that bounded context records a defect on the item, has a new item remedy it serving the same transaction, and ends the run with the slice open, naming the slice and the item (product r136-r141, i1697).
- A job's goal run, `spec pursue --job <job>`, runs every open slice of the job, those that wait for no earlier slice at once and each other one once its earlier slices are closed, unattended, ending once no slice of the job is open or naming each slice whose run ended open; `spec order slice --slice <slice> --after <earlier slice>` orders a slice after an earlier slice of the same job (product r142-r147, i1696).
- `work decision --supersedes` names each requirement, item, use case and design-decision that cites the decision it supersedes, and declares an unmarked, open slice that reworks it for each job served by each product use case that cites it (product r148-r150).

## 0.82.0: a context's run asks its upstream contexts for what it needs, builds against what they accept and integrates once they deliver

- A context's run (context.run) now finds the use cases its transaction needs of its upstream contexts in the design-decision (each named there as upstream use case `<use case>` of `<context>`, as the transaction-designer agent now writes them), opens one transaction to each upstream, and reads each until it is delivered before it shapes its own items; a counter from an upstream has the transaction designed again and its upstream use cases opened again, without the person (i1692).
- A context's run no longer waits for its upstream contexts to deliver before it builds: once an upstream accepts a transaction, the run stubs that upstream's port with a test double drawn from the accepted contract and shapes its own items; once every upstream delivers, it integrates against the real upstreams before delivering its own transaction, and a failed integration records a defect on the delivered item it names and has a new item remedy it, serving the same transaction, with no delivered item reopened (context-runs r28-r39, i1693).
- `shop work batch done` refuses a task while the specification of its workspace violates a rule (`shop spec check`'s violations), naming each rule and the violation detail, so a graph node left unbound is caught at the task and not at submit; `shop work batch review`'s refusal of a violated rule gives the violation detail in its reason too, not the rule's code alone (i1706).
- `shop work batch start` no longer sends a ready item back to `shaped` when the scenario of one of its new lines already passes on the lay and that line belongs to a graph (its group has a `graph:` line): the graph is compiled from its lines, so laying the line builds it. The line is taken out of `unbuilt:` in the lay commit, the opening names it as built by the lay, and the item stays in the batch. A line that belongs to no graph is still sent back, as before (i1708).

## 0.81.0: slices of a job run through transactions to the context that builds them, the product kept at the shop's top level, and the work structure drawn from the spec

- `shop spec show work` prints the work structure from the domain model and the vocabulary as markdown with Mermaid: a flowchart of the work objects (product, job, epic, item, batch, context request, quote, directive, design-decision and the rest) and the relations between them that are not derived, a state diagram of each lifecycle, and a table of each noun with its meaning; `--write` keeps it as the new docs page `work-structure.md`, linked from the docs' index and concepts page, and `--check` fails naming that page when it is stale (i1680).
- `shop work ready` no longer undoes a change another command committed to the item while the readiness bar ran (such as `shop work withdraw go-ahead`): the bar checks the item as read, and the item is read again before it is set to `ready`, the bar run again when the change touched its requirement lines (i1685).
- `shop spec check` warns of a vocabulary drifting from the rest of the spec: an object of the domain model no noun entry means (`w_unnamed_object`), a definition that says only where a file lives (`w_location_definition`), a definition naming an id form no id of the context follows (`w_unseen_id_form`), and a term a design-decision lists under a new `revises:` field whose entry was last committed before the design-decision (`w_unrevised_term`) (i1682).
- `shop work line <item> --drop-adapter <service>.<operation>` takes an operation out of an item's `### cli adapter` block, its operation table or its withholding, so its batch writes no entry for it into the CLI adapter contract; `shop work ready` refuses an item whose cli adapter block exposes or withholds an operation that neither the domain model nor the item's model lines hold, naming the operation (i1700).
- `shop spec check` no longer warns of an object of the domain model as unnamed (`w_unnamed_object`) when a proper noun entry of the vocabulary means it or a noun of an imported pack names it, so the warning names only objects nothing names (i1699).
- In a shop whose shop file lists the bounded context, the product commands (`shop spec product`, `job`, `assign` and the rest) and every reader of the product keep and read the product file at the shop folder's top level, `.shop/product/product.toml` beside `shop.toml`, not in the context's own `.shop/` (decision 0211); a repository of one context with no shop file keeps its own; shopfloor's product file moved there (i1679).
- A line keeps a thing in a place through a relation its kind inherits: where a transaction is a kind of conversation and a mailbox holds conversations, "keep a transaction in a mailbox" parses, its logical form reading a transaction in a mailbox; and `shop spec check` fails on a relation an object of the domain model declares twice, naming its row under `v_t10` (i1701).
- An "always" line that holds every thing of a thing ("A worktree of a session always holds every file of the session") gets a scenario from `shop features generate`: its things brought in with two members, and a Then of each. `shop work ready` refuses an item a group of which still gets no scenario, naming the requirement, `always-never` and `v_s3`, and `shop work batch review` refuses a batch whose merged specification has a group with no scenario, naming the group and `v_s3`, so a merged batch no longer leaves `shop spec check` failing (i1702).
- A job of the product holds its slices: `shop spec slice <id> --job <job> --use-case <service.operation> --context <bounded context>` declares one, unmarked, naming its entry use case and the bounded context that holds it, and `shop spec mark slice <slice>` and `shop spec unmark slice <slice>` set its mark; `shop spec drop context` refuses a bounded context a slice has, naming the slice. The product feature is retired: `shop spec feature`, `shop spec drop feature`, `shop spec show feature`, `shop spec mark feature`, `shop spec unmark feature`, `shop work feature`, `shop work open --feature` and an item's `feature:` field are gone, `shop work backlog` and the work page give upcoming work by epic alone, and `shop work batch start` builds a ready item only with its own go-ahead (i1687).
- An item that retires an object, an actor or a service now also takes it out of every aggregate's `holds:` line when it is applied, and `shop work batch review` refuses a batch whose merged specification violates any rule of `shop spec check`, naming each rule, so a merged batch never leaves spec check failing (i1704).
- `shop spec mark slice <slice>` now runs the slice after marking it. The run opens a transaction for the slice's entry use case with the bounded context that holds it. The transaction is kept as a thread in the shop's file mailbox (`.shop/mailboxes/`). The run then reads the transaction's state, waiting `SHOPSYSTEM_TRANSACTION_POLL` seconds between reads (a minute by default), until the transaction is delivered. It then closes the slice, keeping the transaction's resolution. A countered or withdrawn transaction ends the run refused, leaves the slice open and names the slice and the status. A slice is now declared with the status `open` (i1689).
- `shop work batch start` builds a ready item that serves a transaction its bounded context has accepted (the item's new `serves:` field) with no go-ahead of its own; an item with neither that nor its own go-ahead is left out and named, and the opening reads no product mark (i1691).
- A bounded context runs a transaction it receives through context.run's graph (`context_run`): it answers the transaction `accepted`, has the new `transaction-designer` agent keep its design as a design-decision, has the new `transaction-shaper` agent write, shape and ready the items that serve it (each then written serving the transaction), runs batches until every one is delivered, and delivers the transaction with the requirement ids and the version that hold its use case; the transactions port answers (accepted, or countered with a reason) and delivers (i1688).

## 0.80.0: a go-ahead before a ready item is built, a refined step before shaping, and screens checked once

- **A ready item is built only with your go-ahead** (i1632, decision 0213). `shop work batch start` builds a ready item only when you gave it its own go-ahead (`shop work go-ahead <item>`, taken back with `shop work withdraw go-ahead <item>`) or marked the product feature it moves forward (`shop spec mark feature <feature>`, taken back with `shop spec unmark feature`); it leaves out and names each other ready item, with the command that would let it in. Starting an epic is no longer a go-ahead, though epic rank still orders the pick. A follow-up (`shop work epic follow-up`) and an item split off (`shop work split`) move forward the product feature of the item they came from. Every existing ready item starts with its go-ahead withheld.
- **An idea is refined before it is shaped** (i1631, decision 0213). A new status, `refined`, sits between `idea` and `shaped`: `shop work refine <item> --note "<the context>"` marks an idea refined once its notes hold the context you gave, so one who never saw the conversation could write its lines, and `shop work shape` now takes only a refined item. A session shaping an item that has a question for you sends it back with `shop work send-back <item> --question "<the question>"`: it is an idea again with the question on it. `shop work epic flow` names `refine item` for an idea, `shape item` for a refined item, and `ask the person`, with the question, for an idea a question is on, those listed first, together. Items already shaped or ready keep their status; an idea is no longer shaped until a session refines it.
- The brainstorming and shaping-items skills, the item-shaper agent, the shaping workflow and "Working with the session" now say refinement and shaping as decision 0213 does: brainstorming is refinement and ends when a cold reader could write the item's lines (`shop work refine`); shaping only translates a refined item into lines, and a question for the person sends the item back to refinement (`shop work send-back`), never leaving it shaped with a question.
- `work context keep <id> --project <folder>` now founds the context scaffold `migrate init` writes (index file with title and imports, universal conditions, modules, vocabulary and capabilities folders, the scenario conftest), takes `--purpose`, and, run again for an id kept already, completes a context founded the short way (i1652).
- In a shop whose `shop.toml` lists several bounded contexts, `shop work batch start` names a batch's branch and its tasks' branches by the context it is opened in (`<context name>/batch-<n>`, `<context name>/batch-<n>-<item>`), so two contexts' batches of the same number no longer meet locally or on the remote; a command that keeps a change refuses on such a task branch as on `batch-<n>-<item>`. A shop of one context keeps `batch-<n>`, and batches already merged keep their names.
- **An item whose only change is an upstream entry is readied and built** (i1657). `shop work ready` no longer refuses an item that holds only an upstream entry (`shop work line <item> --upstream`) with "it has no requirement line", so a context names its upstream before any of its lines needs it, and its batch writes the entry under `## Upstreams` of the context's index.
- **A context's own packages are installed with the toolchain** (i1656). The packages your program needs beyond the plugin's own, as the context folder's `requirements.txt` or `pyproject.toml` (`[project] dependencies`) holds them, are context packages: `shop tools install` installs each one missing from the project's virtualenv, changing no dependency file, and `shop work batch start` names each one missing with the command that installs the toolchain, so a batch no longer stops on a package its tests cannot import.
- **One graph node runs alone, a reply's findings are read on their own, and `work context paths` names the shop folder's files** (i1658). `shop work batch node --node <operation> --request <batch>` runs one node of a batch's graph alone for the batch, on the agent model and effort its settings give it, its node run kept in the driver folder's run log and nothing routed after it (a compiled graph takes `--node <operation>` likewise). `shop work batch findings --reply <file>` reads a reviewer's reply in the findings form with no batch: the triage and place of each finding, or every slip of a reply outside the form at once. `shop work context paths` now also prints the backlog, the delivery settings file, the plugin version file and the scratch folder.
- A batch's apply of an item that retires every line of a capability removes the capability's feature file instead of writing a header-only one, and `features generate --preview` of such a capability prints nothing (i1664).
- `shop spec check` no longer fails `v3` on a request this context asked of an upstream whose resolution names the upstream's requirement (i1661).
- `work link request <q> --thread job-thread/<name>` names the job-thread of a request kept with none, so `spec check`'s v17 passes it; `work request` with no origin, no job-thread and no request it is raised for is refused, naming the job-thread (i1662).
- `shop spec check`: a record or an observation whose `about:` is an initiative of the old system (`initiative/<path>/i<n>`, brought from plugin 0.30's queue) no longer fails `v10c` (checking r222, r223, i1667).
- **A capability the 1.0.0 upgrade left with no `language:` line can be codified** (i1665, issue #10). `shop work line <item> --recodify <capability>` now takes such a capability and writes `language: codified-2` into it once the item is laid. `shop work line <item> --retires <capability>#r<n>@0.29 "<line>"` puts the line into the group whose `Restates:` names that id, keeping the group's id and title, and retires nothing. `spec check`'s `v_p0` now names recodifying in an item before `migrate upgrade`, which has nothing pending for such a file.
- **A screen's look is put to you before it is built** (i1671). The new skill `deciding-a-screen` has a session settle first what holds in any channel (the things a screen shows, their names, the flow of the task), then put you two or three options for the screen's look or flow, each with its reason and shown as a run of the screen (for the terminal mail client, Textual's headless screenshot or a text capture); your pick is kept as a design-decision with `shop work decision` and cited by the screen's item.
- **A bounded context with no command line** (i1668, report #13). A context whose interface is not a command line, such as a web app, says so with `cli: absent` in the frontmatter of `spec/index.md`, written by hand as `language:` and `imports:` are. Its operations then need no table in `spec/adapters/cli.toml` and no `--withhold`: `shop work ready` readies an item that adds one, an applied item writes no table of its operations into a CLI adapter contract (and takes out any it held), and `shop spec check` applies none of the CLI adapter rules v_a1-v_a4. A context with no `cli:` field has a command line, as before.
- **What feels wrong about a screen is said once** (i1672). A new skill, `shopfloor:checking-every-screen`, turns what you say feels wrong about a screen into a rule of the channel citing your words, kept in a registry under `tests/channel/` of the product's context, with a check that walks every screen of the channel (a Textual pilot walk for the terminal, a browser check for the web) and asserts the rule on each, so the remark does not come back on another screen. `shopfloor:reviewing-an-interface` names it for a remark made at the look.

## 0.79.0: the graph runner alone drives a batch, product features with their pages, and spec logic that finds a clash within one line

- **The structure of an aggregate gives a requirement about another element only for an operation that takes it**
  (i1609): `shop spec derive` prints a `reference`, `cardinality` or `form` requirement of another element only where the
  operation has a parameter of that element or of a kind of it. An operation that takes none is no longer given one.
- **The product declares its features, and an item names the feature it moves forward** (i1611): `shop spec feature
  <id> --job <job> [--use-case <name> ...] [--query <name> ...]` keeps a product feature in the product file, with the
  jobs it serves and the use cases and queries it is made of, refused with no job, a job the product does not hold, or
  neither a use case nor a query; `shop spec drop feature <id>` takes it out, and a job a feature serves is not
  dropped. `shop work feature <item> --under <feature>` writes `feature: <id>` in the item, in place of any feature it
  named before, refused for a feature the product does not hold.
- `shop spec show feature <product feature>` shows a product feature with the items placed under it, each with its status, and its progress, the delivered items of all; a product feature the product does not hold is refused, naming it (i1617).
- **work backlog shows upcoming work by epic and product feature** (i1618, items r142, r143): once an epic holds an item not yet delivered, `shop work backlog` ends with an `upcoming by epic and feature` section listing each such item under its epic and, within the epic, under the product feature it moves forward, or `no product feature`; each item's row gives its epic and feature in their own columns, and `--json` gives each row's `epic` and the groups as `upcoming`.
- **A batch's page shows where it stands and what waits on you** (i1625, pages r52-r56): `shop work open batch-<n>` shows the batch's status among its stages (building, in-review, awaiting-merge, merged) and what happens next in plain words, each item of its tasks a link with its title, its status and the product feature it moves forward, and each item that waits on the person with every question on it, or `nothing waits on the person`; `--json` gives them as `stages`, `next`, `items`, `waiting` and `nothing_waits`.
- A handoff gives each started epic on one line with its numbers of items not delivered and withdrawn, in place of every item not delivered, so a session's start reads fewer tokens (handoffs r11, i1615).
- **A session's start names only the items that are shaped, ready or need input** (i1616): the SessionStart names
  table no longer lists ideas or items in a batch (a batch's row names its items), so a session's start reads about
  2,500 fewer tokens; the line under it counts the items not listed and names `shop work names` for every item and batch.
- `shop work open --work` opens the work page: each batch being built with its status, each of its items with its title, its status and the product feature it moves forward (or `no batch being built`), and a link for each of the last three merged batches (i1623).
- Every page of `shop work open` has the shop's one look (i1595): a left menu (Work, Product, Requirements, Goals, Decisions) under the shop's name, the search box at the top, the Inter font, the chosen palette and a segmented progress bar, all from one shared stylesheet the pages' server gives in place of the rules each page kept.
- The work page's Up next shows each started epic with the product features its items move forward, each with how many of its items are delivered and in a batch and the epic's items still to deliver, and the epic's items in no product feature counted together; each product feature is a link to its own page (`shop work open --feature <product feature>`), with each item placed under it and how many are delivered (i1624).
- **Monitoring a building batch gives what it has spent so far** (i1622, batches r462): `shop work batch status --json` of a `building` batch returns each task's agent time so far (`agent times`, `t<k>-agent-time`, with its `seconds` and `duration`, `of` the task) and the batch's cost so far (`costs`, `batch-<n>-cost`, its `dollars`, `of` the batch), read from the sessions of the batch's window as `shop measure batch` reads them at the close; a task's agent time is the session time of its subagents, described `<batch> t<k> ...`.
- **A product feature's page shows what it is made of** (i1626, pages r66-r71): `shop work open --feature <product feature>` and the work page's link to each feature now give, beside its progress (delivered of all), each job it serves with the job statement, its use case names and query names, and its items grouped as delivered, in a batch, not started, and refused or withdrawn; `--json` gives them as `jobs`, `use cases` and `queries`.
- **An item has a short plain title and a benefit, which the pages show** (i1621, items r147-r149, pages r72-r74): `shop work describe <item> --plain "<a few words>" --benefit "<one sentence>"` gives an item a plain title, at most 60 characters (a longer one is refused, naming it and the limit), and one sentence of what it gives the person; `shop work show` gives both. Every page that lists or links an item (the work page, a batch's, an epic's, a product feature's, the front page, links back and search results) shows its plain title where it has one, else its title, and an item's own page gives its benefit under its title.
- **`work batch done` runs the tests that read a file the change touches** (i1516, batches r463-r465): a script test whose text names a file a task's kept change touches (a guard reading a grammar file or a data file) is now run at the task's finish, not first at the batch's review; a finish it breaks is refused with the `breaking scenario` reason naming the test, and `work batch route` repairs the task by r465 with its refused finishes, the batch brief and the test's failure.
- The front page and the work page give each merged batch the day its branch's merge commit was made, not the day `work batch merged` recorded it, and order the batches by it: `work batch merged` names the merge commit in a `Merge-commit:` line of its commit (i1580).
- The reviewing-an-interface helper `look.py` waits for the page a `press` leads to, so the look reports that page; lists the select, checkbox and radio controls `type` does not fill under `NOT TYPED`; and reads a field's label from `aria-labelledby` first. The skill also says what to do when docker reports no such container for your `hostname` (i1589).
- **The graph runner alone drives a batch** (i1532, batches r466-r469): `work batch start` names the graph runner as the one driver; where LangGraph is missing it names it, the version the plugin pins and the command that installs the toolchain, never handing the batch to the batch workflow. A graph run that ends refused or broken holds the batch no more and gives no driving instruction: run the graph runner again. The driver setting `[batch] driver` is gone: `work settings set` no longer takes `batch.driver`, `work inspect` no longer checks it, and building-a-batch no longer starts the batch workflow.
- **`shop spec check` accepts a request taken in from another context** (i1633): a request `shop work sync` takes in,
  naming the issue it was asked on and no `source`, `part_of` or `raised_for`, cites that thread as its origin, so
  `v17` no longer fails the check on it.
- **A range or a list of quotes or decisions names each of them** (i1582): on an artifact's page, `quotes 292 to 295` links quote-292 to quote-295, each number inside the range written as a link of its own, and `decisions 0115 and 0122` links both; each artifact so named links back to the text that names it, and the page of a requirement lists each under Why it is here with its title.
- **`work line --retire-term '<word> →'` retires the entry with no arrow when another entry has its word** (i1634, drafting r144, dstengle/shopfloor#8): an entry the 0.38.0 upgrade left with no arrow is named by its word and an empty element, so it is retired even while a later entry of the same word has an arrow, in place of a refusal naming both.
- **spec logic finds a line whose two responses clash, and a line that says one restriction twice** (i1635, consistency r67, r68, report #9): a line that obliges an act on every thing of a kind and forbids it on a thing of that kind its restriction does not rule out is an L1, `<id> contradicts itself`; one that obliges the act on every thing whose value is not V and forbids it on a thing whose value is V (or the other way round) is an L2, `<id> repeats a restriction`, pointing to holds exactly, which says it once.
- `work line --into <capability> --retire-model "operation <service>.<operation>"` retires one operation of a service: once the item is applied the operation line goes from the service, its operation tables from the adapter contracts and its terms from the vocabulary; an operation the service does not declare is refused, naming the model line (i1638).
- **`shop work batch advance` is retired, with the batch workflow `workflows/batch.js`** (i1630, quote-338): a batch is run by the graph runner alone. The batch brief now has its driver run `shop work batch run <batch> --graph-runner --json` once, in the background, and follow the outcome it ends with (`done`: the batch awaits its merge; `refused`: read each parked item's question). `shop work batch run` without `--graph-runner` takes only the run's first request, resuming a building batch or briefing a batch in review, and prints the batch's next step.
- `shop spec logic` and `shop features generate` now read a line whose "holds exactly" things have a relative clause and a whose clause of their own ("holds exactly the files that a session keeps whose version is `2.0.0`", report #9 case 3), where both refused it before as "no translation of a negated restriction (not) on an object"; the scenario `features generate` writes has a thing outside each restriction (consistency r69, scenarios r57, i1636).
- **`work batch next` is retired** (i1637): a batch is run by the graph runner alone, `shop work batch run <batch> --graph-runner`, so the poll a driver looped on is gone with its command; `shop work batch run` without the graph runner prints where the batch stands (`build task` with its tasks and brief, `review change` with the next review's folder, else `stop`) in place of the poll's step.
- **`shop work batch run <batch>` always runs the graph runner, and its `--graph-runner` option is retired** (i1639, quote-338): a batch is run by its own graph alone, so the command takes the batch to its end with no option; the run that took only a batch's first request is gone. A batch awaiting its merge is answered done at once, naming its pull request, and one abandoned is refused, `batch abandoned`, as before; the response names the run's driving run. The driving instruction, the batch brief and the building-a-batch skill run `shop work batch run <batch>`.

## 0.78.0: the domain model declares aggregates and use cases, and an aggregate's structural rules are read, tested and checked with no requirement written for them

- **The domain model declares aggregates and use cases** (i1598). In a module's model block, `aggregate <object>` with a
  `holds: <element>; <element>` line declares a thing changed and saved as one with its parts, and
  `use case <service>.<operation>: adds <element>` (or `removes <element>`) what carries out an operation. `shop spec
  check` fails an aggregate that holds an element no domain model holds (`v_aggregate_undeclared`), an element two
  aggregates hold (`v_aggregate_shared`), a use case of an operation no service declares (`v_use_case_no_operation`),
  two use cases of one operation (`v_use_case_twice`) and a use case that adds or removes an element no aggregate holds
  (`v_use_case_adds_unheld`, `v_use_case_removes_unheld`). [The domain model](docs/reference/domain-model.md) has the
  syntax.
- **An aggregate's structural rules are read as requirements** (i1599). `shop spec derive <aggregate>` prints each
  requirement the domain model's structure gives for a use case: a part refers only to what the aggregate holds, has what
  its relation requires, has its form, and is there to be removed and linked to by nothing. The model's syntax gains the
  cardinality `one or more` and an object's form (`object job statement kind of text in the job statement form`). `shop
  spec check` fails an aggregate named after no object (`v_aggregate_rootless`) and a requirement that restates a derived
  one (`v_restates_derived`). `docs/reference/domain-model.md` has the table of them.
- **An aggregate's structural rules are tested with no requirement written for them** (i1600). `shop features generate`
  writes a scenario for each requirement an aggregate's structure gives, into the feature of the capability that specifies
  the operation, tagged with its name (`@product/presence/product.drop-job`), and `shop spec annotate` lists it under its
  operation. `shop spec check` fails one that does not parse (`v_derived_unparsed`), and a refusal reason one states needs
  no line of its own. A part linked to its own kind (`job needs → job`) now gives requirements too.
- **A relation of the domain model that is worked out from others is marked `derived`** (i1604), in the brackets of its
  cardinality: `depends on → job (many, derived)`. A line may still say it; the structure of an aggregate gives no
  requirement for it, so `shop spec derive` prints none.
- **`shop spec check` passes the scenario of a derived requirement** (i1607). A scenario tagged with the name of a
  requirement an aggregate's structure gives, in the feature of the capability that specifies its operation, no longer
  fails `v_s1`, so a context that declares an aggregate passes the check; one tagged with a name no derived requirement
  has still fails it.

## 0.77.0: the shop's pages are searched, a requirement's page says why it is here and what tests it, and a skill reviews an interface in a browser

- `shop work open` on a requirement shows its scenario with a link for the test module that runs it, the item and the merged batch that brought it, the Python files that item's commits changed, and the requirement it replaced or the one in its place; a retired requirement's name opens that requirement in its last words, from its item or from git, and no longer its capability, unless the words are found nowhere; `--json` gives the scenarios as `scenarios` (i1557).
- Every page of `shop work open` has a search box, and `shop work open --search "<words>"` opens the same search from the terminal: each artifact whose name, title and text hold all the words you give, in any order, with its kind and its title (an artifact whose name you give comes first, then those whose name or title holds the words), or `no matches`; an address or a name of nothing the shop holds gives that name back as a search with a link for the front page; `--json` gives them as `search_box`, `results` and `no_matches`, also on a refusal (i1558).
- The page of a capability in `shop work open` says each job it serves once, as a heading over the requirements that serve it, those that serve none after them under "Serving no job"; a requirement's whole title is the link to its page, with its id small after it, and no group number and no heading of an empty section is shown; the link after "It replaced" on a requirement's page opens that requirement's own address also where its words are lost, so the page says it is retired (i1565).
- A search of the shop's pages (`shop work open --search`, and the search box of every page) finds a word in its other forms (`remove` finds `removes`, `removed` and `removing`), puts what the phrase names or titles first, then lists what it found under a heading for each kind with how many there are, the capabilities and requirements before the items and batches and all but the first 20 of a kind folded, and marks what is retired, after what is live; a name too long for a file is the name of nothing instead of dropping the connection (i1571).
- The page of an epic in `shop work open` says how many of its items are delivered of how many and links each item with its title and its status, those still to deliver first, then the delivered, folded when there are more than 30, and last the refused and the withdrawn, which are not counted; `--json` gives them as `items`, `items_counted` and `delivered` (i1575).
- Every page of `shop work open` links the front page: the shop's name at its top left, beside the search box, is the link; `--json` gives it as `home` (i1574).
- A page of `shop work open` no longer links a requirement number that a note of an item's renumbering gives as the old one (`product#r75` in `renumbered by work batch start: product#r75 -> product#r88`), nor lists the item under "Named by" of the requirement that has that number now, which is another; the number right of the arrow stays a link (i1577).
- The front page of `shop work open` says what changed recently: the last five merged batches, newest first, each with the date it was merged and a link for each item it delivered with its title. Each capability stands beside its purpose, and a shop with no product is told that no product is described yet.
- The front page of `shop work open` has one line of links under the product to the sections on the page: What it is for, What it does, In flight and What changed recently. Each capability takes less height, its purpose straight under its name and counts.
- The page of a requirement in `shop work open` says in one place, under "Why it is here", why it exists: the job statement of each job it serves, the item and the merged batch that brought it, each quote and each design-decision that item names in its notes or its lines, with its title, and each review of that batch; `--json` gives them as `jobs`, `cites` and among the `links` (i1576).
- The pages `shop work open` serves read well where they broke: the page of an epic names each of its items once, no id, however long, and no status in a table is split over two lines, the heading of the batches says `batches`, and wide code and wide tables scroll in a box of their own (i1579).
- A new skill, `shopfloor:reviewing-an-interface`, for building or judging a page or a screen: the session looks at each changed page in a real browser, run in docker, before the merge, and personas, agents of the new type `shopfloor:interface-persona` standing in for people, do the same tasks on the interface in rounds until no task is blocked or the rounds you agreed are used (i1554).
- The skill `reviewing-an-interface` gives the docker command that reaches the interface from inside a devcontainer, beside the one for the machine itself; its helper `look.py` prints each field a person can fill with the selector `type` takes, the status of the page shown after any action, and what it cut with how much there is in all, and no longer crashes on a `goto` to another `#place` of the open page (i1588).

## 0.76.0: the graph runner drives a batch by default, the shop's pages open in a browser, and Macs with Apple silicon are supported

- A compiled graph's reviewer node is granted the read-only lookups grep, sed -n and head beside Read, Glob and Grep, and no tool that writes, and its prompt names them to combine in one call and tells it to read files in slices; the batch workflow's reviewer still has no shell (graph-runner r29)
- **A run of a graph compiled with `spec compile --target langgraph` keeps a log of its node runs** (i1471, LangGraph adapter r26-r32, adapter decision 0014): `node-runs.jsonl` in the run folder, one JSON object a line for each node run as soon as its reply is read, with its operation, task, start, duration, outcome, reason, cost, tokens, permission denials and its agent's session; a run of a batch given no `--run-folder` uses the batch's driver folder in place of a temporary one.
- **A resumed batch corrects its open findings before it is submitted again** (i1483, batches r394, r395 retiring r329): once every task of an item still in the batch is done, `work batch route` of a resume requests the correction of every open `fix now` finding that no commit cites, as `work batch next` does, and the submit only when there is none.
- `shop work batch route` of a resumed batch asks to finish a running task whose branch already holds a commit citing its item, where it asked to build it again, so a graph that drives a batch pays for no second build when it is run again; a task whose branch holds none, or only an amendment `shop work batch amend` applied, is still built (batches r396, r397, r398)
- **A batch corrects its open findings before it is submitted after a finish or a park** (i1486, batches r399-r404 retiring r327, r328): once a task is finished or an item parked and every task of an item still in the batch is done, `work batch route` requests the correction of every open `fix now` finding that no commit cites, as `work batch next` does, and the submit only when there is none. A correction it requested is kept as under way, so it is not requested twice, until `work batch resume` forgets it; a correction's prompt now finds its worktree with `git worktree list`.
- **`shop work batch run <batch> --graph-runner` takes a batch to its end by batches.run's own graph** (i1470, i1492, batches r418-r423). The graph is compiled from the specification at the batch's base revision, kept in the batch's driver folder as `graph-<base revision>.py` and run on the batch, each run kept as `graph-run-<k>.json` beside its log of node runs; the reply names the `compiled graph`, the `graph run` and the batch's pull request when it has one, and is the graph's outcome, `done`, `refused` with its reason and names, or `broken`; a run that ends with no outcome is refused with "graph run with no operation outcome". Where LangGraph is not installed it is refused before anything is compiled, naming the version to install (`langgraph` 1.3.0). Without the option nothing changes: the batch workflow and `shop work batch advance` run as before.
- **An agent of a batch finds its task's worktree without resuming the batch** (i1491): the build, repair, settle and look at prompts of the batch workflow and of a compiled graph name `git worktree list` in place of `shop work batch resume`, which forgets the corrections under way; a correction's prompt also says how to make its worktree again, with `git worktree add` on the item's branch, when its folder is lost.
- A compiled graph's agent nodes read their agent, model and effort from `.shop/delivery.toml` when each node runs, so they can be changed for an experiment without compiling again. `[agents] <role>` takes a model, as before, or a table of any of `model`, `effort` and `agent`, and `[nodes."<service>.<operation>"]` such a table for one node, in place of its role's; each node run keeps the three it ran with, `shop work settings set` sets them and `shop work inspect` fails on one out of form. The batch workflow takes the model alone.
- One run at a time drives a batch: `shop work batch run`, by the batch workflow or with `--graph-runner`, holds the batch until it ends, and a second run is refused with `batch held by another run`, naming the run that holds it. A run that was killed is taken over by the next one; `shop work batch end <driving run>` ends one by hand (i1472).
- `shop measure batch` of a batch the graph runner ran counts each agent in the role its node run's operation gives it in the run log (a build, a repair and a look at a failure implementing, a correction fixing, a review reviewing), never as a digression, an agent that timed out or printed no final result included, as a graph now gives each agent its session id and its run log keeps it, and names the batch driver, `graph runner`, or `workflow` for a batch with no run log; `work batch merged` and `work batch abandon` keep the run log when they remove the batch's driver folder.
- The repair of two tasks' conflicting changes is told that a feature file is never part of its merge: it keeps its own branch's version of each, as the submit writes the features again, so it is not refused a second time for a kept change touching a feature. The batch workflow and the graph say it in the same words (i1504).
- **A setting chooses what drives a batch** (i1475): `[batch] driver` of `.shop/delivery.toml`, `graph-runner` or `batch-workflow`; i1548, below, says which one drives where none is set. `shop work batch start` prints a driving instruction, the whole request that starts that driver, and a `shop work batch run --graph-runner` that ends refused or broken answers with the one that carries the batch on by the batch workflow. `shop work inspect` fails on any other value, and `shop work batch start` refuses it before it lays the batch.
- **An agent of a batch run with the graph runner is held to the form of its reply by its own run** (i1495, LangGraph adapter r33, r34, adapter decision 0016): its outcome, reason and question come from a reply schema given to `claude -p` (`--json-schema`) in place of a JSON object it had to end its reply with, so a build that is done is never broken for leaving that object out. What the agent wrote is kept as `report` beside them in the node run and its reply file. The reviewer's reply is read as before.
- **work batch done names a retired name, not a retired command** (i1510, batches r437, r432): a task whose changelog entry names something the plugin has deleted is refused with the reason `changelog entry mentioning a retired name`, and the refusal's `names` give it as `retired name:<name>`; what is refused and how the driver repairs it are unchanged.
- **shop features vocab --check says when there is no step vocabulary to audit with** (i1502, scenarios r54, r55): in a repository whose tests hold no `vocab.py`, run from an installed plugin, the audit is refused, naming the context and `bounded context with no step vocabulary` and pointing to `shop features test`, where it crashed with a FileNotFoundError. The batch brief says there is nothing to audit there. With a step vocabulary, the audit is unchanged.
- **work batch done lints the task's change and audits its steps itself, and names every check that failed** (i1464, batches r438-r445): with the `layout` code rule it refuses a finding of ruff, vulture or import-linter the change adds to a Python file (`Python file adding a finding`), and, where the context keeps a step vocabulary, a step of the item's scenarios with no handler (`step with no handler`); every check runs before it refuses, and the refusal gives each that failed with its output, one error each under `--json`, which the driver repairs at once. The batch brief gives no lint command and no audit command any more, and the build and repair prompts ask for neither.
- **work ready names the If lines that take precedence over an item's lines, and refuses a line that could never apply** (i1522, items r135-r138): it warns of each line of the item with every If line over it, and of each other line with every If line of the item over it; where an If line's condition holds in every state of the line it takes precedence over, so that line could never apply, it refuses the item, naming both. An If line that holds in only some of those states is named, not refused.
- **A review reply that slips from its form is mended by the reviewer that gave it** (i1494, review-guarantees r19-r22, batches r451-r454): `shop work batch reviewed` refuses a reply once, naming every slip in it, among them a `- where:` place the batch's change does not hold; a batch the graph runner drives has the same reviewer mend its reply in its own session, told each slip, before any fresh review, and gives a fresh reviewer its brief and its findings file; the batch workflow has a fresh reviewer read the change, at most twice, where it stopped before.
- `shop work open <artifact name>` opens an item, batch, review, quote, epic, directive, handoff, design-decision, capability or requirement as a readable page in the browser, served on this machine alone, with a link for every artifact its text names (i1536).
- A page of `shop work open` links back, under "Named by", to every other artifact that names the one opened, by kind and with its title, and an item's page links each requirement it brought, so a requirement leads back through its item to the person's words; `--json` gives them as `links_back` (i1539).
- `shop work open <path of a Python file>` opens the file as a page that links, beside each block of its lines, the items the last commit of those lines cites, and an item's page links each Python file its commits changed; a path written in an artifact's text is a link too, and `--json` gives the lines a link stands beside as `marks` (i1538).
- **`shop spec logic` reads an always or never line as an invariant** (b542). Two lines that apply together only where
  an invariant is broken are no L1, unless one of them by itself speaks of the broken state; two invariants that cannot
  both hold are an L1. Such a line is no longer named unread, but one with a count, a comparison or "never ... every".
- **The grammar tools install on macOS on Apple silicon** (i1552), with no devcontainer: `shop tools install` unpacks GF's
  own macOS release without installing it system-wide, and a session that starts there is told to run it. An Intel Mac,
  Linux on arm64 and Windows still need an x86_64 Linux devcontainer. Contributed by Jonathan Stockdill (jstockdi), in
  pull request 3.
- **`shop work batch run <batch> --graph-runner` runs in every context** (i1546, batches r455-r457, graphs r81, r82). The plugin ships the batch's own graph, and a batch in a context whose specification declares no graph of `batches.run` is run on it, with nothing compiled: the reply names it as the `shipped graph`, kept in the batch's driver folder as `graph-shipped.py`. The run takes your context's folders, `.shop/delivery.toml`, `CLAUDE.md` and virtual environment as they are there, and always the plugin's own programs. A specification that declares the graph still has its own compiled and run. `shop spec shipped graph <service>.<operation>` writes a shipped graph again (`--write`) or says whether it is behind its graph declaration (`--check`).
- **`shop tools install` installs LangGraph, which the graph runner needs** (i1547, toolchain r42-r46). It comes at the version the plugin pins, with the packages it brings, into a folder of its own under `~/.local/share/shopsystem-bdd/` (or `$XDG_DATA_HOME`): nothing of it goes into your project's environment, and `shop work batch run <batch> --graph-runner` finds it there with no pip command of yours. Where LangGraph cannot be installed, the analysis and grammar tools still are, and the outcome is `failed`, naming it and its version. `shop tools probe` prints it under `graph library:` (`--json`: `"graph library": {"langgraph": "1.3.0"}`), and its outcome is `failed`, as documented, where it was `refused`, when any tool is missing. An interpreter that has LangGraph at another version no longer counts as having it.
- **A batch is driven by the graph runner where no setting chooses a driver** (i1548, batches r458, r459 retiring r426): with no `[batch] driver` in `.shop/delivery.toml`, `shop work batch start` prints the driving instruction of `graph-runner` while LangGraph is installed. While it is missing, the instruction is `batch-workflow`'s, as before, and a line after it names LangGraph and the version to install (`shop tools install`). A driver the settings name is followed as before; `batch.driver` set to `batch-workflow` keeps the batch workflow.
- **A submit refused for a breaking scenario of no item sends the repair to the task whose branch breaks it** (i1560, batches r460, r461; r371, r372, r376 retired): `shop work batch review` runs the failed tests, those alone, on each task's branch, and the graph runner repairs each task that breaks one on its own, with the scenario and its failure; one that breaks on no task's own branch goes to the last task, with the batch's branch, as a fault of the tasks together. `shop work batch next` no longer names a task for such a test because its change reaches it: it says `look at failure`. The graph no longer runs a look at the failure.
- The page of a capability, opened with `shop work open <capability>`, starts with its purpose and folds its details, links each of its requirements, marks each that is not built and says how many are built of how many, and says the job statement of each job it serves; `--json` gives them as `requirements`, `built`, `unbuilt_marks` and `jobs` (i1556).
- **The graph the plugin ships always runs the plugin's own programs** (i1561). A batch run with `--graph-runner` in a context whose specification declares no graph of `batches.run` no longer takes a program your CLI adapter contract names: a product with a program of its own called `work` is never run in the plugin's place. A graph your specification declares still runs the programs your contract names.
- On a Mac, `shop work batch done` no longer refuses a task for a lint finding its batch's base already held: the base's files are linted where the temporary folder is reached through a symbolic link, as macOS's is.
- `shop work open` with no name opens the shop's front page, at the pages' address `/`: the product's purpose, whom it is for and its jobs, each with the capabilities that serve it, every live capability with how many of its requirements are built and how many are not, and the started epics, the open batch and the ready items, each a link; `--json` gives them as `product`, `capabilities` and `links` (i1555).

## 0.75.1: a read-only sed -n grant that cannot write

- A program's implementer and fixer agents granted the read-only lookup sed -n run with a guard that denies a call of it that writes a file or runs a command (-i, --in-place, -f, a w, W or e command, an s command's w or e flag), so the grant reads only, as decision 0199 says (graph-runner r28)

## 0.75.0: shop --root before the tool, program agents with no session-start text and read-only lookups, and acceptance tests runnable from any folder

- `shop --root <folder> <command> ...` works as `shop <command> --root <folder> ...` does: the shop program takes the context folder before the command's name and passes it on (measure, migrate and `features test`, which take no `--root`, are run from the folder), where it refused the folder as an invalid command (i1450).
- **A compiled program's agent nodes run with no session-start text** (i1457, langgraph adapter r25). `claude -p` is now given `--settings={"disableAllHooks": true}`, so the plugin's hooks add no directives or item names table to an agent's first prompt (about 4k tokens, $0.15 a run); the live directives stay once in its prompt, and `--setting-sources ''`, the plugin's agents and only the node's grants are kept (adapter decision 0013).
- A compiled program's implementer, fixer and judge nodes may also run the read-only lookups grep, sed -n and head, and their prompt names each one granted as a lookup to combine with others in one call, so one request covers several lookups (i1458, graph-runner r26, r27).
- The batch brief's acceptance tests run `shop features test --root <the task's worktree>` and a chore's check, in the brief and in `shop work batch resume`'s output, is `cd <the task's worktree> && <check>`, so an agent runs each as given from any folder; `shop features test` takes `--root <folder>` first, the folder pytest runs in (i1456).

## 0.74.0: compiled program agents that run with the project instructions and their role's model

- **A compiled program's agent nodes run with the context's project instructions** (i1452, langgraph adapter r24). `claude -p` is now given each CLAUDE.md from the context folder up to its repository's root, outermost first, as `--append-system-prompt`, so a program's builder works by the same rules as the batch workflow's agents; `--setting-sources ''` and only the node's grants are kept (adapter decision 0012).
- **A compiled program's agent nodes run on their agent role's model** (i1453, graph-runner r24, r25). A graph adapter contract's agent binding may name its agent `role`; `spec compile --target langgraph` gives the node the model the delivery settings' `[agents]` table gives that role (opus where it holds none), `claude -p` runs with `--model` and each node run keeps the model. `spec/adapters/graph.toml` binds batches.run's agents as the batch workflow's: build the implementer, repair and correct the fixer, look at the judge, review the reviewer.

## 0.73.0: a short-form refusal that keeps the line's determiner, the size limit in the lint, and program builders that read in slices with a 5-minute cache

- `shop spec parse` refuses a noun value said in the short form naming full forms that keep the line's own determiner: "no K is `v`" is told "the T of no K is `v`" or "no K whose T is `v` exists", never "a K whose T is `v`" (b259).
- `shop tools check` fails on a changed Python file over the size limit, printing it with its line count, where `.shop/delivery.toml` holds the code rule `size`, as `work batch done` refuses it (i1441).
- A LangGraph program's builder is taught to read files in slices (Grep's context, then Read with offset and limit) and its `claude -p` runs write their prompt cache at the 5-minute rate (`FORCE_PROMPT_CACHING_5M=1`, unless set), so a program build costs about what a usual one does (i1444).
- `work record` (and `--design`) refuses a title whose file or folder name would be over the file name limit of 255 bytes, naming the record and the limit, where it broke with the OS's 'File name too long'.

## 0.72.0: a worktree's features audited before its finish, every repair linted against the batch's base, and a refusal's noun with its own article

- **spec parse names a compared attribute with the article its noun takes** (b295, parsing r55): the refusal of a comparison of an attribute with no value order, and of two senses with different value orders, says "the status of an item", where it said "the status of a item".
- **shop features vocab --check audits a worktree from anywhere** (i1437, scenarios r53, batches r388): `--root` is taken before the subcommand as after it (`shop features --root <worktree> vocab --check`), the features and handlers read being the worktree's own, and the batch brief gives each task its audit command, `shop features vocab --check --root <worktree>`, so a step with no handler is found before the task's finish.
- **A repair, a fix and a correction lint against the batch's base** (i1438): the prompts of a repair after a refused finish, a fix after a refused submit and the fix of a review finding, in the batch workflow and the LangGraph program alike, name the task's lint command, `shop tools check --root <your worktree> --base <the batch's base>`, as the build's does, so the agent checks its change against the batch's base and not against the task's lay commit.
- `shop spec parse` refuses a comparison with a code that is no value of an ordered attribute naming its kind with the article its word takes, "the priority of an item", never "of a item".

## 0.71.0: an option named twice refused, a submit that discards a look-at's uncommitted edit and keeps a late changelog change, and retired commands caught at a task's finish

- **spec parse refuses an option named twice in one trigger** (b246, parsing r54): a line whose trigger lists one code twice, as in "with the `--json` and `--json` options", is refused naming the option, where it was read as one run given the option twice.
- **A submit discards an uncommitted change left in the batch's workspace** (i1434, reviews r34): `shop work batch review` puts the batch's workspace back to its last commit before it rebuilds the specification, so an edit a look-at left uncommitted there is never submitted and the submit is no longer refused with git's own message; the look-at prompt says the next submit rebuilds over the workspace and discards such an edit.
- **work batch review keeps a task's change to its changelog entry made after a kept workspace gathered the entry** (i1435, batches r385): the change is written into the changelog in place of the text gathered, where the submit was refused as a conflicting kept change with no next request.
- **work batch done refuses a changelog entry naming a retired command** (i1436, batches r387, r386): a task whose entry in `changelog.d` names a command or name the plugin has deleted is refused at its finish, naming the command, the entry and the `changelog entry mentioning a retired command` reason, and the driver repairs it with the entry; before, only the whole-suite review caught it, once the entry was gathered into the changelog.

## 0.70.0: an added operation exposed or withheld before it is ready, each task's lint command in its brief, and a graph line removed with its group's last line

- **`shop work line --remove` of a group's last line takes the group's graph line out too, and `shop work line <item> --remove-graph <cap>#g<n>` takes a graph line out on its own** (i1430, drafting r141, r142, r143): `work ready` no longer refuses a graph line naming a group the item no longer holds; removing a graph line the item does not hold is refused, naming it.
- **work ready refuses an operation added with no table** (i1431, items r133): an item whose model lines add an operation the domain model does not hold, while the item neither gives it a table (`work line --expose`) nor withholds it (`work line --withhold`), is refused naming the operation, so no batch lays a default table naming a command that does not exist.
- **A batch brief gives each task its lint command** (i1432, batches r383, r384): where `.shop/delivery.toml` holds the layout code rule, each task's section of the brief `work batch start` writes holds `shop tools check --root <the task's worktree> --base <the batch's base>`, and the implementer's agent definition and its build prompt (batch.js, the langgraph program) run it as written, so the check covers the task's own change and not the base checkout.

## 0.69.0: readiness catches a group missing its graph, a finding's item read with its title, and tools check covering uncommitted files

- **An item joining a group to an operation with no graph declaration no longer meets the readiness bar** (i1263, batches r377, drafting r140): `shop work ready` and `shop work batch start` name `v_graph_undeclared` with the group and the operation for each pair `shop work line --graph` wrote, a live group's as well as the item's own, so `batch start` reopens such an item instead of applying it; `work line --graph`'s refusal of a group neither the capability nor the item holds is now declared by drafting's `join graph`.
- **`shop work ready` refuses an item whose group acts in an operation's graph and joins no graph** (i1426, items r131, r132): a group with no `graph:` pair whose line replies to an operation a member line of a graph declaration requests, or completes, returns, refuses or fails the request of an operation that has a graph declaration, is named with the graph declaration (`graph <service>.<operation>`) and `shop work line --graph`, so the item is caught at shaping rather than parked mid-batch.
- `shop work batch done` no longer refuses a task whose branch merged another task's branch for the feature changes that branch brings in: only the task's own commits, and a merge's own resolution, are checked for touching a feature (i1427).
- **`shop tools check --base` checks the Python files no commit holds yet** (i1429, code-analysis r27): against a revision it reads the working tree, so a new file not yet committed is linted by ruff, vulture and the layout rule, and a check that would fail on the committed branch fails before the commit.
- **`shop work batch reviewed` reads a finding's item line with its title after the id, and a reply outside the findings form is reviewed again once** (i1428, review-guarantees r18, batches r380-r382): `- item: i1426 "<title>"` cites the item i1426, an item line that is neither an id nor an id with its quoted title is refused as a reply outside the findings form, `work batch reviewed` keeps a batch's refused concludes in a row with their reason, and `work batch route --from reviews.conclude --outcome refused` sends the reviewer back once for such a reply before the run ends refused.

## 0.68.0: failed tests run alone by their collected id, the batch's workspace kept for a look at a failure, and undeclared outcomes drawn as exits

- **`spec compile --target graph --operation` draws an outcome its operation does not have as an exit node and names it, instead of crashing** (i1276, graphs r77, r78). A member line that reaches an outcome the entry operation does not declare (a `return` of an operation that declares only `done`) now gets an `exit: <outcome>` node of its own in the graph, its JSON and its Mermaid flowchart, is listed under the new gap `undeclared`, and is named in a notice as `<operation>: <outcome>`; the Mermaid render no longer fails on it.
- `shop work batch done` refuses a task whose kept change writes a `graph:` line in a capability file by hand, naming the kept change and the `kept change joining a requirement group` reason: a group is joined to an operation on its item with `shop work line --graph`, so the next lay of the item keeps the pair (i1362).
- **`shop work batch review` runs a failed test alone by the id pytest collects it by** (i1421, reviews r31-r33): in a parallel run by xdist group, which prints a failed test as `<id>@<group>`, the run alone is given `<id>`, so a test broken only by the load of the whole suite is known as succeeded alone and the review goes on; one that fails alone too is refused with its failure alone. A run alone that runs none of the failed tests now names each with its failure in the whole run, as `not run alone:`, instead of a refusal naming no failure. `work batch done` keeps and reruns the collected ids likewise.
- `shop tools check` and `shop tools size` take `--root <context folder>`, before the command or after it, and run from that folder, so they run as written from any folder (i1424).
- **A submit refused for a breaking scenario of no item keeps the batch's workspace as it tested it** (i1423, batches r376, r374 retired): the first such refusal in a row of `shop work batch review` leaves the batch's worktree on its branch with every task's branch merged, so the implementer looking at the failure there finds the merged change and adds or removes no worktree; any other refusal still puts the batch back as it was.

## 0.67.0: a task's next node run without the step's wait, model-only tasks finished without a build, and a failing scenario of no item looked at

- **`shop work batch advance` finishes a task whose item holds no requirement and no chore itself** (i1281, batches r368). An item of only model lines or terms, which the batch's opening already wrote, leaves its implementer nothing to commit: the advance now takes `finish task` (`work batch done`) for its task in place of returning `build task`, so such a batch no longer stalls on it.
- A LangGraph run's implementer is told what its grants allow (one python3 or git command a call, no cd, files through Read, Grep, Glob, Edit and Write) and runs with the context's virtual environment first on its PATH, so no turn goes to a denied command (i1419).
- `shop work batch review` refused for a scenario that breaks alone too now names that scenario's failure (the last lines of its test run alone) and each scenario that succeeded alone, so the refusal says why (i1418).
- **A task's next node run in batches.run's compiled program starts as soon as its own returns** (i1416, langgraph adapter r23). A node run sent a task's next request now runs that task's chain (build, finish, repair) in the same LangGraph node run, so one task's finish no longer waits at LangGraph's step for another task's build; the chains join at the run's own requests, the submit, which runs once (adapter decision 0011).
- `work batch route` of a resumed batch finishes a running task whose item holds no requirement and no chore (only model lines or terms) instead of asking an implementer to build it, as `work batch advance` does, so a LangGraph run spends no build on a model-only item (i1420).
- **A submit refused for a breaking scenario of no item has an implementer look at the failure** (i1417, batches r371-r374, r345 retired). `work batch route` of such a refused submit now returns a request of the new operation `implementers.look at` (its graph node in `spec/adapters/graph.toml`, its prompt the batch workflow's judge of `look at failure`), holding the scenarios, their failures, the batch's workspace and the batch brief; once the implementer is done the batch is submitted again, and the run ends refused, naming each scenario, only at the second such refusal in a row or when the look fails, as `work batch advance`'s `look at failure` does.

## 0.66.0: the graph adapter contract checked in, and compile gaps named in one form

- `work batch route` reads an agent's own reason from its `{outcome, reason}` reply, and an implementer's failed build, repair or correction ends batches.run refused with that reason, naming the task or the review finding (i1404).
- `work batch route` repairs a task that holds a kept change citing no item only through its merge of another task's branch with that branch, and its prompt asks the task to merge that branch again as it now stands rather than cite its own item, so its item is no longer parked for files outside its chore (i1403).
- **`spec compile --target langgraph` names the gaps a graph compile names** (i1405): the langgraph target still returns its wiring, and gives as notices each outcome and each refusal reason of an operation its member lines request that no member line handles, as the graph target does.
- **`spec compile` names each gap in the gap form and never the entry operation's own outcomes** (i1406, graphs r75, r76 retiring r38, r22): a graph compiled with `--operation` no longer lists the entry operation's outcomes, its exits, as unhandled nor names its missing exits in a notice (they stay in the graph), and the graph and langgraph targets name each unanswered outcome or unreplied reason as one `<operation>: <outcome>: <reason>` name, as `reviews.conclude: refused: reply outside the findings form`, never as flattened parts.
- **A refused finish's repair carries what batch.js's repair gives** (i1407, batches r361-r367 retiring r320-r324, r352, r353): `work batch done` refused for a breaking scenario names each scenario's failure, the last lines its run printed of it; `work batch route` repairs a task with its refused finishes in a row, the batch brief, and the scenario and its failure, never a failed test's file as a file; and batches.run's repair prompt says the count from the second refusal and names failed tests only as tests.
- **The graph adapter contract `spec/adapters/graph.toml` is checked in and kept to the model by `shop spec check`** (i1413). It binds each node of batches.run to its `work batch` command or its plugin agent with the grants of its headless `claude -p` (`permission_mode`, `allowed_tools`; the model is the agent definition's), so `shop spec compile --target langgraph --operation batches.run` runs from the repository as it is. `shop spec check` fails an operation a graph's member requirement requests with no graph of its own and no node binding (`v_graph_unbound`), a node binding of an operation the domain model does not hold (`v_graph_binding_no_operation`) and one of an operation no graph's member requirement requests (`v_graph_binding_unrequested`).

## 0.65.0: batches.run compiled as wiring only, routed by work batch route, with refusals repaired by their own reasons

- **The batch's read form in a context folder below the repository's top** (i1376, batches r313, r314): `work batch status --json` gives each kept change's touched files relative to the context folder, so a kept change that conflicts with another reads `conflicts with` it, and each task's workspace as the context folder in its worktree, where the task builds.
- **A review finding a later review confirms reads fixed** (i1379, batches r316, r317): once a concluded review says an earlier finding is `fixed`, `work batch status --json` and `work batch advance` give its status as `fixed`, no longer `corrected`, so a reviewer is not misled into answering it again.
- **`work batch route`: a node run of batches.run routed by the batches service** (i1380, batches r318, r319, decision 0193): `work batch route <batch> --from <operation> --outcome <outcome> [--reply <file>] [--task t<k>]` returns the next requests the entry, resume, build, repair, finish, park and abandon transition lines take on the node's outcome, each naming every thing its operation takes and its line, or the run's end at an exit; an outcome no transition takes is refused, naming the node and the outcome. `--lines` lists every routing decision with its requirement id. `work batch next` and `route` read a batch through the same queries.
- **A refused finish repaired only for its change** (i1366, batches r320-r324 retiring r289): `work batch route --from batches.finish --outcome refused` requests a repair only for a breaking chore, a file outside the chore, a kept change touching a feature, a Python file adding a layout path or one over the size limit, so a refusal for bad usage or a broken command no longer loops repair and finish.
- **batches.run carries on a batch in review** (i1368, batches r325, r326 retiring r274): `work batch route --from batches.run` routes a building batch's run to its resume and a run of a batch in review to its brief, so a run stopped after its submit is carried on.
- **batches.run submits its batch once every task of an item still in it is done** (i1370, batches r327, r328, r329 retiring r265, r294): `work batch route` returns the submit after a finish, a resume and now a park, reading only the tasks of items still `in-batch`, so a park with every other task done submits the batch.
- **An implementer's open question parks its item with that question** (i1373, batches r330, r331, r332): `work batch route` of a build, repair or correction an implementer refused with an open question returns the park of the item with the implementer's own question, and a correction's run (`--from implementers.correct --finding f<m>`) parks the item the review finding cites.
- **`spec compile` reports a graph's lines with no routing decision** (i1382, graphs r66-r69, decision 0193): compiled with `--operation`, the graph target names each member line that no routing decision of its service takes and each routing decision taking no member line, as listed by the service's route command (`work batch route --lines` for batches.run), and the langgraph target refuses to write such a graph, naming them.
- **`work batch route` takes batches.run's submit, review and correction lines and names its exits** (i1381, batches r267, r269, r284, r285, r287, r311, r312, r333, r334): a submit briefed, a brief reviewed, a review concluded with its batch, a correction submitted; a refused submit repairs the tasks `work batch next`'s `fix task` names, each with its files, branch and kept change; a concluded review corrects its open `fix now` findings or ends the run done; `--lines` names each exit line's exit node, and `spec compile --operation batches.run` reports no line without a routing decision.
- **`work batch done` takes a done task again** (i1371, batches r335, r336): a task `done` whose branch was repaired after a refused submit is checked and tested again rather than refused for being done; it stays `done` when its tests pass, and is refused naming the broken scenario when they do not, so the batch is submitted rather than parked and abandoned.
- **`work batch route` names the node run's own refusal reason** (i1369, batches r337, r338): an outcome no transition takes is refused naming the graph node, the outcome and each reason the node's reply gave (`replied reason:<reason>`), and an abandoned batch's run ends refused naming `batch abandoned`, its exit decision citing r337.
- **A refused submit's repairs are bounded, and only the task that made an uncited commit amends it** (i1361, batches r339-r343): `work batch review` keeps a batch's refused submits in a row with their reason and forgets them once the submit is done; `work batch route` repairs a conflict's tasks and the task whose own kept change cites no item (on its branch's first-parent line, not every task whose branch merged it) while the submit is refused at most twice in a row for one reason, and parks the item they name at the third, its question naming the reason; `work batch next`'s `fix task` names the same one task.
- **A reviewer's reason after an earlier finding's status is kept** (i1387, review-guarantees r16, r17): `work batch reviewed` takes an earlier finding's line that gives a status reason after its status (`- f1: fixed. Commit ... adds ...`), keeps the reason in the review and sets the finding `fixed`; a line whose status is neither `fixed` nor `not fixed: <why>` is refused, naming the line and the `reply outside the findings form` reason.
- **A submit refused by failing tests has its own reason, and batches.run repairs the task whose tests fail** (i1367, reviews r29, batches r344, r345): `work batch review` refuses a batch whose whole run fails with tests that do not succeed alone with the `breaking scenario` reason, naming each failed test; `work batch route` repairs every task of the item whose scenario broke, or refuses the run naming the failed tests when no item's scenario broke, as `work batch next` says `fix task` and `look at failure`.
- **`spec compile --target langgraph` writes batches.run as wiring only** (i1383, graph-runner r18-r22, graphs r70, decision 0193): the program is a node per operation, each node run routed by `work batch route` with its outcome and its reply; a next request naming a thing is a Send carrying the reply it follows, one naming only the run's things a plain edge run once, and an exit node sets the run's outcome. The route's refusal refuses the run, a script's `bad usage` fails it as broken, a run lacking a thing its entry operation takes is refused, and one ending with no exit is refused naming its last node runs. The compiled source no longer embeds a condition evaluator, read bindings, fan-outs or inherited referents; the program is run as `python3 <program> --inputs '{"batch": "batch-<n>"}' [--run-folder <folder>]`.
- **The LangGraph adapter reads nothing for a condition** (i1384, decision 0193): `graph.toml` holds the `[nodes]` bindings alone, its `[reads]` table no longer checked or refused, and `spec compile --target langgraph` documents its content as `{"entry", "nodes", "route", "takes", "source"}`; the adapter spec retires its read binding lines (r9-r13), adapter decisions 0001, 0004 and 0006 are superseded by 0008-0010 and 0007 retired, and the adapter's code is named `langgraph_target`, `langgraph_source`, `langgraph_runtime` and `langgraph_nodes`.
- **A compiled program parks an item on its implementer's question** (i1391): an agent node's reply reaches `work batch route` as the JSON it ends with, its outcome, reason and question kept, so a refused build with an open question parks its item and a batch whose items are all parked is abandoned.
- **`work batch done` no longer refuses another task's merged commit** (i1377): after a conflict repair merges one task's branch into another, `done` refuses only the task's own commits (its branch's first-parent line) that cite no item, while a commit citing a parked item is still refused, merged or not.
- **work batch done names the `kept change citing no item` reason, and batches.run repairs it** (i1394): a finish refused for a commit of the task's own that cites no item names the commit and its reason, and `work batch route` repairs the task with that kept change and its branch, at most twice in a row, so the run no longer ends with no exit.
- **`work batch route` keeps a refused node's own reason when no transition routes it onward** (i1396): a node run that replied a refusal reason and that its routing decisions send to no next request and no exit is refused with the `graph node refused with no next request` reason, naming the node, its outcome and its replied reason, so batches.run ends refused with them rather than with `run ending with no exit`.
- **batches.run repairs a kept change citing no item merged in from a side branch** (i1397): a submit refused for a kept change that cites no item of the batch and that no task has of its own, but that tasks' branches hold through a merge, makes `work batch route` repair each such task with the kept change and its branch, and park their items at the third refused submit in a row, so the run no longer ends with no exit.
- **work batch review keeps the paths the apply writes without running git once per path** (i1400): which paths a task owns is read once per call, so a submit spends seconds outside its tests, not a minute.
- **spec compile names what a graph's member lines leave unanswered** (i1393): compiled with `--operation`, the graph target names, as the notices `operation outcome no member requirement handles` and `replied reason no member requirement has`, each outcome and each refusal reason of an operation a member line requests that no member line handles, so a refusal no line routes is found at compile, not at run.
- **A task whose tests fail is refused with its own reason, and batches.run repairs it** (i1395): `work batch done` refused because a test of the task failed says the `breaking scenario` reason and names each failed scenario, and a run of batches.run repairs the task with the failed scenarios' test files and its branch, at most twice in a row, as it repairs a task refused for its change, instead of ending the run.
- **A run of a batch awaiting merge ends done at once** (i1399): `work batch route <batch> --from batches.run` of a batch `awaiting-merge` with its pull request ends the run done, naming the pull request as `proposed change:<url>` (batches r354), so a re-entered run no longer ends `run ending with no exit`.

## 0.64.0: changelog entries that never conflict, two whose clauses in a line, and graph runs that read the shop's own status

- **`work batch advance` fans its repairs and corrections out** (i1342, batches r310-r312): a refused submit's `fix
  task` lists every task whose branch holds a kept change citing no item, each with its `kept change`, or every task of
  the later item of a conflict, with the file and the branch to merge; `fix finding` lists every open `fix now` finding
  no commit cites yet as `findings to fix`. The batch workflow runs one implementer for each, a finding's item's in turn.
- **The batch brief's acceptance tests hold no variable** (i1341, batches r297): each task's test command is
  `shop features test`, run by the base checkout's interpreter, which runs pytest with `-p work_items` and the plugin's
  scripts on its path, so an agent granted only its interpreter runs the command as the brief gives it.
- **A run of a graph compiled with `--target langgraph` evaluates a condition whose state verb's frame has a
  preposition** (i1336): batches r273's `the kept change conflicts with a kept change` is read by the roles its
  frame names, its transition taken while it holds, rather than ending the run with `KeyError: 'object'`.
- **A task's changelog line is a file of its own, and the batch writes them all** (b1185, batches r295, r296): a
  task writes its line as `plugin/changelog.d/batch-<n>-t<k>.md`, never `plugin/CHANGELOG.md`; `work batch review`
  writes every entry of the batch's tasks under `## Unreleased` and removes them, so task branches no longer conflict
  on the changelog, and `work batch done` lets a chore's commit touch its own task's entry.
- **batches.run carries a resumed batch on from where it stands** (i1339, batches r293, r294 retiring r263): its
  running tasks are built only while one is running, and a resumed building batch whose every task is done is
  submitted, so a rerun of a half-run batch is no longer refused at its fan-out.
- **`spec compile --target langgraph` refuses a condition's referent whose kind no read binding returns**
  (i1337, LangGraph adapter decision 0007): a While clause ranging over a kind graph.toml holds no `[reads.<kind>]`
  of is refused, naming the kind, before anything is written, rather than compiling a condition that never holds.
- **`work batch done` keeps the count of a task's refused finishes** (i1340, batches r291, r292): each refusal of
  the finish is kept with its reason and a finish done forgets them, so any driver, not only `work batch advance`, reads
  how often a task's finish was refused in a row and parks its item at the third.
- **A langgraph run refuses a node's outcome whose transition's condition does not hold** (i1338, graph-runner
  r13): where a transition takes the node's outcome but its While condition does not hold of the thing the run's
  request names, the run is refused naming the node and the outcome, with each node run's outcome and cost, rather
  than ending with no outcome.
- **`work chore` replaces the chore of a ready item too** (i1328, drafting r139): a ready item that holds a chore
  takes another in its place, so widening a ready chore waits neither for its batch to open nor for `work reopen`;
  a ready item that holds requirement lines is still refused.
- **A langgraph run checks and evaluates a comparison of two things' values** (i1275): a While condition
  saying the T of one thing is after, before or the same as the T of another is refused when no read binding
  supplies either thing's attribute, and evaluated over the read objects' values in the attribute's order, where
  the run raised `cannot evaluate cmp2` before.
- **A langgraph graph's read binding is given only the things its operation takes, and a refused read fails the
  run** (i1334, the LangGraph adapter's r11-r13): a read binding's command is given the id of each thing the run's
  request names of a kind its operation's parameters name, as `cli.toml` spells them, where it was given every one
  (`work batch status --json batch-313 t1`, bad usage); a read whose command is refused, fails or breaks ends the
  run broken, naming the read binding and the error, where it read no objects and every condition read false.
- **A graph run's `batches.finish` and `batches.park` nodes spell the commands the CLI accepts** (i1335, batches r298,
  r299, graph-runner r11): cli.toml binds `work batch done` with its batch and task and `work batch park` with its
  batch, item and `--question`, and a node reached from a refused node run takes the refusal's reason as its
  question, so a park after a third refused finish names the reason instead of failing as bad usage.
- **`spec compile --operation batches.run` no longer refuses batches r289 and r290** (i1332, graphs r64 retiring r63,
  graph-runner r14, r15): a member line's shared referent of a kind the graph's operation does not take is inherited
  by its transition from the node it leaves, and a run binds it to the read object that node's run took, so the
  transition is taken only while that thing satisfies its precondition; a test compiles batches.run with the graph
  and langgraph targets.
- **work batch done refuses a task that leaves a Python file over the size limit** (i1343, batches r300): where the
  context's settings hold the code rule `size`, a task whose change touches a Python file over 300 lines is refused,
  naming the file and its line count, with the reason `Python file exceeding the size limit`.
- **`work batch status --json` gives a batch's things in the read object form** (i1333, batches r301-r309): the
  batch, its tasks, items, workspaces, kept changes, proposed change, review findings, refused finishes and their
  reasons, each an object of its id, its attributes and each relation word a line reads it by (`of`, `in`, `holds`,
  `on`, `touches`, `cites`, `conflicts with`) with the ids it relates, so graph.toml's read bindings name the shop's
  own command.
- **A requirement names its things by two whose clauses joined by and** (i1344, parsing r52, r53, consistency r60,
  graphs r65, graph-runner r16, r17): "every review finding whose triage is `fix now` and whose status is `open`"
  parses (the construct `rc-whose-and`), its logical form keeps both clauses as the fan-out's restrictions, `spec
  logic` translates it, `spec compile --target graph` gives each transition its `fan-outs`, each with its
  `restrictions`, and a run requests the node only for a thing that meets both.

## 0.63.0: batches that stop instead of looping, the graph runner port and the first adapter specs

- **A task's finish refused a third time in a row for one reason parks its item** (i1330, batches r289, r290):
  `work batch advance` keeps a task's refused `work batch done` runs in a row with their reason (a done, or a refusal
  for another reason, starts the count again) and returns the first two for repair, with `refused finishes`; at the
  third it parks the item with the reason as its question, and `workflows/batch.js` passes each park on in its result.
- **The batch workflow reads a question an implementer asks in its own words** (i1305): `workflows/batch.js` takes
  a reply whose report has a `QUESTION:` line, or ends in a question naming no commit, as the task's open question and
  passes it to `work batch advance --question`, so the item is parked instead of its build being dispatched again.
- **A langgraph graph's read bindings read the run's thing at their reply path** (i1320): `graph.toml`'s
  `[reads.<object>]` gains an optional `reply_path` (`batch.tasks`); each read binding's command is given the id of
  the thing the run's request names, its read objects are those at its reply path in the reply, and a read object
  without a model attribute the binding supplies ends the run `broken`, naming the read binding, the object and the
  attribute. The LangGraph adapter spec writes these as its r8-r10 and adapter decision 0006, and keeps the Claude
  CLI's contract scenarios beside its contract.
- **The graphs capability no longer names LangGraph** (i1318): its langgraph-target lines are retired into the LangGraph
  adapter spec, and `spec compile --target graph --operation <op>` now refuses a graph whose operation does not take
  a member line's shared referent, naming the requirement and the referent, as the langgraph target did.
- **The LangGraph adapter has an adapter spec** (i1317): `adapters/langgraph/` realises the graph runner port's lines
  through three providers, each contract written from the adapter's side: LangGraph 1.3.0 (described), the Claude CLI
  2.1.340 (to be run against it) and the shop's own commands (their `--json` envelope); its realisation lines, its
  `uses:` and four adapter decisions in `adr/` (the state graph, a service node's command, an agent node's `claude -p`,
  an agent's prompt).
- **A graph run refused at a fan-out names the node runs already done** (i1295): a program `spec compile --target
  langgraph` writes, refused because a fan-out's trigger referent is not named or the fan-out holds no read object,
  now prints the node runs that already ran with the outcome and cost of each, their trace and cost, as a refusal of
  an outcome no transition takes does; graphs' run lines are now the graph runner's, capability graph-runner.
- **A review finding has a status, open or corrected** (i1316): `work batch next --json` and `work batch advance
  --json` return every finding of the batch's reviews under `review findings`, each with its status, `corrected` once
  a commit citing it follows the last review or a later review says it is fixed.
- **The notes example stores its notes through a driven port** (b865): `docs/examples/notes-cli/` has a port module,
  note storage (store a note, fetch the notes), its port lines with their `Relied on by:`, the core lines that request
  it and handle each of its outcomes in place of two retired ones, and `notes.py` split into the core and `store.py`;
  the tutorial walks it as its steps 10 to 12, and the README's outputs follow.
- **The notes example's file store has an adapter spec** (i1302): `docs/examples/notes-cli/adapters/file-store/`
  realises the note storage port's lines through the file system, a third-party provider of the product's domain map
  whose contract, written from the file store's side (writing a file whole, reading a file), cites POSIX.1-2017; its
  realisation lines, its decision in `adr/` and its `uses:`. `store.py` now replaces `notes.json` whole through a
  rename. The tutorial writes it by hand as its step 13, and the traces on the docs pages reach the file system's lines.

## 0.62.0: an overlap of two lines on one trigger found, and execution graphs compiled into runnable programs

- **`shop spec logic` finds a change beside a refusal on one trigger, and names where an If line takes precedence**
  (i1298, dstengle/shopfloor#4): two lines on one trigger, neither an If line over the other, one refusing or failing
  the request and the other keeping or setting a thing in a state both hold, are an L1 naming both and the state; and
  each line an If line takes precedence over is printed as `precedence <id>: the If line(s) ... take(s) precedence
  over it on its trigger` (and under `precedence` in `--json`), no finding, so an overlap is never silent.
- **A program refused at a node keeps what its earlier nodes ran and spent** (i1290): a program run whose node
  ends with an outcome no transition leaving it takes prints its refusal with the node runs that already ran
  (`runs`, each with its outcome and cost), their `trace` and their total `cost`, as a finished run's final state
  holds them, not the node and the outcome alone.
- **A program run whose fan-out has nothing to range over is refused, not finished** (i1291): a program `shop spec
  compile --target langgraph` writes refuses its run, naming the node the fan-out reaches, when the fan-out relates its
  objects to a trigger referent the run's `--inputs` does not name (`trigger referent the request does not name`,
  naming the referent's kind) or when it holds no read object (`fan-out with no read object`, naming `every <kind>`).
- **A program gives each agent node a prompt of its own operation** (i1287): `shop spec compile --target langgraph`
  gives each node that invokes a plugin agent an agent prompt (`prompt`) with the referents its operation takes and the
  node reply each transition reaching it carries (`reply`, the node it leaves and the outcome it is taken on); the
  program keeps each node's reply and writes the agent's prompt from the objects those referents are bound to and what
  those nodes gave back, not one generic prompt over the run's inputs.
- **A batch's graph writes the review brief before its review, and a program keeps the reviewer's reply at the brief's findings file** (i1288):
  `batches.run` now goes from the submit to `shop work batch brief` (the operation `batches.brief`) and from the brief to the
  review; a program `shop spec compile --target langgraph` writes keeps the reply of an agent run after the brief byte for
  byte at the `Findings file:` the brief names, where `shop work batch reviewed` reads it, as a headless `claude -p` leaves
  no dispatch's transcript.
- **A program runs a node once for each task a fan-out names, its arguments from that task** (i1286): `shop spec compile
  --target langgraph` keeps on each transition the fan-out of its line (a request of an operation of `every` thing) and
  its forwarded referents (a thing both its trigger and its response's request name), and each node's parameters from
  the CLI adapter contract; the program runs the node a fan-out reaches once for each read object it holds, and the node
  a forwarding transition reaches with the read object the node run it leaves took, each node run's arguments taken from
  that object, never fixed per operation, and keeps every node run in its final state's `runs`.
- **A program's plugin agent runs with the permissions its node binding grants** (i1283): a node binding of the graph
  adapter contract `graph.toml` with an `agent` may name its `permission_mode` and its `allowed_tools`; `shop spec
  compile --target langgraph` keeps them as the graph node's `grants`, and the program runs the agent's `claude -p`
  with `--permission-mode` and `--allowedTools`, so an agent such as batch-implementer can run python3 in its worktree
  (graphs r48, r49).
- **A program refuses a run whose node ends with an outcome no transition takes** (i1289): a program `shop spec
  compile --target langgraph` wrote, whose node gives back an outcome no transition leaving the node takes, prints
  `{"outcome": "refused"}` naming the node and the outcome, where it ended silently with no outcome of its operation
  (graphs r50).
- **`spec compile` refuses an option its target does not read** (i1261): `shop spec compile --target gherkin` with
  `--operation` or `--Mermaid-format` is refused, naming the option and the target, where the option was silently
  ignored (graphs r46, r47).
- **A program refuses a run whose request does not name a While condition's shared referent** (i1277): `shop spec
  compile --target langgraph --operation <op>` refuses a member line whose shared referent the operation takes no
  parameter of, naming the requirement and the referent's kind, and the program refuses a run whose `--inputs` name no
  object of that kind, naming the requirement and the kind, where it bound it to nothing so a negated While condition
  held vacuously (graphs r43, r44).
- **Every refusal of `shop work batch review` and `shop work batch done` names its declared reason** (i1270): `task not
  done`, `kept change citing no item`, `conflicting kept change` and `batch with no base merge` of a review, `chore
  breaking`, `file outside the chore`, `kept change touching a feature` and `Python file adding a layout path` of a
  done, beside what each named, so a program's edge routes on it (reviews r24-r27, batches r277-r280).
- **`shop work batch run` answers with the run's outcome** (i1266): done once the batch stops `awaiting-merge`, its
  review concluded with no finding to fix now, and refused, `batch abandoned`, once the batch is abandoned; returned with
  the batch step while it builds or is in review (batches r275, r276).
- **A program's edge evaluates its While condition of the object its run's request names** (i1273): `shop spec
  compile --target langgraph` gives each transition the referents its While clause and its trigger both name
  (`binds`), and the program binds each to the object of its kind that `--inputs '{"<kind>": "<id>"}'` names, never
  to any object of that kind a read binding returns (graphs r39).
- **`shop spec compile --target langgraph` refuses a read binding that supplies no model attribute** (i1278): a
  `[reads.<object>]` table of `graph.toml` with no `supplies`, or an empty list of them, is refused naming its line
  (`spec/adapters/graph.toml:<n>`), as the release that refused a malformed contract said (graphs r45).
- **`shop spec compile --target langgraph` refuses a malformed graph adapter contract** (i1274): a `graph.toml` that is
  not UTF-8 or not TOML, a node binding with no `command` nor `agent`, or a read binding without its `operation`, its
  `command` or a list of `supplies` is refused naming its line (`spec/adapters/graph.toml:<n>`) instead of crashing
  (graphs r40).
- **`shop spec compile --operation <service>.<operation>` draws the graph's exits** (i1268): an exit node of each
  outcome of the entry operation, a member line that completes or refuses its request a transition ending there, and
  an outcome no member line reaches a missing exit, dashed in the Mermaid flowchart and named in a notice (graphs
  r36-r38). A request a response only names (`complete the request to add the note`) is no longer drawn as a request.
- **`shop features generate` writes the steps of a response that completes or refuses another request** (i1272):
  "the batches service shall refuse the request to run the batch" brings the request in by a Given with its requester
  as subject ("the driver runs the batch b1") and says it in the Then, where it stopped with `no frame of run`.
- **`shop spec compile --target langgraph --operation <service>.<operation>` writes a runnable program of a declared
  graph** (i1244), a LangGraph state graph, as an experiment beside the batch workflow. The graph adapter contract
  `spec/adapters/graph.toml` binds each node to a script command or a plugin agent (run as `claude -p`) and each object
  a While clause reads to the operation that returns it; each edge is taken on its outcome and refusal reason while the
  clause's logical form holds. An unbound node and an unread model attribute are refused, naming them (graphs r27-r35).
- **A batch's own graph is declared: `batches.run`, entered by `shop work batch run <batch>`** (i1264). The run's
  first request resumes the batch and takes every step that needs no subagent, printing the first that does, as
  `shop work batch advance` does; the batch workflow begins with it. Its graph joins batches' transition lines
  (r259-r274).
- **`shop work line <b> --graph <cap>#g<n> <service>.<operation>` joins a group to an operation's graph** (i1260). The
  item keeps the pair on its block's `graph:` line and the batch writes the group's `graph: <service>.<operation>`
  line. `shop spec check` fails a group whose `graph:` line names an operation with no graph declaration
  (`v_graph_undeclared`), two graph declarations of one operation (`v_graph_twice`) and a graph declaration of an
  operation no service declares (`v_graph_no_operation`).
- **A graph is declared behind a port and compiled by its entry operation** (i1256). `graph <service>.<operation>` in
  a module's model block declares a graph whose entry is that operation and whose exits are its outcomes; a group's
  `graph: <service>.<operation>` line makes its requirements the graph's. `shop spec compile --operation
  <service>.<operation>` compiles that graph from its member lines alone, its entry node first; an operation a member
  requests is one node, another graph behind it or not; an operation with no graph declaration is refused, naming
  the declared graphs.
- **`shop spec compile --target` names the compile target** (i1255). `--target graph`, the default, writes the graph
  as before (JSON, or a Mermaid flowchart with `--Mermaid-format`); `--target gherkin` writes the feature of each
  capability (or of `--capability`'s) as `shop features generate` does, which stays its own command. A target the
  compiler does not have is refused, naming it and the compiler's targets.
- **`shop spec compile` compiles the requirement lines into a graph and renders it as a Mermaid flowchart** (i1223).
  Each operation a line requests or replies to is a node with its outcomes, each line from one operation's request or
  reply to another's request a transition with its outcome, refusal reason and guard; the graph names each outcome no
  line handles and each operation a service's line governs that no line requests. `--capability` compiles one
  capability (`--capability batches`, the batch graph), `--json` gives the intermediate form, `--Mermaid-format` the
  flowchart.
- **An implementer's open question parks its item without a judge** (i1243). `work batch advance --question <task>
  "<question>"` parks the task's item with the question before any other step, taken as `park item`; `workflows/batch.js`
  reads each implementer's reply, of a build or of a repair of a refused finish, and passes its question to the next
  advance. The batch's build flow is written as transition lines (batches r259-r265) beside the agents port
  `implementers` (build, repair).
- **A finding's open question parks its item, and a batch whose every item is parked is abandoned, both without a
  judge** (i1246). `work batch advance --question` takes an item as well as a task: `workflows/batch.js` reads the
  reply of an implementer correcting a review finding and passes its question as the finding's item's; and the advance
  runs `work batch abandon` itself once every item of a building batch is `needs-input`. The batch's review flow is
  written as transition lines (batches r266-r272) beside the new port operation `implementers.correct`.

## 0.61.0: agents leave the whole suite to review, a branch conflict settled by the task's implementer, and a response that names an operation read as its request

- **A branch conflict or an uncited commit is settled by the task's implementer** (i1239). `work batch advance`
  returns `fix task` for two conflicting task branches with the later task, the files and the earlier task's branch
  (`merge branch`), and, once every task is done, for a task's commit that cites no item of the batch with that task
  and the commit (`kept change`) in place of a refused submit; `fix task` runs on the implementer's model, and
  `workflows/batch.js` sends it to a `shopfloor:batch-implementer` in the task's worktree that never reruns
  `work batch review` nor the whole suite.
- **The batch's agents leave the whole suite to `work batch review`** (i1240). `agents/batch-implementer.md`,
  building-a-batch step 4 and the prompts of `workflows/batch.js` say `work batch done` runs only the tests a change
  reaches, and tell implementers, fixers and judges to run their own scenarios and reached tests, never the whole suite.
- **A response that names an operation is a request of it, with or without parameters** (i1230, construct
  `response-request`). "the batches service shall finish the task" now reads as `request(e, batches.finish, ...)` in
  `spec parse --form`, as "... with the summary `s1`" did, so a compiler reads the line as an edge; `spec check` counts
  it as a request of the operation (v_m7, v_pb1) and `spec logic` keys it `req(O,())` as before.

## 0.60.0: handoffs between sessions, agent models as settings and grammar for execution graphs

- **The model each agent role runs on is a setting** (i1224). `.shop/delivery.toml`'s `[agents]` table names a model
  (`haiku`, `sonnet` or `opus`) for each role: implementer, fixer, reviewer, shaper, judge and runner, each `opus` but
  the runner `haiku` by default. `shop work batch advance` names it on each step that dispatches an agent, the batch
  workflow runs the agent on it, `shop measure batch` shows it among the knobs, and `shop work inspect` fails on a model
  it does not know.
- **A reply trigger names the refusal reason it handles** (i1229, construct `reply-reason`). "If the batches service
  refuses the request to finish a task with the `scenario breaks` reason, ..." keeps the reason as `reason(r,
  "scenario breaks")` of the refused request; a reason no refusal of the operation declares is refused naming it.
  `spec logic` keys such a trigger by its reason, so lines on two reasons never clash, and `spec check`'s bound check
  counts the line as handling the refusal of that reason alone.
- **A reply trigger says what the reply returned or refused with** (i1228, construct `reply-result`). "When the
  reviews service completes the request to review a change and returns a review whose verdict is `approved`, ..."
  keeps the review as `result(r, x)` of the replied request, so "the review" after it, and a relative clause on it,
  name what the reply gave; "with <np>" after refuse says what a refusal gave. A thing no outcome of the operation
  yields is refused naming the reply result.
- **A response can request an operation of every thing, a fan-out** (i1231). "the decisions service shall enter every
  design-decision that the design-decision supersedes with the tier of the design-decision" parses: one request of
  each design-decision, each with its own parameters, read as `every [x] ... scope request(e, O, object: x)` with its
  `param` atoms (construct `fan-out-request`). A request of a count, a number word, a plural or a list is still refused.
- **A session hands off before a restart** (i1221, skill `shopfloor:handing-off`). When you say you will restart or ask
  for a handoff, or the session nears its context limit, it writes its summary with `shop work handoff` (what it was
  doing, what was settled in conversation, its next step, its open questions) and tells you to restart; a session that
  starts from a handoff takes it up with `shop work handoff --taken handoff-<n>` once it has acted on it.
- **A session hands off to the next** (b1191). `shop work handoff "<summary>"` keeps the session's summary with what
  is in flight as `.shop/handoffs/<n>.md`, named `handoff-<n>`: the batches neither merged nor abandoned, the items
  waiting on the person, each started epic with its items not delivered, the number of live directives, and the plugin
  the session runs beside the one Claude Code has installed. The SessionStart hook shows the newest open handoff to
  every session that starts until one takes it up with `shop work handoff --taken handoff-<n>`; a newer handoff
  supersedes the open one.

## 0.59.0: epics, the roadmap and work that flows without asking

Epics, by `shop work epic note`: **epic-1 "Work flows end to end through epics the person states" (closed)**: b1097, b1208,
b1209, b1210, b1211, b1212, b1213, b1214, b1215, b1217, b1218. In no epic: b1216.

- **Triaging ideas into draft epics** (b1218). The skill `shopfloor:triaging-ideas` reads `shop work epic clusters`
  and goes through the clusters with you one at a time, proposing a title and a goal draft for each; it opens the draft
  epics you accept (`shop work epic open`), joins their ideas and places each idea's capability, and opens or starts
  no epic of its own.
- **After a merge, the started epics are read again and adjusted** (b1217). The building-a-batch skill, and the
  batch workflow's report, have the session reread each started epic that `shop work batch merged` names against
  what was delivered: its remaining items reshaped, split, withdrawn or added, and each change reported to the person
  without asking.
- **A merged batch names the started epics it moved** (b1212). `shop work batch merged` prints each started epic
  that holds an item of the batch, with each of its items not yet delivered, to read again against what was
  delivered; a started epic the batch did not move, and an epic that is not started, is not named.
- **The README shows each refusal with the line to write instead** (b1216). "What it will not let you write" follows
  the ambiguous line with its valid version and its logical form, shows two lines clashing on one trigger as the L1
  alone, and gives the lifecycle its own example: a single line moving a note from `removed` back to `kept`, caught as
  an L3, then the line the lifecycle allows. Every output shown is one the plugin prints.
- **The ideas in no epic, clustered by their dependencies** (b1215). `shop work epic clusters` groups each idea that
  is in no epic with the ideas it depends on and those that depend on it, a lone idea a cluster of its own, each idea
  with the capability it belongs to; an item in an epic or that is not an idea is left out. A session reads it to
  propose candidate epics to the person; it opens none.
- **A new item's id is `i<n>`, told apart from a batch** (b1097). `shop work idea` (and every command that writes
  an item) numbers a new item `i<n>`, one above the highest item id of either form; every item noted before keeps its
  `b<n>` and its whole id. Every command that takes an item takes both forms, and a task's branch (`batch-<n>-i<j>`)
  and its commits' `Item: i<j>` line are read alike.
- **A started epic is the go-ahead: its items flow without asking** (b1210). `shop work epic flow` names, for each
  started epic in rank order, each item that is idea, shaped or ready with its next step (`shape item`, `ready item`,
  `batch item`); `shop work epic follow-up "<title>" --from b<n>` writes a follow-up that joins the epic of the item it
  follows up; `shop work batch start` takes the ready items of the highest-ranked started epic first, before those of
  a draft epic or in no epic.
- **A release note drafted by epic** (b1213). `shop work epic note` gives the items delivered since the newest release
  tag, each under the epic that holds it with the epic's status, so a closed epic reads as closed, then the delivered
  items in no epic; an epic that did not move is left out. The release's CHANGELOG section takes it as drafted.
- **The roadmap: epics in the person's rank order, each with its items, then the items in no epic** (b1209).
  `shop work epic rank epic-<n> <rank>` gives an epic that is not closed its place, 1 the first, the epics at and after
  it moving one place on; `shop work epic roadmap` gives each epic that is not closed in rank order with its title,
  status and items, each after the items it depends on and otherwise by value, then the open items in no epic.
- **Epics: the person states a goal with a finish and the items that serve it** (b1208). `shop work epic open
  "<title>" --goal "<the person's words>" --quote quote-<n>` keeps a draft epic as `.shop/epics/<n>.md`, named
  `epic-<n>`; `shop work epic start epic-<n>` gives it the person's go-ahead and `shop work epic close epic-<n>` ends
  it. `shop work epic join b<n> --to epic-<n>` puts an item into an epic that is not closed (an item is in one epic at
  most) and `remove b<n> --from epic-<n>` takes it out; `shop work epic show epic-<n>` gives the epic's title, goal and
  quotes and its items with their statuses, each after the items it depends on.
- **An item names the capability it belongs to** (b1214). `shop work place --item b<n> --capability <name>` puts an
  item that is not delivered, refused or withdrawn in an existing capability, the part of the product it is for, kept
  as `capability:` in its file; `shop work show` gives its `capability:` line and `shop work backlog` a capability
  column once any item belongs to one, and `--json` a `capability` field.

- **A skill breaks an epic down into vertical slices** (b1211). When the person states an epic, the skill
  `breaking-down-an-epic` opens it as a draft and writes every item it needs (`shop work idea`, `shop work epic join`,
  `shop work depend`), cut into slices that each deliver something usable end to end: foundations first, ports simple
  and adapters minimal until needs grow, each item within a batch's review limit. It shapes the first slice once the
  person starts the epic and reads the remaining items again after each slice merges; brainstorming hands an epic to it.
- No upgrade step; update the plugin and restart the session. New items take `i<n>` ids; every `b<n>` item keeps its id.

## 0.58.0: the plugin's code rules only where a context names them, two reported fixes and faster test runs

- **The plugin's rules for its own code apply to a context only where it names them** (b1206, dstengle/shopfloor#2).
  `[code] rules` of `.shop/delivery.toml` (`shop work settings set code.rules '["layout", "size"]'`) names them:
  `shop work batch done` refuses a change that adds a layout path to a Python file only with `layout`, and a review
  with no `[review] checks` runs `shop tools check` only with `layout` and `shop tools size --limit 300` only with
  `size`. A context's tests may now locate its program by `__file__`.
- **`features generate --check` takes about half the CPU time** (b1189), 2.7 s rather than 4.9 s on a quiet machine,
  so its timing test holds under load with its budget unchanged. The entailment check grounds a premise's body once
  for all its heads, and the generator asks only the queries whose answer can name a universal condition; the
  scenarios written are the same.
- **A vocabulary entry with no arrow is retired or reworded on an item** (b1205, dstengle/shopfloor#1). `work line
  --retire-term <word>` of an entry with no `→ <element>` (as the 0.38.0 upgrade leaves a verb's) keeps ``- term
  `<word>` in <layer>`` and the apply takes the entry out by its word; `--reword-term <word> "<entry>" --into
  <capability>` of such an entry the item holds no term of keeps its retirement and the new entry.
- **A test run of a few tests starts no pytest worker** (b1195). A `shop work batch done` run that selects at most ten
  tests, and an opening's laid run of an item with at most ten requirement ids, run in one process
  (`PYTEST_XDIST_AUTO_NUM_WORKERS=0` for `-n auto`), saving about 5 s and 20 CPU-s a run; each keeps its parallelism.
- **`work batch done` and the laid-lines check collect faster** (b1194). The `work_items` plugin reads and resolves
  the test files `$SHOPSYSTEM_UNREACHED` names once a session, not once for every path pytest visits, so a done of a
  few tests no longer spends about 13 s collecting.
- **A test that fails only in the whole suite no longer stops a review** (b1188). When `shop work batch review`'s
  run of the tests fails, the failed tests are run again alone once; when they pass the review goes on and names each
  as `succeeded alone: <test>`, so `shop work batch advance` returns no `look at failure` for them.
- No upgrade step; update the plugin and restart the session. To keep `shop work batch done`'s layout rule or the
  size limit in a review, run `shop work settings set code.rules '["layout", "size"]'`.

## 0.57.0: shop-ci gates a CI step on its exit

- **`shop-ci` gates a CI step on its exit** (b1166, decision 0181). `scripts/shop-ci <any shop arguments>` runs the
  `shop` command with its output unchanged and exits 0 on done, returned or passed, 1 on refused or failed and 2 on
  broken or no outcome said; [Run the checks in CI](docs/recipes.md#run-the-checks-in-ci) runs each `shop` step
  through it in place of the grep on its `outcome: passed` line. `shop`'s own exit is unchanged.
- No upgrade step; update the plugin and restart the session. A CI job that gates on `outcome: passed` keeps
  working; to gate on an exit instead, run each `shop` step as `shop-ci` with the same arguments.

## 0.56.0: a copyable CI job, a refused push that says why and decisions resting on universal conditions only

- **The recipes give a copyable CI job** (b1178). [Run the checks in CI](docs/recipes.md#run-the-checks-in-ci) is a
  GitHub Actions job that fetches the plugin at the release `.shop/plugin-version` names, installs pytest, pytest-bdd
  and the grammar tools, and runs `shop spec check`, `shop features generate --check` and the scenarios, each `shop`
  step gated on its `outcome: passed` line, not its exit.
- **The glossary has the words a tutorial reader meets before the first batch** (b1179). Outcome, actor, capability,
  model, service, spec, vocabulary, job, core, subdomain, pack, quote, module, narrator, operation, lifecycle, frame
  and scenario, then directive, design-decision, record and retired (a requirement's id, and a capability), each in
  plain words.
- **`shop work decision --item <item>` cites the item in its commit** (b207). The commit of the design-decision
  ends with the paragraph `Item: <item>`, so a decision written for an item is told apart as that item's change.
- **`shop spec logic` reads a count of zero and a may line's count** (b192). "shall print fewer than one stage" (or
  "at most zero", "exactly zero") forbids printing a stage, so it clashes (L1) with a line on the same trigger that
  obliges printing one; "may print at most two stages" permits printing a stage, so a line that forbids it is an L7.
- **`shop spec check` warns of a relation no line can say** (b186). In a context with a domain model, a relation whose
  phrase is neither `has`, `holds` nor a preposition, and that no vocabulary entry means, is named by the new warning
  `w_unnamed_relation` as `<module>.<object>.<phrase>`; before, the grammar dropped it silently. Give it a verb entry
  (`→ relation <object>.<phrase>`) to clear it.
- **A decision rests only on universal conditions** (b172). `shop work decision --rests-on` and `--amend --rests-on`
  refuse, naming it, a foundation that is no live universal condition (`U<n>` or its id); where a decision came from
  goes under `--source`. `shop spec check` fails a decision whose `rests_on:` names anything else (`v_d10`).
- **A command copied from the session still runs** (b1176). The session's display gives an id no title inside a code
  span (between backticks) or a code block (between fence lines of three backticks or tildes), so `shop work show
  b861` is shown as written; an id in the prose around it is still given its title.
- **A refused push says why, and `shop work batch start` refuses a remote it cannot reach** (b1177). `not pushed:
  <remote>: ...` now gives the store's own reason (its `remote:` words, `rejected (fetch first)`, git's `fatal:` line)
  in place of git's `To <url>` line, and adds `pull first` when the remote holds a change this repository lacks. `shop
  work batch start` refuses `shared store unreachable`, naming the remote, when it does not answer or does not exist,
  before a batch is built against it.
- **`shop spec parse` names a relation's has or holds that does not agree with its subject** (b176). "While
  batches holds an item" was refused as `does not parse at holds`; it is refused as `the verb hold does not agree in
  number with its subject`, as a vocabulary verb's disagreement is.
- **A counter-proposal keeps the turn with the upstream** (b38). `shop work outcome q<n> <k> rewritten --line
  "<text>"` no longer passes the turn, so the other lines are settled in the same turn; `shop work turn` then passes it
  to the asker, posted on the issue.
- **Small CLI hygiene** (b18). `shop tools tests-of` and `shop tools untested` refuse a coverage map that has no
  revision file, naming `coverage.at`, where they ended in a traceback; `shop tools check --base <revision>` given
  paths too is refused, naming the base revision, where it dropped the paths silently; and every `shop work` command
  that commits refuses while git has no identity, naming the git identity and how to set it, before it writes
  anything, where it printed git's own complaint.
- No upgrade step; update the plugin and restart the session. A decision whose `rests_on:` names anything but a
  universal condition now fails `shop spec check` (`v_d10`): move that name to its `source:`.

## 0.55.0: retired capabilities, taken-in items ranked first and request titles beside their ids

- **A capability's frontmatter marks it retired, with why and what replaced it** (b101). `shop work retire capability
  --capability <capability> --item <item> --design-decision <decision>` keeps the retirement on the item, refused
  naming the requirement while the capability holds a live one and naming the capability without a design-decision;
  its batch keeps the capability's file with `status: retired` and `retired_by: design-decision/<slug>`. `shop spec
  check` fails on a retired capability whose `retired_by:` names no design-decision, on a live requirement a retired
  capability holds, and on a `replaced_by:` naming a capability the specification does not hold.
- **An item taken in from another context ranks ahead of this context's own** (b29). `shop work backlog` ranks an
  item of provenance `peer` or `product` that is not fully rated just ahead of its state's own items, while a rated
  item of any provenance ranks by its score; `shop work rate` gives such an item `high-urgency` when it is rated
  without an urgency.
- **A session that starts is told the context requests still open by name** (b17). The SessionStart names table lists
  each request under `.shop/requests/` that is not `delivered`, `refused` or `withdrawn`, with its title and status,
  after the items and batches.
- **A message a session displays gives a context request's short title and a requirement's group title** (b17).
  `q14` is shown as `q14 "<its title>"` at its first mention, as an item is, and `items#r113` with the title of the
  group that holds it.
- **A term of no part of speech is refused naming `(verb, state)` and `(verb, action)`, never a bare `(verb)`**
  (b171). `shop features generate` listed `(verb)` among the parts of speech to write and hinted a plugin 0.31
  `(event)` term as `(verb)`, a label v_t14 then refuses; it names the two verb parts of speech now, and the hint is
  `(event) is written (verb, action)`.
- **A frame's kind whose word begins with a preposition reads as that kind, and a line that leaves out its verb's
  preposition is refused naming both** (b111). `Frame: <note> gets <after action review>.` no longer reads `after` as
  the verb's preposition (v_t13); a line `the person replies the item` of `<actor> replies to <item>.` is refused with
  `the verb reply takes its object after to`.
- **A domain model names grammar 4's base kinds `thing` and `agent` as it names a pack's kinds** (b206). In a
  codified-2 context, a relation to `agent` or `thing` is no longer v_m8 and keeps its lexicon row, and an attribute of
  an `object agent` with no vocabulary entry of its own reads as an attribute of the kind agent, so a line about it parses.
- **`shop spec logic` names a necessity it reads no premise of** (b196). A line of "always" or "never" was silently
  left out of the check, so `shop spec logic` said `no findings` over it; it now prints it as an `unread <id>` line naming
  the necessity, which it reads no premise of, as it names a line it has no translation of.
- **"The K of X" after "a K of X" names the same thing when their relation row is one** (b230). In `While a worktree
  of a session holds a file, ... print the worktree of the session` the logical form prints the one worktree, not a
  second; the construct catalogue has its entry, `of-relation-again`.
- **"The T of every K is not after the T of y" in a While clause is read** (b319). `shop spec logic` translates
  every over a comparison of two things' values in a precondition, each K compared as one comparison is, and
  `shop features generate` writes its scenario, the K brought in with a value that meets the comparison.
- **`shop spec logic` reads a relation of cardinality `many` as relating a thing to any number of things** (b187).
  A model relation `(many)` with a preposition (`with`, `for`, `on`, `of`, `in`) was read as relating a thing to one
  thing, so two lines that oblige and forbid an act on things related to it by two codes were never found to clash;
  now only `one` makes a relation relate a thing to one thing, and such lines are an L1.
- **A verb whose entry gives no participle form doubles its final consonant** (b93). `has committed` and `is stopped`
  now read for `commit` and `stop` with only `Forms: commits` or `Forms: stops`, so a perfect parses and a passive is
  refused naming the verb, not `commited` or `stoped`.
- **`shop spec logic` keeps a While count that admits none as a condition** (b233). "While at most one stage is
  done" read as if the line had no condition, so it gave an L1 against a line on "While at least three stages are
  done" though no state meets both; the count is now kept, and two counts of one set of things that no number meets
  both never clash.
- **`shop migrate` refuses through the one refusal base** (b204). A change `shop migrate run` or `migrate upgrade`
  could not make, the repository put back as it was, is answered by `outcome: refused` as every other refusal is.
- **The 0.32.0 "verb frames" upgrade step relabels a term whose bullet wraps before its label** (b99), so a
  repository upgrading from before 0.32 no longer keeps a 2.x category on such a term.
- No upgrade step; update the plugin and restart the session.

## 0.54.0: live directives counted and reviewed, and an operational review of batches

- **A session's start counts your live directives and asks you to review them** (b1107). You are told how
  many directives are live at a session's start; past ten live, or for each one older than seven days (the
  directive age limit), the session offers the directive review.
- **A skill reviews your directives with you** (b1108): `reviewing-directives` lists each live directive with its date
  and quote, groups those that say the same and, on your word for each, promotes it to a backlog item, keeps it or
  drops it. Ask "Review my directives".
- **A skill writes a directive when you set a standing direction** (b1167): `writing-a-directive` fires on words such
  as "from now on", "for this week", "until I say otherwise" or "I'm going offline, keep...". A section "Directives"
  in [Working with Claude](docs/working-with-claude.md) says what a directive is, which words make one and how to see
  and tidy them.
- **An operational review of batches** (b1157): `shop measure review batches --batch <batch>` keeps a record of the
  trends across the measured batches since that one (cost by role, wall time against session time, agent time by
  role and by agent type, tool runs and the other signals: findings, fix rounds, parked items, refused done runs,
  defects, stalls), with each figure's outliers named. The skill `reviewing-operations` (b1163) runs it every few
  batches or when you ask how the system performs, and turns what moved into backlog items.
- **Titles beside ids are shorter** (b1169): a displayed message names an item's title only at the id's first mention,
  cut to 60 characters, and a batch id shows its item count and item ids, not every title.
- **A glossary for newcomers** (b1111): [Glossary](docs/glossary.md) says in plain words what bounded context,
  controlled language, shop, item, batch, ready, upstream and GF mean, linked from the README.
- **Shaping several items at once runs as a workflow** (b1160): `plugin/workflows/shape.js` dispatches one agent of the
  new type `item-shaper` per item, in parallel, in place of general-purpose agents.
- **A batch writes its user-visible line under this changelog's Unreleased heading** (b1168), in the same pull request.
- **A term of the shared vocabulary is kept on its item** (b398). `shop work line <item> --shared --term "<entry>"`
  keeps a vocabulary entry for `spec/vocabulary/shared.md`, the words every module reads (an actor, usually), in the
  item's `### shared model` block, refused naming the term when shared.md or the item has it already; the readiness
  bar reads the item with it laid, and its batch lays it into shared.md. Nothing is written into `spec/` by hand
  between an item's steps any more.
- **`shop work ready` names a term's lexicon problem though one alike is already in the specification** (b168). The
  readiness bar counted the lexicon's problems as a set, so an item's term whose problem read the same as one a module's
  term already had (another term of the same word in the same layer, its gloss two sentences) passed; it counts them
  now, and refuses the item naming the term and the rule.
- **An upgrade says it commits and pushes before it does** (b110). The session offered an upgrade is told that
  `shop migrate upgrade` commits every step in one commit and pushes that commit; `shop migrate --help` says
  `migrate run` commits nothing and `migrate upgrade` commits and pushes.
- **`shop spec check` says what clears a warning a new context expects** (b1170). The warnings a fresh context shows
  before its first lines are merged (`w_unserved_job`, `w_unserved_cap`, `w_unplayed_actor`, `w_untriggered_actor`,
  `w_unreached_sub`) each have a `remedy:` line under their heading, saying they are expected at that stage and the
  step that clears them; `--json` gives them under `remedies`, and the rule catalogue as `- Remedy:`.
- **A line whose subject is a word no term has is refused naming the word** (b1143). `shop spec parse`, with or
  without `--item`, says the subject's word is no term's and gives the vocabulary entry that would declare it, an
  actor's among them (`- **the person** (proper noun) → actor the person. <definition>`), in place of a verb's frame
  the word was never meant to fit.
- **`shop tools check` with no file and no `--base` refuses when no Python file differs from the base branch** (b293),
  naming the base branch, in place of printing "nothing to check" and passing.
- **`shop work chore` corrects an in-batch chore item's files** (b1165), so a wrong path found at `work batch done` no
  longer parks the item.
- **An item given back at opening for a broken rule or a given-back dependency frees its share of the review limit**
  (b1161), as one given back for a scenario passing on the lay did (b883).
- **`shop features generate` keeps the scenario of a group whose code names things of two kinds** (b737) across its
  lines, in place of dropping it as reading two ways.
- Batch-brief and test fixes: the batch brief allows a reworded line whose behaviour exists to pass before it is built
  (b248); the scenario handlers keep every candidate of a printed thing and check what they replace (b283); the
  review-limit world's own item has a trigger of its own (b1164).

## 0.53.0: every command of shop exits 0 but on a crash

- **Every command of shop exits 0 but on a crash** (decision 0156, b3). A command that ran to its response exits 0,
  whatever its outcome: done, returned, passed, refused, failed and bad usage alike; it exits 1 only when it crashed
  (broken). Before, a refusal and a failed check exited 1 and bad usage 2. What a command did is its outcome, the last
  line on stderr (`outcome: <word>`) or the envelope's under `--json`: a gate reads
  `shop spec check 2>&1 | grep -qx 'outcome: passed'`. `tutorial_hook check` says whether the step is done and exits 0;
  a `--hook` command answers Claude Code as before.
- **If your CI or a script reads shop's exit, it no longer fails on a refusal or a failed check.** A line such as
  `shop spec check && echo ok`, `if shop tools check` or a CI step `run: shop spec check` now passes when the check
  fails. The upgrade step 0.53.0 "status gates" changes no file and names, by path and line, each line of a tracked
  file that reads the exit of a `shop` command (a CI workflow, a Makefile, a shell script's `&&`, `||` or `if`,
  `.shop/delivery.toml`'s `[batch] tests` and `[review] checks`, a live chore's check), with the gate on its outcome
  to write in its place. Rewrite each line it names, then commit.
- **A displayed message names each item and batch with its title** (b870): a MessageDisplay hook writes the title
  beside each `b<n>` and `batch-<n>` id in what the session shows; the transcript keeps the original, and an unknown
  id is left as written.
- **A batch opens with what fits after an item is given back** (b883): an item given back at opening, as its scenarios
  already pass, frees its share of the review limit for the items it had pushed out, so the batch no longer fails to
  open.
- **A first task's fix settles a conflict with a later item in the batch** (b72): the later item's branch merges the
  fix and review merges that branch, with no merge by hand.
- **measure batch counts as planning only the batch's own agents** (b1156): an agent whose description does not name
  the batch is a digression, no longer the batch's planning cost.
- **The batch-implementer takes a Python file's paths from plumbing/layout** (b1162), so `work batch done` no longer
  refuses a task once for a literal path.
- Test-suite and fixture fixes: a scenario fails when its world leaves one of its Givens unread (b880); the fixtures
  for a current repository keep the model form (b936); the batch_timings code-map row and test_phases' sleep bounds
  are put right (b881).

## 0.52.4: a batch runs as a workflow, not a driver agent

- **Batches cost less and do not stall** (b1158, b1159, decision 0177): when you ask the session to build a batch, it
  now runs the batch as a workflow, the plugin's `workflows/batch.js`, with Claude Code's Workflow tool, in place of a
  driver agent. A cheap runner takes each step, a fresh implementer builds each task and a fresh reviewer reviews the
  pull request; nothing waits on a driver to notice an agent has finished. In the trial, steering a batch cost about
  $0.01 against the driver agent's $0.66 to $1.59, and a one-item batch cost $0.99 in 5 minutes 35 seconds against
  $2.39 in about 9 minutes.
- **The review is concluded from the reviewer's own transcript**: the reviewer's reply is read from its transcript,
  found by the run's tag, so no findings file has to be written by an agent.
- **Needs the Workflow tool**: where your Claude Code has no Workflow tool, the session drives the batch with a driver
  agent as before.
- No upgrade step; update the plugin and restart the session to get the workflow.

## 0.52.3: you type, the session replies

- **You type, the session replies** (b1154): the docs no longer have you talking or speaking to the session, which
  takes no voice input; you type in Claude Code and the session replies. The README, the docs index, Getting started,
  the tutorial, recipes, concepts, troubleshooting, upgrading, the internals tour, writing-requirements and the skills
  say "you type" and "tell the session".
- **A page renamed**: `docs/talking-with-claude.md` is now
  [docs/working-with-claude.md](docs/working-with-claude.md); a bookmark or link to the old page no longer finds it.
- No upgrade step.

## 0.52.2: reviewing users' reports, and the first-run story in every doc

- **Reviewing the reports** (b1093, b1148): the new reviewing-reports skill goes through the faults and wishes users
  filed on [dstengle/shopfloor](https://github.com/dstengle/shopfloor) and takes each to one end. `shop work list
  reports` lists the open reports no item refers to; `shop work take in` takes one in as a new item, and `shop work
  take in to` into an item already in the backlog with a shaping note, the item and the report then naming each
  other; `shop work answer report` answers one, which stays open; `shop work decline report` closes one with its
  reason, or as a duplicate of its original. No report is closed silently.
- **The first-run story in every doc** (b1151): the tutorial shows the session setting your git identity and
  proposing the context's id for you to confirm; troubleshooting says the session mends the grammar tools at its next
  start; the docs index, analyzing-a-batch and upgrading use one wording with Getting started, and the 0.52.1 entry
  below says what shipped.
- No upgrade step.

## 0.52.1: the launch polish, and reports linked to items

- **One story from the README to the first item** (b1138): the README, Getting started and troubleshooting say the
  plugin runs on Linux x86_64, else in a devcontainer; they lead with the notes example, offer one front door (type
  `/tutorial` to be guided, or set up your own repository), and name `gh auth login` as the one command you type.
- **A new repository's first session names the next step** (b1141): in a repository with no shop directory yet, the
  session is told at its start to offer "Set up this repository for the plugin" or `/tutorial`, changing no file.
- **Setup proposes, you confirm** (b1103): the session proposes the context's id from the folder's name and its purpose
  from your words, and asks you only to confirm them.
- **Setup names what a fresh context needs** (b1142): shaping-items names a git identity before the repository is
  set up, the context's purpose, the actor's own vocabulary entry, and the values an item is rated with.
- **The docs' map** (b1139): every reading path on the docs index starts at Getting started, the map shows the
  tutorial, and upgrading lists its newest release first, as the changelog does.
- **Skill descriptions without internals** (b1140): no skill description names a language version, a numbered code
  or the plugin's old name; each says when the session uses the skill.
- **An item linked to a report** (b1094): `shop work link report` links a backlog item to a report, a fault or a
  wish a user filed as an issue of [dstengle/shopfloor](https://github.com/dstengle/shopfloor); the item names the
  report under `reports:` and the issue gets a comment naming the item. `shop work unlink` takes the link out of
  both, and `shop work show` names an item's reports.
- **A linked report hears how its items move** (b1095): the report gets an entry when an item it is linked to is
  shaped, readied, put in a batch, delivered or withdrawn (with the reason), and is closed once every item it is linked
  to is delivered or withdrawn.
- No upgrade step.

## 0.52.0: the launch for new users: setup is one ask, and the docs are a conversation

- **Setting up is the person's one ask** (b1085, b1122): the session installs and mends the grammar tools itself, a
  start-of-session hook (`shop tools probe --hook`) tells it when a tool is missing or off its pin, and no message or
  page tells the person to install GF or run a command. On a platform the grammar tools do not support, the session
  is told so once, plainly, instead of being ordered to install every session.
- **The docs are a conversation** (b1086, b1089, b1125, b1127): Getting started shows each step as what the person says
  and what the session answers; the README, upgrading and troubleshooting pages say what to ask the session and show
  no shop command for the person to run. Troubleshooting has an entry for each of batch start's up-front refusals.
- **The README's first screen** (b1100, b1110, b1133) says who the plugin is for, what a first session ends with and
  the platforms it runs on, and what the plugin keeps: the person's words quoted under `.shop/quotes/`, nothing leaving
  the machine but what the session pushes or posts, and an issue report sent only after the person agrees to its draft.
  `plugin.json` describes the plugin in plain words with its repository and homepage.
- **A skill to report an issue** (b1092): `shopfloor:reporting-an-issue` drafts a bug report or a feature request for
  the plugin's repository and submits it once the person agrees.
- **Skill descriptions in the person's words** (b1109): each skill's description opens with what the person says or
  wants, before the internal state that also triggers it.
- **A small names table at session start** (b1121, b1130): the start-of-session hook lists at most 50 open items in rank
  order and the open batches, and names `shop work names` for the rest.
- **`shop work batch start` refuses up front** (b394, b507, b1123): it says before it starts when there is no remote or
  no logged-in `gh` to publish the batch with, when its run of the laid scenarios could not run, and, when no item is
  ready, to tell the session what you want built.
- **`shop work quote` reads a transcript still being written** (b258), and the batch summary and `shop measure batch`
  pass over a transcript that cannot be read, naming it (b1114).
- **`shop spec check` accepts a measurement record of a trial on another context's example** (b1132), and
  talking-with-claude names every agent the plugin ships, checked by a test (b521).
- This shop publishes each release to `dstengle/shopfloor` by a script that splits from the last published split
  (b1084, b1091).

Upgrade: update the plugin and ask the session to upgrade the repository; there is no upgrade step
([Upgrading](docs/upgrading.md#from-051-to-052)).

## 0.51.0: the plugin is named shopfloor and published from its own repository

- **The plugin is named shopfloor** (b1017; decision 0171): it is published at each release from the repository
  `dstengle/shopfloor`, whose root is the plugin, and installs as `shopfloor@shopfloor`. Its agents and skills are
  `shopfloor:<name>`. Every relative link of the plugin resolves inside it. `shop measure batch` reads the old
  names of earlier batches' agents too.
- **A README that shows the controlled language** (b1072, b1078): a requirement and its scenario, a line the grammar
  refuses and two that the logic check finds clashing against the note's lifecycle, the basic flow from a product to
  its jobs and requirements, ports and adapters, the three kinds of decisions, and the trace from conversation to
  code. Its outputs are checked against the commands by a test. The skills and agents tables moved to the docs' home.
- **A new context's conftest finds shopfloor in the plugin cache** (b1075), and `shop migrate upgrade` rewrites a
  conftest of the 0.41-0.50 form to it.
- **A batch's review runs its checks again in a context below the top of its repository** (b1076): the review brief
  calls the plugin's own scripts and finds `CLAUDE.md` up to the git top.
- **`shop measure batch` and `shop work batch merged` read the transcripts of the shop's root** (b1077) when the context
  folder's project directory has none, so a batch's cost is measured.

Upgrade: remove the `shopsystem-bdd` marketplace and plugin, add `dstengle/shopfloor` and install `shopfloor@shopfloor`,
then run `shop migrate upgrade` ([Upgrading](docs/upgrading.md#from-050-to-051)).

## 0.50.0: the plugin installs only what it runs, and a context below the top of its repository

- **The plugin installs only what it runs** (b1020, b1062; decision 0170): the marketplace's source is now the folder
  `shopfloor/plugin/` of the plugin's repository, holding `.claude-plugin/plugin.json`, the skills, agents, hooks,
  scripts, grammar and the user docs. The plugin's own spec, features, tests, backlog, records and the grammar's test
  corpus are no longer installed with it. `shop spec constructs` with no construct corpus in the context or beside the
  plugin says so and passes. Doc links to the plugin's own spec and backlog point at GitHub.
- **A bounded context kept below the top level of its git repository builds its batches** (b1063, b1064): a project
  folder of a shop (`shop work context keep --project`) starts, builds, finishes and reviews batches, and
  `shop tools check` reads its changes, with every path taken relative to the context folder. `tools check --base`
  follows renames, so a moved file adds no lines.
- **An item adds an import between modules** (b1061): `shop work line <b> --into <capability> --module-import
  <module>` lets the item's lines use another module's words; the readiness bar reads them with the import applied, and
  the batch adds it to the module's `imports:`.
- **`shop work batch done` refuses a layout path** (b1055): a task whose kept changes add a layout path to a Python file
  is refused at `done`, naming the path and the file, before its review.
- **A batch's driver waits on its subagents by their completion notices** (b635): the batch brief and
  `building-a-batch` tell the driver to end its turn once a step's subagents are dispatched and go on when a completion
  notice wakes it, with the Monitor tool armed on a task's branch or its subagent's transcript as the backup for a
  misrouted notice or a stuck subagent. A foreground wait (sleep, an until loop, a wait script) is forbidden.
- **The SessionStart hooks follow the shop file's `record` context** at a shop's root, so the names table and the
  migrate status show for a shop of several contexts.

No upgrade step: update the plugin (`/plugin`), and `shop migrate upgrade` records the release.

## 0.49.0: a context's layout file, a shop of several contexts, and the batch carried on by one command

- **A context's paths come from its layout file** (b1021; decision 0165): a bounded context may keep `context.toml` in
  its context folder to move its spec, features, tests, code or shop folder; with none, the default layout is used,
  unchanged. `shop work context paths` prints each folder. Every script, migrate and its upgrades, the skills and the
  agents now get a context's paths from one resolver (b1023, b1024, b1025, b1026, b1043, b1044, b1045; decision 0169),
  the skills writing them as `<spec>/`, `<features>/`, `<tests>/` and `<shop>/`, and the plugin's own scripts as
  `<scripts>/`. The context folder is the nearest at or above where a command starts, no higher than its git
  repository's top level (b1030); a relative `--context-folder` is read from the current directory (b1029).
  `shop migrate init` commits a layout file it finds (b1060), and `shop spec check` no longer names a folder the layout
  file gives the context, such as `shop = "work"`, as one of the old layout (b1059). See
  [the layout file and the shop file](docs/reference/layout.md).
- **`shop tools check` refuses a hard-coded layout path** (b1022; decision 0169): a change that adds, in a Python file
  under `scripts`, `hooks` or `tests`, a layout folder joined onto a root, or a root from the current directory or
  `__file__`, fails the check naming the file; the layout module and the plugin's home module are exempt, and paths
  already in the code are not refused.
- **A shop hosts several bounded contexts** (b1011, b1048; decision 0165): `shop.toml` at the shop's root lists each
  context's folder. `shop work locate contexts` returns them, or the shop folder itself when it lists none; a shop folder
  that lists contexts and holds none is refused, naming the shop file. `shop work context keep <id> --project <folder>`
  founds the folder (its index, layout file, shop folder and pytest configuration) and lists it; a folder outside the
  shop folder is refused. The pytest plugin passes over such a shop folder (b1047).
- **Quotes and directives said at the shop folder go to its record context** (b1042; decision 0167): `record =
  "<context>"` in `shop.toml` names it, and the SessionStart hook shows that context's directives.
- **One command carries a batch's mechanical steps on** (b1002, b1004, b1005, b635): `shop work batch advance <batch>`
  runs every step that needs no subagent or judgement and prints the one that does; the batch brief has the driver run
  it in place of polling `shop work batch next`. A reviewer's reply counts only when written after the brief for the
  branch's current head.
- **`shop measure batch` counts as planning only the starting session's work on the batch** (b1003).
- **The check scale test holds on a loaded machine** (b1031, b1046): it bounds four copies by one copy timed in the same
  run.
- **Upgrading:** no upgrade step; `shop migrate upgrade` records the release. See [Upgrading](docs/upgrading.md).

## 0.48.0: files checked against their forms, the product's commands, and the old layout refused

- **A job is reassigned** (b677): `shop spec reassign <job> --to <bounded context>` moves a job in one request and keeps
  the earlier assignment on it. A job a bounded context holds is unassigned whether or not the product declares it, one
  with an id out of form too (b988).
- **An id out of form is not kept** (b650): `shop work context keep` refuses an id out of the context id form, naming
  it, also while no product is declared. A bounded context declared while the product has no id is refused naming the
  product (b978).
- **A third-party provider of a core subdomain is warned of** (b682; decision 0159): `shop spec check` names it,
  `w_core_provider`.
- **A product detail of `inf`, `nan` or an emoji is kept** (b678): it no longer leaves a product file every later command
  refuses. `shop work settings set` refuses a price that is no finite number (b980).
- **Adapter specs and held contracts** (b619, b620, b621, b624, b981): `shop spec check` works in an adapter spec's own
  folder, `shop spec parse --file` reads under `--root` and refuses a missing file, a held contract out of its form is
  named, and `shop spec forms` lists the adapter spec's files and the driven port.
- **A resubmitted batch keeps each task's edits** (b983) to the files its rebuild writes.
- **Checks are faster** (b956): on this repository `shop features generate --check` takes 3.9 s in place of 5.0 and
  `shop spec check` 1.7 s in place of 4.5.
- **A shop's configuration is inspected** (b866): `shop work inspect` fails the check naming every part of the shop's
  configuration that is missing or wrong at once, each with what mends it: a context configuration
  (`.shop/contexts.toml`) that keeps no bounded context, a kept id out of the context id form, and the plugin version
  file missing or holding no version. It reads only, and nothing else runs it. Setting a repository up now keeps its
  context (`shop work context keep`) and inspects the shop; the notes example keeps both files.
- **A shop configuration file that is not UTF-8 is named, and the remedies of the plugin version file work** (b990):
  `shop work inspect`, `shop work context keep` and `shop work context list` name a context configuration that is not
  UTF-8, and `shop work inspect`, `shop migrate status`, its SessionStart hook and `shop migrate upgrade` say a
  `.shop/plugin-version` that is not UTF-8 holds no version, in place of a crash. The inspection says to write the release
  the repository is on in a missing or wrong plugin version file, commit it and then upgrade; a missing file was said to
  be mended by `shop migrate upgrade` alone, which ran every step on a repository of a later release.
- **The product's refusals name every blocker, and an unknown job as unknown** (b842): `shop spec drop` refuses naming
  everything that still refers to what it drops at once, each with what to do of it; `shop spec unassign` and `shop
  spec trace` say of a job that is no job of the product that it is a job outside the product (a job the bounded context
  holds is unassigned, and a job a requirement group serves is traced, as before); `shop spec job` refuses an id that is not lower-case words joined by hyphens (a job kept
  already under another id is still read, assigned and dropped); `shop spec subdomain` is refused before `shop spec product`.
- **A bounded context of the domain map addresses a subdomain** (b681; decision 0128): `shop spec context` with no
  `--addresses` is refused naming the bounded context, and `shop spec check` warns of one kept before,
  `w_unaddressing_ctx`. `shop spec drop subdomain` says what serves a context's only subdomain.
- **`shop spec check` refuses a file that is not of its file form** (b930): a `kind:` the form does not name or none, an
  `id:` of another type, or a field the form requires that is not there, of every item, batch file, request, quote,
  directive and spec file with frontmatter. A record is left to its own checks, and a design-decision's `tier:` to
  `w_untiered`. See [From 0.47 to 0.48](docs/upgrading.md#from-047-to-048).
- **That check's hint has a way out where no upgrade step is pending** (b998): beside `shop migrate upgrade` it says
  what `kind:`, or the id in its type, to write by hand. A file is of a numbered form only when its name has the number,
  so `.shop/quotes/README.md` or `.shop/backlog/b1-notes.md` is none; a file of `spec/` is checked as before.
- **The reference says the lexicon's codes, the `shop spec` commands that write and one line a group as they are**
  (b985): `shop spec lexicon --check` prints `v_t4` to `v_t17`, `v_t22` has its row, the commands that write files are
  each named with whether they commit, and a group is one line (`v15l`), in the shaping-items skill too.
- **A repository with the old modules folder is refused, not read** (b927): every command that reads the domain model
  refuses a `spec/model/` that holds a model file naming `shop migrate upgrade`, and `shop spec check` fails with it as
  its one file problem. The refusal names the folder by its path from the top folder, and says the move by hand where no
  upgrade step mends it, as that of a `.shop/modules.toml` table with `modules` says the rename (b994). Every reader
  outside the upgrade steps reads `module:`, `files` and `spec/modules/` alone; the steps read an earlier release's
  files through one scratch copy. See [From 0.47 to 0.48](docs/upgrading.md#from-047-to-048).
- **An upgrade from 0.45.0 or later rewrites no old command line** (b966): a page that tells history, under `docs/`
  say, stays as it is. `shop migrate upgrade` rewrites them only of a repository before 0.45.0, once, naming each file;
  a page put back by hand stays put back. See [From 0.45 to 0.46](docs/upgrading.md#from-045-to-046).
- **An upgrade brings each adapter spec to the file forms of 0.46.0 and 0.47.0** (b963): three upgrade steps at 0.48.0,
  "adapter specs: modules", "adapter specs: kinds" and "adapter specs: the modules folder", do in each tracked
  `adapters/<name>/spec/` that says `kind: adapter` what the earlier steps did in `spec/`. Its index keeps its kind, and
  `provider/` and `adr/` are left as they are. The 0.47.0 step "the modules folder" names no file of an adapter spec
  these steps name (b1000). See [From 0.47 to 0.48](docs/upgrading.md#from-047-to-048).
- **An upgrade from before 0.47.0 is refused while a batch is open** (b997): `shop migrate upgrade` changes nothing and
  names the batch, its status and what to do: finish it with the plugin release the repository is on, or `shop work
  batch abandon` it and start it again after the upgrade; one `awaiting-merge` is merged and recorded with `shop work
  batch merged` first. Its branches hold `spec/model/`, so it could not be finished after the upgrade.
- **`shop migrate run` writes the `kind:` of the index file, each design-decision and each capability** (b971). The
  missing `language:` is named by `shop spec check` until a session codifies the files. See
  [On the old system?](docs/upgrading.md#on-the-old-system).
- **pytest-bdd 9 works too** (b256): an unbuilt id's scenario is a strict expected failure under pytest-bdd 9 as under
  8. pytest 9.2 needs pytest-bdd 9: with 8.1.0 every scenario fails there. A new project is still given pytest 9.1.1 and
  pytest-bdd 8.1.0.

## 0.47.0: every artifact file says its kind, the modules folder, and a brainstorming skill

- **Every artifact file says its kind** (b928): every command that writes a design-decision, a capability, a vocabulary
  file, a module file or the index file writes its `kind:`, and `shop spec forms --json` gives each form's kinds, id
  types and required fields. The 0.47.0 upgrade step "kinds" adds `kind:` to each such file that has none. One command
  does not yet: `shop migrate run` writes a converted ledger's decisions without it (b960), and the upgrade adds it
  when it runs after.
- **A brainstorming skill** (b952; decision 0158): the plugin has its own, based on superpowers' and ending in shaped
  items; superpowers' MIT notice is kept in `THIRD_PARTY_NOTICES.md`. No other plugin is needed for it.
- **A command says its outcome** (b943; decision 0156): the last line every `shop` command writes on stderr is
  `outcome: <word>` (`done`, `returned`, `refused`, `passed`, `failed` or `broken`), a usage error `refused` with the
  reason `bad usage` and a crash `broken`; `--help` and a `--hook` command say nothing. Exits are unchanged. A shell
  gate reads the line: `shop spec check 2>&1 | grep -qx "outcome: passed"`.
- **What reads a command reads its outcome** (b943): the review brief gives a check's `Outcome: failed (base: passed)`,
  so that a check refused, which could not run, is told from one that failed; a chore's check, `[batch] tests`, the
  feature generator's caller and the tutorial's steps do not hold while a `refused`, `failed` or `broken` outcome is
  left unread on stderr. A check that is `shop A && grep b` no longer passes when A is refused; one that expects a
  refusal reads it: `shop ... 2>&1 | grep -qx "outcome: refused"`.
- **The modules folder is `spec/modules/`** (b931; decision 0155): a module's file, a driven port's too, is
  `spec/modules/<module>.md`, as a capability's is in `spec/capabilities/`. `shop migrate init` founds a context with
  it. The 0.47.0 upgrade step "the modules folder" moves every file of `spec/model/` there, writes the new path in
  `spec/index.md` and the comments of the contracts under `spec/adapters/`, and names each other tracked file
  that mentions the old folder, for a session to reword. A repository not upgraded yet is read and written in the
  folder it has. See [From 0.46 to 0.47](docs/upgrading.md#from-046-to-047).
- **The code map** (b929; decision 0153): the module map is renamed the code map, `docs/reference/code-map.md`, so module
  means only a part of the domain model, and a Python file is a Python file. The brief, the agents and the skills name
  it; a repository that keeps its own `docs/reference/modules.md` moves it there. See
  [From 0.46 to 0.47](docs/upgrading.md#from-046-to-047).

## 0.46.1: a worktree uses the main checkout's virtualenv

- **`shop tools` in a git worktree** (b941): when the worktree has no `.venv` or `venv` and `$VIRTUAL_ENV` names none,
  every `tools` command, and `spec decisions --check`, runs with the main checkout's `.venv`, else its `venv`. A
  review's `tools check` no longer reports its tools missing, and exits 1, because the batch's worktree has no
  virtualenv. `tools install` in a worktree installs into the main checkout's virtualenv.
- **A batch's commands in a worktree** (b940): `[batch] tests` may name `.venv/bin/python` or set a variable first, and
  the checkout's `venv` is used where it has no `.venv`; review checks and a chore's check are read the same way, and
  the brief's acceptance tests name the checkout's interpreter.
- A `tools check` whose tools are missing everywhere still exits 1, as one that found something does (b942).
- No upgrade step.

## 0.46.0: a part of the domain model is a module

- **Module in place of area** (b790, b920, b921, b922, b935; decisions 0153, 0154): a named part of a bounded context's
  domain model is a module, and a driven port a port, in the model, the vocabulary, the requirement lines, the commands,
  the code, the docs and the skills. `shop work line --area` is `--module`, with no old name kept. The contract form's
  object key and the item block's line say `module`. Module here is a part of the model; a Python file is a Python
  module.
- **Upgrading to 0.46.0** (b920, b933): `shop migrate upgrade`'s 0.46.0 step, "modules", writes each model file's
  `kind: module` (or `port`) and its `module/` id, `module:` in vocabulary files and capabilities, the Composition's
  `module` column and the `files` key of `.shop/modules.toml`. The fallback that reads the old field stays for now
  (b927). An upgrade rewrites only the lines that run a command of `shop`, not what a command printed (b933). It cannot
  tell that a page keeps the words of a past release: restore such pages after it. See
  [From 0.45 to 0.46](docs/upgrading.md#from-045-to-046).
- **An item is applied** (b861, b871-b873, b900): the specification service applies an item to a specification, keeps
  its pieces there, prepares its scenarios, corpus, catalogues and index, and checks only what the item brings. The
  words lay and lift and the laying port are gone.
- **Batches** (b874-b876, b889): a task's workspace holds only its own item's lines, and the batch's specification is
  rebuilt from the base at submit; a parked item is simply not merged; a task's dependents follow it, reopened and
  amended with it; the opening time is kept by phase.
- **Drafting** (b877, b882): a new term re-parses only the lines it can change; a line drafted into one capability can
  retire a requirement of another.
- **Retiring a module that holds nothing** (b898, b899, b903): `shop work line --retire-module <module>`; the laying
  module is retired, and a capability named after a retired module is read in no module.
- **A tutorial** (b868, b869): `docs/tutorial.md` builds the notes product from an empty folder and is run as an
  end-to-end test; `/tutorial`, started by the person, walks through it step by step.
- **The docs** (b859, b862, b863): getting started, the README and the index lead with the product; `docs/tour.md` is
  `docs/internals-tour.md`; the module map is a reference page.
- **Not in this release**: the old command names (`work`, `spec`, `model` and the others) were to go in this release.
  They still work and print their notice (b633).

## 0.45.0: the product layer, contracts between bounded contexts, and one command shop

- **The product layer** (b602, b642, b675, b644, b680, b643, b795, b797; decisions 0140-0144): `spec product`,
  `spec actor`, `spec job` (a job statement, its actors and needs), `spec subdomain` and `spec context` keep the
  product's identity, jobs and domain map in `.shop/product/product.toml`; `spec assign` gives a job to one bounded
  context, `spec plays` maps a product actor to a context's actor, and `spec unassign` and `spec drop` take a
  declaration back. `work line --serves` dedicates a requirement group to a job (its `serves:` line, b641).
  `spec trace <job>` derives a job's trace: its serving groups, the requests they reach, the jobs it needs, adapter
  specs and their providers' requirements, and its coordination (port request, long-running process or saga).
  `spec check` checks the product: v_job_elsewhere, v_need_cycle, w_unheld_job, w_untriggered_actor,
  w_unaddressed_sub, w_unreached_sub, w_unserved_job, w_unserved_cap, w_unformed_product. `spec check --item` and
  `spec trace --item` read an item's lines as `spec parse --item` does, and `spec check --item` reports the item's lexicon problems as `work ready` does (b848). `w_unplayed_actor` names a product actor of a job held here that no actor here plays (b849). An item whose only lines dedicate groups to jobs is ready (b845); `--serves <job>` may come before the line's text or after it (b839). The forms are checked: one bounded-context
  id form (b793), a product id with a dotted domain, actors with "the", the order of declarations (b827), and
  refusals that name their cause and option (b798, b807, b809, b812, b813, b824).
- **A shop's bounded contexts** (b576, b666): `work context keep` and `work context list` keep
  `.shop/contexts.toml`, under the product's id.
- **Contracts between bounded contexts** (b547, b348, b587, b636, b735, b743, b596, b736, b739): `spec prepare
  --contract` prints a context's contract; `spec publish` deposits it at a version, `spec fetch` reads it back, and
  `spec obtain` registers an upstream's contract in each adapter spec of that provider, all through the contract
  registry port (a shop-folder adapter, GitHub for a remote upstream). A failure undoes what was registered.
- **Driven ports and adapter specs** (b548, b549, b705, b540, b550, b593, b595, b599, b637, b701): an area of kind
  `port` holds port lines with `Relied on by:`; the bound check (v_pb1-v_pb4) makes the core request, handle and rely
  on them. An adapter spec at `adapters/<name>/` realises port lines, speaks its provider's words (`renames:`) and
  names in `uses:` the provider operations each port operation uses.
- **Requests in responses and reply triggers** (b543, b545, b571, b579, b569, b626, b724, b726, b727, b728): a
  response can make a request with its parameters; a line can be triggered on a reply ("when the stock service
  completes the request to reserve the note"); entailment follows a request to the lines of the same requester.
- **One command `shop`** (b575, b629, b630, b631, b632; decision 0132): `shop work|spec|features|measure|migrate|tools`.
  The old names are aliases that print a notice on stderr; they go in the next release. `shop migrate upgrade`
  rewrites a consumer's old command lines in hooks, CLAUDE.md, `.shop/delivery.toml` and docs.
- **The domain model edited by command** (b463, b598, b647, b607, b672, b688, b367, b645, b830): a model line restates
  an operation or element in place; `work line --move-model`/`--move-term` move an element or term to another area;
  `--import` imports a plugin pack; `--retire-model`/`--retire-term` retire, `--reinstate-*` and `--remove-import`
  take back; `--capability --area [--port]` places a new capability. The base pack (`text`, `file`, `version`,
  `repository`, `bounded context`) is one `migrate init` imports (b609).
- **Stricter lexicon checks** (b825, b840, b811, b810, b826, b801): a vocabulary entry's part of speech must fit its
  element (v_t22); a `Frame:` ends its entry, names its slots in angle brackets, and each slot is a kind, an actor or
  a parameter (v_t13); `work line --term` and `--reword-term` refuse what `spec check` would fail, and warn of an
  actor that reads as a kind. A term that `Redefines:` a pack's word, such as the request pack's `return`, is the context's own (b847). A capability a batch lays says the service of its area's model in `specifies:` (b850).
- **The domain model's own rules** (b610, b605, b604): a lifecycle transition that another area's operation performs
  is v_m9.
- **Item commands** (b459, b48, b450, b460, b583, b705, b759, b760, b768, b815, b829): `work split`, `work
  retitle`, `work line --remove <cap>`, piece edits (`--remove-`/`--replace-universal`, `-upstream`, `-given`),
  `work batch amend` of an in-batch item's lines; a second line joins its item's group of the same title; every
  line added is confirmed with its text.
- **Records, decisions and settings by command** (b475, b49, b462, b741, b750): `work record --design`, `--plan`,
  `--about`, `work observe`; `spec catalogue entry`; `work settings set`; a laid retirement of a line that enforces a
  decision writes the superseding decision.
- **Tracking and the batch poll** (b578, b585, b683, b692, b696, b702, b703, b710, b713, b722, b787): `work
  allocate`, `deliver`, `restore`, `suspend`; `work batch next` says a batch's next step to any driver, and the
  batch brief loops on it. `work batch reopen` reopens a batch with a person's finding (b69); a
  `batch-implementer` agent builds a task (b34).
- **Batches** (b483, b640, b663, b478, b488, b491, b492, b588, b611, b745-b747, b758, b707, b721, b731, b749): a
  batch past the review limit is split; a lay that breaks a test or adds a violation is refused at opening; a
  submit's conflicts are merged in task order; a batch that merged its base is reviewed for that merge alone; opening
  takes under a minute; the lay goes through a laying port. `spec/index.md`'s `## Composition` is written in the index
  form on every lay (b606). The batch brief's rules beyond the plugin's own come from `[batch] rules` (b75).
- **`spec coupling`** (b612, b744, b762, b772): the coupling between a context's areas (words, references,
  requirements, and code imports by `.shop/modules.toml`).
- **`migrate init`** (b464, b470, b487, b802): `--purpose`, a `.gitignore` matched as git matches it, a warning off
  `main`.
- **Upgrading to 0.45.0** (b851, b853, b854): `shop migrate upgrade`'s 0.45.0 step writes `spec/index.md`'s `## Composition` in the index form and reports, for a session to reword, each term v_t13 or v_t22 now fails, each transition v_m9 fails and each requirement grammar 4 no longer reads (an actor named as a frame's subject now takes that actor only). [Upgrading](docs/upgrading.md#from-044-to-045) has the rest: `[batch] rules` are now only a consumer's own, the base pack, and the plugin's modules moved into the `plumbing` and `upgrades` packages.
- **The docs** (b792, b838, b846, b856, b796, b816, b828): a new user's walk-through of the product layer on the notes example made a product, as a conversation with Claude in talking-with-claude, with every output pasted from a real run.

## 0.44.0: commands for what was edited by hand

- **`work reopen`** (b431, items#r31, r32): a ready item goes back to shaped to take more lines; an item that is not
  ready is refused, named.
- **`work annotate`, `work merge`, and `work ready` on a ready item** (b281, items#r33-r39): a note on any open item,
  a withdrawal with its reason and the item it went into, and a ready item checked against the bar again.
- **`work decision <id> --amend`** (b458, decisions#r21-r23): an accepted design-decision given `enforced_by` and
  `rests_on` entries in place, in one commit.
- **`work line --retirement-list`** (b461, drafting#r29, r30): a list of requirements to retire applied to an item in
  one commit, refused whole on an id no requirement has; `work line --retires` names each design-decision the retired
  requirement enforces (drafting#r28).
- **`work line --expose` and `--withhold`** (b355, drafting#r31-r34, batches#r79, r80): an operation's CLI table, or
  its withholding, kept in an item and laid into `spec/adapters/cli.toml` by `work batch start`.
- **`work line --term` repeatable** (b453): several entries in one run, one commit, all or none.
- **`work line --remove` keeps a new capability** (b448, drafting#r27): removing the last line of a capability new on
  the item leaves its narrator, group and purpose, so the next `--into` still finds it.
- **`spec parse --item b<n>`** (b452, parsing#r19, r20, r22): a line read with an item's terms and model lines laid on
  a copy of the spec.
- **`spec forms` gives the current writers** (b451): every form a context keeps is listed (the construct catalogue,
  the catalogue entries, the spec corpus, the term packs, CLAUDE.md among them), `--json` carries each form's `kind`,
  and `--check` names the forms still written by hand.
- **`migrate init` writes `.gitignore`** (b454, upgrades#r38): naming `.venv/` and the caches; an existing one is
  given the names it lacks. An existing context needs no upgrade step.
- **Tests run by the `.venv` interpreter** (b449, batches#r77): the tests command's leading `python3` is the
  `.venv/bin/python` of the tree it runs in, of the task's worktree or of the checkout, when one holds one.
- **`work batch done` runs only the tests a change reaches** (b456, batches#r78), and **`work batch brief` runs its
  checks in parallel** (b457), with `features bindings` parsing each test module once.
- **Docs fixes** (b455): a bounded context id's domain has a dot, `work line` shows `--model`, and a refusal naming
  its command is no longer prefixed twice (`work: work ...`).

## 0.43.0: the readiness bar answers in seconds, and grammar 4 builds and parses faster

- **The readiness bar answers in seconds** (b430, decision 0112): `work ready` stats the spec once, parses each line
  once and only the lines a lay's change can reach (the misses several at once), reads the model facts once and keeps
  its result before the lay on disk. On this repository: 7.5 s to 1.6 s warm, and 35 s to 12.8 s on the first run
  after a vocabulary change. What it refuses is unchanged.
- **The bar checks an item's lines, not the adapter contract's annotations** (decision 0112): it no longer runs
  `spec annotate`, compares v_a5 or v_a6, or runs `spec logic`'s L2 and the entailment check (L8). Those stay with
  `spec check`, `spec logic` and the batch's tests.
- **Grammar 4 factors its relative clauses as the RGL's RelCN does** (b437): an object relative clause is built once
  per verb and gap and attached per kind, so the grammar grows by a few funs a kind, not a fun per gap and kind. A cold
  readiness bar run: 434 s to 44 s. Every line keeps its reading and its logical form; only the funs' names in a tree
  change (`spec parse` shows the new names, and the construct catalogue's Functions follow).
- **The step grammar reuses grammar 4's compiled modules** (b439): ContextSteps compiles in 2.2 s in place of 6.0 s,
  its PGF byte for byte the same.
- **Guards on grammar 4's size and parse time** (b441): tests bound the funs per kind of the generated grammar and the
  parse time of a fixed set of lines, so a generator that multiplies is caught before a release.

## 0.42.0: a request acts on one thing, one verb for several operations, and a made thing introduced by the When

- **A request acts on one thing** (b420, parsing#r13-r16): a verb names an operation by each of its frames, so
  "the person lists a checklist" and "the person lists the checklists" are two requests of one word, each read one
  way. A request's object is one thing: a line whose request has a plural object ("the person deletes two
  checklists") no longer parses and is refused naming the line; a collection is said by the frame's own words. A
  line that reads two ways is refused naming the words that read two ways and, where two frames of a verb read
  them, each frame. Lines of the old form need rewording: say the collection in a frame of its own.
- **measurement#r4 and #r8 retired for #r10 and #r11** (b420): `measure compare` of two batches, and of two
  measurements, is one request returning two measurements (or two total rows) and a ratio.
- **One verb for several operations** (b429): shaping keeps the person's verb and gives it a second entry with a
  frame that tells it apart, never a coined verb; [recipes](docs/recipes.md#one-verb-for-several-operations) shows the
  entries and their lines.
- **A request can name a value another thing has** (b418, parsing#r17, #r18, consistency#r34, scenarios#r36-#r43): a
  line can say that a request names a title another checklist has (a value in use, `param-of`), not only an example
  value; its logical form keeps it, `spec logic` reads it and a code of the same value as one request, and the
  generated scenario gives the code to a Given and to the When. [Recipes](docs/recipes.md#refuse-a-value-already-in-use)
  shows it.
- **Generated features of operations that make their object change once** (b418, scenarios#r37): the thing an
  operation makes is introduced by the When ("the person adds the checklist c1 ..."), not by a Given, so the scenario
  no longer says the thing exists before the request that makes it. Regenerate your features
  (`features generate`) after upgrading; handlers that keyed on a Given of the made thing take it from the When.
- **`migrate upgrade` rewrites an old scenario conftest** (b423, upgrades#r36, #r37): a `tests/scenarios/conftest.py`
  that is still the form `migrate init` wrote before 0.41.0 is rewritten to the one that loads `work_items`, so plain
  pytest warns of no unknown mark; a conftest of neither form is named and left alone.
- **A response's thing owned by an indexical or a While part's thing is brought in before the When** (b421,
  scenarios#r34, #r35): "the items of this backlog" and the like get a Given and its row, so no step names an
  instance no Given introduces.
- **The prompt hook keeps the session in a repository `migrate init` founds in that same turn** (b417): `work quote`
  works on the person's first words in a fresh repository with no `--transcript`.
- **A decision may cite the person's words** (b435): `spec check` resolves a `quote-<n>` in a decision's `source` to
  `.shop/quotes/<n>.md` when that file is kept.

## 0.41.0: a fresh context's scenarios run with plain pytest, and a response's owned thing given before the When

- **A response's thing that a trigger's thing has is brought in before the When** (b416, scenarios#r33): for a line
  such as "return the items of the checklist", `features generate` writes the item and its row to the checklist as
  Givens before the When, so no step mentions an instance no Given introduces.
- **A fresh context's scenarios run with plain pytest** (b419): the plugin's pytest plugin `work_items` registers
  each `@g<n>` and `@r<n>` tag of the context's `features/*.feature` as a mark, and the `tests/scenarios/conftest.py`
  that `migrate init` writes loads `work_items` itself, finding the plugin's scripts on `PYTHONPATH`, else in
  `$CLAUDE_PLUGIN_ROOT`, else in the plugin cache's folder of the release `.shop/plugin-version` names. Plain
  `python -m pytest` then runs the scenarios with no unknown-mark warning and an unbuilt scenario as a strict
  expected failure; [getting started](docs/getting-started.md) shows that command. A context founded before 0.41.0
  keeps its old conftest (b423).
- **A Given of a text attribute's value says its code** (b413): a value no entry lists, such as a title, is written
  "the title of the checklist c1 is `groceries`", not as a placeholder.
- **`work line --into` a capability no file holds names `--capability`** (b414): the refusal says a new capability
  is given to an item with `work line <item> --capability <name>`.
- **`migrate init` with no git identity is refused before it writes** (b415), naming `git config` and saying to ask
  the person for their name and email.

## 0.40.0: a new context built by command, and the docs as prompts to the session

- **A new capability on an item takes model lines and vocabulary entries** (b387, b354): `work line --into
  <capability> --model ...` and `--term ...` keep them on the item for a capability the item itself adds with
  `work line --capability`, in the area its block names, else its own name; the lay makes `spec/model/<area>.md`
  when the context has none, and the unlay takes it out again. Nothing under `spec/model/` or `spec/vocabulary/` is
  written by hand, from `migrate init` to `work ready`.
- **A new capability is laid in 0.38's form** (b391): its file says `area:` and `specifies:` and holds no empty
  `## Terms`; `spec/index.md` keeps one `## Composition` whose `| area | kind | capabilities |` table names it in its
  area's row. An index still in the old `| capability | narrator | group |` tables is written in that form, its
  other subsections (a retired list) kept, and the unlay puts it back byte for byte.
- **`tools install` and `tools probe` in a project with no source file yet** (b388) reach the grammar tools: probe
  prints the grammar block and says the analysis tools are not probed, install installs GF, pgf, clingo and the RGL;
  a virtualenv's files are not the project's.
- **The lay writes the construct catalogue only for a line that cites a construct** (b390): a code counts as a
  citation after "uses" (or in its list), not as a backticked value such as a status `done`.
- **A fresh context's first batch** (b389): the batch brief runs the acceptance tests with `-p work_items` and, for a
  context with no step bindings or no `spec/adapters/cli.toml`, says how the first task makes the bindings, the
  program and the adapter contract, and that `work batch review` needs a remote and gh.
- **The user docs lead with prompts to the session** (b397): the [README](README.md) and
  [getting started](docs/getting-started.md) say what the person says and what the session does, not commands they
  run; the commands are in the [command reference](docs/reference/commands.md#how-the-commands-are-run). shaping-items
  sets up a repository with no spec (`tools install`, `migrate init`, the first capability by `work line`) and writes
  0.38's model lines, relations and vocabulary entries.

## 0.39.0: each operation carries its lines, the catalogues as specification, migrate init, and the docs revised

- **Each adapter contract's operation carries its business rules** (b368): `spec annotate` writes under each
  operation of `spec/adapters/cli.toml` the requirement lines that govern it (a line governs an operation when its
  trigger requests it), its refusals among them, as `requirements = ["<capability>#r<n>: <line>", ...]`; `--check`
  names a stale contract and writes nothing. `spec check` fails an operation that misses a governing line (`v_a5`)
  or holds one that no longer governs it (`v_a6`). [Adapter contracts](docs/reference/adapters.md).
- **The capability reading is renamed parsing** (b369), its construct-by-construct lines replaced by the language
  service's general behaviour: a line parsed to one meaning or refused naming why, its logical form returned, a line
  that uses a construct the construct catalogue has no entry of refused naming the construct.
- **The catalogues are specification** (b370): the construct catalogue (`grammar/constructs.md`) and the rule
  catalogue (`grammar/rules.md`) specify the language and the checks, each entry with a purpose, `Since:` and
  `Changed:` naming delivered items (or, for the 18 entries from before items were tracked, the release `0.38.0`, a
  section of this file), and its example as its test; the purposes and items are kept in
  `grammar/catalogue-entries.toml`. `spec check` holds them: `v_c1` a line naming a rule with no entry, `v_c2` an
  entry with no purpose, `v_c3` one naming neither an item nor a release, `v_c4` one naming an item not delivered.
  Checking's rule-by-rule lines are retired for general ones (a violation of an error rule fails the check naming
  the rule, a warning is named and the request completes). [The catalogues](docs/reference/design-model.md#the-catalogues-are-specification).
- **The documentation revised** (b371) around the specification's four parts (domain model, vocabulary,
  requirements, decisions), services and operations, adapters and their contracts, the catalogues and the records
  policy: the [README](README.md), [concepts](docs/concepts.md), [getting started](docs/getting-started.md), the
  references, recipes, upgrading and [the notes-cli example](docs/examples/notes-cli/README.md).
- **A new bounded context in one command** (b318): `migrate init --id <bounded context id>` writes and commits the
  context scaffold (`spec/index.md` in `language: codified-2` importing `request`, `spec/universal.md`, `spec/model/`,
  `spec/vocabulary/`, `spec/capabilities/`, `.shop/`, `features/` and `tests/scenarios/conftest.py`), refused where
  an index file or a shop directory exists. [migrate init](docs/reference/commands.md#shop-migrate-init).
- **holds-exactly in a precondition** (b309) is read by `spec logic` and `features generate`, whose scenario brings
  in a thing outside the restriction that the collection does not hold.
- **An order on a collection orders its members** (b334): "print a worktree that holds a file, ordered by version,
  in descending order" puts the `ordered` atom on the files the worktree holds, in an every box, not on the worktree.
- **Fixes**: `backlog_lines.renumber` keeps an item's model blocks (b378); the readiness bar and the batch's lay
  annotate the adapter contract on the laid copy, so an item adding service lines is no longer refused with `v_a5`
  (b379).

## 0.38.0: the domain contract

A requirement used to say how a command-line tool is run: "When the person runs `work shape` on the item, `work`
shall ...". The business rule and its one interface were one sentence, so the rule could not outlive the interface.
0.38.0 separates them, ports and adapters: the specification is the domain's (a model, a vocabulary, requirements
and decisions), and each interface is an adapter with its own contract.

- **The domain model** (`spec/model/<area>.md`): one file per area of a bounded context (core, supporting or
  generic), a ` ```model ` block of its objects with their attributes, lifecycles and relations, its services with
  their operations (parameters, the kinds of outcome, the refusal reasons), its events and actors; the structure,
  no rules. `spec check` holds it to itself (`v_m8`) and every line to it: a word naming no element (`v_m1`), a
  parameter or value an operation does not declare (`v_m2`), a requester it does not allow (`v_m3`), a refusal reason
  no line states (`v_m4`), a transition no line causes (`w_m5`) or the lifecycle forbids (`v_m6`), an operation no
  line requests (`v_m7`). [The domain model](docs/reference/domain-model.md).
- **The vocabulary** (`spec/vocabulary/<area>.md` and `shared.md`): each word names one element of the model, `-
  **shape** (verb, action) → operation backlog.shape. Frame: <actor> shapes <item>.`; a frame is word order only, the
  kinds come from the model; one layer per area, so one word may name two elements in two areas. `## Glossary`, `##
  Terms` and `## Relations` are gone (`v_t18`-`v_t20` check the entries).
- **Operations with parameters in the grammar.** A verb that names an operation is a request, its parameters after
  its object: "When the person enters a design-decision with the tier `check`, ...", "If the person enters a
  design-decision without a tier, then the decisions service shall refuse the request and name the tier." The logical
  form says `request(e1, decisions.enter, ...)` with `param` and `noparam`; `spec logic` unifies two requests by
  operation and parameters, and names every kind by its model element, qualified by its area.
- **The request pack** (`grammar/packs/request.md`) replaces the CLI pack in every context's `imports:`: request,
  parameter, service, reason, response, check; refuse, name, return, notify, complete, fail, keep. The CLI pack's
  reading (a run with its options, the run frames, the bridge) stays live beside the request reading until b356, and
  `imports: [cli]` is refused only in a context with a domain model (`v_t21`); the upgrade scaffolds one.
- **The response envelope.** Every operation answers with `{outcome, content, errors, notices}`: `done`, `returned`,
  `refused`, `passed` or `failed` (a failure of the infrastructure, `broken`, is outside the domain), its errors
  naming business references (`parameter:tier`, `item:b12`). Every command takes `--json` and prints it.
- **The CLI adapter's contract** (`spec/adapters/cli.toml`): each operation's command, each parameter's option or
  place, how each outcome shows (exit 0 or 1, stdout or stderr), the hooks and the environment. `spec check` reads
  each program's argparse (in a process of its own) and holds the two to each other both ways (`v_a1`-`v_a4`). The
  protocol driver `tests/scenarios/driver_cli.py` makes a request through it and reads the envelope back; the
  generated scenarios do not use it yet: their request steps are re-keyed to the CLI handlers, which read text and
  exit codes, until b358. [Adapter contracts](docs/reference/adapters.md).
- **This repository's spec moved whole**: six areas (specification, tracking, execution, measurement, analysis,
  upgrades), 22 capabilities by service and lifecycle, every live line reworded under a new id, the old ids retired
  with a `## Moved` table and `spec/moves.json` (old id to new id, read wherever an old id is named). U12, U14 and U15
  are U17-U19 in request words; U13 and U16 retired into design-decisions. Mechanisms left the requirements for
  design-decisions: the CLI, GitHub issues, pull requests, git as the store, the files, the hooks, the envelope.
- **`model` is `spec`**: the command checks the specification, and "model" now means the domain model. `scripts/model`
  still works for this release, with a notice on stderr.
- **Records are kept, never cited**: a new item's `source:` naming a record is refused (`v_r1`; older ones warn,
  `w_r1`).
- **The upgrade step** 0.38.0 "the domain contract": `migrate upgrade` scaffolds the model, the vocabulary and the
  CLI contract from a context's glossary, relations and the commands its lines run, imports the request pack, and
  names by file and id each line a session rewords. [Upgrading](docs/upgrading.md#0380-the-domain-contract).
- **`work line` lays model lines and vocabulary entries** (`--model`, `--relation "<object>: <phrase> → <object>
  (<cardinality>)"`, `--term "<entry>"`) into `spec/model/` and `spec/vocabulary/` with the item's lines, through the
  readiness bar and `work batch start`.

### Breaking

- **Every line in 0.37's words is refused** until reworded: a command, an option, print or exit in a line does not
  parse (`v_p1`) or names no element (`v_m1`). `migrate upgrade` names each.
- **`imports: [cli]` is refused** in a context with a domain model (`v_t21`).
- **The `--json` shapes changed.** Each command that printed a JSON object of its own now prints the envelope, the
  old object under `content`: `work backlog`, `work batch status`, `work list`, `work show`, `spec rules`, `spec
  check`, `spec logic`, `spec restates`, `spec forms`, `features list`, `features deprecated`, `features bindings`,
  `tools probe`, `tools map`, `tools tests-of`, `tools untested`, `tools refs`. Read `.content` where you read the
  object.
- **`model` is `spec`.** The alias `scripts/model` goes in the next release.
- **The generated scenarios changed**: a When is a request ("When the person shapes the item i1"), a Then the
  response ("Then the backlog service refuses this request"); step handlers keyed on a command re-key on the operation.

## 0.37.0: whole-spec faults caught before a batch, chores, new capabilities by command, and model logic's precision

- **`work ready` refuses every model check violation its lines bring** (b333, PR #69): a laid item could break the
  whole spec (a group holding statements of different conditions, v15k and v15l; a 0.29 id no group restates once a retire removed
  its group) and nothing said so until every task of the batch failed its first `work batch done`. Now the readiness
  bar runs every rule of `model check` on the copy of `spec/` before and after the lay, and refuses each violation
  the lay brings that names one of the item's groups or requirements, naming the group and the rule; v15n, which
  0.36.0's bar ran alone (readiness#r49), is one of them (readiness#r58). `work batch start` does the bookkeeping in
  its lay's one commit, so no task writes it and no two tasks conflict over it, where the repository keeps these files: a block in `grammar/corpus/spec/` of
  each laid line with its logical form, the block of each retired id removed, `grammar/rules.md` and
  `grammar/constructs.md` regenerated, and a retire that removes a group writes each 0.29 id the group restated
  under `## Dropped`.
- **`work ready` names every failing line in one run** (b305, PR #66): it stopped at the first stage with a reason,
  so a line that did not parse hid another that `model logic` could not read, and two rewordings took three runs.
  Now every stage runs over every line (the parse, `model logic`, `features generate`), each line named by the first
  stage that refuses it.
- **A chore item** (b316, PR #67): an item with no behaviour a scenario checks (docs, a skill's text, a refactor)
  could not be readied, since the bar refused an item with no requirement line. `work chore b<n> --file <path>
  --check "<command>"` writes its `## Chore`, the files its work changes and the command whose exit 0 shows it done;
  `work ready` readies it with no line. `work batch done` runs the check in the task's worktree and refuses a commit
  of the task that touches a file the chore does not name; the batch briefs name the chore in place of ids. A chore
  and requirement lines exclude each other, and a path under `spec/`, `features/` or `.shop/` is refused.
- **A new capability by command** (b317, PR #67): a reader was told to write `spec/capabilities/<name>.md` by hand.
  Now `work line b<n> --capability <name> --narrator "<who>" [--group service|guarantees] "<purpose>"` writes it as a
  block of the item, refused when the capability exists; the bar lays it with the item's lines, and `work batch
  start` writes the file, its row under `## Composition` and its feature. `model forms --check` exits 1 naming each
  file form still written by hand.
- **Directives** (b20, PR #67): a short-term direction the person gives a session was kept nowhere but a session's
  memory. Now `work directive "<words>"` keeps the words as a quote and a `live` directive, `.shop/directives/<n>.md`,
  in one commit; `work directives` lists the live ones; a new SessionStart hook shows them to every session; `work
  promote directive-<n> --to <b<n>, a decision or CLAUDE.md>` and `work drop directive-<n> --why "<reason>"` review
  one, a directive not live refused.
- **Shaping several items at once** (b346, PR #69): `skills/shaping-items/parallel-brief.md` is the brief of one
  agent per item, run in parallel when each writes only its own item, and the shaping skill says when to use it.
- **No `git stash` in a batch** (b289, PR #69): every worktree of a repository shares one stash list, and two task
  agents' stashes were swapped. The batch brief's subagent rules and the batch skill now forbid it.
- **A parked item's lines taken out as they were laid** (b324, PR #69): an item parked and then reshaped on the
  base left its laid lines in a running task's tested tree, since they were cut by the item's new text, and the
  task's `work batch done` failed. Now they are taken out as `work batch start` laid them.
- **`work line --remove` keeps a retired id** (b323, PR #68): which line retires which id was read from commit
  subjects, so removing a line whose id was reused dropped another line's `retired:` id. The item's block now keeps
  `retires:` pairs, and `--remove` takes out only the id its own line retires.
- **A state verb in a response refused as the response's** (b175, PR #66): "... `model` shall unify the
  requirement." was refused as if the verb were in the trigger. Now the refusal names the response and the verb.
- **A closing comma after an order** (b301, PR #68): "give every file, ordered by version, in ascending order, to
  the person" did not parse at "to"; only the form with no comma before the recipient did. Now both read.
- **`model logic`'s precision** (b314, PR #66; b315, PR #67; b232, PR #68): no L1 between "return a
  worktree that holds nothing" (or "holds no file") and "shall not return a worktree that holds a file", whose
  objects no worktree meets both of (b314); a clash of "print a stage whose status is `open`" with "shall not print a
  stage whose status is not `done`" found (b232); holds-exactly on a response's object whose relative clause reaches
  a second thing ("... holds exactly the files that cover the line of a stage") read, where it was `unread` (b315),
  and its scenario gets the file outside the restriction.
- **A counter-example of a count on a written thing** (b296, PR #66): "write a file that holds at most three notes"
  got no Givens a program writing too many could fail. Now its scenario brings in one note past the bound.
- **Upgrading:** a y release (decision 0092): no upgrade step. `work ready` and `work batch start` now refuse an item
  whose lines bring any violation of a `model check` rule naming its group or requirement, not only v15n's shared
  condition and trigger: fix the group the refusal names. Run `features generate`: a count on a written thing and
  holds-exactly whose restriction reaches a second thing get new Givens and scenarios to write handlers for. New
  commands: `work chore`, `work line --capability`, `work directive`, `work directives`, `work promote`, `work drop`
  and `model forms --check`, and the SessionStart hook of the directives. A repository's tests pin
  `pytest==9.1.1` and `pytest-bdd==8.1.0`, as [Getting started](docs/getting-started.md) says: with pytest-bdd 9,
  `unbuilt:` ids are no longer marked as expected failures. See
  [From 0.36.0 to 0.37.0](docs/upgrading.md#from-0360-to-0370).

## 0.36.0: migrate records the version, orders after any act, line commands, groomed ideas, and requests resolved, offered and confirmed

- **`migrate upgrade` records the release** (b303, PR #61): on a repository behind the plugin's release with no
  upgrade step pending, it printed `no upgrade step is pending` and left `.shop/plugin-version` as it was, so
  `migrate status` kept showing the repository behind the plugin. Now it writes the plugin's version, commits and
  pushes it; with the two releases the same it still changes nothing.
- **Every over a negated value in a precondition** (b310, PR #61): "While every work-item is not `ready`, ..."
  crashed `model logic` and `features generate` (and so `work ready`). Now `model logic` translates it and the
  scenario's Givens meet it.
- **`work line --reword` and `--remove`** (b14, PR #61): `--reword <cap>#r<n> "<line>"` puts a new text in place of
  one of an item's own lines, keeping its id and group; `--remove <cap>#r<n>` takes one out, its group too when it
  was the last line. Each refuses an id that is no line of the item, a live requirement's among them.
- **`spec/universal.md` written in `codified-2`** (b203, PR #61): laying an item's universal conditions on a spec
  with no `spec/universal.md` (`work ready`, `work batch start`) wrote it as `codified-1`, so its conditions were
  read in no grammar and never checked. Now it is written as `codified-2`.
- **`work decision --supersedes`** (b179, PR #62): a decision is amended by a new one that names it; the old one is
  set `superseded` and committed with the new one. A decision not accepted, or an id that names none, is refused.
- **`work line --retires <cap>#r<n> --no-line`** (b271, PR #62): a live requirement retired with no line in its
  place, its id under the item's `retired:`.
- **"Every K, ordered by ..." after any act** (b300, PR #62; b328, PR #64): an order on a printed every read only
  after a verb whose frame takes `thing`, such as `print`; "return every video from the channel, ordered by ..." did
  not parse, and with a frame naming the collection's kind it got no scenario. Now it reads after any verb whose
  frame takes K, and gets its Then of the order and its counter-example. "Every K in the Y, ordered by T" after such
  a verb reads one way, with the order on the Ks (b328; 0.35.1 put it on the Y).
- **An idea is groomed before it is shaped** (b65, PR #63): `work shape` on an idea with no shaping note under
  `## Notes` and no `--note` shaped it all the same. Now it refuses, naming `--note`, and `work backlog` prints such an
  idea with `--note` beside it.
- **The readiness bar runs v15n** (b77, PR #63): an item whose group repeated another group's condition and trigger
  went `ready`, and `model check` found the two groups (v15n) only once the lines were laid on a batch. Now `work
  ready` refuses the item, naming its group and `v15n`.
- **The merge resolves the request** (b6, PR #63): `work batch merged` set each item `delivered` and left the request
  it was taken in from `accepted` until someone ran `work resolve`. Now it resolves each `accepted` request of a
  delivered item: the request `delivered`, its resolution written and posted, its issue closed. A request not
  `accepted` is left as it is and named, and so is one whose item was accepted before 0.36.0 (it records no request
  line): resolve those with `work resolve`.
- **The things a printed thing holds brought in** (b286, PR #63): the scenario of "print a worktree that holds a
  file" said "the worktree w1 holds the file f1" with no Given of either, and an order on a collection ("a worktree
  that holds a file, ordered by version, ...") added a fourth file beside the three members. Now both things are
  brought in by a Given before the When, and the file the line names is the first member.
- **Requests' output** (b39, PR #64): `work show <request>` prints each line's reason beside its outcome; `work sync`
  records a comment that does not conform to the comment form under the record's `## Comments`, applying nothing of
  it, and so prints it once, not on every run; `work offer`, `propose`, `reply` and `turn` print the request and its
  status; `work request` takes `--from` as optional, this context its default.
- **An offer quotes lines, not files** (b40, PR #64): `work offer --capability` pasted the capability file whole,
  frontmatter, prose and given blocks too, and the glossary with it. Now it quotes each named capability's groups
  and requirements and only the terms they mention; an offer with no `--capability` posts no glossary.
- **`work quote` finds a message sent mid-turn** (b52, PR #64): a message the person sent while the session worked
  is kept in the transcript apart from the prompts, and `work quote` refused its words. Now it quotes and cites it.
- **Upgrading:** a y release, because regenerated features change for lines that read the same (decision 0092):
  no upgrade step; `migrate upgrade` now records the release even when nothing is pending. Run
  `features generate`: a line that crashed it or got no scenario now gets one, and a scenario of a printed thing
  that holds another, or of an order on a collection, gains the Givens of both things ("a file f1", "a worktree w1"),
  for which a repository with no Given of those kinds writes a handler. An item already `ready` whose group shares
  another group's condition and trigger (v15n) is now refused at its next `work ready` or `work batch start`: put
  the two groups' lines in one. `work shape` now needs `--note` on an idea
  with no shaping note. An offer with no `--capability` posts no glossary. See
  [From 0.35.1 to 0.36.0](docs/upgrading.md#from-0351-to-0360).

## 0.35.1: collections on any response's object

- **Holds-exactly with a relative clause or a negated value, and holds nothing, on a response's object** (b297, PR #59): in 0.35.0
  holds-exactly on a response's object read only a value restriction ("a worktree that holds exactly the files whose
  version is `2.0.0`"); with a relative clause or a negated value ("... the files that a session keeps") `model logic`
  and `features generate` had no translation of it. Now its only half is read for a value, a negated value, or a
  relative clause over one row or state to a thing of its own ("that a session keeps", "that do not cover a line"),
  and its scenario gets the file that fails the restriction and the Then that the worktree does not hold it.
  "A worktree that holds nothing" on a response's object had no translation either; now `model logic` reads it and
  its scenario says "the worktree w1 holds nothing". Both hold on the object of any act, `print` or another.
- **An order on the object of any verb** (b298, PR #59): an order on a collection (`order-by`) had no scenario when
  the act's verb has a frame that names the collection's kind and no frame on `thing` ("return a worktree that
  holds every file, ordered by version, in descending order to the person"). Now it gets its Then of the order and
  its counter-example, as on `print`. An order after "every K" of such a verb is still refused or gets no scenario
  (b300, b312).
- **Holds no K on a response's object** (b299, PR #59): "a worktree that holds no file" on a response's object had
  no scenario ("no Then of not"). Now its Then says "the worktree w1 holds no file", after the act that brings the
  worktree in, and a counter-example brings in a file the worktree does not hold.
- **`work ready` refuses what `model logic` cannot read** (b307, PR #59): an item a requirement of which
  `model logic` names `unread` is refused, naming the requirement, where the bar passed it before.
- **Upgrading:** no upgrade step. Run `features generate` and write the handlers of the new scenarios; `work ready`
  may now refuse an item `model logic` cannot read. See [From 0.35.0 to 0.35.1](docs/upgrading.md#from-0350-to-0351).

## 0.35.0: collections, comparisons and orders

- **`model logic` reads what parses** (b272, PR #54): only and a count over a relation in a response ("print only
  worktrees that hold a file", "a batch that holds at most three items") are translated for `model logic` and
  `features generate`, and `model logic` names each requirement it has no translation of (`unread <id>: ...`)
  instead of printing `no findings` over lines it skipped.
- **Generated scenarios that can fail** (b273, PR #54): an every or only line's scenario gets a counter-example,
  the Givens of a thing that fails the restriction and a negated Then of it, which a program that ignores the
  restriction fails. A count on what a response prints gets one thing past an upper bound, and its Then states the
  count ("`notes` prints at most three notes"); a count that restricts a written thing gets none. An every in a
  condition, and two Ks, get the Givens that meet them.
- **Exact membership, nothing, and the member's side** (b274, PR #54): "a worktree that holds exactly the files
  whose version is `2.0.0`" (`holds-exactly`), "a worktree holds nothing" (`nothing`, no thing of any kind a row
  `K | in | S` lets it hold) and "a file is in a worktree" (`is-in`, the row read from the member's side).
- **The Thens of a response's thing after its act** (b268, PR #54): `features generate` writes the Thens that
  restrict a thing the response brings in after the act that brings it in, not before.
- **Value order, comparisons and orders** (b275, PR #55; b287, b288, PR #56): an attribute's value order is its
  `Order:` or the type its new `Type: number|time|text` declares, whose values are any literal of the type. Two
  things' values compare, "the release of this repository is after the release of `migrate`" (`value-compare`) and
  "is the same as" (`value-same`), also across two senses of one word whose entries have one value order. An order,
  ", ordered by <attribute>, in ascending order" or "in descending order", on a collection (`order-by`) or on a
  printed every (`order-by-every`), is kept as one atom; two opposite orders on one trigger are an L1, and the
  scenario gets a Then that states the order, which a handler checks by a sorted comparison. An order, or an
  after/before comparison, on an attribute with no value order is refused, naming the attribute.
- **An order only in what a response prints** (b285, PR #56): an order in a precondition, in the trigger, or in an
  act under "shall not" is refused, naming the order.
- **This repository**: migration-tools' release lines compare the repository's release with the release of
  `migrate` (r77, r78, r79 retired for r81, r82, r83: b284, PR #57), so they no longer take a new id when the
  plugin's release moves on.
- **Upgrading:** no upgrade step. Regenerate the features and update the step handlers they now need: see
  [From 0.34.1 to 0.35.0](docs/upgrading.md#from-0341-to-0350).

## 0.34.1: the version reset and the Givens of a trigger's referents

- **Versions are 0.y.z until 1.0** (design-decision 0092, b264): the releases made as 1.0.0-4.1.0 are renumbered into
  the 0.y.z series, continuing the tagged 0.1-0.29 releases. y counts a large or incompatible change (past .9 to .10),
  z a non-breaking update; 1.0.0 is a decision of its own. Each section below keeps the number it was released as in
  brackets. The upgrade steps of `migrate upgrade` are keyed by the new numbers:

  | released as | now |
  |---|---|
  | 1.0.0 codified requirements | 0.30.0 |
  | 2.0.0 the workflow simplified | 0.31.0 |
  | 2.1.0 requests exchanged through GitHub issues | 0.31.1 |
  | 2.2.0 decisions and records written by command | 0.31.2 |
  | 2.3.0 work pushes its commits | 0.31.3 |
  | 2.3.1 a batch runs in one fresh agent | 0.31.4 |
  | 2.4.0 the request watch wakes on GitHub's events | 0.31.5 |
  | 3.0.0 verb frames | 0.32.0 |
  | 3.0.1 the scenario of a negated response with a recipient | 0.32.1 |
  | 4.0.0 the controlled language 4 | 0.33.0 |
  | 4.1.0 value kinds | 0.34.0 |

- **A Given for each referent of the trigger** (b263, PR #51): `features generate` writes, after the Givens of the
  While and Where parts, a Given of each referent of the trigger's event not yet brought in
  (`scripts/spec_steps4.py`), so that every instance a When names has a Given that brings it in.
- **Upgrading:** `migrate` has no translation of an old number. A consuming repository rewrites its
  `.shop/plugin-version` by hand with the table above (a repository on 3.0.1 writes `0.32.1`), then reinstalls the
  plugin: Claude Code keeps installs by version and may not move from 4.1.0 down to 0.34.1. No upgrade step.

## 0.34.0 (released as 4.1.0): value kinds, adjective or noun, and Gherkin in the full form

- **An attribute declares its values adjectives or nouns** (b257): `Values (adjective):` lists the values that read
  after "is" as an adjective or a participle (`shaped`, `in-batch`), `Values (noun):` every other (a noun, a verb
  phrase, a release: `idea`, `needs-input`, `check`, `0.30.0`); one entry may give both. `model lexicon` prints each
  value with its kind.
- **The short form only for an adjective**: "an item is `shaped`" parses; "an item is `idea`" is refused, naming the
  full form, "the status of the item is `idea`" or "an item whose status is `idea`" (construct `adjective-value`;
  `attribute-is` is the full form, which any value takes). A plain `Values:` declares neither and keeps 0.33's
  reading, so nothing that parsed under 0.33 is refused until its attribute declares a value a noun; `model check`
  warns `w_value_kind` of each such attribute.
- **Generated Gherkin is always the full form**: `features generate` writes every value step as "the status of the
  item i1 is `idea`", whatever the value's kind, and a value of "no K" as "no item whose status is `idea` exists",
  so whoever binds a step reads the attribute in it. The step's template, kind and attribute are as before
  (`GivenK_A`, `ThenK_A`); a handler that read the thing out of the step's text reads `step.subject`. Regenerate
  the features after the upgrade (`features generate`).
- **This repository**: every attribute declared; 17 lines that said a noun or verb-phrase value in the short form
  (backlog r23, r24, r28-r31; batches r27, r33; decision-tiers r14-r17, r23; pr-review r4, r13-r15) reworded to the
  full form under new ids, the old ones retired.
- **Upgrade step 0.34.0 "value kinds"** changes no file: it names each attribute whose values are declared neither
  way and each line that says one of its values in the short form, by file and id, for a session to declare the
  values and reword each line whose value is a noun.

## 0.33.0 (released as 4.0.0): the controlled language 4

- **One language, grammar 4** (b112, b240; design `.shop/records/2026-11-09-cnl-4/`): a requirement line is read by a
  grammar over GF's resource grammar library, generated per context from its glossary, and has one meaning or is
  refused (`model parse` names why: a verb's frame, a verb's aspect, two readings, a reading rule). A file says
  `language: codified-2`; the old grammar of `codified-1` is gone, and `model check`, `features generate`, the
  readiness bar and the request lines refuse a `codified-1` file, naming `migrate upgrade` (design-model-check r287).
- **The glossary**: a verb says its aspect, `(verb, action)` or `(verb, state)`: an action in a trigger or a
  response, a state in a While clause or a relative clause (v_t14). Packs of words are imported by `spec/index.md`
  (`imports: [cli, time]`): `cli` (tool, command, option, run, print, exit, refuse, name, conform), `time`, `spec`;
  a word of the context's own spelled as a pack's carries `Redefines: <pack>` (v_t16). A relation row's word is a
  preposition or a role noun.
- **The reading rules R1-R12 and the logical form** (`grammar/language.md`): what "a", "the", "no", "every", "only",
  "its", "one" and a negated clause mean, checked on every line; `model parse --form` prints a line's referents,
  atoms and boxes; `model explain <cap>#r<n>` what the other lines force with it. `model logic` reads the form (L1-L7,
  L8: a Then other lines entail); `features generate` writes the steps from it in the step grammar 4.
- **New constructs** (`grammar/constructs.md`, each a code `model constructs` checks): conformance to a named
  artifact, ordered comparison ("after `0.32.0` and before `0.33.0`"), value sets and a value's absence ("is one of",
  "has no"), the number of Ks, identity and distinctness ("another", "two", "the same"), existence, a command's
  options in the trigger ("runs `x` with the `--json` option"), the run's own things ("this K", `This:`), counts,
  modality ("may", "always", "never") and time (the time pack).
- **Example data out of lines**: a code or quoted string that names no declared constant is a parameter, bound in
  its group's given block (`w_example`).
- **`migrate upgrade` 0.33.0, "the controlled language 4"** (b161, migration-tools r61): writes each file's marker
  `codified-2`, imports the CLI pack when a line uses its words, and gives each verb its aspect where its lines
  decide it. It prints, by file and id, what a session rewords: each line grammar 4 refuses with the reason ("the"
  with no antecedent and a negated indefinite in a While clause among them), each condition (adjective) and the
  lines using it (grammar 4 reads no adjective: say the state with a structure), each line holding example data,
  each "exit with an error naming" ("refuse the command and name" says it shorter), each verb whose aspect its lines
  do not decide (v_t14), each relation row of no cardinality on of, for, with, on or in (the old check read it as
  one: write `one` where one is meant) and each term the CLI pack defines too (v_t16). It rewords no line. After it,
  reword each line it names under a new id with its old id in `retired:`; then run `model check`, `model logic` and
  `features generate`.
- **Known limits** (`grammar/language.md`, "What the language cannot say yet"; a corpus line traces `Known limit:
  #<n>`): #3 one above the highest; #6 a value compared with another thing's value; #8 a change of an attribute's
  value; #10 for each X its Y, each of the Ks, one thing counted for each of another's; #11 the outcome of the
  response's own act; #12 an option set to a value of an attribute; #13 what a command would write; #14 ordered
  choice and up to a number in rank order; #15 an adjunct of a verb's frame; #16 liveness, an answer within a time,
  history and moments in `model logic` and `features generate`; #17 a default value; #18 the ratio of two figures.

## 0.32.1 (released as 3.0.1): `features generate` writes the scenario of a negated response with a recipient

- **A negated response with a recipient gets its scenario** (b103, feature-file-tools r20): "`feed` shall not return
  the video to the caller" is written as the Then "`feed` does not return the video v1 to the caller c1" (the step
  template `ThenDoesToNot`). In 0.32.0 its group got no scenario and `model check` reported v_s3. Run `features
  generate` again, and give a consumer's `ThenDoesToNot` steps their handler.
- **No upgrade step.**

## 0.32.0 (released as 3.0.0): verb frames, parts of speech in the glossary, and verbs typed by kind

- **Every glossary term names its part of speech** (b83, design-model-check r67): `(noun)` for a kind, `(proper
  noun)` for an actor, `(adjective of <kind>)` for a condition, `(attribute of <kind>)` for an attribute with values,
  `(noun, exclusive)` for a resource and `(verb)` for an event. Plugin 0.31's categories (`kind`, `event`,
  `condition of …`) are refused, each term named with the label it is to carry.
- **A verb's entry gives its frame** (b82, r60): a `Frame:` field in the order the verb is read, its kinds glossary
  terms: `Frame: caller requests video.`, `Frame: feed returns video to caller.`, `Frame: session ends.`. `model check`
  refuses a verb with no frame (v_t11), and a condition whose definition names another kind (v_t12): a relation
  between two kinds is a verb between them. `model parse` refuses a line whose verb is missing its object (r58) or its
  recipient (r59), naming the verb.
- **Verbs typed by kind** (b84, r63): the generic verb funs are gone; each verb's subject, object and recipient take
  a noun of the frame's kind or a kind under it (`Kind of:`). A line that gives a verb a noun of another kind is
  refused, naming the term.
- **Verbs in conditions, positive and negated** (b85, r64): "a user does not subscribe to a channel" parses. **The
  passive with no agent is refused** (r65): "a channel is not subscribed" names no subscriber; the active clause is
  the one form.
- **A trigger with a recipient** (b86, r66): "when a feed returns a video to a caller", object then "to" recipient,
  the one order.
- **`migrate upgrade` 0.32.0, "verb frames"** (b87, migration-tools r25): writes each glossary entry's and each
  capability term's category as its part of speech, and prints each verb that needs a `Frame:` (v_t11), each
  relational condition (v_t12) and each requirement that no longer parses, by file and id. It rewords no line. After
  it, give each verb its frame, write each relational condition as a verb, and reword each line it names, a changed
  line under a new id with its old id in `retired:`; then run `model check`, `model parse` and `features generate`.

## 0.31.5 (released as 2.4.0): the request watch wakes on GitHub's events and starts with the session

- **`work watch --forward`** (b78, requests r57, r58) wakes on GitHub's events instead of a 60-second poll. On each
  repository the account administers, it forwards the repository's issue and comment events to a local port with
  `gh webhook forward` (the `cli/gh-webhook` extension). On the others, such as an upstream's repository, it polls
  GitHub's notifications, which cost no rate limit when nothing changed. `--every` is then the longest wait. It
  prints each comment a request does not hold and each new ask, then exits, as `work watch` does.
- **The skills start the watch with Claude Code's Monitor tool** (raising-a-request, taking-in-a-request,
  building-a-batch), and start it again after each `work sync`.
- **A SessionStart hook names the requests waiting on the other side** (b79, requests r54-r56): `request_hook watch`
  (`work watch --hook`) prints each sent request awaiting the upstream and each received one awaiting the asker, so a
  new session starts the watch. It prints nothing when every request is closed, and never fails a session start.
- **No upgrade step.**

## 0.31.4 (released as 2.3.1): a batch runs in one fresh agent, and a parked item leaves the batch at once

- **A batch runs in one fresh agent** (b55, batches r14): `work batch start` writes a batch brief,
  `batch-<n>-driver/brief.md` under the worktrees directory (never committed), and prints its path. The session hands
  that brief to one fresh agent, which runs the batch to a clean pull request (building-a-batch, step 2). An optional
  `[batch] push` in `.shop/delivery.toml` gives the prefix the brief puts on every push and gh call.
- **A parked item's lines leave at once** (b47, batches r17, r18): `work batch park` takes the item's lines out of
  `batch-<n>`, and `work batch done` runs a task's tests with every parked item's lines out, so a park no longer
  breaks the other tasks.
- **`work batch merged` and `abandon` remove the batch's folders** (b58, batches r15, r16): each
  `batch-<n>-review-<k>` folder, and the driver's brief folder.
- **`work sync` applies only the poster's side of a comment** (b35, requests r52, r53): every comment is still
  recorded, but a late comment no longer changes a delivered, refused or withdrawn request.
- **No upgrade step.**

## 0.31.3 (released as 2.3.0): work pushes its commits, requests post after they commit, and work watch

- **`work` pushes every commit it makes** (b51, b56, b57): to the branch's upstream remote, else `origin`. A refused
  push prints `not pushed: <remote>: <reason>` and keeps the commit; a push never prompts, and it gives up after
  `$SHOPSYSTEM_PUSH_TIMEOUT` seconds (default 60). A command that commits is refused on a batch task's branch
  `batch-<n>-b<j>`, naming the task.
- **A request's step is committed before it is posted** (b36): a commit git refuses posts nothing, and a post GitHub
  refuses puts the record back. When GitHub accepts a post and the commit of its URL then fails, the refusal names the
  URL. `work sync`, or the same command run again, records it without posting it again.
- **`work watch`** (b31) polls the issues of the requests not closed, and this context's own open issues, every
  `--every` seconds. It prints each comment a request does not hold and each new ask, then exits, so a session started
  on it wakes when the other side moves.
- **`work reply` and `work turn` check the side** (b30): each is refused on the side of a request that is not this
  repository's. A refused request line needs `--reason` again (b37).
- **`work line --relation`, `--universal`, `--upstream` and `--given`** (b43) write a relation row, a universal
  condition, an upstream entry or a given block onto an item, each checked for its shape.
- **The readiness bar refuses a scenario with an unworded step** (b46), naming the step. `work decision` and `work
  record` refuse an absent argument by name (b45).
- **No upgrade step.**

## 0.31.2 (released as 2.2.0): decisions and records written by command

- **`work decision`** writes a design-decision whole from its arguments (b41, decision-tiers r7, r8): `work decision
  "<title>" --summary "<one sentence>" --tier check|requirement|judgement --decision "<text>"`, with `--context`,
  `--alternatives` (text, or `@<file>`), `--source`, `--by` and `--enforced-by`. It numbers the file after the
  highest in `spec/decisions/`, rewrites the decisions index as `model decisions` does, and commits both. With no
  `--tier` it is refused and writes nothing.
- **`work record`** writes a record (design-model-check r56): `work record "<title>" --kind <kind> --summary "<the
  index row>" --body <file>` writes `.shop/records/<date>-<slug>.md` with its frontmatter, adds its row to
  `.shop/records/README.md`, and commits both. A record's supporting files, and a design's or plan's folder, are
  still written by hand (b44).
- **`model forms`** lists each kind of file a context keeps, with its path and the command that writes it
  (design-model-check r55), so a session finds the command instead of copying an existing file. `--json` gives the
  same as one object. The forms with no command yet name the plugin item that will give them one.
- **No upgrade step.**

## 0.31.1 (released as 2.1.0): requests exchanged through GitHub issues

- **A request is a conversation on one GitHub issue** on the upstream's repository (b26, requests r27-r41, intake
  r7). Each side keeps its record in its own repository, and nothing reads or writes the other side's checkout:
  - the asker asks in its own words with `work request --ask`, and the upstream answers with `work offer`;
  - the asker ends the request with `work fits`, or writes lines with `work propose`;
  - each side ends its turn with `work turn`, which posts it on the issue;
  - the upstream's person accepts with `work accept`, which writes the item;
  - `work resolve` posts the resolution and closes the issue;
  - `work sync` records what the other side posted. A comment whose block of fields does not parse is printed,
    never acted on.
- **Where the issue lives:** an upstream's bullet under `## Upstreams` in `spec/index.md` names its repository as
  `github: <owner>/<name>`. A context's own request goes on its own repository, read from `origin`.
- **Retired:** `work intake`, `work outcome --into` on an item, and `work request --lines`. `work outcome accepted`
  now parses the line in this context's grammar and names its capability with `--into`.
- **Not yet:** `work sync` applies a readable comment whoever posted it (b35). Until that is fixed, exchange
  requests only between your own contexts, or on private repositories.
- **No upgrade step.** A 0.31.0 repository needs only `github:` on each upstream it asks. A request it already holds
  has no issue, and is read as before.

## 0.31.0 (released as 2.0.0): the workflow simplified

- **One item, a backlog, batches, one review at the pull request** (design-decision/the-workflow-simplified): work is
  an item in `.shop/backlog/`, shaped and readied against the codified spec (`work idea`, `shape`, `line`, `ready`),
  built with other ready items in a batch (`work batch`), and reviewed once, by `pr-reviewer`, at the batch's pull
  request. A peer's request is taken in as an item (`work intake`). `measure batch` measures a merged batch.
- **The old workflow retired** (design-decision/the-old-workflow-retired): `work run` and its stages, initiatives,
  work-items, capability- and glossary-proposals, delegations, `work add`, `retry`, `note`, `status`, `start` and
  `delegate`, `measure initiative` and `model why` are gone, with ten agents and six skills; their capabilities keep
  their files as the record of their ids. The agents are `pr-reviewer`, `architecture-reviewer` and `trial-runner`
  (design-decision/the-2-0-agents).
- **`.shop/work/` frozen** (design-decision/the-2-0-layout): nothing writes it, and `model check` reads only the
  `source` of its initiatives and requests, as citations of observations. Live requests are `.shop/requests/q<n>.md`,
  numbered above the frozen ones.
- **`migrate upgrade` 0.31.0, "the workflow simplified"**: a 0.30.x repository is moved to the new workflow in one
  commit. It writes `.shop/work/FROZEN.md`, moves each open request of a peer to `.shop/requests/` with `git mv`, and
  rewrites `spec/decisions/index.md`. Nothing is deleted. It names each open initiative, each proposal never applied
  and each internal request not closed, to be shaped as items with `work idea`. A 0.29.x repository reaches 0.31.0
  through the 0.30.0 step in the same commit. From 0.29.x, write each scaffold's requirements and the typed glossary
  as `docs/capability-format.md` § Doing it says, checking with `model parse`, `model check`, `model logic` and
  `model restates`, then run `features generate`.

## 0.30.0 (released as 1.0.0): codified requirements

- **Requirements are written in a controlled language** (design model v5, `docs/design-model/`): the glossary of
  `spec/index.md` is typed (`- **<term>** (<part of speech>): …`) and is the lexicon of a GF grammar; every Behaviour
  statement is an EARS requirement that parses to exactly one tree, in a requirement group `[g<n>]`; a capability
  file says `language: codified-1`. `spec/universal.md` holds the universal conditions `U<n>`.
- **New tools:** `tools install` installs GF 3.12 and the pinned pgf and clingo; `model parse`, `model lexicon`,
  `model logic` (one clingo solve of `grammar/check.lp` over each requirement's facts: clashes naming both ids,
  duplicates, transitions, reachability, untriggered event obligations) and `model restates` (each 0.29 id
  restated, dropped or moved); `features generate` and `features vocab`.
- **Scenarios are generated**, not written: `features generate` writes one scenario a group, tagged `@g<n> @r<n>…`,
  and step definitions are handlers of a fixed step vocabulary. The agent that wrote feature files is gone, and so are
  `features tag`, `move`, `deprecate`, `retire`, `rebind` and `verify-moved`. `work run`'s formulate round is a script.
- **Requests are codified:** `work request` parses each line in the upstream's grammar and refuses one that does not
  parse, with a hint; the new skill `raising-a-request` writes the lines from English.
- **The 0.29 reader is gone.** `model check` reports a capability file or a `spec/index.md` without
  `language: codified-1` (`v_p0`), and `features generate` (exit 2) and `work request` refuse it, each naming
  `migrate upgrade`.

Upgrading a consuming repository from 0.29: update the plugin, run `python3 scripts/tools install`, then
`python3 scripts/migrate upgrade` on a clean tree. Its 0.30.0 step writes `spec/restated.json` (the text of every 0.29
id), turns each capability's Behaviour into a scaffold of one group per old line with `Restates:` filled and the old
text kept as a comment, deletes `@deprecated` scenarios, rewrites the old references in `.shop/work/` to
`<cap>#r<n>@0.29`, and lists what is left for a session to write: the typed glossary, each scaffold's requirements and
each open capability-proposal. Write those with `integrating-a-proposal` (checking them with `model parse`, `model
check`, `model logic` and `model restates`), then `features generate` and the handlers of the new scenarios.

## 0.29.0: glossary-proposals, delegations given late, and fewer stops from outside a work-item

- **The glossary is a target of spec work** (i46, i50, i51, i64): an integrate round's glossary entries are written as a
  drafted glossary-proposal (supervision r171, r172); an apply round withholds the terms of one the person has not
  approved (spec-integration r55); its gate asks the person to approve its terms even with no question; a question
  naming a glossary term or a glossary-proposal is left for the person under a delegation (r162, r163); a
  glossary-proposal whose apply round applied nothing goes back to an integrate round (r221).
- **A redraft keeps the ids it does not name** (i48, i54; supervision r188, r189): an integrate round that redrafts some
  of a proposal's lines keeps the proposal's other ids and terms. Before, the other ids were dropped and their scenarios,
  accepted by no work-item, failed every whole-suite check.
- **A delegation can be given after a request is raised** (i60): `work delegate` writes it in the request (requests
  r65), `work run` reads the delegation the request has at that moment (supervision r211), and a new UserPromptSubmit
  hook tells a session to write a delegation the person gives in conversation (requests r72).
- **A flaky scenario no longer stops a merge** (i62; supervision r219, r220, r222): a scenario that fails in the
  whole-suite check gets one more run, alone, and a pass lets the merge go ahead. A run with errors, or a failure that is
  not a pytest-bdd scenario, is not taken back; a refused merge's question gives each scenario's runs.
- **An answering session is not faulted for another initiative's changes** under `.shop/work/` (i63; r218).
- **`work list` and `work show`** show requests and observations no initiative names (i54, i55; requests r64), and
  `work run`'s exit names what is open (r212, r213).

Upgrading a consuming repository from 0.28.3: update the plugin and start a session. No file is rewritten; the new
UserPromptSubmit hook comes with the plugin.

## 0.28.3: a branch review that runs nothing

- **`work run` makes the branch review's runs before it starts** (supervision r154, r155): the whole suite, each
  work-item's scenarios, each check a work-item names, `tools check`, `tools size`, `features deprecated` and
  `features bindings`, at the branch's head, and gives the reviewer each one's command, how it exited and its output,
  naming the commit.
- **The reviewer is given what to read** (supervision r156, r157): the commits from the initiative's base, each with its
  work-item or none, the change less `.shop/`, and the capabilities, decisions, plans, reports and review findings.
- **The branch reviewer runs nothing and has no shell tool** (review r32-r34, role-boundaries r7): a behaviour only a
  run would show is a finding with the test that would show it, marked not run. review r9 is retired. In i42 a
  branch review took about 33 turns, 6 to 8 of them commands the sandbox refused, and re-ran every check itself.

Upgrading a consuming repository from 0.28.2: update the plugin and start a session. No file is rewritten.

## 0.28.2: answers a round cannot hold go back to integration

- **An apply round names the answers its drafts do not hold** (spec-integration r46): `initiative-round` gives them in
  its result.
- **`work run` starts a new integrate round for them** (supervision r150, r151): when an apply round gives an answer
  its drafts do not hold, the proposal goes back to integration, and no formulate round starts for it until the new
  integrate round has been applied. r140 is retired for r150.
- **A formulate round that formulates nothing because the answers change lines not in `spec/`** (supervision r149,
  r152, r153) starts a new integrate round, keeps the proposal's status and counts as the round's output, where before
  the proposal was set `formulated` with nothing formulated.

Upgrading a consuming repository from 0.28.1: update the plugin and start a session. No file is rewritten.

## 0.28.1: `work run` stops visibly on questions, and spends less agent time

- **`work run <initiative>` prints each capability-proposal with its status**, and one awaiting an answer with its open
  questions, exiting 3; before, an initiative with no work-item yet exited 0 printing nothing.
- **An initiative is not set `done` while a capability-proposal of it is neither formulated, withdrawn nor merged**, by
  `work run` or by `work withdraw`.
- **A researcher's empty file set** (no file to change) is its output, not a missing one.
- **Less agent time, quality kept** (from a measurement of 801 sessions): a branch review is started only when an
  unread commit touches the initiative's own files, not for another initiative's commits on a shared branch; a
  work-item's worker is refused `pytest --whole-suite` (`work run` runs the suite at the merge); a task reviewer's brief
  gives the merged `Commits:` and the `Suite record:`; the researcher locates the change (one run of the accepted
  scenarios, no probes); the branch reviewer runs the whole suite once.

Upgrading a consuming repository from 0.28.0: update the plugin and start a session. No file is rewritten.

## 0.28.0: one set of request commands, `work list` and `work show`, and answers that redraft

- **`work list` and `work show <id>`** (work-queue r34-r39, decision 0072): `work list` lists every initiative, request
  and work-item with its status; `work show <initiative>` gives where an initiative stands (what `work status
  <initiative>` gave), `work show <work-item>` a work-item's status and open questions, `work show <request>` a
  request. `work status` and the old `work show` are retired in the spec; `work status` still runs in this release
  and is removed in a later one.
- **Requests** (requests r25, r29-r34, r44, r45; q14 lines 1, 5-7, 10-12): one set of commands and one lifecycle for
  every request; `work request` refuses, changing nothing, a request from another asker raised with `--source` or with
  neither `--raised-for` nor `--thread`, and an asker that is not the context or product whose repository raises it;
  `--raised-for <request>` names the request it is raised for. The side that writes a part of a request is taken from
  the repository, and `work outcome`, `ask` and `resolve` refuse a side writing the other side's part. Requests between
  repositories (q14 lines 2-4, 13-16, 18, 20-22) are not in this release: they will travel as GitHub issues. Until then another
  context cannot raise a request into this repository with `work request`, which raises only as the repository it runs
  in; `work run`'s raise is the one way a request reaches an upstream.
- **An integrate round that needs an upstream** (spec-integration r44; supervision r135, r136; work-queue r39; q14 lines
  23-26): the round gives the lines of a request into the upstream named in `spec/index.md`; `work run` raises them,
  raised for the request the initiative fulfils and with its delegation, holds the proposal's work-items until that
  request is `delivered`, and `work list` shows the initiative waiting on it.
- **`model check`** (design-model-check r120, r121; q14 lines 8-9): no `v17` for a request that is part of a job-thread
  kept in another repository, and neither `v17` nor `v18` for a request raised for a request of another context.
- **Answers that ask for what the drafts do not hold are redrafted** (supervision r140-r148, spec-integration r45):
  an apply round that applies nothing because of its answers sends the proposal back to a new integrate round, given
  its questions, answers and the initiative's ledger; that round drafts the lines the answers ask for, and the ids it
  writes for another capability are added to that capability's proposal, never written over it. An apply round also
  gives in its result (`unheld_answers`, spec-integration r46) each answer its applied drafts do not hold.

Upgrading a consuming repository from 0.27.0: update the plugin and start a session. No file is rewritten. Use `work
list` and `work show <id>` in place of `work show` and `work status`.

## 0.27.0: transitions from how a session ended, and the turn of an accepted request

- **`work run` moves a node by how its session ended and what its result holds** (supervision r128-r134), never by
  the outcome word a result gives (r133). A session that ends in an error, at its turn limit or with no result
  `work run` can read is a fault, whatever its result says (r128): a work-item goes to `failed`; a round's or an
  answering session's fault is recorded under its node's `## Faults` and printed, the node keeping its status. A
  result that gives questions sends them where its stage's questions go (r129): a researcher's into the planner's
  brief, the work-item moving on to `researched`; every other stage's under the node's `## Questions`, the node
  `awaiting-answer`. A result with no question and its stage's output makes the next transition (r130); one with
  neither gets a question naming the missing output (r131). Each stage's output (r132): a researcher's file set, a
  planner's plan and file set, an implementer's commits on which the work-item's scenarios and the whole suite pass,
  a reviewer's findings, an answer, an integrate or apply round's change list, a formulate round's scenario for each
  requirement its proposal adds or changes (none for a requirement of a guarantees capability, none for a term), an
  intake round's line outcome or question on each line, a gate round's questions. So a formulate round's question
  waits for its answer whatever the round reports (q13). Supervision r3, r5, r16, r112 and r113 are removed; "fault",
  "outcome" and "stage" in the glossary now speak of every session.
- **An accepted request stays in the upstream's turn** (requests r23, r24, r7 narrowed): the delivery an acceptance
  promises is the upstream's, so `work` keeps the turn there when it sets a request `accepted`, and passes it to the
  asker when the request is `delivered`.

Upgrading a consuming repository from 0.26.0: update the plugin and start a session. No file is rewritten. A request
already `accepted` in the asker's turn stays there until it is resolved, which passes the turn to the asker as before.
Workers are still asked for an outcome word; it is kept for reports.

## 0.26.0: requests and the context loop

- **Requests** (capability requests, decision 0067): the one way work enters a bounded context. `work request <title>
  --from <asker> --lines <file>` takes one in (strict EARS lines; `--source` or `--thread`; `--delegation <text>` for
  questions a session may answer in the person's place). The upstream writes each line's outcome with `work outcome`
  and its questions with `work ask`; the asker answers with `work reply`; `work turn` passes the turn; `work resolve`
  writes the requirement and version that hold each accepted line. `work start <request>` writes the initiative an
  accepted request begins. `work delegate <request> <delegation>` writes, replaces and commits a request's delegation
  (refused for a delivered, refused or withdrawn request); a UserPromptSubmit hook tells a session, in a repository
  that keeps an open request, to write a delegation the person gives with it, in the same reply. Requests are kept as
  `.shop/work/requests/q<n>.md`.
- **The context runs without a coordinator** (decision 0068): `work run` with no initiative takes every open request and
  initiative through every transition it can: the intake round of a request, the initiative of an accepted one, its
  integrate round (drafts kept on the branch, one capability-proposal a capability, ids above those other initiatives'
  drafts hold), the gate (its questions on the proposal, or one asking for approval), answers under the request's
  delegation, the apply round (the proposal's ids rewritten from what it applied), the formulate round (a question
  sends the proposal back to awaiting-answer), drafting (deprecated scenarios listed under `## Retires` by their
  `Deprecated for:`), delivery, the branch review again after its fixes, the measurement and analysis, committed, and
  the initiative set `done` once it has a green work-item and nothing open. A round that stops does not stop the
  other nodes.
- **A reviewer's question reaches implementation** (decision 0069, superseding 0063's row): `work answer <work-item>
  --change <answer>` returns the work-item to `ready` with the findings and the answer in the implementer's brief;
  `--accept` returns it to `done`. One of them is required on a reviewer's question.
- **Sessions start from the repository's state**: `work status` prints where each open initiative stands; `work note`
  appends to the initiative's ledger, now tracked as `.shop/work/<initiative>/ledger.md` (decision 0066). The
  SessionStart hook gives a new session `work status`; a PreCompact hook logs the compaction and asks for a hand-off.
- **`measure initiative`** gives each session's round trips, tool uses, dispatches and compactions, and whether the
  request behind the initiative was internal or external.
- **`work run`** delivers a work-item whose requirements are all of guarantees capabilities; a researcher's limit is
  80 turns; `work start` commits the initiative; `work add` refuses a done initiative; `work answer
  <initiative>/<name>` names a node of one initiative.
- **`model check`** reads requests: a request's form, an initiative dated after 2026-10-23 that fulfils none, a request
  neither part of a job-thread nor citing an origin, a delivered request naming a requirement the spec lacks.
- **Skills**: `delivering-an-initiative` starts `work run` and shows what it printed; `integrating-a-proposal` and
  `formulating-features` have no small-change path: every change goes through rounds.

Upgrading a consuming repository from 0.25.0: update the plugin and start a session; accept the offered upgrade (or
run `migrate upgrade` with a clean checkout). There is no file to rewrite: initiatives dated before 2026-10-24 need no
request, and a ledger under `.shop/scratch/` stays where it is while new lines go to the initiative's `ledger.md`.

## 0.25.0: work-items side by side, answers, and guarantees

- **`work run` runs work-items side by side** (supervision r59-r63): research and plan stages of independent
  work-items start at the same time, up to `workers` in `.shop/delivery.toml` (4 where it gives none). Implementers'
  branches merge one at a time. A work-item whose `blocked_by` names one that is not `green`, in any initiative, gets
  no worker. Each stage's `session.json` records the path of its transcript.
- **Answers, not rulings** (decisions 0063, 0064): the status `awaiting-ruling` is `awaiting-answer`.
  `work answer <work-item> <answer>` (or `<initiative>/<name>`, naming the initiative) writes a one-line answer under the work-item's `## Answers` and returns it to the
  status the stage that asked started from, so `work run` takes it up again. On an awaiting-answer capability-proposal
  it writes the answer under the proposal's `## Answers` and commits the proposal's file alone.
- **Workflow capabilities are guarantees** (decision 0065, superseding 0030 and 0043): the ten workflow capabilities
  have no scenarios and are checked by `measure` on real batches.
  `--work-item` still refuses a work-item with no scenarios: deliver such a work-item outside `work run`.
- **`measure`** counts round trips, reads an empty `session.json`, Unicode line breaks in transcripts and times
  ending in `Z`. The analysis tools answer with `--json`.
- **`model check`**'s own gaps are fixed; a capability-proposal argues one capability.
- **`delivering-an-initiative`** lists a proposal's `## Retires`, and stops before drafting when the formulation
  added or reworded a scenario that no requirement of the initiative accepts.
- **`tools install` pins ruff**; `tools check` is clean.
- **Design model v4** is written in `docs/design-model/`: requests are the one way work enters a bounded context.
  `model check` still checks the v3 rules until a later release implements v4.

Upgrading a consuming repository from 0.24.0: update the plugin and start a session; accept the offered upgrade (or
run `migrate upgrade` with a clean checkout). Its step "answers, not rulings" renames `awaiting-ruling` to
`awaiting-answer` in work-items and `log.jsonl`, and `## Rulings` to `## Answers`.

## 0.24.0: work-items named by ids, and upgrades between plugin releases

- **Work-items are named by ids** (decision 0061): `work add <initiative> <title>` drafts `w<n>`, `<n>` one above the
  highest of any work-item in the bounded context, writes the title as its heading and prints the id. Every command
  that names a work-item takes the id (`work retry`, `work withdraw`, `--work-item`, `work run`'s branches and stage
  directories). `model check` prints a work-item whose file is not `w<n>.md`, and two with one id.
- **Upgrades between plugin releases** (decision 0062): a repository records its plugin version in
  `.shop/plugin-version` (none means 0.23.1). `migrate status` prints the repository's version, the plugin's and each
  pending upgrade step; `migrate upgrade` applies them, records the version and commits it all in one commit, and
  refuses on uncommitted changes. When a session starts, the plugin's SessionStart hook offers the person the upgrade
  when a step is pending, and asks for a plugin update when the repository is ahead of it.
- **The first upgrade step**, "work-items named by ids": every work-item becomes `w<n>`, numbered by initiative and
  then file name; its file and `runs/` directory are renamed, its old name kept as its heading, and its name rewritten
  in its initiative's `log.jsonl` and in every work-item's `blocked_by`, `depends_on` and `for`.
- **A researcher's limit is 40 turns** (supervision r19), up from 25: researchers that finished used 14 to 30.

Upgrading a consuming repository from 0.23.x: update the plugin and start a session; accept the offered upgrade (or
run `migrate upgrade` with a clean checkout). Scripts or skills that call `work add <initiative> <name>` now pass a
title and read the printed id.

## 0.23.1: `--work-item` keeps tests that are not scenarios

- **`--work-item` keeps tests that are not scenarios** (supervision r55, r56): the option `work run` gives every
  worker's pytest now keeps a probe file or a script's test it collects, deselects only the scenarios the work-item
  does not accept, and refuses only a run that collected scenarios and none the work-item accepts. A researcher's
  probes run again, the cause of research stages ending at their turn limit since 0.22.0
  (`.shop/records/measurements/2026-10-22-research-at-the-limit.md`).
- **Still known**: work-item names repeat across initiatives, and `--work-item` takes the first initiative's
  work-item of a name; 0.24.0 gives work-items `w<n>` ids.

Upgrading a consuming repository from 0.23.0: a worker's `python3 -m pytest -q` under `--work-item` now also runs the
repository's tests that are not scenarios; nothing needs to change.

## 0.23.0: faults settled, query output as JSON, the session keeps the gate, measurement on v3

- **Faults settled** (the 0.22.0 review's deferred findings, decision 0057): a fault decides a work-item's status
  whatever its worker's outcome; a session that exits with an error or prints no JSON result is a fault;
  `work withdraw <work-item>`; `work retry` returns to the status `log.jsonl` gives before `failed`; the branch
  review's directory is kept under `.shop/work/<initiative>/runs/branch-review/<k>/`, committed, logged and pushed,
  and not run again while only its own commit is new; a run first pushes an initiative branch that is ahead of its
  remote; a run with a `failed` work-item exits with an error naming each fault. The glossary gains fault, remote and
  work-item branch.
- **Query commands answer in their output** (decision 0058, superseding 0055): `--json` prints a query's whole
  result as one JSON object for `features list`, `deprecated` and `bindings`, `model why` and `rules`, and
  `work show`; a query that finds nothing exits successfully (`features list`, `model why`). The `tools` query
  commands follow in a later release.
- **The session keeps the gate** (decision 0059): `initiative-round` gains a `gate` job and appends to the
  initiative's ledger; `delivering-an-initiative` sends fixes through `work run` and new scenario rows to the blind
  formulator; a new agent, `trial-runner`, runs one trial and writes a measurement record.
- **Measurement on v3** (decision 0060): `measure initiative <initiative>` measures an initiative's deliveries from
  `work run`'s log, the stages' sessions and git, with `--sessions` for the sessions around them; `measure show` and
  `measure compare` read the records. The old `measure batch` is removed; `analyzing-a-batch` follows.
- **Known**: a researcher under `work run` can end at its turn limit, because the `--work-item` option `work run`
  gives every worker's pytest refuses the researcher's probe files
  (`.shop/records/measurements/2026-10-22-research-at-the-limit.md`); work-item names repeat across initiatives.
  Both are next. Until then, deliver a work-item whose researcher fails by a direct `bdd-implementer`.

Upgrading a consuming repository from 0.22.0: scripts that read the exit of `features list` or `model why` on an
empty answer now see success (read the output, or use `--json`); records written by the old `measure batch` cannot be
read by `measure show` (measure an initiative instead); nothing else needs to change.

## 0.22.0: one requirement per scenario, faults, and the lessons of a blind formulation

- **One requirement per scenario** (decision 0054): a scenario names exactly one `@r<n>`; `model check` reports a
  scenario naming more (v_s2); `features tag` replaces the requirement tag. Steps are shared in code.
- **Exits in words** (decision 0055): a line and its scenario say a command exits successfully or with an error;
  exit codes live in a capability's Implementation section.
- **Faults** (decision 0056): `failed`, `work retry`, a push check before every worker and a push after every commit,
  worktrees removed on exit, a session ending in an error or at its turn limit is a fault, results start as
  `PARTIAL`, and expected red before a merge. `work add` and `work retry` commit what they change.
- **Small work-items**: `delivering-an-initiative` gives a work-item at most five requirements.
- **The spec's language**: a glossary in which each term has one meaning (run, delivery, stage directory, status,
  outcome, result, brief, input, template, transition, failed, ...), and five lessons in `docs/capability-format.md`
  that the spec-checker and the reviewers check (spec-consistency r22-r27, review r29-r30).
- **Records**: formulators' questions, reviews, run reports and gate verdicts kept under `.shop/records/`; bulky
  data (slim transcript exports) in a separate records repository, scanned by gitleaks before every push.

Upgrading a consuming repository from 0.21.0: give its initiative branches a pushable remote and run `work run` with
your push credentials; split any scenario that names two requirements (`model check` lists them under v_s2); reword
scenario steps that name exit codes as "exits successfully" or "exits with an error"; commit `.shop/work/` before each
`work run`.

## 0.21.0: the final layout and delivery by `work run`

What changes for a consuming repository:

- **The layout.** `spec/` (with `decisions/` one file a decision, where 0.20.0 had the ledger
  `spec/decisions.md`), `features/`, and `.shop/` for work, records, scratch and worktrees. `docs/superpowers/`
  and top-level `decisions/`, `work/` and `records/` are gone; `model` reads only the new layout.
- **Delivery is v3.** Slicing, slice plans, lanes and steps, `scripts/plan` and the `slicing-into-increments` skill
  are removed, and so is the dependency on superpowers (design-decision/superpowers-not-a-dependency).
  An initiative's work-items are drafted by `delivering-an-initiative` and delivered by `work run`.
- **EARS.** Behaviour lines are EARS requirements with "shall"; `model check` reports any that is not.
- **`migrate run`** makes every mechanical change of the move in one run, or none: moves, decision files from the
  ledger, ids, `@holding` scenarios to `@deprecated`, rewritten references.
- **pytest-bdd and xdist.** The plugin's scenarios run as pytest-bdd step definitions, every scenario bound
  exactly once (`features bindings --unbound`), in parallel under pytest-xdist.
- **`tools size`.** Tracked Python files stay at 300 lines or fewer; `tools size --limit 300` lists those over it,
  and the reviewers run it.

To upgrade: install 0.21.0, `python3 -m pip install clingo pytest pytest-bdd` (and pytest-xdist), and from a clean
checkout with nothing in progress ask Claude to migrate the repository: the `migrating-to-capabilities` skill runs
`migrate run`, re-pairs what needs judgment, and stops at its one gate. Then git-ignore `.shop/scratch/` and
`.shop/worktrees/`, and give pytest a `--work-item` option or set `[tests]` in `.shop/delivery.toml` before the first
`work run`. Earlier releases' notes are in git's history of this file.
