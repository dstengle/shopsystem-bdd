---
id: capability/missingmass.io/shopsystem/shopsystem-bdd/batches
kind: capability
title: Batches
narrator: the person
group: service
module: execution
specifies: object batch, object task, service batches
language: codified-2
retired: [g69, r69, g82, r82, g88, r88, g53, r53, g59, r59, g51, r51, g103, r103, g50, r50, g54, r54, g55, r55, g57, r57, g58, r58, g65, r65, g89, r89, g93, r93, g94, r94, g97, r97, g101, r101, g107, r107, g138, r138, g140, r140, g139, r139, g136, r136, g137, r137, g145, r145, g146, r146, g152, r152, g149, r149, g154, r154, g160, r160, g166, r166, g108, r108, g106, r106, g60, r60, g130, r130, g71, r71, g72, r72, g73, r73, g74, r74, g75, r75, g113, r113, g114, r114, g115, r115, g157, r157, g164, r164, g167, r167, g169, r169, g64, r64, g95, r95, g128, r128, g132, r132, g76, r76, g124, r124, g129, r129, g151, r151, g79, r79, g80, r80, g92, r92, g126, r126, g87, r87, g116, r116, g120, r120, g121, r121, g117, r117, g118, r118, g127, r127, g133, r133, g134, r134, g142, r142, g81, r81, g90, r90, g156, r156, g91, r91, g119, r119, g155, r155, g179, r179, g180, r180, g181, r181, g184, r184, g188, r188, g189, r189, g185, r185, g170, r170, g172, r172, g175, r175, g174, r174, g178, r178, g182, r182, g183, r183, g176, r176, g192, r192, g216, r216, g217, r217, g228, r228, g66, r66, g67, r67, g205, r205, g238, r238, g268, r268, g275, r275, g266, r266, g281, r281, g282, r282, g260, r260, g263, r263, g272, r272, g273, r273, g286, r286, g289, r289, g274, r274, g265, r265, g294, r294, g259, r259, g262, r262, g270, r270, g310, r310, g276, r276, g319, r319, g311, r311, g334, r334, g350, r350, g320, r320, g321, r321, g322, r322, g323, r323, g324, r324, g352, r352, g353, r353, g293, r293, g345, r345, g374, r374, g277, r277, g297, r297, g68, r68, g329, r329, g369, r369, g327, r327, g328, r328, g394, r394, g395, r395, g405, r405, g406, r406, g407, r407, g408, r408, g409, r409, g410, r410, g207, r207, g208, r208, g210, r210, g387, r387, g386, r386, g392, r392, g384, r384, g388, r388, g383, r383, g109, r109, g232, r232, g233, r233, g234, r234, g193, r193, g380, r380, g418, r418, g419, r419, g426, r426, g376, r376, g371, r371, g372, r372]
unbuilt: [r463, r464, r465]
---

# Batches

## Purpose
Batches of ready items: opened, their tasks finished in workspaces of their own, items parked, abandoned or delivered
when the change is merged.

## Behaviour

### [g52] A batch abandoned keeps no review folder
- [r52] When the person abandons a batch, the batches service shall keep no review folder of the batch.

### [g56] A batch resumed gives its plan and asks nothing
- [r56] While a batch is `building`, when a session resumes the batch, the batches service shall return the batch plan
  of the batch and not ask a question.

### [g61] A task finishes while a parked item's scenario breaks
- [r61] While an item in a batch is `in-batch` and a task of the item is `running` and the status of an item in the
  batch is `needs-input` and a scenario of the item breaks in the workspace of the task, when a session finishes the
  task, the batches service shall set the status of the task to `done`.

### [g62] A task finishes while another item's scenario succeeds
- [r62] While an item in a batch is `in-batch` and a task of the item is `running` and another item in the batch is
  `in-batch` and a scenario of the item succeeds in the workspace of the task, when a session finishes the task, the
  batches service shall set the status of the task to `done`.

### [g63] A batch monitored gives its items, tasks and their status
- [r63] While a batch holds an item and the batch has a task, when the person monitors the batch, the batches service
  shall return the item, the task and the status of the task.

### [g70] A task finishes while a parked item's line is out of the batch
- [r70] While an item in a batch is `in-batch` and a task of the item is `running` and the status of an item in the
  batch is `needs-input` and the item has a requirement that is not in the workspace of the batch and a scenario of the
  item breaks in the workspace of the task, when a session finishes the task, the batches service shall set the status
  of the task to `done`.

### [g77] A task finishes with its tests run by the workspace's virtual environment
- [r77] While a task of an item is `running` and the workspace of the task holds a virtual environment and a scenario of the item succeeds in the workspace of the task, when a session finishes the task, the batches service shall set the status of the task to `done`.

### [g78] A task finishes while a scenario its change does not reach breaks
- [r78] While a task of an item is `running` and a scenario breaks in the workspace of the task and the scenario has a capability and the item holds no requirement id that is in the capability and no kept change in the workspace of the task touches the feature of the capability, when a session finishes the task, the batches service shall set the status of the task to `done`.

### [g83] Amending an item that is not in a batch is refused
- [r83] While an item is not `in-batch`, if the person amends the item, then the batches service shall refuse the request and name the item.

### [g84] `work settings set` writes a setting in its own table
- [r84] When the person configures a setting with a setting value, the batches service shall keep a settings file that holds the setting, keep the settings file that conforms to the delivery settings form and complete the request.

### [g85] `work settings set` refuses a setting the plugin does not read
- [r85] If the person configures a setting that does not conform to the delivery settings form, then the batches service shall refuse the request and name the setting.

### [g86] `work settings set` refuses a value of the wrong type
- [r86] If the person configures a setting with a setting value that does not conform to the delivery settings form, then the batches service shall refuse the request and name the setting value.

### [g96] An in-batch item amended that does not meet the readiness bar is refused and nothing changes
- [r96] While an item in a batch is `in-batch` and the item does not meet the readiness bar, if the person amends the item, then the batches service shall refuse the request, name the item and change nothing.

### [g98] A batch opened keeps a brief that holds each batch rule of the settings file
- [r98] While a settings file holds a batch rule, when the person opens a batch, the batches service shall keep a batch brief that holds the batch rule.

### [g99] A batch opened with no batch rule keeps a brief that holds none
- [r99] While no settings file holds a batch rule, when the person opens a batch, the batches service shall keep a batch brief that holds no batch rule.

### [g102] Every batch summary states its cost and timing
- [r102] When the person merges the proposed change of a batch, the batches service shall keep no review folder of the batch and return the batch summary of the batch.

### [g104] Every batch brief holds the batch summary form
- [r104] When the person opens a batch, the batches service shall keep a batch brief that holds a batch summary form and return the batch brief.

### [g100] Merging a batch's change delivers its items
- [r100] While an item in a batch is `in-batch`, when the person merges the proposed change of the batch, the batches service shall deliver the item and set the status of the batch to `merged`.

### [g110] An item a ready item depends on and that is not ready is not allocated
- [r110] While an item is not `ready` or `delivered` and a dependency on the item exists and another item whose status is `ready` has the dependency, when the person opens a batch, the batches service shall not allocate the item.

### [g111] An item parked is suspended and the batch goes on
- [r111] While an item in a batch is `in-batch`, when a session parks the item, the batches service shall suspend the item with a question and not set the status of the batch to `abandoned`.

### [g112] A batch abandoned restores its items
- [r112] While a batch is `building`, when the person abandons the batch, the batches service shall set the status of the batch to `abandoned` and restore every item in the batch whose status is `in-batch`.

### [g105] Merging a batch's change resolves the accepted context request of its item
- [r105] While an item in a batch is `in-batch` and the item has a request line of a context request and the context request is `accepted`, when the person merges the proposed change of the batch, the batches service shall resolve the context request.

### [g125] An item amended with a review finding keeps a change for the finding, which its review accepts
- [r125] While an item in a batch is `in-batch` and a review of the batch holds a review finding, when the person amends the item with the review finding, the batches service shall keep a kept change for the review finding.

### [g131] A ready item whose change would take the batch past the review limit is not allocated, whether or not it meets the bar
- [r131] While an item is `ready` and the item exceeds the review limit, when the person opens a batch, the batches service shall not allocate the item.

### [g141] A batch whose every task is done asks the driver to submit it
- [r141] While a batch is `building` and every task of the batch is `done`, when the driver polls the batch, the batches service shall return a batch step whose instruction is `submit batch`.

### [g135] A batch awaiting its merge tells the driver to stop
- [r135] While a batch is `awaiting-merge`, when the driver polls the batch, the batches service shall return a batch step whose instruction is `stop`.

### [g143] A batch with a failed task of an in-batch item asks the driver to park the task's item
- [r143] While a batch is `building` and a task of an item in the batch is `failed` and the item is `in-batch`, when the driver polls the batch, the batches service shall return a batch step whose instruction is `park item` and the task.

### [g144] A batch with a built running task and no failed task asks the driver to finish the task
- [r144] While a batch is `building` and a task of an item in the batch is `running` and the item is `in-batch` and the workspace of the task holds a kept change that cites the item and no task of the batch is `failed`, when the driver polls the batch, the batches service shall return a batch step whose instruction is `finish task` and the task.

### [g147] A batch in review asks the driver to review its change with the review folder and its findings file
- [r147] While a batch is `in-review`, when the driver polls the batch, the batches service shall return a batch step whose instruction is `review change`, a review folder of the batch and a findings file in the review folder.

### [g148] A batch with a finding to fix now that no kept change is for asks the driver to fix the finding
- [r148] While a batch is `building` and a review of the batch holds a review finding whose triage is `fix now` and no kept change for the review finding exists, when the driver polls the batch, the batches service shall return a batch step whose instruction is `fix finding` and the review finding.

