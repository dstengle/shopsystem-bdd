---
id: record/missingmass.io/shopsystem/shopsystem-bdd/2026-12-12-backlog-epics-proposal
kind: analysis
about: bounded-context/missingmass.io/shopsystem/shopsystem-bdd
date: 2026-12-12
---

# The open backlog sorted into ten proposed epics, with the slice as the level between an epic and an item

Every open item of the backlog on 2026-12-12 (517: 503 ideas, 12 shaped, 2 ready) sorted from its title, with notes read only where the title did not settle it. A proposal: no epic is opened and no item moved. Each epic's slices are a first cut.

## Is a level needed between epic and item

Yes, one: the slice. Epic-2 holds 174 items, too many to see what is done; the epics below hold 19 to 70. i1455 (a slice is an addressable part of an epic) and b1096 (an item names a parent item) both ask for it, and i1455 is the better form: an ordered part of an epic, usable end to end, holding items, finished when they all are. The word is slice and not feature, since a feature is already a Gherkin file here. A slice is optional, for an epic that needs it. No level above the epic: the roadmap's rank orders them. The capability is no level but the other axis, the part of the product an item touches; none of the 517 items names one.

## The proposed epics

### A wrong requirement is caught before anything is built from it (20)

A line that clashes, makes another pointless, says more than was meant, reads otherwise than meant or leaves a case out is caught while it is written, and the live specification holds no accepted contradiction.

Slices: clashes and pointless lines (i1521, i1522, i1300); the line fails before it is built (i1262, i1359); wide, misread and missing cases (i1514, i1520); what the person is asked (b958, b959, b1207).

- b8 Strengthen the weak requirement lines
- b376 consistency#r26's scenario able to fail
- b403 A negated keep Then fails when its check fails, not passes on a later spelling of requested.KEEPS
- b832 product r71's scenario holds no product id, so it fails without the product id form check
- b837 drafting r106 rewords a requirement to a text other than the one the item holds
- b947 Skills for product brainstorming and bounded context brainstorming, each ending in what shaping-items takes
- b958 An only-thinking brainstorming writes its idea as soon as its open question is known, quotes the person and tells them it is kept
- b959 The brainstorming skill asks an only-thinking person about the cases and exceptions they care about, in place of 'what should be treated differently'
- b1051 A chore whose check contradicts an existing test is caught when its item is readied or its batch opens, not only by park mid-batch (batch-218 b1026)
- b1180 A requirement line may name a rule code its own item introduces: work ready catches it, or v_c1 exempts a code of an in-flight item, so the item is not returned at batch opening (b172 was)
- b1181 The six live relations with no vocabulary entry get one (bounded context.is hosted by, design-decision.supersedes duplicate, operation table.names, product actor.is called, driven port.imports, initiative.fulfils), so b186's warning can become an error
- b1182 An item that restates a model operation is checked again when another item changes that operation, so its stale restatement is caught when that item merges, not at the next batch opening (b207 after b172)
- b1207 Research: example mapping as a source for how items are shaped — compare how shaping-items and brainstorming draw out an item's lines with example mapping's rules, examples and questions, and turn what is worth borrowing into items
- i1262 work ready runs the opening's check that each line's scenario fails before the item is built, so a line that already passes is refused at shaping, not returned at batch start
- i1297 A step of the standards for core lines keeps implementation terms and statements out of them: the vocabulary marks a term as an implementation word (a product, a runtime, a transport, a command), and shaping, the readiness bar or the review refuses a core line using one (design-decision 0124)
- i1300 features generate gives an If line that takes precedence over a When line on one trigger a scenario in a state both preconditions hold, in which only the If line's response happens, instead of reading the If line as a When line
- i1359 An item shaper lays its item on a scratch copy and runs its scenarios before work ready, so a line whose scenario passes before it is built is reshaped at shaping, not returned at a batch's opening (i1275 three times, i1336, i1332, i1344)
- i1520 A builder builds scenarios: an item whose notes ask for behaviour is not readied as a chore, and behaviour said only in an item's notes is said in its requirement lines before it is ready, so that a builder is never left to find it (the person, 2026-12-12; i1514 checks the item against live lines)
- i1522 work ready shows each line of the item that an If line takes precedence over, or that takes precedence over a live line, and refuses an If line whose condition covers every case of the line it overrides, so that line could never apply (drafting r107 over r106, batch-161 review 1 f1)
- i1514 An item is held against the live requirement lines, contracts and decisions of what it changes before it is ready, by one reading on the strongest model, so that a contradiction is asked of the person at shaping and no build rests on its implementer seeing it (hidden-contradiction evaluation, 2026-12-12)

### A requirement can say what the person means, and its scenario tests all of it (45)

Grammar 4 has the constructs lines need (time, durations, order, comparison, defaults), reads each one way, and writes a scenario that tests the whole line.

Slices: time and duration; order and comparison; one reading a line; scenarios that keep the line's meaning.