### [g150] A running task whose only kept change citing its item is an amendment asks the driver to build it
- [r150] While a batch is `building` and a task of an item in the batch is `running` and the item is `in-batch` and the workspace of the task holds an amendment that cites the item and the workspace of the task holds exactly one kept change that cites the item and no task of the batch is `failed`, if the driver polls the batch, then the batches service shall return a batch step whose instruction is `build task`, the task and the batch brief of the batch.

### [g153] A batch with pending tasks and no failed or running task asks the driver to prepare every pending task
- [r153] While a batch is `building` and two tasks of items in the batch are `pending` and no task of the batch is `failed` and no task of the batch is `running`, when the driver polls the batch, the batches service shall return a batch step whose instruction is `prepare task` and every task of the batch whose status is `pending`.

### [g158] A batch whose task branches conflict is polled for the later item's task and the file
- [r158] While a batch is `building` and every task of the batch is `done` and a kept change that cites an item in the batch touches a file and the kept change conflicts with another kept change, if the driver polls the batch, then the batches service shall return a batch step whose instruction is `fix task`, the task of the item and the file.

### [g159] A batch with running tasks none of which is built asks the driver to build every running task with its brief
- [r159] While a batch is `building` and two tasks of items in the batch are `running` and no task of the batch is `failed` and no workspace of a task of the batch holds a kept change that cites an item in the batch, when the driver polls the batch, the batches service shall return a batch step whose instruction is `build task`, every task of the batch whose status is `running` and the batch brief of the batch.

### [g163] A batch whose failure has a fix is polled for its submit
- [r163] While a batch is `building` and every task of the batch is `done` and a scenario breaks in the workspace of the batch and a fix exists, when the driver polls the batch, the batches service shall return a batch step whose instruction is `submit batch`.

### [g161] A batch whose item's scenario breaks with no fix is polled for the item's task
- [r161] While a batch is `building` and a task of an item in the batch is `done` and every task of the batch is `done` and a scenario of the item breaks in the workspace of the batch and no fix exists, if the driver polls the batch, then the batches service shall return a batch step whose instruction is `fix task` and the task.

### [g162] A batch whose other scenario breaks with no fix is polled to look at the failure
- [r162] While a batch is `building` and every task of the batch is `done` and a scenario breaks in the workspace of the batch and no scenario of an item in the batch breaks in the workspace of the batch and no fix exists, if the driver polls the batch, then the batches service shall return a batch step whose instruction is `look at failure` and the scenario.

### [g165] A building batch whose every item is parked is polled for its abandonment
- [r165] While a batch is `building` and the status of every item in the batch is `needs-input`, when the driver polls the batch, the batches service shall return a batch step whose instruction is `abandon batch`.

### [g168] An item whose port outcomes were unhandled before it is allocated at the opening
- [r168] While an item is `ready` and the item meets the readiness bar and the item has no dependency on an item whose status is not `delivered` and the item does not exceed the review limit and the item holds a port line that governs an operation and another port line that governs the operation is not in the item and the operation has an operation outcome and no core line handles the operation outcome and no port line excludes the operation outcome, when the person opens a batch, the batches service shall allocate the item.

### [g171] An in-batch item amended with no review finding given keeps a change for the review finding its batch holds open
- [r171] While an item in a batch is `in-batch` and a review of the batch holds a review finding, when the person amends the item, the batches service shall keep a kept change for the review finding.

### [g173] A batch opened supersedes each accepted decision a laid line's retirement leaves unenforced
- [r173] While an item is `ready` and the item meets the readiness bar and the item holds a requirement and the requirement retires the requirement id of a requirement that enforces a design-decision whose status is `accepted`, when the person opens a batch, the batches service shall set the status of the design-decision to `superseded`, keep a design-decision that supersedes the design-decision and name the design-decision.

### [g177] A batch opened with two items retiring ids of one decision supersedes it by one decision every retiring line enforces
- [r177] While an item is `ready` and the item meets the readiness bar and the item holds a requirement and the requirement retires the requirement id of a requirement that enforces a design-decision whose status is `accepted` and a requirement that enforces the design-decision has a requirement id and another item that meets the readiness bar holds another requirement and the requirement retires the requirement id, when the person opens a batch, the batches service shall keep a design-decision that the requirement enforces.

### [g187] A ready item that no longer meets the readiness bar at opening is reopened naming each bar check it does not meet
- [r187] While an item is `ready` and the item does not meet the readiness bar and the item does not exceed the review limit, when the person opens a batch, the batches service shall reopen the item and name every bar check that the item does not meet.

### [g190] An item picked whose requirement id a capability holds keeps its pack term once renumbered
- [r190] While an item is `ready` and the item meets the readiness bar and the item holds a term of a pack and a capability holds a requirement id that the item holds, when the person opens a batch, the batches service shall keep the pack that has the term.

### [g191] An item picked whose requirement id a capability holds keeps its operation table once renumbered
- [r191] While an item is `ready` and the item meets the readiness bar and the item holds an operation table and a capability holds a requirement id that the item holds, when the person opens a batch, the batches service shall keep an adapter contract that holds the operation table.

### [g194] An item allocated to a batch is applied to the specification of its task's workspace
- [r194] While an item is `ready` and the item meets the readiness bar and the item has no dependency on an item whose status is not `delivered` and the item does not exceed the review limit, when the person opens a batch, the batches service shall allocate the item, keep a batch that holds the item, keep a batch plan of the batch and apply the item to the specification of the workspace of a task of the item.

### [g195] A specification the specification service has applied an item to is validated with the item
- [r195] When the specification service completes the request to apply an item to a specification, the batches service shall validate the specification with the item.

### [g196] An item whose task's specification fails validation is reopened naming the rules it violates
- [r196] While the workspace of a task of an item has a specification, when the specification service fails the request to validate the specification, the batches service shall reopen the item and name every rule that a requirement of the item violates.

### [g197] An item whose task's specification is validated is kept in a change that cites it
- [r197] While the workspace of a task of an item has a specification, when the specification service completes the request to validate the specification, the batches service shall keep a kept change that cites the item.

### [g198] An amended item is applied again to the specification of its task's workspace
- [r198] While an item in a batch is `in-batch` and a task of the item is `running`, when the person amends the item, the batches service shall apply the item to the specification of the workspace of the task.

### [g199] An in-batch item amended has its features written by the generator its task's workspace holds
- [r199] While an item in a batch is `in-batch` and a task of the item is `running` and the item holds a requirement and the workspace of the task has a feature generator, when the person amends the item, the batches service shall keep a workspace of the task that holds a feature of the feature generator.

### [g200] An in-batch item amended keeps a corpus of the corpus form in its task's workspace
- [r200] While an item in a batch is `in-batch` and a task of the item is `running` and the item holds a requirement and this corpus holds the requirement, when the person amends the item, the batches service shall keep a corpus that conforms to the corpus form and keep a workspace of the task that holds the corpus.

### [g201] An in-batch item amended while its task's feature generator is unresponsive is refused, naming the generator
- [r201] While an item in a batch is `in-batch` and a task of the item is `running` and the workspace of the task has a feature generator and the feature generator is `unresponsive`, if the person amends the item, then the batches service shall refuse the request, name the feature generator and change nothing.

### [g202] A dependent item's task workspace holds the lines of the item it depends on
- [r202] While an item in a batch is `in-batch` and a task of the item has a workspace and the item has a dependency on an item that holds a requirement, when the person opens the batch, the batches service shall keep the workspace that holds the requirement.

### [g203] An item reopened at opening reopens each item of the batch that depends on it
- [r203] When the batches service reopens an item in a batch, the batches service shall reopen every item in the batch that has a dependency on the item.

### [g204] An amended item is applied again to the task workspace of each item that depends on it
- [r204] While an item in a batch is `in-batch` and a task of the item is `running` and the item has a dependency on an item in the batch, when the person amends the item, the batches service shall apply the item to the specification of the workspace of the task.

### [g206] An item picked whose requirement id a capability holds keeps the term it moves once renumbered
- [r206] While an item is `ready` and the item meets the readiness bar and the item moves a term that means an element and a module holds the element and a capability holds a requirement id that the item holds, when the person opens a batch, the batches service shall keep the module that holds the term.

### [g209] A task finishes with its tests run by the base checkout's `venv` virtual environment
- [r209] While a task of an item is `running` and a scenario of the item succeeds in the workspace of the task and the workspace of the task holds no virtual environment and the base checkout holds the `venv` virtual environment and the base checkout does not hold the `.venv` virtual environment, when a session finishes the task, the batches service shall set the status of the task to `done`.

### [g211] A batch advanced with pending tasks only prepares them and asks the driver to build them
- [r211] While a batch is `building` and two tasks of items in the batch are `pending` and no task of the batch is `failed` and no task of the batch is `running`, when the driver advances the batch, the batches service shall resume the batch and return a batch step whose instruction is `build task`, every task of the batch whose status is `running` and the batch brief of the batch.

### [g212] A batch advanced with its last task built finishes it, submits the batch and asks for its review
- [r212] While a batch is `building` and a task of an item in the batch is `running` and the workspace of the task holds a kept change that cites the item and no scenario of the item breaks in the workspace of the task and one task of the batch is `running` and no task of the batch is `pending` and no task of the batch is `failed` and no scenario breaks in the workspace of the batch, when the driver advances the batch, the batches service shall set the status of the task to `done`, submit the batch and return a batch step whose instruction is `review change`.

### [g213] A batch advanced whose built task's scenario breaks asks the driver to finish the task, naming the scenario
- [r213] While a batch is `building` and a task of an item in the batch is `running` and the workspace of the task holds a kept change that cites the item and a scenario of the item breaks in the workspace of the task, when the driver advances the batch, the batches service shall return a batch step whose instruction is `finish task`, the task and the scenario.

### [g214] A batch advanced whose every task is done submits it, writes the review brief and asks for the review
- [r214] While a batch is `building` and every task of the batch is `done` and no scenario breaks in the workspace of the batch, when the driver advances the batch, the batches service shall submit the batch, keep a review folder of the batch that holds a review brief and return a batch step whose instruction is `review change`, the review folder and a findings file in the review folder.

### [g215] A batch advanced whose item's scenario breaks in the batch asks the driver to fix the item's task
- [r215] While a batch is `building` and a task of an item in the batch is `done` and every task of the batch is `done` and a scenario of the item breaks in the workspace of the batch and no fix exists, when the driver advances the batch, the batches service shall return a batch step whose instruction is `fix task` and the task.

### [g218] A batch advanced in review with no reply yet writes the review brief and asks for the review
- [r218] While a batch is `in-review` and no review folder of the batch holds a findings file that holds a reply, when the driver advances the batch, the batches service shall keep a review folder of the batch that holds a review brief and return a batch step whose instruction is `review change`, the review folder and a findings file in the review folder.

### [g219] A batch advanced in review with a reply to the brief for its head that holds a finding to fix now concludes the review and asks to fix the finding
- [r219] While a batch is `in-review` and the triage of a review finding on the proposed change of the batch is `fix now` and a review folder of the batch holds a review brief for the head of the batch and the review folder holds a findings file that holds a reply that follows the review brief, when the driver advances the batch, the batches service shall conclude a review of the batch and return a batch step whose instruction is `fix finding` and the review finding.

### [g220] A batch advanced in review with a clean reply to the brief for its head concludes the review and tells the driver to stop
- [r220] While a batch is `in-review` and the batch has a proposed change and no review finding on the proposed change whose triage is `fix now` exists and a review folder of the batch holds a review brief for the head of the batch and the review folder holds a findings file that holds a reply that follows the review brief, when the driver advances the batch, the batches service shall conclude a review of the batch and return a batch step whose instruction is `stop`.

### [g221] A batch advanced in review whose branch moved since its review brief writes a brief for its head and asks for the review
- [r221] While a batch is `in-review` and the batch has a head and no review brief for the head exists, when the driver advances the batch, the batches service shall keep a review folder of the batch that holds a review brief for the head and return a batch step whose instruction is `review change`, the review folder and a findings file in the review folder.

### [g222] A batch advanced in review whose brief for its head has no reply written after it asks for the review
- [r222] While a batch is `in-review` and a review folder of the batch holds a review brief for the head of the batch and no findings file in the review folder holds a reply that follows the review brief, when the driver advances the batch, the batches service shall return a batch step whose instruction is `review change`, the review folder and a findings file in the review folder.

### [g223] A layout file's shop directory holds the plan of an opened batch
- [r223] While a context folder holds a layout file that has a shop directory, when the person opens a batch, the batches service shall keep a batch plan in the shop directory of the layout file.

### [g224] A batch opened from a project folder keeps each task's workspace holding the project folder
- [r224] While a session works in a project folder and an item is `ready` and the item meets the readiness bar and the item has no dependency on an item whose status is not `delivered` and the item does not exceed the review limit, when the session opens a batch, the batches service shall allocate the item, keep a workspace of a task of the item that holds the project folder and apply the item to the specification of the workspace.

### [g226] A batch in a project folder whose every task is done is submitted and its review brief written
- [r226] While a session works in a project folder and a batch is `building` and every task of the batch is `done` and no scenario breaks in the workspace of the batch, when the session advances the batch, the batches service shall submit the batch, keep a review folder of the batch that holds a review brief and return a batch step whose instruction is `review change`, the review folder and a findings file in the review folder.

### [g227] A task in a project folder whose kept change touches a file of its chore finishes
- [r227] While a session works in a project folder and a task of an item is `running` and the item holds a chore and the chore holds a file and a kept change in the workspace of the task touches the file and the chore does not break in the workspace of the task, when the session finishes the task, the batches service shall set the status of the task to `done`.

### [g229] A batch is not opened where no shared store exists to share its change
- [r229] While no shared store exists, if the person opens a batch, then the batches service shall refuse the request and name the shared store.

### [g230] A batch is not opened while the issue host denies this repository's access
- [r230] While the access of the issue host is `denied`, if the person opens a batch, then the batches service shall refuse the request and name the issue host and the `issue host denying access` reason.

### [g231] An item whose laid scenario neither succeeds nor breaks is allocated, naming the scenario
- [r231] While an item is `ready` and the item meets the readiness bar and a scenario of the item refers to the requirement id of a requirement of the item and a workspace of a batch holds the requirement and the scenario does not succeed in the workspace and the scenario does not break in the workspace, when the person opens the batch, the batches service shall name the scenario.

### [g235] A batch is not opened while the shared store does not answer
- [r235] While the shared store is `unreachable`, if the person opens a batch, then the batches service shall refuse the request and name the shared store and the `shared store unreachable` reason.

### [g236] A task whose test run selects a few tests finishes with no test worker
- [r236] While a task of an item is `running` and a scenario of the item succeeds in the workspace of the task and a test run of the task selects at most ten tests, when a session finishes the task, the batches service shall set the status of the task to `done` and keep a test run of the task whose parallelism is `serial`.

### [g237] A batch whose items hold a few requirements opens with no test worker
- [r237] While an item is `ready` and the item holds a requirement and the item meets the readiness bar and the item holds at most ten requirements, when the person opens a batch, the batches service shall keep a test run of the batch whose parallelism is `serial`.

### [g239] A task whose kept change adds a layout path to a Python file finishes where the context holds no layout rule
- [r239] While a task of an item is `running` and a kept change in the workspace of the task touches a Python file and the Python file adds a layout path and no settings file holds a layout rule and no scenario breaks in the workspace of the task, when a session finishes the task, the batches service shall set the status of the task to `done`.

### [g240] A review brief holds no code rule the context does not hold
- [r240] While no settings file holds a review check, the batches service shall not keep a review brief that holds a code rule that no settings file holds.

### [g241] A batch opened takes a ready item of a started epic before a ready item in no epic
- [r241] While an item whose status is `ready` is in no epic and an epic whose status is `started` holds another item whose status is `ready` and the item meets the readiness bar and the item has no dependency on an item whose status is not `delivered` and the item does not exceed the review limit, when the person opens a batch, the batches service shall allocate the item that precedes every item in no epic.

### [g242] A batch opened takes a ready item of a started epic before a ready item of a draft epic
- [r242] While an epic whose status is `draft` holds an item whose status is `ready` and an epic whose status is `started` holds another item whose status is `ready` and the item meets the readiness bar and the item has no dependency on an item whose status is not `delivered` and the item does not exceed the review limit, when the person opens a batch, the batches service shall allocate the item that precedes every item in an epic whose status is `draft`.

### [g243] A batch opened takes a ready item of a higher-ranked started epic first
- [r243] While an epic whose status is `started` holds an item whose status is `ready` and the rank of the epic is after the rank of another epic whose status is `started` and the epic holds another item whose status is `ready` and the item meets the readiness bar and the item has no dependency on an item whose status is not `delivered` and the item does not exceed the review limit, when the person opens a batch, the batches service shall allocate the item that precedes every item in an epic that the epic outranks.

### [g244] A kept change that cites an item of the item id form finishes its task
- [r244] While a batch is `building` and a task of an item in the batch is `running` and the item is `in-batch` and the item id of the item conforms to the item id form and the workspace of the task holds a kept change that cites the item and no task of the batch is `failed`, when the driver polls the batch, the batches service shall return a batch step whose instruction is `finish task` and the task.

### [g245] The workspace name of an item's task holds the item id of the item, of either form
- [r245] While an item is `ready` and the item meets the readiness bar and the item id of the item conforms to the item id form, when the person opens a batch, the batches service shall keep a task of the item whose workspace has a workspace name that holds the item id of the item.

### [g247] A merged batch names each started epic it moved with the epic's items still to deliver, to read again
- [r247] While an epic whose status is `started` holds an item in a batch, when the person merges the proposed change of the batch, the batches service shall return the epic and every item in the epic whose status is not `delivered`.

### [g246] A merged batch names no started epic it did not move
- [r246] While a batch exists and an epic whose status is `started` holds no item in the batch, when the person merges the proposed change of the batch, the batches service shall not return the epic.

### [g248] A batch advanced to build its tasks names the agent model the settings give its implementer
- [r248] While a batch is `building` and two tasks of items in the batch are `pending` and no task of the batch is `failed` and no task of the batch is `running` and a settings file holds an implementer that has an agent model, when the driver advances the batch, the batches service shall resume the batch and return a batch step whose instruction is `build task`, every task of the batch whose status is `running`, the batch brief of the batch and the agent model of the implementer.

### [g249] A batch advanced to build its tasks with no implementer in the settings names opus
- [r249] While a batch is `building` and two tasks of items in the batch are `pending` and no task of the batch is `failed` and no task of the batch is `running` and no settings file holds an implementer, when the driver advances the batch, the batches service shall resume the batch and return a batch step whose instruction is `build task`, every task of the batch whose status is `running`, the batch brief of the batch and an agent model whose variant is `opus`.

### [g250] A batch advanced to fix a finding names the agent model the settings give its fixer
- [r250] While a batch is `in-review` and the triage of a review finding on the proposed change of the batch is `fix now` and a review folder of the batch holds a review brief for the head of the batch and the review folder holds a findings file that holds a reply that follows the review brief and a settings file holds a fixer that has an agent model, when the driver advances the batch, the batches service shall conclude a review of the batch and return a batch step whose instruction is `fix finding`, the review finding and the agent model of the fixer.