- b124 The rule catalogue's labels written in the controlled language, with the vocabulary for talking about specs as a pack
- b127 Operational timing in requirement lines: within N, always, eventually, as a fixed timing slot with runtime monitors
- b174 v_t18: a declared compound that a relation row or attribute derives refused by model check, with its own line
- b189 Newest and oldest: an order over a kind
- b190 model logic reads time: comparisons of moments and histories
- b191 A necessity as a premise of every pair in model logic
- b229 features generate numbers the second copy of an every box's acts as the first's when it looks up entailment
- b270 A group's given block bound to its lines' referents: by kind and rank, a value overriding a generated one, extra instances extending the population, a contradiction refused
- b291 value-same over two unordered senses of one attribute word checked against their values in check.lp
- b294 A comparison's counter-example: the scenario of value-compare and value-same gives a second case whose values fail the comparison
- b306 Every construct of grammar 4 has a translation in each place a line is read, or is refused
- b308 Research: Gherkin and check facts as GF concrete syntaxes of grammar 4
- b320 An adjective defined by a sentence reads in grammar 4, or its term is refused
- b331 features generate does not bring in by a Given a thing a write act creates while it holds a held thing
- b336 Grammar 4: a state verb after may refused as the response's, as after shall
- b337 Grammar 4: a state verb in a response's relative clause is not refused as the response's verb
- b361 v_m4 matches a refusal reason by its kind as a word, and spec logic unifies requests with differing parameter sets
- b365 an attribute typed (version) reads in grammar 4: 'whose version is `1.2.0`', after and before by number
- b402 features generate's Given of a multi-atom 'no' box keeps the line's meaning, not 'no item whose status is ready exists'
- b427 A condition on a request's parameter: 'with a title and another checklist has the title'
- b428 A relative clause joins a negated part and a positive one ('a requirement that has the trigger and that does not use X')
- b434 spec_frames reads a frame whose fixed words end in an object slot, as grammar 4 does
- b440 spec logic's L1 never depends on a referent's name, and the flipped twins check.lp misses are found
- b527 Grammar 4 reads 'the text' in a request as the parameter given the record, not the While part's text
- b539 v_t2 counts an attribute word's entries as senses only when their kinds do not overlap
- b542 State invariants in grammar 4: a line that states what always holds between two states of things, read by spec logic as a premise
- b557 v_t13 refuses a frame grammar 4 accepts
- b558 A response's 'the K' binds the trigger's new K, not the While part's
- b560 The property pattern of a model operation line reads its outcomes part
- b562 v_m8 on a property naming a missing parameter or event, and an event line's parts, stated by lines
- b565 A Relied on by: id that was moved is resolved or refused, never passed
- b566 A forbidden response request neither requests nor states reasons
- b567 v_m4 matches a response request's refusal by operation, not by object kind
- b572 The request chain covers a request whose parameter names a thing
- b627 A count compared with an attribute's value
- b628 Set an attribute of text type to a request's parameter
- b676 A forbidden act of an operation's verb is not read as asking for the operation
- b818 A requirement can name a request's absent parameter whose name is a kind
- b884 A grammar gf cannot compile is reported even when every line's parse is kept
- b890 A line can name an earlier item when a second item appears, so parking an item can suspend its in-batch dependents
- i1232 The parser's word gaps found writing the batch graph: three and forty as determiners, digits, 'open question' lexed as the verb open, a refusal that names the wrong verb, and a fail reply accepted on an operation that declares no fail outcome
- i1247 features generate counts a fan-out's request (inside an every box) as the requester of its reply: spec_steps4_request.asking reads only top-level response atoms, so work ready refused i1243's reply lines with 'no requester of the request of implementers.build' until the port operations said 'by the driver'
- i1299 A line can say a duration (a state that holds for a time after an act, an answer not given within a time) and a default value (a thing's value while it has none), so the number is in the line and in its scenario
- i1323 Standards for grammar additions: what a new construct, word or form of grammar 4 must meet before it is added
- i1356 rc-whose-and joins as many whose clauses as a line needs, attribute and relation clauses alike (decision 0191: three or more, and whose worktree holds a file), not exactly two attribute clauses (batch-319 f3)

### Writing an item's lines takes one try (51)

The drafting commands accept every piece an item needs, undo exactly what they did, and refuse in plain words that say what to do.

Slices: a new capability; restating and moving words; refusals in plain words; an item shaped on another's words.

- b13 An item proposes a new capability or a glossary term
- b282 Dependent items share a new term: the item picked first defines it, the item that depends on it is checked over it
- b322 Laying a relation row keeps the blank line under ## Relations
- b338 work ready names a capability's groups with no scenario even when another of its lines does not parse
- b347 work decision --source refuses an id model reads as no node, a quote's among them
- b364 work line --capability gives the new capability its area and what it specifies, so its model lines and vocabulary go to that area
- b393 The request pack's words a context may want for its own told up front, and v_t16 says what a Redefines costs
- b395 An item's first line asks for its group's title instead of taking the item's
- b396 A refusal of an item named without its b names the form b<n>
- b399 An item's model lines add a parameter or an outcome to an operation the model declares, not only new elements and member lines
- b400 A fresh context's model knows the base kinds: an object kind of file, an actor and a service read without extra entries
- b401 work line --capability takes --area, a new capability's area other than its own name
- b407 A new capability's vocabulary entries with no model lines lay a model file for its area, or are refused at work line
- b408 A new guarantees capability's specifies: is written as the repository's guarantees capabilities write it
- b433 work line --retires keeps the retired group's title, and features generate refuses two scenarios of one title
- b435 spec check resolves a quote-<n> reference to a kept quote, so a decision may cite the person's words
- b493 work line --reword-term and --reword-model take the new text as an option value, so an entry starting with - needs no --
- b494 An item's vocabulary entry restates a live one, replacing it when the batch lays the item, as an item's model line restates an operation
- b498 work line --reword-model and --reword-term with the same text refused naming the model line or term, not git's nothing to commit
- b504 A given block's blank lines inside a docstring survive the lay: spec_read_given keeps them
- b505 work line --pack refuses --group and --in, and its unlay undoes only what its lay did
- b510 work line refuses a piece flag beside an option dispatched before it, and a removed universal condition's retirement
- b512 work split moves a new capability's declaration, terms, relations and model lines with its lines, or refuses naming what stays behind
- b522 work decision refuses a --source that spec check would report as naming nothing
- b651 The unlay of an area move puts a model file back byte for byte, and a test runs it
- b652 An area move's refusals carry the reasons the model declares, and r69 says no vocabulary layer
- b656 An event or an actor restated in place keeps its continuation lines
- b658 A move lay adds the imports an area's lines need for every moved word
- b661 work line --serves refuses the options it would drop
- b664 work ready names a renumbered item's refusal by the ids the item holds, not the ones the bar's copy took
- b665 work line refuses --area without --capability, naming the option
- b693 The lexicon names only kinds as kinds, and --reinstate refuses another edit option beside it
- b699 v_t16 tells a context's verb from a pack's noun, by a line, and the domain model reloads when imports change
- b714 A port import is kept while any word of the imported area is used, not only by requirement lines
- b805 work line --term warns of a v_t6 problem its term keeps even when one existed before
- b833 A term reworded to its own text is still checked against the lexicon rules
- b835 work line --term returns the entry as the item keeps it
- b843 Rewording a model line to the same text, and naming one of two terms of a word, say what they did
- b852 work line --model restates an element that holds one member line
- b860 work chore refuses a check the shell cannot parse
- b879 spec check --item renumbers the item's ids past its capabilities' before it leaves out the root's findings
- b886 A line drafted into a capability new or recodified on its item can retire a requirement of another
- b887 A split takes a line's retires pair under another capability's block along with the line
- b909 spec/index.md's title and imports and a shared vocabulary layer are written by a command
- b989 work line --in refuses a requirement line joined to a group that holds one, which work ready refuses (v15l)
- b1032 work decision refuses a check decision with no --enforced-by test, as test_decision_checks does
- b1099 shop work ready and spec parse --item lay an item's ready dependencies first, so an item can be shaped with the words of an item it depends on before that one merges
- b1115 work decision refuses a source that names nothing in this repository and an enforced_by that is not a file of it, before it writes, so a decision never fails main
- b1124 A readiness refusal says each rule's plain sentence first and its code after it
- b1144 work ready and the shaping skill agree on whether an item must be rated before it is ready
- i1321 work line takes back an operation an item withholds from the CLI adapter (--withhold's inverse), and work ready refuses a withheld operation the model does not declare, where i1295 kept a stray specification.run under withheld

### A batch runs to its end without hand repair (70)

What runs a batch under either driver (opening, amending, finishing, submitting, merging) loses no work, never blames a task for another's fault and says why it stopped.

Slices: opening says what it left out and why; amend and park; finish and submit; after the review.

- b194 An earlier item's fix that conflicts with a later item already merged into the batch
- b280 A batch awaiting merge takes more work: fixes after a clean review go through the fix loop again
- b327 A park's take-out gives back the capability file byte for byte
- b343 work batch done's chore scope check covers every commit of the task's branch, or the exception is stated
- b345 A chore task passes work batch done in a batch whose laid lines leave the catalogues stale
- b380 batch_start.unlay_lines re-annotates the adapter contract
- b382 batch start's lay annotates only the operations the picked lines govern
- b384 A batch awaiting merge takes more work: reopened to building with a reason, then reviewed again
- b385 work batch park takes out a model block that extends an existing object by removing the whole object
- b410 The unlay of a new capability reads the old index from git only when the lay converted it
- b425 A fix an earlier task's done needs because of a later task's laid lines reaches that task's branch (a chore task cannot hold it)
- b432 work batch start's pick does not crash on a stale grammar 4 context
- b495 The review limit is a setting of .shop/delivery.toml ([review] max_lines), not a constant
- b497 work batch start's rule check names the items' group ids too, as the readiness bar's does
- b499 work batch amend keeps an operation an item's model line restates identically, as park does
- b506 A failed work batch amend cleans only what its relay changed, or is refused while the batch worktree has uncommitted files
- b508 work batch review of an awaiting-merge batch refuses a commit since the last review that is no base merge, and marks the pull request draft again
- b509 work batch review's conflict refusal names the items with git merge-tree -z and treats any other exit as a git failure
- b511 work batch amend keeps an item's operation tables as the task's branch corrected them
- b513 work batch merged and abandon remove the batch's rerun files
- b514 work batch done runs tools check beside the tests, so a lint failure goes back to the task, not to the review
- b517 A chore check that sets HOME finds the developer's user-site pytest
- b519 work batch amend in the fix loop cites the finding, and the merge keeps no id the item's branch built
- b662 work batch amend unlays an item over the batch's base
- b708 The batch brief names a guarantees capability's marked script tests
- b718 A park or unlay regenerates the features and corpus blocks the lay's model change reached
- b720 The poll's conflict check and the lay's corpus rewrite stay cheap as batches grow
- b752 A feature generator that stalls after its first run refuses at once, and a refused park removes only what it made
- b806 work batch done runs the rule catalogue and module-map tests when a task adds a module or changes a rule
- b822 work batch amend writes the rule catalogue with the batch's own scripts
- b823 work batch done takes a done task that has new commits since it was done
- b836 work batch amend writes the catalogues with the batch's scripts
- b878 The batches service's lay and prepare go through the specification service's apply, so an unresponsive feature generator is its refused reply
- b891 A ready item whose every dependency is delivered or allocated in the same opening is allocated to the batch
- b892 A task's changes kept at submit are its own commits', not another in-batch item's merged into its branch
- b893 The batch's specification rebuilt at submit has its features written by the batch's own generator
- b895 A done task can be done again after a fix that a refused submit asked for
- b896 A hand edit of a feature is refused at finish even when its commit takes an amend's subject
- b897 A dependent's workspace takes its blockers' lines as their tasks last applied them
- b904 An amendment keeps a task's corrected adapter entry
- b917 work batch merged removes the batch's local branch, as the tutorial says
- b919 A batch can widen a chore's files when a test outside them must follow the chore's change
- b923 A building batch takes a base fix in spec/ that came after its fork
- b932 A batch whose driver ended with a task running is seen: work batch status says since when no task, commit or command has moved it
- b950 A line says how a [review] checks command that names .venv/bin, or sets a variable first, is run in the worktree
- b951 An empty quoted PYTHONPATH in a chore's check leaves no empty path entry
- b1034 The batch brief carries the person's live directives, as the parallel shaping brief does
- b1037 work batch merged refuses a bare batch number with 'there is no batch 215' though the folder is .shop/batches/215; take 215 as batch-215 or name the form
- b1065 A folder inside a linked base checkout is not taken for a task's worktree: removing a leftover workspace never force-removes the base checkout
- b1066 work batch start's refusal of an unclean specification names the layout's spec and features folders, not the literal spec/ or features/
- b1068 work batch done reads a task's kept changes relative to the context folder within the task's worktree, so a layout path is refused in a context folder below its repository's top level
- b1116 work batch review rebuilds spec/ from the base the batch forked from the current base, so a merge of a corrected base into a building batch is not reverted without a word
- b1118 work batch done runs, or work batch review names apart, a failure already on the base, so a task is not sent to fix what the base broke
- b1120 work batch start's check for somewhere to share the batch accepts a context whose [batch] push command needs no git remote
- b1129 work batch review holds a fix commit to its chore item's files, as work batch done holds a task's commits
- b1135 The batch brief tells each implementer that paths come from plumbing/layout, so done does not refuse a task for it first time
- b1136 The batch brief's acceptance command runs the task's worktree scripts, not the base checkout's, so a changed handler is tested as built
- i1219 An item over about 700 changed lines is split into two before its batch, so no batch costs over 4.00
- i1238 work batch review's merge of a task branch that merged another in-batch item's branch adds that item's lines a second time on a rebuilt path: batch_merge._kept takes the branch head as theirs, so lines the branch took in by the merge, in another order than the rebuild's, are merged onto the rebuilt file again (batch-281: i1236 holding i1230's g49, g50 after g51 gave parsing.md two g49 and g50)
- i1242 work batch start names each ready item it leaves out for a dependency not delivered, and that dependency, in place of a bare 'no batch started'
- i1296 work batch abandon takes a batch awaiting merge that the person decides not to merge, closing its pull request and keeping its branches
- i1303 A withdrawn dependency no longer blocks its item: the backlog and work batch start read a dependency on a withdrawn item as settled, as a delivered one
- i1304 work batch start that picks nothing names why: each ready item it passed over with its reason (blocked by an item, failing the bar), not only 'no batch started'
- i1315 A chore replaced on an in-batch item reaches its task: work batch resume and work batch done read the item's chore files, and the task's brief is rewritten, where batch-306's brief kept the 8 paths of the chore before it was widened
- i1324 work batch done's refusal of a failing chore check shows the check's own output, not an empty block, when the check pipes a command's text into grep -q: it reruns the check's first command unpiped, or the chore form keeps the command and its expected outcome apart
- i1349 work batch start leaves out an item that depends on another item of the same batch, or orders it after that item, so a change the others rely on (b1185's changelog entries) lands first (batch-315 took i1336 and i1341 beside b1185 though both depend on it)
- i1350 A fix commit that edits a task's changelog entry after the first review is gathered again, not refused as a modify/delete conflict against the entry the batch branch removed (batch-315 f4)
- i1353 The review brief's runs include the batch's own scenario runs at Head, so a reviewer sees whether the batch's new and changed scenarios pass (batch-316 f2)
- i1354 work batch status --json computes the conflicts and kept changes of the read object form only when asked for them (or caches them by head), so every status call does not run git merge-tree for each pair of tasks and git log for each task (batch-318 f2)
- i1446 work batch review opens its pull request with a title of at most 256 characters, the batch's item titles shortened to fit, where gh refused a longer one (batch-356)

### The test suite is fast, and a failure means a fault (59)

No test fails by load or chance, each check runs once a round, and the whole suite's time stays flat as the specification grows.

Slices: flaky tests; what runs when (b1190 first); time of the suite; grammar caches.

- b325 A readiness_bar test of an item whose only piece is a retired id
- b326 A test that 'every K, ordered by T' reads one way when K and its members both carry T
- b350 Grammar 4's caches stay bounded: compiled grammars and parses unused for a while are pruned
- b352 A pass/fail parse of lines: refused or not, without the hint
- b353 Scenario steps reuse the requirement's parsed noun phrases and frames, not rebuild them from the logical form
- b372 Scenarios for the parsing refusals reading's retirement left uncovered
- b377 Restore a test of the ready items in the readiness lay
- b412 tools check runs ruff and vulture over this repository's Python files, not 'nothing to check'
- b424 check.lp's pairing of two lines on one trigger by compatible kinds tested on a set clash across different kinds and one across compatible sub-kinds
- b436 The live features generate --check timing test measures CPU time that a 32-worker suite still inflates past 5 s
- b438 Grammar 4's Context compiled with --optimize-pgf, its sequence table re-sorted case-sensitively, and every subtree linearized from the whole tree
- b447 A narrow parse key: content-derived fun names and a literal callback keyed by the line's own words, so a lay re-parses only the lines it can reach
- b469 test_bound's every-scenario-one-test check back under the suite's 10 s ceiling
- b500 tools check reads the default base from the repository's top level and falls back when main does not exist
- b520 requests' "has the thread" Then checks a thread a Given bound, not one it binds itself
- b535 A test shows work batch done, review and start record their timings
- b537 batch_templates' copy of a template does not fail when the template's files change under it
- b568 A plural response request is refused end to end in a parse test
- b570 Entailment's request-following stays bounded and within its time budget
- b653 test_only_the_windows_requests_count fails when it cannot copy from its shared template
- b655 A relation to an imported pack's kind is a lexicon row a test shows
- b670 A test of batch_pick with an item past the review limit that fails the readiness bar
- b671 test_a_watch_that_finds_nothing_ends_after_its_waits fails under the full suite's load
- b679 A job's own extra keys are kept on a second spec job, checked by a test
- b684 The assign and plays refusal Thens check that nothing was committed and that the exit is no usage error
- b717 A batch template copied for a test is not raced by another template's copy on the same worker
- b786 batch_reached's provider pathspec is tested at a contract's real depth, provider/<id path>/<version>/contract.toml
- b791 batch_templates copies a worker's template without a race when two tests copy it at once
- b820 A script test drives a job statement whose situation holds a comma
- b885 The parse footprint replay test runs over this repository's own spec history
- b926 relocated()'s catch-all in the migration Then handlers passes a change of any file it has no reading for
- b953 tools size answers refused, not failed, when it could not run
- b968 The timing test of model logic on the live spec holds again: it takes 4.8 s against its 2 s limit, and the default run leaves it out
- b1036 The layout rule of tools check reads the working tree, not B, for a two-dot --base A..B (batch-215 review 1 observation)
- b1040 test_model_logic_on_the_live_spec_is_fast fails alone on main: spec logic takes 4.2 s of its 2 s ceiling
- b1054 test_check_scale's time bound is 16x one copy, which a square of four copies (16x) meets; four copies take 10-12x one on an idle machine, so the check's time grows faster than its rules: find why
- b1083 test_batch_brief.py::test_a_parked_item_is_not_in_the_brief fails now and then in the full suite: batch_templates copies a template whose origin.git objects are missing (shutil.Error)
- b1113 The zstd branches of the GF package unpacking (compression.zstd, the zstd program, the zstandard wheel) are each covered by a test with a data.tar.zst package
- b1172 test_batch_brief::test_the_first_brief_gives_every_requirement_of_its_items errored once in the full suite before 0.54.0 and passed alone: find what it shares with another test
- b1173 tests/scenarios/test_directives.py's scenario a session that starts with more than ten live directives is told the directive review failed once in five full parallel runs after 0.54.0: find what it shares with another test
- b1184 features generate --check takes less CPU time on the live repository, so its budget need not grow with the spec
- b1186 work batch done runs a task's own acceptance tests and the tests its change touches, not the whole suite; the whole suite runs once, on the merged branch at work batch review
- b1190 A comprehensive review of how this repository tests: what each layer of tests checks, what runs where and how often (done, review, release), the full suite's time and its timing tests, kept as a record whose recommendations become items
- b1196 Every refused done or review run keeps its failed test ids and first error lines after a later run passes, so a flaky test can be traced across batches
- b1197 The timing tests run at release or after a merge, reported but not gating, so a regression in them is seen
- b1198 Each live-repository check runs once per review round: the suite and the review checks do not repeat features generate --check, spec check or the check decisions' tests
- b1199 pytest's default options select tests only by marks that exist
- b1201 A work subprocess imports only what its command needs, so the suite's 2000 work runs and the batch flow's commands spend little CPU on imports
- b1202 No single test runs longer than about 10 s in the full suite, so the parallel run is not held up by a long tail
- b1203 The budget tests run against a known cache state and the user's shopsystem cache is kept within a size
- i1220 A batch's opening reuses the grammar 4 its item's readiness check compiled, so an item with new vocabulary opens in under 60 seconds
- i1237 Recent batches take longer and load the CPU: analyze batches since ~275 for what crept in (test suite time, checks, workflow steps, background processes)
- i1250 A test handler a capability's scenarios hook on a Given word (batches_handlers_driven_review's GivenK keys) never shadows the handler another feature reaches the same word by: 'workspace' is still keyed there and read as 'worktree' elsewhere (batch-286's judge fixed 'kept change')
- i1251 work batch done's reached tests take no longer than work batch review's whole suite: a task that touches batch modules reaches most of tests/scripts, and its done run outlasts the review
- i1254 batches_handlers_driven_conflict's g273 handler reads a refused work batch review by its outcome line, not by a non-zero exit, so it holds when review exits 0 on a refusal as decision 0156 says
- i1269 No test, probe or agent run writes git config into the shop's own repository: a git command for a scratch repository runs only where that directory is its own repository
- i1322 test_handoffs::test_a_handoff_handed_off_keeps_the_summary_the_live_directives_number_and_both_plugins failed in batch-307's full suite and passed alone: find what it shares with another test (as b1173 for test_directives)
- i1351 shop features test reads pytest's usage error (exit 4) as refused and exits 0, as decision 0156 says of bad usage, keeping 2 and 3 broken (batch-315 f6)
- i1454 test_handoffs::test_a_handoff_handed_off_keeps_the_summary_the_live_directives_number_and_both_plugins failed in batch-358's whole-suite run and passed alone: find what it shares with another test

### Shopfloor is several bounded contexts whose batches run in parallel (25)

The codebase is split where it pays, each context with its own specification, tests and batches.

Slices: the research (i1528) first, then: packages with import contracts; the language toolchain; batches of several contexts at once.

- b24 Move the design model's ownership to shopsystem-knowledge
- b577 The language toolchain as its own bounded context
- b613 A published contract per hosted context
- b616 A scenario world per hosted context
- b623 A context's model kind accepts only port or nothing
- b774 The registry area's modules are a package kept apart by its own import-linter contract
- b775 The measurement area's modules are a package kept apart by its own import-linter contract
- b776 The analysis area's modules are a package kept apart by its own import-linter contract
- b777 The execution area's modules are a package kept apart by its own import-linter contract
- b778 The tracking area's modules are a package kept apart by its own import-linter contract
- b779 The specification area's modules are a package kept apart by its own import-linter contract
- b789 spec coupling reports a same-stem clash whose files all belong to one area as a coupling to that area
- b867 This shop is converted to a product
- b901 Execution's modules are a package that imports nothing of the specification area but spec_apply and spec_apply_check, kept by its own import-linter contract
- b949 The main checkout of a worktree is found by one plumbing helper, so analysis does not import execution's batch_git
- b1012 Shopfloor's modules are named for what they hold: backlog in place of tracking, activities in place of execution, and a record module
- b1013 The messaging context: mailboxes, typed messages in threads, and a file adapter
- b1014 The execution context runs a graph of activities, the batch its first graph, in place of the batch driver
- b1015 The observation context keeps telemetry and status from the notices sent to its mailbox
- b1016 The user experience context: application services over messaging and observation, run in the product shop
- b1019 A hosted context renamed keeps its former id path readable
- b1020 Shopfloor moves from the shop's root into a project folder of its own
- b1027 Batches of several contexts of one shop run at once, their branches named by context
- b1028 An item depends on another context's item, and a session at the shop's root works every context's backlog
- i1528 Research: the benefit of splitting the shop's codebase into multiple bounded contexts, for parallel batches and a smaller full-suite test run for each bounded context

### The shop's logic runs behind any adapter: CLI, library or MCP server (18)

The core answers operations in process, and the CLI is one adapter of several.

Slices: old option readings gone; the library adapter; the MCP adapter; shop's command tree.

- b241 An artifact registry: each artifact's schema type, file, conforming kinds and fields declared once, checked, its fields read in as attributes and relations, conforming and non-conforming instances generated for scenarios, model forms as its view of the plugin's own files
- b356 the old run/option reading deleted: every fixture and test line in request words, then spec_lf_option, the CLI pack's run frames, WhenRuns and the bridge removed
- b357 Every command calls its core function by business name and gives structured content, beyond what a scenario requests
- b358 the scenario handlers keyed on the operations: requested.legacy's re-keying replaced by handlers keyed on (WhenRequests, <service>.<operation>) that drive through driver_cli and check the envelope
- b359 storage mechanisms out of the domain model and the lines (kind of file, review folder, the interpreter's paths)
- b360 restate the behaviour ten lines dropped as the --json shape carried
- b362 the envelope's errors name the business reference, and a store failure is broken, not refused
- b366 data schemas made from the domain model and the HTTP adapter's OpenAPI document checked against it, as plugin commands
- b426 A core driver runs the generated scenarios against the service's operations in process, not through a port adapter
- b541 Research architecture description languages (CALM, ArchiMate, C4, UML) to bridge the core and its implementation
- b633 The CLI adapter contract names shop's commands and the old names go
- b649 The CLI reorganized as shop <noun> <verb>
- i1245 spec compile's Mermaid option is spelled --format mermaid, not --Mermaid-format taken from the model's parameter name
- i1410 A library adapter: each operation the CLI adapter contract exposes is called in-process by its parameters' names and answers the response envelope, sharing the command handlers (i1408)
- i1411 An MCP adapter over the library adapter: one tool per exposed operation, its schema from the domain model's operation (i1408)
- i1412 A command handler returns its Response and prints nothing, printing being the CLI adapter's, applied file by file as work touches each handler (i1408)
- i1447 Command is used only in its hexagonal sense, one specific request through a port: every requirement line, vocabulary term, doc, skill and prompt that says command for a CLI program's invocation is reworded (lines retired and replaced, never edited in place) (decision 0194, quote-261, directive-30)
- i1448 Brainstorm and rework the system into core logic with driving and driven adapters, so it runs as a CLI, a library or an MCP server alike: the logic now reached through shell invocations (work batch route, cli.toml, the graph's read bindings, the shop's subprocess calls) moves into the core behind ports, each way in a driving adapter and each outside component a driven adapter (decision 0194, quote-261)

### Contexts and providers work together through contracts (26)

An adapter's specification stands on its provider's and parent's contracts without restating them, and a change or a gap in a contract reaches whoever relies on it.

Slices: no restating; contracts checked; gaps and changes become requests; an example of two contexts.

- b5 Withdraw a request whole, and the asker's own withdrawals
- b534 A term proposal is told from a requirement line by the step that kept it, not by its prefix
- b546 Outcome checks for port requests, long-running processes and sagas
- b551 An adapter spec shows each port line it realises is met
- b552 A gap in an upstream's contract becomes a drafted request
- b553 An upstream's change names the port and core lines it touches
- b554 Stubs generated from contracts
- b555 Every adapter of a port passes the port's conformance scenarios
- b556 Docs and a two-context example of contracts and adapter specs
- b625 v_m4 on a port operation is met by a core line on its refusal
- b634 The bound check reads who gives an outcome, and every outcome kind it can handle
- b639 spec obtain says when an adapter spec's pin overrides the version asked for
- b659 A provider pinned with no version reads its latest contract by version order
- b723 spec publish with no version raises the highest kept version, and obtain checks the upstream's host before the adapter specs
- b753 A deregister that fails while spec obtain compensates does not hide the registry's refusal, and the deregister port operation's done outcome is handled by a core line
- b976 An adapter spec, the provider operations it uses and its adapter decisions are written by a command
- i1307 A provider's contract names the standard it cites, its version and each clause relied on in keys of its own (decision 0187), not in TOML comments and its terms' text
- i1308 A realisation line of an adapter spec requests its provider's operations from the provider's contract, without the adapter restating the provider's service and operations as a module of its own model
- i1309 An adapter spec reads the model and vocabulary of the port it realises from its parent context, without restating the port's service, operations and objects
- i1310 spec lexicon --check names a word an adapter spec's own vocabulary repeats from its provider's contract terms or its port's vocabulary, as it names a word repeated from a pack
- i1311 spec trace names, under an adapter spec's row, each realisation line that answers the port lines the trace reaches, in the order the trace reaches them
- i1312 spec context declares a third-party provider of a product with its own id (bounded-context/<its domain>/<path>, such as the file system's), not only one under the product's id
- i1325 A provider module an adapter spec restates holds only the operations its realisation lines request, without v_m7, v_pb1 and v_pb2 asking a line for each operation the contract has, so a contract's operations need not be split into one line per outcome
- i1326 spec check names an adapter spec whose provider is its own parent context and says the contract must be written by hand, and spec obtain or a command writes that contract from the parent's cli.toml
- i1327 features generate writes a scenario for an adapter's realisation line whose trigger is the reply to the port's own request, where it reports 'no requester of the request of graph runner.run a reply is on'
- i1365 An adapter's spec and its adapter decisions are written and checked against decisions 0115-0124 before its code: where each business decision (a precondition, a refusal's repair) is taken is settled in the spec first, never described after the code as adapter decision 0001 of the LangGraph adapter was (quote-253, decision 0193)

### A new user gets to a first delivered batch, and upgrades without surprises (53)

Setup works on the platforms people use, the docs show what really happens, and an upgrade names everything it leaves.

Slices: platforms and setup; docs that are run; upgrades; the release script.

- b249 raising-a-request teaches every binding of a bare "the K" that R2 allows
- b253 The tour follows a feature not yet built
- b254 Commands reference: every refusal's first word
- b255 Recipes show what their examples stand on
- b335 commands.md and troubleshooting.md catch up with batches 41 and 42
- b342 The docs' model forms listing checked against model forms' output
- b404 docs/tour.md and docs/how-it-works.md run the scenarios with -p work_items, as the batch brief does
- b405 tools probe with an explicit --python that does not run says so, in a project with no Python file too
- b406 A fresh context's setup installs the analysis tools once migrate init has made it a Python project
- b525 docs/recipes.md: work watch's sample output with the new comment endings
- b667 The refusals' remaining run hints say shop's commands
- b685 spec assign's docs say what it checks: a job assigned to a bounded context, not yet one whose capabilities serve it
- b817 features generate and features vocab show their positionals readably
- b819 A positional's readable metavar reads as one argument in usage
- b908 Getting started's step bindings match the generated feature, as the tutorial's do
- b910 A docs console check reads a --term value that starts with a dash
- b916 The tutorial's file-for-file claim matches the example, or the example gains spec/universal.md, .gitkeep and tests/scenarios
- b924 tutorial_hook check and start refuse with a message where there is no tutorial state
- b954 spec logic tells a broken import of the plugin's own from a missing tool
- b955 The refusal without clingo names the interpreter in its envelope, and a test holds it
- b1090 After the session makes .venv for an externally managed Python, the SessionStart hook and spec parse find the grammar wheels there, so the hook stops asking for an install that is done
- b1101 The grammar tools install on macOS (arm64 and x86_64) and Linux arm64
- b1102 Getting started says how long a first batch takes and roughly what it costs, from a measured trial
- b1104 Getting started says what setting up does in a repository that already holds code, and a first item's shaping reads that code
- b1106 The notes example keeps its step bindings and passes pytest as kept
- b1128 The README pitch test finds each output block right after the lines it shows, not anywhere on the page
- b1131 The platform note gives a way that works whole: a devcontainer, since a hand-built GF leaves pgf and gf-rgl missing and the note repeats at every start
- b1137 The commands reference's Hooks table lists every hook hooks.json runs: tutorial_hook status and tools probe --hook among them
- b1145 tools install and probe in a repository with no Python file print the grammar block first and the analysis-tools notice after it, worded as expected
- b1147 When the person has said nothing of what they want built, setup asks for one sentence of it before proposing the context's id and purpose
- b1192 A friendly but knowledgeable persona critiques the user experience periodically, and each critique's findings become items
- i1313 The docs tests read a provider's lines pasted in a trace in that provider's grammar, so a page shows the provider's lines whole and an example README can show its adapter spec's realisation lines
- i1314 docs/internals-tour.md's keep-notes trace of the notes example shows the file system's lines that batch-306 added to the example's traces
- b102 Each requirement names the plugin version it was introduced in
- b409 Converting old Composition tables reads capabilities from the area subsections only, an area heading's area where a file has none
- b646 An upgrade rewrites only the commands of a console fence, not its output
- b857 The 0.45.0 upgrade report names a line grammar 4 raises an error on under its id, keeping the others' refusals
- b858 The 0.45.0 upgrade report reads the lexicon once for all its term notes
- b937 An upgrade leaves a shop command split over continuation lines as it is, adding no second shop
- b938 An upgrade names a rewriting it cannot read, in place of a traceback, when a program of the plugin is unreadable
- b939 An upgrade names an old command whose subcommand is a variable or quoted, which it leaves as it is
- b965 The spec/modules upgrade sees relative links and paths joined in code, and leaves no emptied nested folder
- b967 migrate upgrade names a missing .shop/plugin-version instead of an Errno 2, in a bare ledger repository after migrate run
- b969 A hand-written .shop/plugin-version of two parts, such as 0.45, reads as that release's .0 and not as before it
- b1001 A file of an adapters folder that is no adapter spec is named when it relies on the old modules folder, and the From 0.46 to 0.47 notes list what the step leaves
- b1038 spec_preview misses a nested spec folder's sibling files (spec = "docs/spec") (batch-216 review 1 observation)
- b1039 model_rules.implemented raises when the plugin's home comes from CLAUDE_PLUGIN_ROOT (batch-216 review 1 observation)
- b1057 The upgrade steps that run inside an adapter spec read spec/model at its default path; an adapter whose moved spec folder holds an old model folder is refused, not migrated (batch-220 b1044)
- b1058 shop_frozen.WORK and migrate_upgrade_simplified.WORK still join the default layout's .shop/work onto the root; the frozen requests read the context's layout but the initiatives and marker do not (batch-221 review 1 f2; the readiness read count of spec/index.md limits shop_frozen)
- b1071 migrate upgrade on shopfloor warns its tests/scenarios/conftest.py is of neither scenario conftest form since the move (b1020): give shopfloor's conftest the form, or let the form find the plugin's scripts by the layout
- b1087 release/publish.py pushes only the tag of a version older than the published main, and names a failed fetch as a failed fetch, not a non-fast-forward
- b1088 release/publish.py's refusals exit as decision 0156 has a refusal exit, or a decision says why the release script differs
- b1152 The plugin's data and cache folders and its environment variables carry the name shopfloor, with an upgrade step moving what the old names hold

### The person sees what the shop is doing, what it costs, and can steer it (31)

Every thing is shown by a readable name, epics show their parts and progress, reports and directives are handled by commands, and a batch's figures can be trusted.

Slices: slices (i1455, b1096); slugs (i1529); reports of users; figures of a batch; research and experiments.

- b50 Manage CLAUDE.md with tools
- b64 A shopsystem TUI: see the state of the system and take actions
- b528 work record --about: resolve a node by its file, not a full spec read, and a test of an unheld item or batch id
- b529 work record names a design to file and a design to file a plan in by two options, not one
- b975 A shop health check fails when the shop keeps no product file
- b1053 The SessionStart directives hook shows a context's own directives inside its folder and the record context's only at the shop folder, and says why when the shop file's record cannot be resolved
- b1069 work directive refuses words that are a subcommand's name alone (list, show), naming the command meant (work directives), so a slip does not record a directive
- b1070 An item done outside a batch (a move a batch cannot make, b1020) is delivered by a command naming the pull request that carried it, so it does not stay idea
- b1096 An item names a parent item, the backlog shows each parent with its children and their progress, and a parent is delivered once every child is delivered or withdrawn
- b1146 work link report reads a report's marks only from the plugin's own comments, and commits the item before it posts, so the two sides never drift
- b1149 A report closes only when every item it lists is delivered or withdrawn, whichever item moved, and batch start posts the reports' entries after releasing the batch lock
- b1153 The report review commands are safe on a partial GitHub failure, list every open report no item names (past 200, saying so), and are tested on items that are not open
- b1193 work promote --to CLAUDE.md finds the CLAUDE.md of the shop's root in a shop layout, not only one in the bounded context's folder, and --to takes a decision's number as work decision --supersedes does
- b1204 Reviewing the issues a context receives is done by shop commands: one lists the open issues no item, request or quote claims, across the plugin's repository and this context's own, with each issue's author, date, title and body, and others take one in, answer it or decline it, so a session never starts from an issue's JSON
- i1227 work batch start leaves out the ready items of a draft epic, as it does an idea's: a draft epic groups, only a started epic's items flow
- i1234 A research item is closed by the record that answers it: work deliver takes an idea or shaped research item with --record, so a started epic's flow does not keep asking to shape research that is done
- i1301 A report closed by its items' delivery is told the release that ships them: the release posts its version on each report closed since the last release, or work answer report answers a closed report
- i1363 work show reads a record by its id or its date-slug, and lists the records whose title holds given words, so a session reads a record through shop rather than ls and cat (quote-251)
- i1455 A slice is a term of the model and an addressable thing of an epic: an ordered, end-to-end usable part of the epic that holds items, so a slice is opened, its items joined and listed, and its merge known, as an epic's are today
- i1529 Every titled thing has a slug, so that its id can always be shown with the slug
- b19 Tune telemetry and the PR review on real batches
- b536 measure batch gives no test time, not 0 seconds, for a batch with no recorded test runs
- b925 A trial-runner's record takes this repository's measurement id and names the trial's target in about:, not the target's context id
- b974 A batch's measured cost leaves out the agents that shape other items while it builds (batch-199 counts 5 planning sessions, 7.09 of its 10.97 dollars)
- b1035 spec check fails on the b906 tutorial-walk measurement record, whose id names the fixture's context (v10c and a file problem); a trial's record is about this context
- b1080 batch reviewed finds the reviewer's transcript in the project directory of the shop's root, as measure batch does, not only the context folder's
- b1081 measure batch reads transcripts of the batch's window from both the context folder's and the shop root's project directories, so one stray session in the context folder hides none at the root
- b1126 measure batch counts a dangling transcript link as unreadable, not as a transcript found
- b1150 A measurement record is written by a command that gives it a name the record check accepts, so a trial runner's record never fails spec check
- i1360 Skills to run a spike or an experiment (a simulation of a path with scripted agents, a side-by-side trial on real agents), each kept as a record and its findings shaped as one wave, and a threshold, set by a design-decision, for when work is simulated or tried first instead of going through the normal iterative batches
- i1364 A spike is one of three kinds, each its own term: a discovery (analyzing a new domain, tool or method), an experiment (running a process to test a hypothesis, such as a way to reduce testing cycles or a comparison of implementations) and a simulation (a new process built out as a skeleton and tested end to end to prove it viable and to work out its system) (quote-252)

### Joins epic-5 (multi-user) (1)

- b530 A step's earlier post is told from the other side's comment when both sides use one GitHub account

### Joins epic-2 (the graph) (4)

- i1257 Research: the kind of a flow behind a port operation (the plugin's own run graph, a saga for a long-running business process, a data flow graph for a pipeline), chosen per product by its adapter, and whether a kind needs constructs the lines lack (a saga's compensation, a data flow's streams) or only a different adapter
- i1222 Research: the batch graph's transitions written as requirement lines, each a node's response that triggers a request of the next port, recording which parse in grammar 4 and which need a construct
- i1267 spec compile reads a specification with an item applied (--item), as spec check and spec trace do
- i1386 Telemetry of a graph's run: what a run records of each node run (its outcome, duration, cost, the routing decision taken) and where each is said, in core lines of the graph runner, in the LangGraph adapter's spec, or in the measurements batches keep, so a run of batches.run is measured as a batch of the workflow is (quote-257)

### Joins epic-3 (least expensive agent) (5)

- i1462 shop features test --help gives its own options in a few lines, not pytest's whole help (i1451 pair 1 D4)
- i1463 An agent never needs a shop tool's help to do its step: each brief, agent definition and skill an agent works from gives the exact forms it runs, a tool's --help is a short synopsis with the long form text on request, and measure batch counts the help an agent read and what it cost
- i1465 A specialist agent knows its craft from its own definition: the item-shaper's definition gives each form it runs with an example, the model syntax and the line patterns it writes, generated from the CLI contract and the grammar so it never drifts, and it reads no skill, no help and no spec to learn how to shape
- i1466 Agents and the shop exchange structured requests and replies: an agent's step ends in a JSON reply that conforms to its node's schema, and an operation of the shop takes a JSON request that conforms to the operation's schema from the model, so no agent composes a tool's arguments or parses a reply's text
- i1468 Every shop tool reads --root after its subcommand as well as before it (shop spec check --root <folder> as shop spec --root <folder> check), so no form of the context folder an agent writes is refused (i1451 pair 2 D3)

### Joins epic-2 as the slice that retires the batch workflow (24)

These are faults of `work batch advance` and workflows/batch.js alone. When the graph runner replaces them, they are withdrawn and never built, unless one bites before that.

- b821 work batch next says finish task for a running task an amend sent back before submit batch
- b855 work batch next names the later task for a fix that needs both tasks' branches
- b894 work batch next names the failing task and its files after a refused submit
- b957 work batch next does not say fix task for a task when the failing test passes on a rerun of the same commit
- b970 The building skill and batch next say what a done task with new commits needs: review takes them, a second done is refused
- b995 work batch next says build task, not finish task, for a running task whose worktree still has uncommitted changes
- b1006 work batch advance counts a findings file older than its brief as no reply, shown by a test
- b1009 The batch brief names the live transcript of a subagent to watch, under the project's subagents folder, not the task output file
- b1010 The batch brief says how to save a reviewer's reply whose relayed text has escaped characters: work batch reviewed --reply <transcript>
- b1033 work batch advance has a step for a review refused only by a test that fails on main too, and runs the review again in place of returning the stored fix task
- b1041 The batch brief's 'save the reviewer reply byte for byte' cannot be done by a driver subagent, whose Write the harness refuses; reviewed reads the transcript, so the brief says that
- b1050 work batch advance returns finish task for a task whose subagent is still running, and done refuses its uncommitted files; it waits while a task's subagent runs (batch-218)
- b1056 work batch advance returns every open finding at fix finding, not one, as the skill dispatches a fixer for each at once (batch-220)
- b1067 work batch advance --json prints one JSON object only: no trailing 'outcome: returned' line after it
- b1082 work batch advance runs work batch done of a task whose subagent has replied while another task waits on its fix, and runs work batch review again on a fix task whose failed test passes on a re-run
- b1098 Every agent the plugin's skills dispatch has an agent type of its own: the batch's driver, an item's shaper and a finding's fixer, none a general-purpose agent
- b1117 work batch advance runs review again after a refused review once the batch's branch has changed, instead of returning the cached look-at-failure step
- b1119 work batch advance --json prints JSON alone, its outcome line inside the object, so a json.load of the output reads it
- b1134 work batch advance runs done on every finished task, not only the first, when one task's done is refused
- b1200 The batch-implementer agent and the batch workflow describe what done and advance actually run
- i1233 The batch machinery's dead and prose-only edges: a task's failed status is never set so park item from a failed task never fires, an implementer's question is dropped and its build sent again, and the third review does not park the items with open findings
- i1253 The batch workflow's review step, when work batch reviewed refuses the reviewer's reply (a section twice, a line it cannot read), writes the brief again and dispatches a fresh pr-reviewer with the refusal's text, as building-a-batch step 7 says, instead of failing the run
- i1345 batch.js's stall check counts a fix task step with a new merge branch as progress, so a batch settling one changelog conflict per round is not stopped as stuck (batch-314 stopped after three such rounds)
- i1445 The batch workflow (workflows/batch.js) dispatches no judging agent for an advance round that returns no instruction; it runs advance again or stops naming the round, where it dispatched 'batch-354 judge undefined'

### In no epic: one sweep (47)

Small stale texts and code map rows, several from early releases. One session reads each against today's files, withdraws what no longer holds and does the rest as one or two chores.

- b23 Design model v6: items in place of initiatives
- b25 Drop _LineParser once the Python floor is 3.12
- b27 Go through the 2.0 plan rulings marked revisit
- b67 requests' Implementation section says commit first, post after
- b213 The glossary's copies of the CLI pack's words removed once no codified-1 line uses them
- b242 The glossary's unused coined terms removed: the adjectives grammar 4 cannot read and the terms no live line uses
- b243 grammar/language.md's known limits current: #13's example not the retired readiness r33, limit #1 tracing every line with meta-level words
- b244 feature-file-tools r108 and r258 name the modal construct alike
- b260 pr-review r20 read with whose attached to the review finding only
- b261 the short form of a noun value out of the docs and skills
- b292 The spec corpus's traces of design-model-check r311-r313 name b287's own ids, and the module map names batch-36's new concerns
- b302 language.md says where an order may stand, not that it is a property of what a response prints
- b339 The module map's rows of design_model_check_worlds_member.py and readiness_world.py name batch-43's additions
- b344 conversation.md's unbuilt: key restored as unbuilt: []
- b349 The parallel shaping brief tells an agent to run again a work command refused on index.lock
- b363 stale text and dead code after the domain contract: spec/index.md's CLI pack and model commands, spec_lf_request.as_events, spec examine
- b374 spec annotate writes one requirement once when its line wraps
- b375 b309's excluded Given confined to its own lines
- b381 The module map rows of readiness_bar and batch_start name the adapter contract annotation
- b411 CLAUDE.md's row of backlog_capability says the old tables are converted and put back from git
- b496 The ignore file form's vocabulary entry says an anchored entry counts only at the top (after b487, by b494's restate)
- b501 The ignore file form's gloss says a leading slash anchors a line, as b487's lines and code read it
- b502 The review limit's gloss names [review] size, 1000 by default
- b503 backlog_note.merge cites items#r43-r45 in place of the retired r33, and its module map row names the successor refusals
- b523 The batch brief and batch-implementer keep the task rules in one place
- b524 test_agents' docstring names decision 0114, the four batch agents
- b531 A decision or a checking line records that v_t2 counts a verb's senses among its verb entries only
- b532 tests/scenarios/records_handlers_files.py gets its row in the module map
- b533 A task-branch refusal names the tool the person ran, not work
- b561 spec prepare --contract's CLI example is a version
- b564 batch-78's leftovers: v10c's old pass example in model.lp, and shop_ids' module map row
- b615 Subdomain kinds leave the model files
- b638 spec composition reads area rows only under the index form's header
- b657 checking r107 and r108 say the provider's term, not the other term
- b668 CLAUDE.md says shop's commands and the old names' notice
- b669 CLAUDE.md's batch_pick and batches_handlers_limit rows say what r130 and r131 now say
- b690 product_coordination's docstring cites no review finding
- b719 The commands reference and module map say fix task also names conflicting task branches
- b834 The gloss of fit says what v_t22's FITS allows
- b902 building-a-batch says a driver concludes a review with work batch reviewed --reply when it cannot write the findings file
- b905 The module map names the module that builds the applying worlds
- b996 spec check --item reports no 'not a file of this repository' for the tests decisions name: it did before 0.47.0 too
- b1007 batches#r218 is retired for a line that defers the review brief to the head (r221) and the reply to the brief (r222)
- b1155 tutorial-steps.json's key for the person's turn is named type, and tutorial_hook reads it so
- i1249 batch_advance.py's docstring no longer lists abandon batch as a judgement step, and work batch advance --question's metavar names the task as it is given (batch-286 review f1, f2)
- i1355 The read object form's vocabulary entry names every relation word its output uses, has and for included (batch-318 f1)
- i1415 The purpose paragraphs of spec/modules/agents.md and spec/capabilities/agents.md say an implementer repairs a task whose finish or submit was refused, and that a build, repair or correct can fail, as i1282's model and entry do

## Likely duplicates

b280 and b384; b822 and b836; b1067 and b1119; b968 and b1040; b717 and b791; i1322 and i1454. b514 looks delivered by i1464. Each is read before it is withdrawn.