### [g251] A batch advanced in review names the agent model the settings give its reviewer
- [r251] While a batch is `in-review` and a review folder of the batch holds a review brief for the head of the batch and no findings file in the review folder holds a reply that follows the review brief and a settings file holds a reviewer that has an agent model, when the driver advances the batch, the batches service shall return a batch step whose instruction is `review change`, the review folder, a findings file in the review folder and the agent model of the reviewer.

### [g252] A batch advanced to park an item names the agent model the settings give its judge
- [r252] While a batch is `building` and a task of an item in the batch is `failed` and the item is `in-batch` and a settings file holds a judge that has an agent model, when the driver advances the batch, the batches service shall return a batch step whose instruction is `park item`, the task and the agent model of the judge.

### [g253] A batch advanced with conflicting task branches asks the later item's task to merge the earlier branch, on the implementer's model
- [r253] While a batch is `building` and every task of the batch is `done` and a settings file holds an implementer that has an agent model and a kept change that cites an item in the batch touches a file and the kept change conflicts with a kept change in a workspace of the batch, when the driver advances the batch, the batches service shall return a batch step whose instruction is `fix task`, the task of the item, the file, the branch of the workspace and the agent model of the implementer.

### [g254] A batch advanced with conflicting task branches and no implementer set asks the later item's task to merge, on opus
- [r254] While a batch is `building` and every task of the batch is `done` and no settings file holds an implementer and a kept change that cites an item in the batch touches a file and the kept change conflicts with a kept change in a workspace of the batch, when the driver advances the batch, the batches service shall return a batch step whose instruction is `fix task`, the task of the item, the file, the branch of the workspace and an agent model whose variant is `opus`.

### [g255] A batch advanced with a task's commit that cites no item of the batch asks that task to amend it, on the implementer's model, before any submit
- [r255] While a batch is `building` and every task of the batch is `done` and a workspace of a task of the batch holds a kept change that cites no item in the batch and a settings file holds an implementer that has an agent model, if the driver advances the batch, then the batches service shall return a batch step whose instruction is `fix task`, the task, the kept change and the agent model of the implementer, and the batches service shall not submit the batch.

### [g256] A batch advanced with a task's commit that cites no item of the batch and no implementer set asks that task to amend it, on opus, before any submit
- [r256] While a batch is `building` and every task of the batch is `done` and a workspace of a task of the batch holds a kept change that cites no item in the batch and no settings file holds an implementer, if the driver advances the batch, then the batches service shall return a batch step whose instruction is `fix task`, the task, the kept change and an agent model whose variant is `opus`, and the batches service shall not submit the batch.

### [g261] A task repaired is finished again
graph: batches.run
- [r261] When the implementers service completes the request to repair a task, the driver shall finish the task.

### [g264] A task built is finished
graph: batches.run
- [r264] When the implementers service completes the request to build a task, the driver shall finish the task.

### [g267] A proposed change reviewed has its review concluded
graph: batches.run
- [r267] When the reviews service completes the request to review a proposed change and returns a review, the driver shall conclude the review.

### [g269] A batch whose finding is corrected is submitted again
graph: batches.run
- [r269] When the implementers service completes the request to correct a review finding on the proposed change of a batch, the driver shall submit the batch.

### [g271] A building batch whose last item is parked is abandoned
graph: batches.run
- [r271] While a batch is `building` and the status of every item in the batch is `needs-input`, when the batches service completes the request to park an item in the batch, the driver shall abandon the batch.

### [g279] A task whose chore breaks is not finished, naming the chore breaking reason
- [r279] While a task of an item is `running` and the item holds a chore and the chore breaks in the workspace of the task, if a session finishes the task, then the batches service shall refuse the request and name the chore and the `chore breaking` reason.

### [g280] A task that touches a file outside its chore is not finished, naming the file outside the chore reason
- [r280] While a task of an item is `running` and the item holds a chore and a kept change in the workspace of the task touches a file that is not in the chore, if a session finishes the task, then the batches service shall refuse the request and name the file and the `file outside the chore` reason.

### [g278] A task whose kept change adds a layout path to a Python file is not finished, naming the Python file adding a layout path reason
- [r278] While a task of an item is `running` and a kept change in the workspace of the task touches a Python file and the Python file adds a layout path and the workspace of the task holds a settings file that holds a layout rule, if a session finishes the task, then the batches service shall refuse the request and name the layout path, the Python file and the `Python file adding a layout path` reason.

### [g284] A batch submitted has its review brief written
graph: batches.run
- [r284] When the batches service completes the request to submit a batch and returns a proposed change, the driver shall brief the batch.

### [g285] A batch whose review brief is written has its proposed change reviewed
graph: batches.run
- [r285] When the batches service completes the request to brief a batch and returns a review brief, the driver shall review the proposed change of the batch.

### [g283] A batch in review has a review brief for its head written
- [r283] While a batch is `in-review` and the batch has a head, when the driver briefs the batch, the batches service shall keep a review folder of the batch that holds a review brief for the head and return the review brief.

### [g287] A batch whose review is concluded with no open finding to fix now on its proposed change ends its run done
graph: batches.run
- [r287] While a batch has a proposed change and no review finding on the proposed change whose triage is `fix now` is `open`, when the reviews service completes the request to conclude a review of the batch, the batches service shall complete the request to run the batch.

### [g288] A completed correction of a review finding sets its status to corrected
- [r288] When the implementers service completes the request to correct a review finding, the batches service shall set the status of the review finding to `corrected`.

### [g290] An item whose task's finish is refused a third time in a row for one reason is parked, naming the reason
graph: batches.run
- [r290] While a task of an item has at least three refused finishes and a refused finish of the task has a reason, if the batches service refuses the request to finish the task, then the driver shall park the item and name the reason.

### [g291] A refused finish of a task is kept by the batches service, so any driver reads the count
- [r291] If the batches service refuses the request to finish a task, then the batches service shall keep a refused finish of the task that has a reason.

### [g292] A finish done of a task starts the count of its refused finishes again
- [r292] While a task has a refused finish, when the batches service completes the request to finish the task, the batches service shall keep no refused finish of the task.

### [g295] A batch submitted writes each changelog entry of its tasks into the changelog and keeps none of them
- [r295] While a task of a batch has a changelog entry, when the driver submits the batch, the batches service shall keep a changelog that holds the changelog entry and keep no changelog entry of a task of the batch.

### [g296] A chore task whose kept change touches its own changelog entry finishes
- [r296] While a task of an item is `running` and the item holds a chore and a kept change in the workspace of the task touches the changelog entry of the task and the chore does not break in the workspace of the task, when a session finishes the task, the batches service shall set the status of the task to `done`.

### [g298] A task finished with its batch is done
- [r298] While an item in a batch is `in-batch` and a task of the item is `running` and a scenario of the item succeeds in the workspace of the task, when a session finishes the task with the batch, the batches service shall set the status of the task to `done`.

### [g299] An item parked with its batch and a question is suspended with the question
- [r299] While an item in a batch is `in-batch`, when a session parks the item with the batch and a question, the batches service shall suspend the item with the question.

### [g300] A task whose kept change pushes a Python file over the size limit is not finished, naming the Python file exceeding the size limit reason
- [r300] While an item in a batch is `in-batch` and a task of the item is `running` and a kept change in the workspace of the task touches a Python file and the Python file exceeds the `300` size limit and the workspace of the task holds a settings file that holds a size rule, if a session finishes the task with the batch, then the batches service shall refuse the request and name the Python file and the `Python file exceeding the size limit` reason.

### [g301] A batch monitored gives itself in the read object form
- [r301] When the person monitors a batch, the batches service shall return the batch that conforms to the read object form.

### [g302] A batch monitored gives each task in the read object form
- [r302] While a batch has a task, when the person monitors the batch, the batches service shall return the task that conforms to the read object form.

### [g303] A batch monitored gives each item in the read object form
- [r303] While a batch holds an item, when the person monitors the batch, the batches service shall return the item that conforms to the read object form.

### [g304] A batch monitored gives each workspace of a task in the read object form
- [r304] While a task of a batch has a workspace, when the person monitors the batch, the batches service shall return the workspace that conforms to the read object form.

### [g305] A batch monitored gives each kept change of a workspace in the read object form
- [r305] While a workspace of a batch holds a kept change, when the person monitors the batch, the batches service shall return the kept change that conforms to the read object form.

### [g306] A batch monitored gives its proposed change in the read object form
- [r306] While a batch has a proposed change, when the person monitors the batch, the batches service shall return the proposed change that conforms to the read object form.

### [g307] A batch monitored gives each review finding in the read object form
- [r307] While a review of a batch holds a review finding, when the person monitors the batch, the batches service shall return the review finding that conforms to the read object form.

### [g308] A batch monitored gives each refused finish and its reason in the read object form
- [r308] While a task of a batch has a refused finish, when the person monitors the batch, the batches service shall return the refused finish that conforms to the read object form.

### [g309] A batch monitored gives the reason of each refused finish in the read object form
- [r309] While a task of a batch has a refused finish and the refused finish has a reason, when the person monitors the batch, the batches service shall return the reason that conforms to the read object form.

### [g312] A concluded review has every finding to fix now on its batch's proposed change corrected
graph: batches.run
- [r312] While a review finding on the proposed change of a batch is `open` and the triage of the review finding is `fix now`, when the reviews service completes the request to conclude a review of the batch, the driver shall correct every review finding on the proposed change of the batch whose triage is `fix now` and whose status is `open`.

### [g313] A batch monitored in a project folder gives a kept change that conflicts with another on a file they touch in the read object form
- [r313] While a session works in a project folder and a kept change in a workspace of a batch touches a file and the kept change conflicts with another kept change that touches the file, when the session monitors the batch, the batches service shall return the kept change that conforms to the read object form.

### [g314] A batch monitored in a project folder gives each workspace of a task holding the project folder
- [r314] While a session works in a project folder and a task of a batch has a workspace, when the session monitors the batch, the batches service shall return the workspace that holds the project folder.

### [g315] A task finishes while the tests of another task of its batch run
- [r315] While a batch is `building` and a task of the batch has a test run that has no duration and another task of an item in the batch is `running` and a scenario of the item succeeds in the workspace of the task, when a session finishes the task, the batches service shall set the status of the task to `done`.

### [g316] A review finding a concluded review confirms is fixed
- [r316] While a review of a batch confirms a review finding, when the reviews service completes the request to conclude the review, the batches service shall set the status of the review finding to `fixed`.

### [g317] A batch monitored gives a review finding a later review confirms as fixed
- [r317] While a review of a batch confirms a review finding, when the person monitors the batch, the batches service shall return the review finding whose status is `fixed`.

### [g318] A node run routed returns a next request for each transition it takes, holding every thing the next operation takes
- [r318] While a node run for a graph node has an operation outcome and a graph transition that leaves the graph node holds the operation outcome and the graph transition holds no precondition and the graph transition reaches another graph node for an operation and the operation takes a referent, when the driver routes the node run with a batch, the batches service shall return a next request for the operation that holds the referent.

### [g325] A building batch run is resumed
graph: batches.run
- [r325] While a batch is `building`, when the person runs the batch, the driver shall resume the batch.

### [g326] A batch run in review has its review brief written
graph: batches.run
- [r326] While a batch is `in-review`, when the person runs the batch, the driver shall brief the batch.

### [g330] An item whose task's build is refused with an open question is parked with that question
graph: batches.run
- [r330] If the implementers service refuses the request to build a task of an item with an open question, then the driver shall park the item with the open question.

### [g331] An item whose task's repair is refused with an open question is parked with that question
graph: batches.run
- [r331] If the implementers service refuses the request to repair a task of an item with an open question, then the driver shall park the item with the open question.

### [g332] An item whose finding's correction is refused with an open question is parked with that question
graph: batches.run
- [r332] If the implementers service refuses the request to correct a review finding that cites an item with an open question, then the driver shall park the item with the open question.

### [g333] A node run routed on a transition to an exit node returns the exit node, which ends the run
- [r333] While a node run for a graph node has an operation outcome and a graph transition that leaves the graph node holds the operation outcome and the graph transition holds no precondition and the graph transition reaches an exit node, when the driver routes the node run with a batch, the batches service shall return the exit node.

### [g335] A done task repaired after a refused submit is finished again
- [r335] While a batch is `building` and an item in the batch is `in-batch` and a task of the item is `done` and a scenario of the item succeeds in the workspace of the task, when a session finishes the task with the batch, the batches service shall set the status of the task to `done`.

### [g336] A done task whose scenario breaks after its repair is refused again
- [r336] While a batch is `building` and an item in the batch is `in-batch` and a task of the item is `done` and a scenario of the item breaks in the workspace of the task, if a session finishes the task with the batch, then the batches service shall refuse the request and name the scenario.

### [g337] An abandoned batch refuses its run, naming the batch abandoned reason
graph: batches.run
- [r337] When the batches service completes the request to abandon a batch, the batches service shall refuse the request to run the batch and name the `batch abandoned` reason.

### [g338] A node run whose outcome no transition takes is refused, naming its replied reason
- [r338] While a node run for a graph node has an operation outcome and no graph transition that leaves the graph node holds the operation outcome, if the driver routes the node run with a batch, then the batches service shall refuse the request and name the graph node, the operation outcome, the replied reason of the node run and the `graph node outcome no graph transition takes` reason.

### [g340] A refused submit of a batch is kept by the batches service, so any driver reads the count
- [r340] If the batches service refuses the request to submit a batch, then the batches service shall keep a refused submit of the batch that has a reason.

### [g341] Every task of the item whose kept change conflicts is repaired with the file and the branch, while the batch's submit is refused at most twice in a row for one reason
graph: batches.run
- [r341] While a batch has at most two refused submits and a kept change that cites an item in the batch touches a file and the kept change conflicts with a kept change in a workspace of the batch, if the batches service refuses the request to submit the batch with the `conflicting kept change` reason, then the driver shall repair every task of the item with the file and the branch of the workspace.

### [g342] Only the task whose own kept change cites no item of its batch is repaired, with the kept change and its branch, while the batch's submit is refused at most twice in a row for one reason
graph: batches.run
- [r342] While a batch has at most two refused submits and a kept change of a task of the batch cites no item in the batch, if the batches service refuses the request to submit the batch with the `kept change citing no item` reason, then the driver shall repair the task with the kept change and the branch of the workspace of the task.

### [g343] The item whose kept change conflicts is parked, naming the reason, when the batch's submit is refused a third time in a row for one reason
graph: batches.run
- [r343] While a batch has at least three refused submits and a refused submit of the batch has a reason and a kept change that cites an item in the batch conflicts with a kept change in a workspace of the batch, if the batches service refuses the request to submit the batch with the `conflicting kept change` reason, then the driver shall park the item and name the reason.

### [g339] The item of the task whose own kept change cites no item of its batch is parked, naming the reason, when the batch's submit is refused a third time in a row for one reason
graph: batches.run
- [r339] While a batch has at least three refused submits and a refused submit of the batch has a reason and an item in the batch has a task and a kept change of the task cites no item in the batch, if the batches service refuses the request to submit the batch with the `kept change citing no item` reason, then the driver shall park the item and name the reason.

### [g344] Every task of an item whose scenario breaks is repaired when the submit is refused with the breaking scenario reason
graph: batches.run
- [r344] While a scenario of an item in a batch breaks in the workspace of the batch, if the batches service refuses the request to submit the batch with the `breaking scenario` reason, then the driver shall repair every task of the item.

### [g346] A task finishes while its workspace holds another task's merged kept change that cites no item of the batch
- [r346] While a task of an item in a batch is `running` and a scenario of the item succeeds in the workspace of the task and the workspace of the task holds a kept change that the task does not have and the kept change cites no item in the batch, when a session finishes the task, the batches service shall set the status of the task to `done`.

### [g347] A task whose own kept change cites no item of its batch is not finished, naming the kept change citing no item reason
- [r347] While an item in a batch is `in-batch` and a task of the item is `running` and a kept change of the task cites no item in the batch, if a session finishes the task with the batch, then the batches service shall refuse the request and name the kept change and the `kept change citing no item` reason.

### [g348] A task whose finish is refused for its own kept change citing no item, at most twice in a row, is repaired with the kept change
graph: batches.run
- [r348] While a task of an item in a batch has at most two refused finishes and a kept change of the task cites no item in the batch, if the batches service refuses the request to finish the task with the `kept change citing no item` reason, then the driver shall repair the task with the kept change.

### [g349] A refused node run that no transition routes onward is refused, naming its own replied reason
- [r349] While a node run for a graph node has a replied reason and the node run has no next request and the node run has no exit node, if the driver routes the node run with a batch, then the batches service shall refuse the request and name the graph node, the operation outcome of the node run, the replied reason and the `graph node refused with no next request` reason.

### [g351] The item of a task whose workspace holds a kept change that no task of the batch has and that cites no item of the batch is parked, naming the reason, when the batch's submit is refused a third time in a row for one reason
graph: batches.run
- [r351] While a batch has at least three refused submits and a refused submit of the batch has a reason and an item in the batch has a task and the workspace of the task holds a kept change and no task of the batch has the kept change and the kept change cites no item in the batch, if the batches service refuses the request to submit the batch with the `kept change citing no item` reason, then the driver shall park the item and name the reason.

### [g354] A run of a batch awaiting merge ends at once
graph: batches.run
- [r354] While a batch is `awaiting-merge` and the batch has a proposed change, when the person runs the batch, the batches service shall complete the request to run the batch and name the proposed change.

### [g355] A node run with a replied reason whose outcome no transition takes, as an agent's failed reply with its own reason, is refused naming that reason
- [r355] While a node run for a graph node has an operation outcome and the node run has a replied reason and no graph transition that leaves the graph node holds the operation outcome, if the driver routes the node run with a batch, then the batches service shall refuse the request and name the graph node, the operation outcome, the replied reason and the `graph node outcome no graph transition takes` reason.

### [g356] A run whose task's build fails is refused, naming the task
graph: batches.run
- [r356] If the implementers service fails the request to build a task of a batch, then the batches service shall refuse the request to run the batch and name the task.

### [g357] A run whose task's repair fails is refused, naming the task
graph: batches.run
- [r357] If the implementers service fails the request to repair a task of a batch, then the batches service shall refuse the request to run the batch and name the task.

### [g358] A run whose finding's correction fails is refused, naming the review finding
graph: batches.run
- [r358] If the implementers service fails the request to correct a review finding on the proposed change of a batch, then the batches service shall refuse the request to run the batch and name the review finding.

### [g359] A task whose workspace holds a kept change citing no item of the batch through a merge of another task's branch is repaired with that branch, to merge it again, while the batch's submit is refused at most twice in a row for one reason
graph: batches.run
- [r359] While a batch has at most two refused submits and the workspace of a task of the batch has a branch and the workspace of another task of the batch holds a kept change that merges the branch and the workspace of the task holds a kept change and no task of the batch has the kept change and the kept change cites no item in the batch, if the batches service refuses the request to submit the batch with the `kept change citing no item` reason, then the driver shall repair the task with the kept change and the branch.

### [g360] Every task whose workspace holds a kept change that no task of the batch has and that cites no item of the batch, through no merge of another task's branch, is repaired with the kept change and its own branch, while the batch's submit is refused at most twice in a row for one reason
graph: batches.run
- [r360] While a batch has at most two refused submits and the workspace of a task of the batch holds a kept change and no task of the batch has the kept change and the kept change cites no item in the batch and no kept change in the workspace of the task merges the branch of the workspace of a task of the batch, if the batches service refuses the request to submit the batch with the `kept change citing no item` reason, then the driver shall repair the task with the kept change and the branch of the workspace of the task.

### [g362] A task whose finish is refused for its breaking chore, at most twice in a row, is repaired with its refused finishes and the batch brief
graph: batches.run
- [r362] While a task of a batch has at most two refused finishes, if the batches service refuses the request to finish the task with the `chore breaking` reason, then the driver shall repair the task with the refused finishes of the task and the batch brief of the batch.

### [g363] A task whose finish is refused for a file outside its chore, at most twice in a row, is repaired with the file, its refused finishes and the batch brief
graph: batches.run
- [r363] While a task of an item in a batch has at most two refused finishes and the item holds a chore and a kept change in the workspace of the task touches a file that is not in the chore, if the batches service refuses the request to finish the task with the `file outside the chore` reason, then the driver shall repair the task with the file and the refused finishes of the task and the batch brief of the batch.

### [g364] A task whose finish is refused for a kept change touching a feature, at most twice in a row, is repaired with its refused finishes and the batch brief
graph: batches.run
- [r364] While a task of a batch has at most two refused finishes, if the batches service refuses the request to finish the task with the `kept change touching a feature` reason, then the driver shall repair the task with the refused finishes of the task and the batch brief of the batch.

### [g365] A task whose finish is refused for a Python file adding a layout path, at most twice in a row, is repaired with its refused finishes and the batch brief
graph: batches.run
- [r365] While a task of a batch has at most two refused finishes, if the batches service refuses the request to finish the task with the `Python file adding a layout path` reason, then the driver shall repair the task with the refused finishes of the task and the batch brief of the batch.

### [g366] A task whose finish is refused for a Python file exceeding the size limit, at most twice in a row, is repaired with its refused finishes and the batch brief
graph: batches.run
- [r366] While a task of a batch has at most two refused finishes, if the batches service refuses the request to finish the task with the `Python file exceeding the size limit` reason, then the driver shall repair the task with the refused finishes of the task and the batch brief of the batch.

### [g367] A running task whose scenario breaks is not finished, naming the scenario, its failure and the breaking scenario reason
- [r367] While an item in a batch is `in-batch` and a task of the item is `running` and a scenario of the item breaks in the workspace of the task, if a session finishes the task with the batch, then the batches service shall refuse the request and name the scenario, the failure of the scenario and the `breaking scenario` reason.

### [g361] A task whose finish is refused for a breaking scenario, at most twice in a row, is repaired with the scenario, its failure, the task's refused finishes and the batch brief
graph: batches.run
- [r361] While a task of an item in a batch has at most two refused finishes and a scenario of the item breaks in the workspace of the task, if the batches service refuses the request to finish the task with the `breaking scenario` reason, then the driver shall repair the task with the scenario and the failure of the scenario and the refused finishes of the task and the batch brief of the batch.

### [g368] A batch advanced with a task whose item holds only model lines or terms finishes the task itself, with no build asked
- [r368] While a batch is `building` and a task of an item in the batch is `pending` and the item holds no requirement and the item holds no chore, when the driver advances the batch, the batches service shall set the status of the task to `done`.

### [g370] A resumed batch has each running task whose item holds only model lines or terms finished, with no build asked
graph: batches.run
- [r370] While a batch is `building` and a task of an item in the batch is `running` and the item holds no requirement and the item holds no chore, when the batches service completes the request to resume the batch, the driver shall finish the task with the batch.

### [g373] A run whose submit is refused a second time in a row for a scenario of no item in the batch is refused, naming the scenario
graph: batches.run
- [r373] While a batch has at least two refused submits and a scenario breaks in the workspace of the batch and no scenario of an item in the batch breaks in the workspace of the batch, if the batches service refuses the request to submit the batch with the `breaking scenario` reason, then the batches service shall refuse the request to run the batch and name the scenario.

### [g375] A task whose kept change joins a requirement group to an operation is not finished
- [r375] While an item in a batch is `in-batch` and a task of the item is `running` and a kept change of the task joins a requirement group, if a session finishes the task with the batch, then the batches service shall refuse the request and name the kept change and the `kept change joining a requirement group` reason.

### [g377] An item holding a group that joins an operation with no graph declaration is reopened at batch opening, naming the group and the operation
- [r377] While an item is `ready` and the item does not meet the readiness bar and the item holds a requirement group that joins an operation that has no graph declaration, when the person opens a batch, the batches service shall reopen the item and name the requirement group and the operation.

### [g378] A task finishes while its workspace holds another task's merged kept change that touches a feature
- [r378] While a task of an item in a batch is `running` and a scenario of the item succeeds in the workspace of the task and the workspace of the task holds a kept change that the task does not have and the kept change touches a feature, when a session finishes the task, the batches service shall set the status of the task to `done`.

### [g379] A task whose own change touches a feature is not finished, naming the kept change touching a feature reason
- [r379] While a task of an item is `running` and a kept change of the task touches a feature, if a session finishes the task, then the batches service shall refuse the request and name the kept change and the `kept change touching a feature` reason.

### [g381] A refused conclude of a batch's review is kept by the batches service, so any driver reads the count
graph: batches.run
- [r381] If the reviews service refuses the request to conclude a review of a batch, then the batches service shall keep a refused conclude of the batch that has a reason.

### [g382] A conclude done of a batch's review starts the count of its refused concludes again
graph: batches.run
- [r382] While a batch has a refused conclude, when the reviews service completes the request to conclude a review of the batch, the batches service shall keep no refused conclude of the batch.

### [g385] A task's change to its changelog entry after its batch's workspace gathered the entry is kept in the changelog at the next submit, not refused as a conflicting kept change
- [r385] While a workspace of a batch holds a changelog that holds the changelog entry of a task of the batch and a kept change of the task that the workspace does not hold touches the changelog entry, when the driver submits the batch, the batches service shall keep the kept change and a changelog that holds the changelog entry and keep no changelog entry of a task of the batch.

### [g391] A batch resumed gives each running chore task its check naming the task's workspace
- [r391] While a batch is `building` and a task of an item in the batch is `running` and the item holds a chore, when a session resumes the batch, the batches service shall return a chore check that holds the workspace of the task.

### [g393] A batch opened keeps a brief that holds each chore and its check naming each task's workspace
- [r393] While an item is `ready` and the item holds a chore and the item meets the readiness bar, when the person opens a batch, the batches service shall keep a batch brief that holds the chore and keep a chore check in the batch brief that holds the workspace of a task of the batch.

### [g397] A resumed batch has each running task whose workspace holds a kept change citing its item finished, with no build asked
graph: batches.run
- [r397] While a batch is `building` and a task of an item in the batch is `running` and the workspace of the task holds a kept change that cites the item and the item holds a requirement or the item holds a chore, when the batches service completes the request to resume the batch, the driver shall finish the task with the batch.

### [g398] A resumed batch has each running task whose workspace holds no kept change citing its item built with the batch brief
graph: batches.run
- [r398] While a batch is `building` and a task of an item in the batch is `running` and the workspace of the task holds no kept change that cites the item and the item holds a requirement or the item holds a chore, when the batches service completes the request to resume the batch, the driver shall build the task with the batch brief of the batch.

### [g396] A resumed batch has each running task whose only kept change citing its item is an amendment built with the batch brief
graph: batches.run
- [r396] While a batch is `building` and a task of an item in the batch is `running` and the workspace of the task holds an amendment that cites the item and the workspace of the task holds exactly one kept change that cites the item and the item holds a requirement or the item holds a chore, if the batches service completes the request to resume the batch, then the driver shall build the task with the batch brief of the batch.

### [g400] A batch whose every task of an item still in it is done when a task is finished, with no open review finding to fix now of such an item, is submitted
graph: batches.run
- [r400] While a batch is `building` and the status of an item in the batch is not `needs-input` and no task of an item in the batch whose status is `in-batch` is `pending` and no task of an item in the batch whose status is `in-batch` is `running` and no task of an item in the batch whose status is `in-batch` is `failed` and no review of the batch holds a review finding whose triage is `fix now` and whose status is `open` that cites an item whose status is `in-batch`, when the batches service completes the request to finish a task of the batch, the driver shall submit the batch.

### [g401] A batch whose every task of an item still in it is done when an item is parked, with no open review finding to fix now of such an item, is submitted
graph: batches.run
- [r401] While a batch is `building` and the status of an item in the batch is not `needs-input` and no task of an item in the batch whose status is `in-batch` is `pending` and no task of an item in the batch whose status is `in-batch` is `running` and no task of an item in the batch whose status is `in-batch` is `failed` and no review of the batch holds a review finding whose triage is `fix now` and whose status is `open` that cites an item whose status is `in-batch`, when the batches service completes the request to park an item in the batch, the driver shall submit the batch.

### [g402] A batch whose every task of an item still in it is done when a task is finished has each open review finding to fix now with no correction under way corrected
graph: batches.run
- [r402] While a batch is `building` and no task of an item in the batch whose status is `in-batch` is `pending` and no task of an item in the batch whose status is `in-batch` is `running` and no task of an item in the batch whose status is `in-batch` is `failed` and a review of the batch holds a review finding and the review finding is `open` and the triage of the review finding is `fix now` and the review finding cites an item in the batch and the status of the item is not `needs-input` and no correction for the review finding exists, when the batches service completes the request to finish a task of the batch, the driver shall correct the review finding.

### [g403] A batch whose every task of an item still in it is done when an item is parked has each open review finding to fix now with no correction under way corrected
graph: batches.run
- [r403] While a batch is `building` and no task of an item in the batch whose status is `in-batch` is `pending` and no task of an item in the batch whose status is `in-batch` is `running` and no task of an item in the batch whose status is `in-batch` is `failed` and a review of the batch holds a review finding and the review finding is `open` and the triage of the review finding is `fix now` and the review finding cites an item in the batch and the status of the item is not `needs-input` and no correction for the review finding exists, when the batches service completes the request to park an item in the batch, the driver shall correct the review finding.

### [g404] A review finding the driver has corrected keeps its correction as under way
- [r404] When the driver corrects a review finding, the batches service shall keep a correction for the review finding.

### [g399] A batch resumed keeps no correction of the run before it
- [r399] When the driver resumes a batch, the batches service shall keep no correction for a review finding on the proposed change of the batch.

### [g411] A resumed batch whose every task of an item still in it is done, with no open review finding to fix now of such an item, is submitted
graph: batches.run
- [r411] While a batch is `building` and the status of an item in the batch is not `needs-input` and no task of an item in the batch whose status is `in-batch` is `pending` and no task of an item in the batch whose status is `in-batch` is `running` and no task of an item in the batch whose status is `in-batch` is `failed` and no review of the batch holds a review finding whose triage is `fix now` and whose status is `open` that cites an item whose status is `in-batch`, when the batches service completes the request to resume the batch, the driver shall submit the batch.

### [g412] A resumed batch whose every task of an item still in it is done has each open review finding to fix now of such an item corrected
graph: batches.run
- [r412] While a batch is `building` and no task of an item in the batch whose status is `in-batch` is `pending` and no task of an item in the batch whose status is `in-batch` is `running` and no task of an item in the batch whose status is `in-batch` is `failed` and a review of the batch holds a review finding and the review finding is `open` and the triage of the review finding is `fix now` and the review finding cites an item in the batch and the status of the item is not `needs-input`, when the batches service completes the request to resume the batch, the driver shall correct the review finding.

### [g413] A batch another run holds refuses a second run, naming the run that holds it
graph: batches.run
- [r413] While a batch is not `awaiting-merge` and a driving run holds the batch and the driving run is `running`, if the person runs the batch, then the batches service shall refuse the request and name the driving run and the `batch held by another run` reason.

### [g414] A building batch that no run holds is held by the run that starts
- [r414] While a batch is `building` and no driving run holds the batch, when the person runs the batch, the batches service shall keep a driving run that holds the batch.

### [g415] A batch in review that no run holds is held by the run that starts
- [r415] While a batch is `in-review` and no driving run holds the batch, when the person runs the batch, the batches service shall keep a driving run that holds the batch.

### [g416] The hold on a batch ends with its run
- [r416] While a driving run holds a batch and the driving run is `running`, when the driver ends the driving run, the batches service shall set the status of the driving run to `ended` and keep a batch that the driving run does not hold.

### [g417] A batch held by a run that no longer runs is taken over
- [r417] While a batch is not `awaiting-merge` and a driving run holds the batch and the driving run is `lost`, when the person runs the batch, the batches service shall set the status of the driving run to `ended` and keep another driving run that holds the batch.

### [g420] A batch run with the graph runner replies with the outcome its graph run ended with
- [r420] While a batch is not `awaiting-merge` and `langgraph` is `installed` and a graph run of the batch has an operation outcome, when the person runs the batch with the graph runner, the batches service shall return the operation outcome.

### [g421] A batch run with the graph runner that has a proposed change names it
- [r421] While a batch is not `awaiting-merge` and `langgraph` is `installed` and a graph run of the batch has an operation outcome and the batch has a proposed change, when the person runs the batch with the graph runner, the batches service shall return the operation outcome and name the proposed change.

### [g422] A batch run with the graph runner where LangGraph is missing is refused, naming the package and the version the plugin pins
graph: batches.run
- [r422] While a batch is not `awaiting-merge` and `langgraph` is `missing`, if the person runs the batch with the graph runner, then the batches service shall refuse the request and name `langgraph` and the version of `langgraph` that the plugin pins.

### [g423] A batch run without the graph runner has no graph run
- [r423] When the person runs a batch without the graph runner, the batches service shall not keep a graph run of the batch.

### [g424] A batch merged keeps its run log for its measurement
- [r424] While a batch has a run log, when the person merges the proposed change of the batch, the batches service shall keep the run log.

### [g425] A batch abandoned keeps its run log for its measurement
- [r425] While a batch has a run log, when the person abandons the batch, the batches service shall keep the run log.

### [g430] A batch started where the settings choose the graph runner says to run it with the graph runner, and how
- [r430] While a settings file holds a driver setting and the chosen driver of the driver setting is `graph runner`, when the person opens a batch, the batches service shall return a driving instruction whose chosen driver is `graph runner`.

### [g431] A batch started where the settings choose the batch workflow says to run it by the batch workflow, and how
- [r431] While a settings file holds a driver setting and the chosen driver of the driver setting is `batch workflow`, when the person opens a batch, the batches service shall return a driving instruction whose chosen driver is `batch workflow`.

### [g428] A batch whose run of the graph ends refused says to carry it on by the batch workflow, and no run holds it
- [r428] While a batch is not `awaiting-merge` or `abandoned` and `langgraph` is `installed` and the ending of a graph run of the batch is `refused`, when the person runs the batch with the graph runner, the batches service shall return a driving instruction whose chosen driver is `batch workflow` and keep a driving run whose status is `ended`.

### [g429] A batch whose run of the graph breaks says to carry it on by the batch workflow, and no run holds it
- [r429] While a batch is not `awaiting-merge` or `abandoned` and `langgraph` is `installed` and the ending of a graph run of the batch is `broken`, when the person runs the batch with the graph runner, the batches service shall return a driving instruction whose chosen driver is `batch workflow` and keep a driving run whose status is `ended`.

### [g435] A task finishes with a test invocation that names the base checkout's virtual environment
- [r435] While a task of an item is `running` and a scenario of the item succeeds in the workspace of the task and the workspace of the task holds no virtual environment and the base checkout holds a virtual environment and a settings file holds a test invocation that holds the virtual environment, when a session finishes the task, the batches service shall set the status of the task to `done`.

### [g427] A task finishes with a test invocation that begins with a variable
- [r427] While a task of an item is `running` and a scenario of the item succeeds in the workspace of the task and the workspace of the task holds no virtual environment and the base checkout holds a virtual environment and a settings file holds a test invocation that holds a variable, when a session finishes the task, the batches service shall set the status of the task to `done`.

### [g436] A batch opened keeps a brief whose test invocation names the base checkout's virtual environment
- [r436] While an item is `ready` and the item holds a requirement and the item meets the readiness bar and the base checkout holds a virtual environment, when the person opens a batch, the batches service shall keep a batch brief that holds a test invocation that holds the virtual environment.

### [g437] A task whose changelog entry mentions a retired name is not finished, naming the retired name and the changelog entry mentioning a retired name reason
- [r437] While an item in a batch is `in-batch` and a task of the item is `running` and the changelog entry of the task mentions a retired name, if a session finishes the task with the batch, then the batches service shall refuse the request and name the retired name, the changelog entry and the `changelog entry mentioning a retired name` reason.

### [g432] A task whose finish is refused for a changelog entry mentioning a retired name, at most twice in a row, is repaired
graph: batches.run
- [r432] While a task of a batch has at most two refused finishes and the changelog entry of the task mentions a retired name, if the batches service refuses the request to finish the task with the `changelog entry mentioning a retired name` reason, then the driver shall repair the task with the changelog entry and the refused finishes of the task and the batch brief of the batch.

### [g434] A batch opened keeps a brief whose test invocations hold no variable and name each task's workspace
- [r434] While an item is `ready` and the item holds a requirement and the item meets the readiness bar, when the person opens a batch, the batches service shall keep a batch brief that holds a test invocation that holds no variable and keep a test invocation in the batch brief that holds the workspace of a task of the batch.

### [g443] A task whose item's scenario has a step with no handler is not finished, naming the step and the step with no handler reason
- [r443] While an item in a batch is `in-batch` and a task of the item is `running` and a scenario of the item has a step that has no handler, if a session finishes the task with the batch, then the batches service shall refuse the request and name the step and the `step with no handler` reason.

### [g444] A task whose Python file exceeds the size limit and whose scenario breaks is not finished, naming both with their reasons
- [r444] While an item in a batch is `in-batch` and a task of the item is `running` and a kept change in the workspace of the task touches a Python file and the Python file exceeds the `300` size limit and the workspace of the task holds a settings file that holds a size rule and a scenario of the item breaks in the workspace of the task, if a session finishes the task with the batch, then the batches service shall refuse the request and name the Python file, the `Python file exceeding the size limit` reason, the scenario, the failure of the scenario and the `breaking scenario` reason.

### [g445] A task whose finish is refused for a step with no handler, at most twice in a row, is repaired with its refused finishes and the batch brief
graph: batches.run
- [r445] While a task of a batch has at most two refused finishes, if the batches service refuses the request to finish the task with the `step with no handler` reason, then the driver shall repair the task with the refused finishes of the task and the batch brief of the batch.

### [g438] A task whose kept change adds a finding of an analysis tool to a Python file is not finished, naming the finding and the Python file adding a finding reason
- [r438] While an item in a batch is `in-batch` and a task of the item is `running` and a kept change in the workspace of the task touches a Python file and the Python file adds a finding of an analysis tool and the workspace of the task holds a settings file that holds a layout rule, if a session finishes the task with the batch, then the batches service shall refuse the request and name the finding, the Python file and the `Python file adding a finding` reason.

### [g439] A task whose kept change touches a Python file that held a finding before it and adds none is finished
- [r439] While an item in a batch is `in-batch` and a task of the item is `running` and a kept change in the workspace of the task touches a Python file and the Python file holds a finding of an analysis tool and the Python file adds no finding and the workspace of the task holds a settings file that holds a layout rule and no scenario breaks in the workspace of the task, when a session finishes the task with the batch, the batches service shall set the status of the task to `done`.

### [g440] A task whose Python file adds a finding and whose chore breaks is not finished, naming both with their reasons
- [r440] While an item in a batch is `in-batch` and a task of the item is `running` and the item holds a chore and the chore breaks in the workspace of the task and a kept change in the workspace of the task touches a Python file and the Python file adds a finding of an analysis tool and the workspace of the task holds a settings file that holds a layout rule, if a session finishes the task with the batch, then the batches service shall refuse the request and name the finding, the Python file, the `Python file adding a finding` reason, the chore and the `chore breaking` reason.

### [g441] A task whose finish is refused for a Python file adding a finding, at most twice in a row, is repaired with its refused finishes and the batch brief
graph: batches.run
- [r441] While a task of a batch has at most two refused finishes, if the batches service refuses the request to finish the task with the `Python file adding a finding` reason, then the driver shall repair the task with the refused finishes of the task and the batch brief of the batch.

### [g442] A batch opened keeps a brief with no lint check and no audit check, which finishing a task runs itself
- [r442] While an item is `ready` and the item meets the readiness bar, when the person opens a batch, the batches service shall keep a batch brief that holds no lint check and keep no audit check in the batch brief.

### [g446] A ready item whose new line's scenario passes on the lay is reopened
- [r446] While an item is `ready` and the item meets the readiness bar and a requirement in the item retires no requirement id and a scenario of the item refers to the requirement id of the requirement and the scenario succeeds in a workspace of a batch, when the person opens the batch, the batches service shall reopen the item and name the scenario.

### [g447] A ready item given back at opening because its scenario passes on the lay frees its share of the review limit for each item it displaces
- [r447] While an item is `ready` and the item meets the readiness bar and a requirement in the item retires no requirement id and a scenario of the item refers to the requirement id of the requirement and the scenario succeeds in a workspace of a batch and the item displaces another item and the item is `ready` and the item meets the readiness bar and the item has no dependency on an item whose status is not `delivered` and the item does not exceed the review limit, when the person opens the batch, the batches service shall allocate the item.

### [g448] A ready item given back at opening because a requirement of it violates a rule frees its share of the review limit for each item it displaces
- [r448] While an item is `ready` and the item meets the readiness bar and a requirement of the item violates a rule and the item displaces another item and the item is `ready` and the item meets the readiness bar and the item has no dependency on an item whose status is not `delivered` and the item does not exceed the review limit, when the person opens a batch, the batches service shall allocate the item.

### [g449] A ready item given back at opening with an item it depends on frees its share of the review limit for each item it displaces
- [r449] While an item is `ready` and the item meets the readiness bar and a requirement of the item violates a rule and a dependency on the item exists and another item has the dependency and the item is `ready` and the item meets the readiness bar and the item displaces another item and the item is `ready` and the item meets the readiness bar and the item has no dependency on an item whose status is not `delivered` and the item does not exceed the review limit, when the person opens a batch, the batches service shall allocate the item.

### [g450] A ready item whose every line retires a requirement is not reopened when the scenario of a line that retires a requirement of another capability passes on the lay
- [r450] While an item is `ready` and the item meets the readiness bar and the item holds no requirement that retires no requirement id and the item holds a requirement of a capability and a scenario of the item refers to the requirement id of the requirement and the scenario succeeds in a workspace of a batch and the requirement retires the requirement id of a requirement of another capability, when the person opens the batch, the batches service shall not reopen the item.

### [g451] A batch whose review's conclude is refused once for its reply has the review mended, told every slip in the reply
graph: batches.run
- [r451] While a batch has exactly one refused conclude and a review folder of the batch holds a findings file that holds a reply, if the reviews service refuses the request to conclude a review of the batch with the `reply outside the findings form` reason, then the driver shall mend the review with every slip in the reply.

### [g452] A batch whose review's conclude is refused twice in a row for its reply has its proposed change reviewed again
graph: batches.run
- [r452] While a batch has exactly two refused concludes, if the reviews service refuses the request to conclude a review of the batch with the `reply outside the findings form` reason, then the driver shall review the proposed change of the batch.

### [g453] A review mended is concluded
graph: batches.run
- [r453] When the reviews service completes the request to mend a review of a batch and returns a review, the driver shall conclude the review.

### [g454] A batch whose review's mend fails has its proposed change reviewed again
graph: batches.run
- [r454] If the reviews service fails the request to mend a review of a batch, then the driver shall review the proposed change of the batch.

### [g455] A batch run with the graph runner where the specification holds no graph declaration of the operation runs the graph the plugin ships
- [r455] While the status of a batch is one of `building` or `in-review` and `langgraph` is `installed` and a shipped graph for an operation exists and this specification holds no graph declaration for the operation, when the person runs the batch with the graph runner, the batches service shall keep a graph run of the shipped graph.

### [g456] A building batch run with the graph runner where the specification holds the graph declaration of the operation has its graph compiled for its base revision and run
- [r456] While a batch is `building` and `langgraph` is `installed` and this specification holds a graph declaration for an operation and a shipped graph for the operation exists, when the person runs the batch with the graph runner, the batches service shall keep a compiled graph for the base revision of the batch and keep a graph run of the compiled graph.

### [g457] A batch in review run with the graph runner where the specification holds the graph declaration of the operation has its graph compiled for its base revision and run
- [r457] While a batch is `in-review` and `langgraph` is `installed` and this specification holds a graph declaration for an operation and a shipped graph for the operation exists, when the person runs the batch with the graph runner, the batches service shall keep a compiled graph for the base revision of the batch and keep a graph run of the compiled graph.

### [g458] A batch started where the settings choose no driver and LangGraph is installed says to run it with the graph runner, and how
- [r458] While no settings file holds a driver setting and `langgraph` is `installed`, when the person opens a batch, the batches service shall return a driving instruction whose chosen driver is `graph runner`.

### [g459] A batch started where the settings choose no driver and LangGraph is missing says to run it by the batch workflow, and how, naming the package and the version the plugin pins
- [r459] While no settings file holds a driver setting and `langgraph` is `missing`, when the person opens a batch, the batches service shall return a driving instruction whose chosen driver is `batch workflow` and name `langgraph` and the version of `langgraph` that the plugin pins.

### [g460] A task whose own workspace breaks a scenario of no item in the batch is repaired with the scenario and its failure, when the batch's submit is refused for it the first time in a row
graph: batches.run
- [r460] While a batch has at most one refused submit and a scenario breaks in the workspace of the batch and no scenario of an item in the batch breaks in the workspace of the batch and an item in the batch is `in-batch` and the scenario breaks in the workspace of a task of the item, if the batches service refuses the request to submit the batch with the `breaking scenario` reason, then the driver shall repair the task with the scenario and the failure of the scenario and the batch brief of the batch, and the driver shall not repair a task that has a workspace that the scenario does not break in.

### [g461] The last task of a batch is repaired, with the batch's branch, for a scenario of no item in the batch that breaks in the batch's workspace and in no task's own, a fault of the tasks together
graph: batches.run
- [r461] While a batch has at most one refused submit and a scenario breaks in the workspace of the batch and no scenario of an item in the batch breaks in the workspace of the batch and the scenario breaks in no workspace of a task of the batch and an item in the batch is `in-batch` and a task of the item is `done` and no task of the batch follows the task, if the batches service refuses the request to submit the batch with the `breaking scenario` reason, then the batches service shall keep the workspace of the batch that holds every kept change of the batch, and the driver shall repair the task with the scenario and the failure of the scenario and the branch of the workspace of the batch and the batch brief of the batch.

### [g462] A building batch monitored gives each task's agent time so far and the batch's cost so far
- [r462] While a batch is `building` and the batch has a task, when the person monitors the batch, the batches service shall return the task, the agent time of the task and the cost of the batch.

### [g463] A task finished runs each test that reads a file its kept change touches
- [r463] While an item in a batch is `in-batch` and a task of the item is `running` and a kept change in the workspace of the task touches a file and a test reads the file and a scenario of the item succeeds in the workspace of the task, when a session finishes the task with the batch, the batches service shall set the status of the task to `done` and keep a test run of the task that selects the test.

### [g464] A task whose kept change touches a file that a breaking test reads is not finished, naming the test and the breaking scenario reason
- [r464] While an item in a batch is `in-batch` and a task of the item is `running` and a kept change in the workspace of the task touches a file and a test reads the file and the test breaks, if a session finishes the task with the batch, then the batches service shall refuse the request and name the test and the `breaking scenario` reason.

### [g465] A task whose finish is refused for a breaking test that reads a file its kept change touches, at most twice in a row, is repaired with its refused finishes and the batch brief
graph: batches.run
- [r465] While a task of a batch has at most two refused finishes and a kept change in the workspace of the task touches a file and a test reads the file and the test breaks, if the batches service refuses the request to finish the task with the `breaking scenario` reason, then the driver shall repair the task with the refused finishes of the task and the batch brief of the batch.

