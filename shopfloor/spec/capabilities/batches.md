---
id: capability/missingmass.io/shopsystem/shopsystem-bdd/batches
kind: capability
title: Batches
narrator: the person
group: service
module: execution
specifies: object batch, object task, service batches
language: codified-2
retired: [g69, r69, g82, r82, g88, r88, g53, r53, g59, r59, g51, r51, g103, r103, g50, r50, g54, r54, g55, r55, g57, r57, g58, r58, g65, r65, g89, r89, g93, r93, g94, r94, g97, r97, g101, r101, g107, r107, g138, r138, g140, r140, g139, r139, g136, r136, g137, r137, g145, r145, g146, r146, g152, r152, g149, r149, g154, r154, g160, r160, g166, r166, g108, r108, g106, r106, g60, r60, g130, r130, g71, r71, g72, r72, g73, r73, g74, r74, g75, r75, g113, r113, g114, r114, g115, r115, g157, r157, g164, r164, g167, r167, g169, r169, g64, r64, g95, r95, g128, r128, g132, r132, g76, r76, g124, r124, g129, r129, g151, r151, g79, r79, g80, r80, g92, r92, g126, r126, g87, r87, g116, r116, g120, r120, g121, r121, g117, r117, g118, r118, g127, r127, g133, r133, g134, r134, g142, r142, g81, r81, g90, r90, g156, r156, g91, r91, g119, r119, g155, r155, g179, r179, g180, r180, g181, r181, g184, r184, g188, r188, g189, r189, g185, r185, g170, r170, g172, r172, g175, r175, g174, r174, g178, r178, g182, r182, g183, r183, g176, r176, g192, r192, g216, r216, g217, r217, g228, r228, g66, r66, g67, r67, g205, r205, g238, r238, g268, r268, g275, r275, g266, r266, g281, r281, g282, r282, g260, r260, g263, r263, g272, r272, g273, r273, g286, r286, g289, r289, g274, r274, g265, r265, g294, r294, g259, r259, g262, r262, g270, r270, g310, r310, g276, r276, g319, r319, g311, r311, g334, r334, g350, r350, g320, r320, g321, r321, g322, r322, g323, r323, g324, r324, g352, r352, g353, r353, g293, r293, g345, r345, g374, r374, g277, r277, g297, r297, g68, r68, g329, r329, g369, r369, g327, r327, g328, r328, g394, r394, g395, r395, g405, r405, g406, r406, g407, r407, g408, r408, g409, r409, g410, r410, g207, r207, g208, r208, g210, r210, g387, r387, g386, r386, g392, r392, g384, r384, g388, r388, g383, r383, g109, r109, g232, r232, g233, r233, g234, r234, g193, r193, g380, r380, g418, r418, g419, r419, g426, r426, g376, r376, g371, r371, g372, r372, g458, r458, g459, r459, g428, r428, g429, r429, g430, r430, g431, r431, g211, r211, g212, r212, g213, r213, g214, r214, g215, r215, g218, r218, g219, r219, g220, r220, g221, r221, g222, r222, g226, r226, g248, r248, g249, r249, g250, r250, g251, r251, g252, r252, g253, r253, g254, r254, g255, r255, g256, r256, g368, r368, g135, r135, g141, r141, g143, r143, g144, r144, g147, r147, g148, r148, g150, r150, g153, r153, g158, r158, g159, r159, g161, r161, g162, r162, g163, r163, g165, r165, g244, r244, g423, r423, g420, r420, g421, r421, g422, r422, g455, r455, g456, r456, g457, r457, g466, r466, g469, r469, g241, r241, g242, r242, g243, r243, g168, r168, g194, r194, g224, r224, g447, r447, g448, r448, g449, r449, g478, r478, g479, r479, g480, r480, g481, r481, g482, r482, g483, r483, g484, r484, g491, r491, g446, r446, g500, r500, g444, r444, g340, r340, g283, r283, g505, r505, g516, r516, g517, r517, r375, r377, r518, r330, r331, r295, r385, r332, r269, r556]
unbuilt: [r578, r579, r580]
---

# Batches

## Purpose
Batches of ready items: opened, their tasks finished in workspaces of their own, items parked, abandoned or delivered
when the change is merged.

## Behaviour

### [r52] A batch abandoned keeps no review folder
When the person abandons a batch, the batches service shall keep no review folder of the batch.

### [r56] A batch resumed gives its plan and asks nothing
While a batch is `building`, when a session resumes the batch, the batches service shall return the batch plan of the batch and not ask a question.

### [r61] A task finishes while a parked item's scenario breaks
While an item in a batch is `in-batch` and a task of the item is `running` and the status of an item in the batch is `needs-input` and a scenario of the item breaks in the workspace of the task, when a session finishes the task, the batches service shall set the status of the task to `done`.

### [r62] A task finishes while another item's scenario succeeds
While an item in a batch is `in-batch` and a task of the item is `running` and another item in the batch is `in-batch` and a scenario of the item succeeds in the workspace of the task, when a session finishes the task, the batches service shall set the status of the task to `done`.

### [r63] A batch monitored gives its items, tasks and their status
While a batch holds an item and the batch has a task, when the person monitors the batch, the batches service shall return the item, the task and the status of the task.

### [r70] A task finishes while a parked item's line is out of the batch
While an item in a batch is `in-batch` and a task of the item is `running` and the status of an item in the batch is `needs-input` and the item has a requirement that is not in the workspace of the batch and a scenario of the item breaks in the workspace of the task, when a session finishes the task, the batches service shall set the status of the task to `done`.

### [r77] A task finishes with its tests run by the workspace's virtual environment
While a task of an item is `running` and the workspace of the task holds a virtual environment and a scenario of the item succeeds in the workspace of the task, when a session finishes the task, the batches service shall set the status of the task to `done`.

### [r78] A task finishes while a scenario its change does not reach breaks
While a task of an item is `running` and a scenario breaks in the workspace of the task and the scenario has a capability and the item holds no requirement id that is in the capability and no kept change in the workspace of the task touches the feature of the capability, when a session finishes the task, the batches service shall set the status of the task to `done`.

### [r83] Amending an item that is not in a batch is refused
While an item is not `in-batch`, if the person amends the item, then the batches service shall refuse the request and name the item.

### [r84] `work settings set` writes a setting in its own table
When the person configures a setting with a setting value, the batches service shall keep a settings file that holds the setting, keep the settings file that conforms to the delivery settings form and complete the request.

### [r85] `work settings set` refuses a setting the plugin does not read
If the person configures a setting that does not conform to the delivery settings form, then the batches service shall refuse the request and name the setting.

### [r86] `work settings set` refuses a value of the wrong type
If the person configures a setting with a setting value that does not conform to the delivery settings form, then the batches service shall refuse the request and name the setting value.

### [r96] An in-batch item amended that does not meet the readiness bar is refused and nothing changes
While an item in a batch is `in-batch` and the item does not meet the readiness bar, if the person amends the item, then the batches service shall refuse the request, name the item and change nothing.

### [r98] A batch opened keeps a brief that holds each batch rule of the settings file
While a settings file holds a batch rule, when the person opens a batch, the batches service shall keep a batch brief that holds the batch rule.

### [r99] A batch opened with no batch rule keeps a brief that holds none
While no settings file holds a batch rule, when the person opens a batch, the batches service shall keep a batch brief that holds no batch rule.

### [r102] Every batch summary states its cost and timing
When the person merges the proposed change of a batch, the batches service shall keep no review folder of the batch and return the batch summary of the batch.

### [r104] Every batch brief holds the batch summary form
When the person opens a batch, the batches service shall keep a batch brief that holds a batch summary form and return the batch brief.

### [r100] Merging a batch's change delivers its items
While an item in a batch is `in-batch`, when the person merges the proposed change of the batch, the batches service shall deliver the item and set the status of the batch to `merged`.

### [r110] An item a ready item depends on and that is not ready is not allocated
While an item is not `ready` or `delivered` and a dependency on the item exists and another item whose status is `ready` has the dependency, when the person opens a batch, the batches service shall not allocate the item.

### [r111] An item parked is suspended and the batch goes on
While an item in a batch is `in-batch`, when a session parks the item, the batches service shall suspend the item with a question and not set the status of the batch to `abandoned`.

### [r112] A batch abandoned restores its items
While a batch is `building`, when the person abandons the batch, the batches service shall set the status of the batch to `abandoned` and restore every item in the batch whose status is `in-batch`.

### [r105] Merging a batch's change resolves the accepted context request of its item
While an item in a batch is `in-batch` and the item has a request line of a context request and the context request is `accepted`, when the person merges the proposed change of the batch, the batches service shall resolve the context request.

### [r125] An item amended with a review finding keeps a change for the finding, which its review accepts
While an item in a batch is `in-batch` and a review of the batch holds a review finding, when the person amends the item with the review finding, the batches service shall keep a kept change for the review finding.

### [r131] A ready item whose change would take the batch past the review limit is not allocated, whether or not it meets the bar
While an item is `ready` and the item exceeds the review limit, when the person opens a batch, the batches service shall not allocate the item.

### [r171] An in-batch item amended with no review finding given keeps a change for the review finding its batch holds open
While an item in a batch is `in-batch` and a review of the batch holds a review finding, when the person amends the item, the batches service shall keep a kept change for the review finding.

### [r173] A batch opened supersedes each accepted decision a laid line's retirement leaves unenforced
While an item is `ready` and the item meets the readiness bar and the item holds a requirement and the requirement retires the requirement id of a requirement that enforces a design-decision whose status is `accepted`, when the person opens a batch, the batches service shall set the status of the design-decision to `superseded`, keep a design-decision that supersedes the design-decision and name the design-decision.

### [r177] A batch opened with two items retiring ids of one decision supersedes it by one decision every retiring line enforces
While an item is `ready` and the item meets the readiness bar and the item holds a requirement and the requirement retires the requirement id of a requirement that enforces a design-decision whose status is `accepted` and a requirement that enforces the design-decision has a requirement id and another item that meets the readiness bar holds another requirement and the requirement retires the requirement id, when the person opens a batch, the batches service shall keep a design-decision that the requirement enforces.

### [r187] A ready item that no longer meets the readiness bar at opening is reopened naming each bar check it does not meet
While an item is `ready` and the item does not meet the readiness bar and the item does not exceed the review limit, when the person opens a batch, the batches service shall reopen the item and name every bar check that the item does not meet.

### [r190] An item picked whose requirement id a capability holds keeps its pack term once renumbered
While an item is `ready` and the item meets the readiness bar and the item holds a term of a pack and a capability holds a requirement id that the item holds, when the person opens a batch, the batches service shall keep the pack that has the term.

### [r191] An item picked whose requirement id a capability holds keeps its operation table once renumbered
While an item is `ready` and the item meets the readiness bar and the item holds an operation table and a capability holds a requirement id that the item holds, when the person opens a batch, the batches service shall keep an adapter contract that holds the operation table.

### [r195] A specification the specification service has applied an item to is validated with the item
When the specification service completes the request to apply an item to a specification, the batches service shall validate the specification with the item.

### [r196] An item whose task's specification fails validation is reopened naming the rules it violates
While the workspace of a task of an item has a specification, when the specification service fails the request to validate the specification, the batches service shall reopen the item and name every rule that a requirement of the item violates.

### [r197] An item whose task's specification is validated is kept in a change that cites it
While the workspace of a task of an item has a specification, when the specification service completes the request to validate the specification, the batches service shall keep a kept change that cites the item.

### [r198] An amended item is applied again to the specification of its task's workspace
While an item in a batch is `in-batch` and a task of the item is `running`, when the person amends the item, the batches service shall apply the item to the specification of the workspace of the task.

### [r199] An in-batch item amended has its features written by the generator its task's workspace holds
While an item in a batch is `in-batch` and a task of the item is `running` and the item holds a requirement and the workspace of the task has a feature generator, when the person amends the item, the batches service shall keep a workspace of the task that holds a feature of the feature generator.

### [r200] An in-batch item amended keeps a corpus of the corpus form in its task's workspace
While an item in a batch is `in-batch` and a task of the item is `running` and the item holds a requirement and this corpus holds the requirement, when the person amends the item, the batches service shall keep a corpus that conforms to the corpus form and keep a workspace of the task that holds the corpus.

### [r201] An in-batch item amended while its task's feature generator is unresponsive is refused, naming the generator
While an item in a batch is `in-batch` and a task of the item is `running` and the workspace of the task has a feature generator and the feature generator is `unresponsive`, if the person amends the item, then the batches service shall refuse the request, name the feature generator and change nothing.

### [r202] A dependent item's task workspace holds the lines of the item it depends on
While an item in a batch is `in-batch` and a task of the item has a workspace and the item has a dependency on an item that holds a requirement, when the person opens the batch, the batches service shall keep the workspace that holds the requirement.

### [r203] An item reopened at opening reopens each item of the batch that depends on it
When the batches service reopens an item in a batch, the batches service shall reopen every item in the batch that has a dependency on the item.

### [r204] An amended item is applied again to the task workspace of each item that depends on it
While an item in a batch is `in-batch` and a task of the item is `running` and the item has a dependency on an item in the batch, when the person amends the item, the batches service shall apply the item to the specification of the workspace of the task.

### [r206] An item picked whose requirement id a capability holds keeps the term it moves once renumbered
While an item is `ready` and the item meets the readiness bar and the item moves a term that means an element and a module holds the element and a capability holds a requirement id that the item holds, when the person opens a batch, the batches service shall keep the module that holds the term.

### [r209] A task finishes with its tests run by the base checkout's `venv` virtual environment
While a task of an item is `running` and a scenario of the item succeeds in the workspace of the task and the workspace of the task holds no virtual environment and the base checkout holds the `venv` virtual environment and the base checkout does not hold the `.venv` virtual environment, when a session finishes the task, the batches service shall set the status of the task to `done`.

### [r223] A layout file's shop directory holds the plan of an opened batch
While a context folder holds a layout file that has a shop directory, when the person opens a batch, the batches service shall keep a batch plan in the shop directory of the layout file.

### [r227] A task in a project folder whose kept change touches a file of its chore finishes
While a session works in a project folder and a task of an item is `running` and the item holds a chore and the chore holds a file and a kept change in the workspace of the task touches the file and the chore does not break in the workspace of the task, when the session finishes the task, the batches service shall set the status of the task to `done`.

### [r229] A batch is not opened where no shared store exists to share its change
While no shared store exists, if the person opens a batch, then the batches service shall refuse the request and name the shared store.

### [r230] A batch is not opened while the issue host denies this repository's access
While the access of the issue host is `denied`, if the person opens a batch, then the batches service shall refuse the request and name the issue host and the `issue host denying access` reason.

### [r231] An item whose laid scenario neither succeeds nor breaks is allocated, naming the scenario
While an item is `ready` and the item meets the readiness bar and a scenario of the item refers to the requirement id of a requirement of the item and a workspace of a batch holds the requirement and the scenario does not succeed in the workspace and the scenario does not break in the workspace, when the person opens the batch, the batches service shall name the scenario.

### [r235] A batch is not opened while the shared store does not answer
While the shared store is `unreachable`, if the person opens a batch, then the batches service shall refuse the request and name the shared store and the `shared store unreachable` reason.

### [r236] A task whose test run selects a few tests finishes with no test worker
While a task of an item is `running` and a scenario of the item succeeds in the workspace of the task and a test run of the task selects at most ten tests, when a session finishes the task, the batches service shall set the status of the task to `done` and keep a test run of the task whose parallelism is `serial`.

### [r237] A batch whose items hold a few requirements opens with no test worker
While an item is `ready` and the item holds a requirement and the item meets the readiness bar and the item holds at most ten requirements, when the person opens a batch, the batches service shall keep a test run of the batch whose parallelism is `serial`.

### [r239] A task whose kept change adds a layout path to a Python file finishes where the context holds no layout rule
While a task of an item is `running` and a kept change in the workspace of the task touches a Python file and the Python file adds a layout path and no settings file holds a layout rule and no scenario breaks in the workspace of the task, when a session finishes the task, the batches service shall set the status of the task to `done`.

### [r240] A review brief holds no code rule the context does not hold
While no settings file holds a review check, the batches service shall not keep a review brief that holds a code rule that no settings file holds.

### [r245] The workspace name of an item's task holds the item id of the item, of either form
While an item is `ready` and the item meets the readiness bar and the item id of the item conforms to the item id form, when the person opens a batch, the batches service shall keep a task of the item whose workspace has a workspace name that holds the item id of the item.

### [r247] A merged batch names each started epic it moved with the epic's items still to deliver, to read again
While an epic whose status is `started` holds an item in a batch, when the person merges the proposed change of the batch, the batches service shall return the epic and every item in the epic whose status is not `delivered`.

### [r246] A merged batch names no started epic it did not move
While a batch exists and an epic whose status is `started` holds no item in the batch, when the person merges the proposed change of the batch, the batches service shall not return the epic.

### [r261] A task repaired is finished again
When the implementers service completes the request to repair a task, the driver shall finish the task.
graph: batches.run

### [r264] A task built is finished
When the implementers service completes the request to build a task, the driver shall finish the task.
graph: batches.run

### [r267] A proposed change reviewed has its review concluded
When the reviews service completes the request to review a proposed change and returns a review, the driver shall conclude the review.
graph: batches.run

### [r271] A building batch whose last item is parked is abandoned
While a batch is `building` and the status of every item in the batch is `needs-input`, when the batches service completes the request to park an item in the batch, the driver shall abandon the batch.
graph: batches.run

### [r279] A task whose chore breaks is not finished, naming the chore breaking reason
While a task of an item is `running` and the item holds a chore and the chore breaks in the workspace of the task, if a session finishes the task, then the batches service shall refuse the request and name the chore and the `chore breaking` reason.

### [r280] A task that touches a file outside its chore is not finished, naming the file outside the chore reason
While a task of an item is `running` and the item holds a chore and a kept change in the workspace of the task touches a file that is not in the chore, if a session finishes the task, then the batches service shall refuse the request and name the file and the `file outside the chore` reason.

### [r278] A task whose kept change adds a layout path to a Python file is not finished, naming the Python file adding a layout path reason
While a task of an item is `running` and a kept change in the workspace of the task touches a Python file and the Python file adds a layout path and the workspace of the task holds a settings file that holds a layout rule, if a session finishes the task, then the batches service shall refuse the request and name the layout path, the Python file and the `Python file adding a layout path` reason.

### [r284] A batch submitted has its review brief written
When the batches service completes the request to submit a batch and returns a proposed change, the driver shall brief the batch.
graph: batches.run

### [r285] A batch whose review brief is written has its proposed change reviewed
When the batches service completes the request to brief a batch and returns a review brief, the driver shall review the proposed change of the batch.
graph: batches.run

### [r287] A batch whose review is concluded with no open finding to fix now on its proposed change ends its run done
While a batch has a proposed change and no review finding on the proposed change whose triage is `fix now` is `open`, when the reviews service completes the request to conclude a review of the batch, the batches service shall complete the request to run the batch.
graph: batches.run

### [r288] A completed correction of a review finding sets its status to corrected
When the implementers service completes the request to correct a review finding, the batches service shall set the status of the review finding to `corrected`.

### [r290] An item whose task's finish is refused a third time in a row for one reason is parked, naming the reason
While a task of an item has at least three refused finishes and a refused finish of the task has a reason, if the batches service refuses the request to finish the task, then the driver shall park the item and name the reason.
graph: batches.run

### [r291] A refused finish of a task is kept by the batches service, so any driver reads the count
If the batches service refuses the request to finish a task, then the batches service shall keep a refused finish of the task that has a reason.

### [r292] A finish done of a task starts the count of its refused finishes again
While a task has a refused finish, when the batches service completes the request to finish the task, the batches service shall keep no refused finish of the task.

### [r296] A chore task whose kept change touches its own changelog entry finishes
While a task of an item is `running` and the item holds a chore and a kept change in the workspace of the task touches the changelog entry of the task and the chore does not break in the workspace of the task, when a session finishes the task, the batches service shall set the status of the task to `done`.

### [r298] A task finished with its batch is done
While an item in a batch is `in-batch` and a task of the item is `running` and a scenario of the item succeeds in the workspace of the task, when a session finishes the task with the batch, the batches service shall set the status of the task to `done`.

### [r299] An item parked with its batch and a question is suspended with the question
While an item in a batch is `in-batch`, when a session parks the item with the batch and a question, the batches service shall suspend the item with the question.

### [r300] A task whose kept change pushes a Python file over the size limit is not finished, naming the Python file exceeding the size limit reason
While an item in a batch is `in-batch` and a task of the item is `running` and a kept change in the workspace of the task touches a Python file and the Python file exceeds the `300` size limit and the workspace of the task holds a settings file that holds a size rule, if a session finishes the task with the batch, then the batches service shall refuse the request and name the Python file and the `Python file exceeding the size limit` reason.

### [r301] A batch monitored gives itself in the read object form
When the person monitors a batch, the batches service shall return the batch that conforms to the read object form.

### [r302] A batch monitored gives each task in the read object form
While a batch has a task, when the person monitors the batch, the batches service shall return the task that conforms to the read object form.

### [r303] A batch monitored gives each item in the read object form
While a batch holds an item, when the person monitors the batch, the batches service shall return the item that conforms to the read object form.

### [r304] A batch monitored gives each workspace of a task in the read object form
While a task of a batch has a workspace, when the person monitors the batch, the batches service shall return the workspace that conforms to the read object form.

### [r305] A batch monitored gives each kept change of a workspace in the read object form
While a workspace of a batch holds a kept change, when the person monitors the batch, the batches service shall return the kept change that conforms to the read object form.

### [r306] A batch monitored gives its proposed change in the read object form
While a batch has a proposed change, when the person monitors the batch, the batches service shall return the proposed change that conforms to the read object form.

### [r307] A batch monitored gives each review finding in the read object form
While a review of a batch holds a review finding, when the person monitors the batch, the batches service shall return the review finding that conforms to the read object form.

### [r308] A batch monitored gives each refused finish and its reason in the read object form
While a task of a batch has a refused finish, when the person monitors the batch, the batches service shall return the refused finish that conforms to the read object form.

### [r309] A batch monitored gives the reason of each refused finish in the read object form
While a task of a batch has a refused finish and the refused finish has a reason, when the person monitors the batch, the batches service shall return the reason that conforms to the read object form.

### [r312] A concluded review has every finding to fix now on its batch's proposed change corrected
While a review finding on the proposed change of a batch is `open` and the triage of the review finding is `fix now`, when the reviews service completes the request to conclude a review of the batch, the driver shall correct every review finding on the proposed change of the batch whose triage is `fix now` and whose status is `open`.
graph: batches.run

### [r313] A batch monitored in a project folder gives a kept change that conflicts with another on a file they touch in the read object form
While a session works in a project folder and a kept change in a workspace of a batch touches a file and the kept change conflicts with another kept change that touches the file, when the session monitors the batch, the batches service shall return the kept change that conforms to the read object form.

### [r314] A batch monitored in a project folder gives each workspace of a task holding the project folder
While a session works in a project folder and a task of a batch has a workspace, when the session monitors the batch, the batches service shall return the workspace that holds the project folder.

### [r315] A task finishes while the tests of another task of its batch run
While a batch is `building` and a task of the batch has a test run that has no duration and another task of an item in the batch is `running` and a scenario of the item succeeds in the workspace of the task, when a session finishes the task, the batches service shall set the status of the task to `done`.

### [r316] A review finding a concluded review confirms is fixed
While a review of a batch confirms a review finding, when the reviews service completes the request to conclude the review, the batches service shall set the status of the review finding to `fixed`.

### [r317] A batch monitored gives a review finding a later review confirms as fixed
While a review of a batch confirms a review finding, when the person monitors the batch, the batches service shall return the review finding whose status is `fixed`.

### [r318] A node run routed returns a next request for each transition it takes, holding every thing the next operation takes
While a node run for a graph node has an operation outcome and a graph transition that leaves the graph node holds the operation outcome and the graph transition holds no precondition and the graph transition reaches another graph node for an operation and the operation takes a referent, when the driver routes the node run with a batch, the batches service shall return a next request for the operation that holds the referent.

### [r325] A building batch run is resumed
While a batch is `building`, when the person runs the batch, the driver shall resume the batch.
graph: batches.run

### [r326] A batch run in review has its review brief written
While a batch is `in-review`, when the person runs the batch, the driver shall brief the batch.
graph: batches.run

### [r333] A node run routed on a transition to an exit node returns the exit node, which ends the run
While a node run for a graph node has an operation outcome and a graph transition that leaves the graph node holds the operation outcome and the graph transition holds no precondition and the graph transition reaches an exit node, when the driver routes the node run with a batch, the batches service shall return the exit node.

### [r335] A done task repaired after a refused submit is finished again
While a batch is `building` and an item in the batch is `in-batch` and a task of the item is `done` and a scenario of the item succeeds in the workspace of the task, when a session finishes the task with the batch, the batches service shall set the status of the task to `done`.

### [r336] A done task whose scenario breaks after its repair is refused again
While a batch is `building` and an item in the batch is `in-batch` and a task of the item is `done` and a scenario of the item breaks in the workspace of the task, if a session finishes the task with the batch, then the batches service shall refuse the request and name the scenario.

### [r337] An abandoned batch refuses its run, naming the batch abandoned reason
When the batches service completes the request to abandon a batch, the batches service shall refuse the request to run the batch and name the `batch abandoned` reason.
graph: batches.run

### [r338] A node run whose outcome no transition takes is refused, naming its replied reason
While a node run for a graph node has an operation outcome and no graph transition that leaves the graph node holds the operation outcome, if the driver routes the node run with a batch, then the batches service shall refuse the request and name the graph node, the operation outcome, the replied reason of the node run and the `graph node outcome no graph transition takes` reason.

### [r341] Every task of the item whose kept change conflicts is repaired with the file and the branch, while the batch's submit is refused at most twice in a row for one reason
While a batch has at most two refused submits and a kept change that cites an item in the batch touches a file and the kept change conflicts with a kept change in a workspace of the batch, if the batches service refuses the request to submit the batch with the `conflicting kept change` reason, then the driver shall repair every task of the item with the file and the branch of the workspace.
graph: batches.run

### [r342] Only the task whose own kept change cites no item of its batch is repaired, with the kept change and its branch, while the batch's submit is refused at most twice in a row for one reason
While a batch has at most two refused submits and a kept change of a task of the batch cites no item in the batch, if the batches service refuses the request to submit the batch with the `kept change citing no item` reason, then the driver shall repair the task with the kept change and the branch of the workspace of the task.
graph: batches.run

### [r343] The item whose kept change conflicts is parked, naming the reason, when the batch's submit is refused a third time in a row for one reason
While a batch has at least three refused submits and a refused submit of the batch has a reason and a kept change that cites an item in the batch conflicts with a kept change in a workspace of the batch, if the batches service refuses the request to submit the batch with the `conflicting kept change` reason, then the driver shall park the item and name the reason.
graph: batches.run

### [r339] The item of the task whose own kept change cites no item of its batch is parked, naming the reason, when the batch's submit is refused a third time in a row for one reason
While a batch has at least three refused submits and a refused submit of the batch has a reason and an item in the batch has a task and a kept change of the task cites no item in the batch, if the batches service refuses the request to submit the batch with the `kept change citing no item` reason, then the driver shall park the item and name the reason.
graph: batches.run

### [r344] Every task of an item whose scenario breaks is repaired when the submit is refused with the breaking scenario reason
While a scenario of an item in a batch breaks in the workspace of the batch, if the batches service refuses the request to submit the batch with the `breaking scenario` reason, then the driver shall repair every task of the item.
graph: batches.run

### [r346] A task finishes while its workspace holds another task's merged kept change that cites no item of the batch
While a task of an item in a batch is `running` and a scenario of the item succeeds in the workspace of the task and the workspace of the task holds a kept change that the task does not have and the kept change cites no item in the batch, when a session finishes the task, the batches service shall set the status of the task to `done`.

### [r347] A task whose own kept change cites no item of its batch is not finished, naming the kept change citing no item reason
While an item in a batch is `in-batch` and a task of the item is `running` and a kept change of the task cites no item in the batch, if a session finishes the task with the batch, then the batches service shall refuse the request and name the kept change and the `kept change citing no item` reason.

### [r348] A task whose finish is refused for its own kept change citing no item, at most twice in a row, is repaired with the kept change
While a task of an item in a batch has at most two refused finishes and a kept change of the task cites no item in the batch, if the batches service refuses the request to finish the task with the `kept change citing no item` reason, then the driver shall repair the task with the kept change.
graph: batches.run

### [r349] A refused node run that no transition routes onward is refused, naming its own replied reason
While a node run for a graph node has a replied reason and the node run has no next request and the node run has no exit node, if the driver routes the node run with a batch, then the batches service shall refuse the request and name the graph node, the operation outcome of the node run, the replied reason and the `graph node refused with no next request` reason.

### [r351] The item of a task whose workspace holds a kept change that no task of the batch has and that cites no item of the batch is parked, naming the reason, when the batch's submit is refused a third time in a row for one reason
While a batch has at least three refused submits and a refused submit of the batch has a reason and an item in the batch has a task and the workspace of the task holds a kept change and no task of the batch has the kept change and the kept change cites no item in the batch, if the batches service refuses the request to submit the batch with the `kept change citing no item` reason, then the driver shall park the item and name the reason.
graph: batches.run

### [r354] A run of a batch awaiting merge ends at once
While a batch is `awaiting-merge` and the batch has a proposed change, when the person runs the batch, the batches service shall complete the request to run the batch and name the proposed change.
graph: batches.run

### [r355] A node run with a replied reason whose outcome no transition takes, as an agent's failed reply with its own reason, is refused naming that reason
While a node run for a graph node has an operation outcome and the node run has a replied reason and no graph transition that leaves the graph node holds the operation outcome, if the driver routes the node run with a batch, then the batches service shall refuse the request and name the graph node, the operation outcome, the replied reason and the `graph node outcome no graph transition takes` reason.

### [r356] A run whose task's build fails is refused, naming the task
If the implementers service fails the request to build a task of a batch, then the batches service shall refuse the request to run the batch and name the task.
graph: batches.run

### [r357] A run whose task's repair fails is refused, naming the task
If the implementers service fails the request to repair a task of a batch, then the batches service shall refuse the request to run the batch and name the task.
graph: batches.run

### [r358] A run whose finding's correction fails is refused, naming the review finding
If the implementers service fails the request to correct a review finding on the proposed change of a batch, then the batches service shall refuse the request to run the batch and name the review finding.
graph: batches.run

### [r359] A task whose workspace holds a kept change citing no item of the batch through a merge of another task's branch is repaired with that branch, to merge it again, while the batch's submit is refused at most twice in a row for one reason
While a batch has at most two refused submits and the workspace of a task of the batch has a branch and the workspace of another task of the batch holds a kept change that merges the branch and the workspace of the task holds a kept change and no task of the batch has the kept change and the kept change cites no item in the batch, if the batches service refuses the request to submit the batch with the `kept change citing no item` reason, then the driver shall repair the task with the kept change and the branch.
graph: batches.run

### [r360] Every task whose workspace holds a kept change that no task of the batch has and that cites no item of the batch, through no merge of another task's branch, is repaired with the kept change and its own branch, while the batch's submit is refused at most twice in a row for one reason
While a batch has at most two refused submits and the workspace of a task of the batch holds a kept change and no task of the batch has the kept change and the kept change cites no item in the batch and no kept change in the workspace of the task merges the branch of the workspace of a task of the batch, if the batches service refuses the request to submit the batch with the `kept change citing no item` reason, then the driver shall repair the task with the kept change and the branch of the workspace of the task.
graph: batches.run

### [r362] A task whose finish is refused for its breaking chore, at most twice in a row, is repaired with its refused finishes and the batch brief
While a task of a batch has at most two refused finishes, if the batches service refuses the request to finish the task with the `chore breaking` reason, then the driver shall repair the task with the refused finishes of the task and the batch brief of the batch.
graph: batches.run

### [r363] A task whose finish is refused for a file outside its chore, at most twice in a row, is repaired with the file, its refused finishes and the batch brief
While a task of an item in a batch has at most two refused finishes and the item holds a chore and a kept change in the workspace of the task touches a file that is not in the chore, if the batches service refuses the request to finish the task with the `file outside the chore` reason, then the driver shall repair the task with the file and the refused finishes of the task and the batch brief of the batch.
graph: batches.run

### [r364] A task whose finish is refused for a kept change touching a feature, at most twice in a row, is repaired with its refused finishes and the batch brief
While a task of a batch has at most two refused finishes, if the batches service refuses the request to finish the task with the `kept change touching a feature` reason, then the driver shall repair the task with the refused finishes of the task and the batch brief of the batch.
graph: batches.run

### [r365] A task whose finish is refused for a Python file adding a layout path, at most twice in a row, is repaired with its refused finishes and the batch brief
While a task of a batch has at most two refused finishes, if the batches service refuses the request to finish the task with the `Python file adding a layout path` reason, then the driver shall repair the task with the refused finishes of the task and the batch brief of the batch.
graph: batches.run

### [r366] A task whose finish is refused for a Python file exceeding the size limit, at most twice in a row, is repaired with its refused finishes and the batch brief
While a task of a batch has at most two refused finishes, if the batches service refuses the request to finish the task with the `Python file exceeding the size limit` reason, then the driver shall repair the task with the refused finishes of the task and the batch brief of the batch.
graph: batches.run

### [r367] A running task whose scenario breaks is not finished, naming the scenario, its failure and the breaking scenario reason
While an item in a batch is `in-batch` and a task of the item is `running` and a scenario of the item breaks in the workspace of the task, if a session finishes the task with the batch, then the batches service shall refuse the request and name the scenario, the failure of the scenario and the `breaking scenario` reason.

### [r361] A task whose finish is refused for a breaking scenario, at most twice in a row, is repaired with the scenario, its failure, the task's refused finishes and the batch brief
While a task of an item in a batch has at most two refused finishes and a scenario of the item breaks in the workspace of the task, if the batches service refuses the request to finish the task with the `breaking scenario` reason, then the driver shall repair the task with the scenario and the failure of the scenario and the refused finishes of the task and the batch brief of the batch.
graph: batches.run

### [r370] A resumed batch has each running task whose item holds only model lines or terms finished, with no build asked
While a batch is `building` and a task of an item in the batch is `running` and the item holds no requirement and the item holds no chore, when the batches service completes the request to resume the batch, the driver shall finish the task with the batch.
graph: batches.run

### [r373] A run whose submit is refused a second time in a row for a scenario of no item in the batch is refused, naming the scenario
While a batch has at least two refused submits and a scenario breaks in the workspace of the batch and no scenario of an item in the batch breaks in the workspace of the batch, if the batches service refuses the request to submit the batch with the `breaking scenario` reason, then the batches service shall refuse the request to run the batch and name the scenario.
graph: batches.run

### [r378] A task finishes while its workspace holds another task's merged kept change that touches a feature
While a task of an item in a batch is `running` and a scenario of the item succeeds in the workspace of the task and the workspace of the task holds a kept change that the task does not have and the kept change touches a feature, when a session finishes the task, the batches service shall set the status of the task to `done`.

### [r379] A task whose own change touches a feature is not finished, naming the kept change touching a feature reason
While a task of an item is `running` and a kept change of the task touches a feature, if a session finishes the task, then the batches service shall refuse the request and name the kept change and the `kept change touching a feature` reason.

### [r381] A refused conclude of a batch's review is kept by the batches service, so any driver reads the count
If the reviews service refuses the request to conclude a review of a batch, then the batches service shall keep a refused conclude of the batch that has a reason.
graph: batches.run

### [r382] A conclude done of a batch's review starts the count of its refused concludes again
While a batch has a refused conclude, when the reviews service completes the request to conclude a review of the batch, the batches service shall keep no refused conclude of the batch.
graph: batches.run

### [r391] A batch resumed gives each running chore task its check naming the task's workspace
While a batch is `building` and a task of an item in the batch is `running` and the item holds a chore, when a session resumes the batch, the batches service shall return a chore check that holds the workspace of the task.

### [r393] A batch opened keeps a brief that holds each chore and its check naming each task's workspace
While an item is `ready` and the item holds a chore and the item meets the readiness bar, when the person opens a batch, the batches service shall keep a batch brief that holds the chore and keep a chore check in the batch brief that holds the workspace of a task of the batch.

### [r397] A resumed batch has each running task whose workspace holds a kept change citing its item finished, with no build asked
While a batch is `building` and a task of an item in the batch is `running` and the workspace of the task holds a kept change that cites the item and the item holds a requirement or the item holds a chore, when the batches service completes the request to resume the batch, the driver shall finish the task with the batch.
graph: batches.run

### [r398] A resumed batch has each running task whose workspace holds no kept change citing its item built with the batch brief
While a batch is `building` and a task of an item in the batch is `running` and the workspace of the task holds no kept change that cites the item and the item holds a requirement or the item holds a chore, when the batches service completes the request to resume the batch, the driver shall build the task with the batch brief of the batch.
graph: batches.run

### [r396] A resumed batch has each running task whose only kept change citing its item is an amendment built with the batch brief
While a batch is `building` and a task of an item in the batch is `running` and the workspace of the task holds an amendment that cites the item and the workspace of the task holds exactly one kept change that cites the item and the item holds a requirement or the item holds a chore, if the batches service completes the request to resume the batch, then the driver shall build the task with the batch brief of the batch.
graph: batches.run

### [r400] A batch whose every task of an item still in it is done when a task is finished, with no open review finding to fix now of such an item, is submitted
While a batch is `building` and the status of an item in the batch is not `needs-input` and no task of an item in the batch whose status is `in-batch` is `pending` and no task of an item in the batch whose status is `in-batch` is `running` and no task of an item in the batch whose status is `in-batch` is `failed` and no review of the batch holds a review finding whose triage is `fix now` and whose status is `open` that cites an item whose status is `in-batch`, when the batches service completes the request to finish a task of the batch, the driver shall submit the batch.
graph: batches.run

### [r401] A batch whose every task of an item still in it is done when an item is parked, with no open review finding to fix now of such an item, is submitted
While a batch is `building` and the status of an item in the batch is not `needs-input` and no task of an item in the batch whose status is `in-batch` is `pending` and no task of an item in the batch whose status is `in-batch` is `running` and no task of an item in the batch whose status is `in-batch` is `failed` and no review of the batch holds a review finding whose triage is `fix now` and whose status is `open` that cites an item whose status is `in-batch`, when the batches service completes the request to park an item in the batch, the driver shall submit the batch.
graph: batches.run

### [r402] A batch whose every task of an item still in it is done when a task is finished has each open review finding to fix now with no correction under way corrected
While a batch is `building` and no task of an item in the batch whose status is `in-batch` is `pending` and no task of an item in the batch whose status is `in-batch` is `running` and no task of an item in the batch whose status is `in-batch` is `failed` and a review of the batch holds a review finding and the review finding is `open` and the triage of the review finding is `fix now` and the review finding cites an item in the batch and the status of the item is not `needs-input` and no correction for the review finding exists, when the batches service completes the request to finish a task of the batch, the driver shall correct the review finding.
graph: batches.run

### [r403] A batch whose every task of an item still in it is done when an item is parked has each open review finding to fix now with no correction under way corrected
While a batch is `building` and no task of an item in the batch whose status is `in-batch` is `pending` and no task of an item in the batch whose status is `in-batch` is `running` and no task of an item in the batch whose status is `in-batch` is `failed` and a review of the batch holds a review finding and the review finding is `open` and the triage of the review finding is `fix now` and the review finding cites an item in the batch and the status of the item is not `needs-input` and no correction for the review finding exists, when the batches service completes the request to park an item in the batch, the driver shall correct the review finding.
graph: batches.run

### [r404] A review finding the driver has corrected keeps its correction as under way
When the driver corrects a review finding, the batches service shall keep a correction for the review finding.

### [r399] A batch resumed keeps no correction of the run before it
When the driver resumes a batch, the batches service shall keep no correction for a review finding on the proposed change of the batch.

### [r411] A resumed batch whose every task of an item still in it is done, with no open review finding to fix now of such an item, is submitted
While a batch is `building` and the status of an item in the batch is not `needs-input` and no task of an item in the batch whose status is `in-batch` is `pending` and no task of an item in the batch whose status is `in-batch` is `running` and no task of an item in the batch whose status is `in-batch` is `failed` and no review of the batch holds a review finding whose triage is `fix now` and whose status is `open` that cites an item whose status is `in-batch`, when the batches service completes the request to resume the batch, the driver shall submit the batch.
graph: batches.run

### [r412] A resumed batch whose every task of an item still in it is done has each open review finding to fix now of such an item corrected
While a batch is `building` and no task of an item in the batch whose status is `in-batch` is `pending` and no task of an item in the batch whose status is `in-batch` is `running` and no task of an item in the batch whose status is `in-batch` is `failed` and a review of the batch holds a review finding and the review finding is `open` and the triage of the review finding is `fix now` and the review finding cites an item in the batch and the status of the item is not `needs-input`, when the batches service completes the request to resume the batch, the driver shall correct the review finding.
graph: batches.run

### [r413] A batch another run holds refuses a second run, naming the run that holds it
While a batch is not `awaiting-merge` and a driving run holds the batch and the driving run is `running`, if the person runs the batch, then the batches service shall refuse the request and name the driving run and the `batch held by another run` reason.
graph: batches.run

### [r414] A building batch that no run holds is held by the run that starts
While a batch is `building` and no driving run holds the batch, when the person runs the batch, the batches service shall keep a driving run that holds the batch.

### [r415] A batch in review that no run holds is held by the run that starts
While a batch is `in-review` and no driving run holds the batch, when the person runs the batch, the batches service shall keep a driving run that holds the batch.

### [r416] The hold on a batch ends with its run
While a driving run holds a batch and the driving run is `running`, when the driver ends the driving run, the batches service shall set the status of the driving run to `ended` and keep a batch that the driving run does not hold.

### [r417] A batch held by a run that no longer runs is taken over
While a batch is not `awaiting-merge` and a driving run holds the batch and the driving run is `lost`, when the person runs the batch, the batches service shall set the status of the driving run to `ended` and keep another driving run that holds the batch.

### [r424] A batch merged keeps its run log for its measurement
While a batch has a run log, when the person merges the proposed change of the batch, the batches service shall keep the run log.

### [r425] A batch abandoned keeps its run log for its measurement
While a batch has a run log, when the person abandons the batch, the batches service shall keep the run log.

### [r435] A task finishes with a test invocation that names the base checkout's virtual environment
While a task of an item is `running` and a scenario of the item succeeds in the workspace of the task and the workspace of the task holds no virtual environment and the base checkout holds a virtual environment and a settings file holds a test invocation that holds the virtual environment, when a session finishes the task, the batches service shall set the status of the task to `done`.

### [r427] A task finishes with a test invocation that begins with a variable
While a task of an item is `running` and a scenario of the item succeeds in the workspace of the task and the workspace of the task holds no virtual environment and the base checkout holds a virtual environment and a settings file holds a test invocation that holds a variable, when a session finishes the task, the batches service shall set the status of the task to `done`.

### [r436] A batch opened keeps a brief whose test invocation names the base checkout's virtual environment
While an item is `ready` and the item holds a requirement and the item meets the readiness bar and the base checkout holds a virtual environment, when the person opens a batch, the batches service shall keep a batch brief that holds a test invocation that holds the virtual environment.

### [r437] A task whose changelog entry mentions a retired name is not finished, naming the retired name and the changelog entry mentioning a retired name reason
While an item in a batch is `in-batch` and a task of the item is `running` and the changelog entry of the task mentions a retired name, if a session finishes the task with the batch, then the batches service shall refuse the request and name the retired name, the changelog entry and the `changelog entry mentioning a retired name` reason.

### [r432] A task whose finish is refused for a changelog entry mentioning a retired name, at most twice in a row, is repaired
While a task of a batch has at most two refused finishes and the changelog entry of the task mentions a retired name, if the batches service refuses the request to finish the task with the `changelog entry mentioning a retired name` reason, then the driver shall repair the task with the changelog entry and the refused finishes of the task and the batch brief of the batch.
graph: batches.run

### [r434] A batch opened keeps a brief whose test invocations hold no variable and name each task's workspace
While an item is `ready` and the item holds a requirement and the item meets the readiness bar, when the person opens a batch, the batches service shall keep a batch brief that holds a test invocation that holds no variable and keep a test invocation in the batch brief that holds the workspace of a task of the batch.

### [r443] A task whose item's scenario has a step with no handler is not finished, naming the step and the step with no handler reason
While an item in a batch is `in-batch` and a task of the item is `running` and a scenario of the item has a step that has no handler, if a session finishes the task with the batch, then the batches service shall refuse the request and name the step and the `step with no handler` reason.

### [r445] A task whose finish is refused for a step with no handler, at most twice in a row, is repaired with its refused finishes and the batch brief
While a task of a batch has at most two refused finishes, if the batches service refuses the request to finish the task with the `step with no handler` reason, then the driver shall repair the task with the refused finishes of the task and the batch brief of the batch.
graph: batches.run

### [r438] A task whose kept change adds a finding of an analysis tool to a Python file is not finished, naming the finding and the Python file adding a finding reason
While an item in a batch is `in-batch` and a task of the item is `running` and a kept change in the workspace of the task touches a Python file and the Python file adds a finding of an analysis tool and the workspace of the task holds a settings file that holds a layout rule, if a session finishes the task with the batch, then the batches service shall refuse the request and name the finding, the Python file and the `Python file adding a finding` reason.

### [r439] A task whose kept change touches a Python file that held a finding before it and adds none is finished
While an item in a batch is `in-batch` and a task of the item is `running` and a kept change in the workspace of the task touches a Python file and the Python file holds a finding of an analysis tool and the Python file adds no finding and the workspace of the task holds a settings file that holds a layout rule and no scenario breaks in the workspace of the task, when a session finishes the task with the batch, the batches service shall set the status of the task to `done`.

### [r440] A task whose Python file adds a finding and whose chore breaks is not finished, naming both with their reasons
While an item in a batch is `in-batch` and a task of the item is `running` and the item holds a chore and the chore breaks in the workspace of the task and a kept change in the workspace of the task touches a Python file and the Python file adds a finding of an analysis tool and the workspace of the task holds a settings file that holds a layout rule, if a session finishes the task with the batch, then the batches service shall refuse the request and name the finding, the Python file, the `Python file adding a finding` reason, the chore and the `chore breaking` reason.

### [r441] A task whose finish is refused for a Python file adding a finding, at most twice in a row, is repaired with its refused finishes and the batch brief
While a task of a batch has at most two refused finishes, if the batches service refuses the request to finish the task with the `Python file adding a finding` reason, then the driver shall repair the task with the refused finishes of the task and the batch brief of the batch.
graph: batches.run

### [r442] A batch opened keeps a brief with no lint check and no audit check, which finishing a task runs itself
While an item is `ready` and the item meets the readiness bar, when the person opens a batch, the batches service shall keep a batch brief that holds no lint check and keep no audit check in the batch brief.

### [r450] A ready item whose every line retires a requirement is not reopened when the scenario of a line that retires a requirement of another capability passes on the lay
While an item is `ready` and the item meets the readiness bar and the item holds no requirement that retires no requirement id and the item holds a requirement of a capability and a scenario of the item refers to the requirement id of the requirement and the scenario succeeds in a workspace of a batch and the requirement retires the requirement id of a requirement of another capability, when the person opens the batch, the batches service shall not reopen the item.

### [r451] A batch whose review's conclude is refused once for its reply has the review mended, told every slip in the reply
While a batch has exactly one refused conclude and a review folder of the batch holds a findings file that holds a reply, if the reviews service refuses the request to conclude a review of the batch with the `reply outside the findings form` reason, then the driver shall mend the review with every slip in the reply.
graph: batches.run

### [r452] A batch whose review's conclude is refused twice in a row for its reply has its proposed change reviewed again
While a batch has exactly two refused concludes, if the reviews service refuses the request to conclude a review of the batch with the `reply outside the findings form` reason, then the driver shall review the proposed change of the batch.
graph: batches.run

### [r453] A review mended is concluded
When the reviews service completes the request to mend a review of a batch and returns a review, the driver shall conclude the review.
graph: batches.run

### [r454] A batch whose review's mend fails has its proposed change reviewed again
If the reviews service fails the request to mend a review of a batch, then the driver shall review the proposed change of the batch.
graph: batches.run

### [r460] A task whose own workspace breaks a scenario of no item in the batch is repaired with the scenario and its failure, when the batch's submit is refused for it the first time in a row
While a batch has at most one refused submit and a scenario breaks in the workspace of the batch and no scenario of an item in the batch breaks in the workspace of the batch and an item in the batch is `in-batch` and the scenario breaks in the workspace of a task of the item, if the batches service refuses the request to submit the batch with the `breaking scenario` reason, then the driver shall repair the task with the scenario and the failure of the scenario and the batch brief of the batch, and the driver shall not repair a task that has a workspace that the scenario does not break in.
graph: batches.run

### [r461] The last task of a batch is repaired, with the batch's branch, for a scenario of no item in the batch that breaks in the batch's workspace and in no task's own, a fault of the tasks together
While a batch has at most one refused submit and a scenario breaks in the workspace of the batch and no scenario of an item in the batch breaks in the workspace of the batch and the scenario breaks in no workspace of a task of the batch and an item in the batch is `in-batch` and a task of the item is `done` and no task of the batch follows the task, if the batches service refuses the request to submit the batch with the `breaking scenario` reason, then the batches service shall keep the workspace of the batch that holds every kept change of the batch, and the driver shall repair the task with the scenario and the failure of the scenario and the branch of the workspace of the batch and the batch brief of the batch.
graph: batches.run

### [r462] A building batch monitored gives each task's agent time so far and the batch's cost so far
While a batch is `building` and the batch has a task, when the person monitors the batch, the batches service shall return the task, the agent time of the task and the cost of the batch.

### [r463] A task finished runs each test that reads a file its kept change touches
While an item in a batch is `in-batch` and a task of the item is `running` and a kept change in the workspace of the task touches a file and a test reads the file and a scenario of the item succeeds in the workspace of the task, when a session finishes the task with the batch, the batches service shall set the status of the task to `done` and keep a test run of the task that selects the test.

### [r464] A task whose kept change touches a file that a breaking test reads is not finished, naming the test and the breaking scenario reason
While an item in a batch is `in-batch` and a task of the item is `running` and a kept change in the workspace of the task touches a file and a test reads the file and the test breaks, if a session finishes the task with the batch, then the batches service shall refuse the request and name the test and the `breaking scenario` reason.

### [r465] A task whose finish is refused for a breaking test that reads a file its kept change touches, at most twice in a row, is repaired with its refused finishes and the batch brief
While a task of a batch has at most two refused finishes and a kept change in the workspace of the task touches a file and a test reads the file and the test breaks, if the batches service refuses the request to finish the task with the `breaking scenario` reason, then the driver shall repair the task with the refused finishes of the task and the batch brief of the batch.
graph: batches.run

### [r467] A batch started where LangGraph is installed says to run it with the graph runner, and how
While `langgraph` is `installed`, when the person opens a batch, the batches service shall return a driving instruction whose chosen driver is `graph runner`.

### [r468] A batch started where LangGraph is missing says to run it with the graph runner once the toolchain is installed, naming the package, the version the plugin pins and how to install it
While `langgraph` is `missing`, when the person opens a batch, the batches service shall return a driving instruction whose chosen driver is `graph runner` and name `langgraph`, the version of `langgraph` that the plugin pins and the installation of the toolchain.

### [r470] A batch run replies with the outcome its graph run ended with
While a batch is not `awaiting-merge` and `langgraph` is `installed` and a graph run of the batch has an operation outcome, when the person runs the batch, the batches service shall return the operation outcome.

### [r471] A batch run that has a proposed change names it with the outcome of its graph run
While a batch is not `awaiting-merge` and `langgraph` is `installed` and a graph run of the batch has an operation outcome and the batch has a proposed change, when the person runs the batch, the batches service shall return the operation outcome and name the proposed change.

### [r472] A batch run where LangGraph is missing is refused, naming the package and the version the plugin pins
While a batch is not `awaiting-merge` and `langgraph` is `missing`, if the person runs the batch, then the batches service shall refuse the request and name `langgraph` and the version of `langgraph` that the plugin pins.
graph: batches.run

### [r473] A batch run where the specification holds no graph declaration of the operation runs the graph the plugin ships
While the status of a batch is one of `building` or `in-review` and `langgraph` is `installed` and a shipped graph for an operation exists and this specification holds no graph declaration for the operation, when the person runs the batch, the batches service shall keep a graph run of the shipped graph.

### [r474] A building batch run where the specification holds the graph declaration of the operation has its graph compiled for its base revision and run
While a batch is `building` and `langgraph` is `installed` and this specification holds a graph declaration for an operation and a shipped graph for the operation exists, when the person runs the batch, the batches service shall keep a compiled graph for the base revision of the batch and keep a graph run of the compiled graph.

### [r475] A batch in review run where the specification holds the graph declaration of the operation has its graph compiled for its base revision and run
While a batch is `in-review` and `langgraph` is `installed` and this specification holds a graph declaration for an operation and a shipped graph for the operation exists, when the person runs the batch, the batches service shall keep a compiled graph for the base revision of the batch and keep a graph run of the compiled graph.

### [r476] A batch whose graph run breaks is held by no driving run, so it may be run again
While a batch is not `awaiting-merge` or `abandoned` and `langgraph` is `installed` and the ending of a graph run of the batch is `broken`, when the person runs the batch, the batches service shall keep a driving run whose status is `ended`.

### [r477] A batch whose graph run ends refused is held by no driving run, so it may be run again
While a batch is not `awaiting-merge` or `abandoned` and `langgraph` is `installed` and the ending of a graph run of the batch is `refused`, when the person runs the batch, the batches service shall keep a driving run whose status is `ended`.

### [r485] In a shop of several bounded contexts, a batch's branch carries the context name of the context it is opened in
While a shop file holds at least two context folders and the shop file holds a context folder that holds this repository and the context folder has a context name, when the person opens a batch, the batches service shall keep a workspace of the batch that has a workspace name that holds the context name.

### [r486] In a shop of several bounded contexts, each task's branch carries the context name of the context its batch is opened in
While a shop file holds at least two context folders and the shop file holds a context folder that holds this repository and the context folder has a context name and an item is `ready` and the item meets the readiness bar, when the person opens a batch, the batches service shall keep a task of the item whose workspace has a workspace name that holds the context name.

### [r487] In a shop of one bounded context, a batch's branch carries no context name
While no context folder that holds this repository has a context name, when the person opens a batch, the batches service shall not keep a workspace of the batch that has a workspace name that holds a context name.

### [r488] A task's branch that carries the context name is read as a task's, so nothing is kept on it
While a shop file holds at least two context folders and the shop file holds a context folder that holds this repository and the context folder has a context name and this repository is in the workspace of a task and the workspace has a workspace name that holds the context name, if the person notes an idea, then the backlog service shall refuse the request and name the task.

### [r489] A batch opened where a context package is missing names it and the installation of the toolchain
While a dependency file holds a context package and the context package is `missing`, when the person opens a batch, the batches service shall name the context package and the installation of the toolchain.

```given
the dependency file `requirements.txt` holds "textual>=8.2"
```

### [r490] A batch opened where every context package is installed does not name it
While a dependency file holds a context package and the context package is `installed`, when the person opens a batch, the batches service shall not name the context package.

### [r492] An item whose port outcomes were unhandled before it is allocated at the opening, with its go-ahead
While an item is `ready` and the item meets the readiness bar and the item has no dependency on an item whose status is not `delivered` and the item does not exceed the review limit and the item holds a port line that governs an operation and another port line that governs the operation is not in the item and the operation has an operation outcome and no core line handles the operation outcome and no port line excludes the operation outcome and the go-ahead of the item is `granted`, when the person opens a batch, the batches service shall allocate the item.

### [r493] An item allocated to a batch is applied to the specification of its task's workspace, with its go-ahead
While an item is `ready` and the item meets the readiness bar and the item has no dependency on an item whose status is not `delivered` and the item does not exceed the review limit and the go-ahead of the item is `granted`, when the person opens a batch, the batches service shall allocate the item, keep a batch that holds the item, keep a batch plan of the batch and apply the item to the specification of the workspace of a task of the item.

### [r494] A batch opened from a project folder keeps each task's workspace holding the project folder, with its go-ahead
While a session works in a project folder and an item is `ready` and the item meets the readiness bar and the item has no dependency on an item whose status is not `delivered` and the item does not exceed the review limit and the go-ahead of the item is `granted`, when the session opens a batch, the batches service shall allocate the item, keep a workspace of a task of the item that holds the project folder and apply the item to the specification of the workspace.

### [r495] A ready item given back at opening because its scenario passes on the lay frees its share of the review limit for each item it displaces, with its go-ahead
While an item is `ready` and the item meets the readiness bar and a requirement in the item retires no requirement id and a scenario of the item refers to the requirement id of the requirement and the scenario succeeds in a workspace of a batch and the item displaces another item and the item is `ready` and the item meets the readiness bar and the item has no dependency on an item whose status is not `delivered` and the item does not exceed the review limit and the go-ahead of the item is `granted`, when the person opens the batch, the batches service shall allocate the item.

### [r496] A ready item given back at opening because a requirement of it violates a rule frees its share of the review limit for each item it displaces, with its go-ahead
While an item is `ready` and the item meets the readiness bar and a requirement of the item violates a rule and the item displaces another item and the item is `ready` and the item meets the readiness bar and the item has no dependency on an item whose status is not `delivered` and the item does not exceed the review limit and the go-ahead of the item is `granted`, when the person opens a batch, the batches service shall allocate the item.

### [r497] A ready item given back at opening with an item it depends on frees its share of the review limit for each item it displaces, with its go-ahead
While an item is `ready` and the item meets the readiness bar and a requirement of the item violates a rule and a dependency on the item exists and another item has the dependency and the item is `ready` and the item meets the readiness bar and the item displaces another item and the item is `ready` and the item meets the readiness bar and the item has no dependency on an item whose status is not `delivered` and the item does not exceed the review limit and the go-ahead of the item is `granted`, when the person opens a batch, the batches service shall allocate the item.

### [r498] A ready item with no go-ahead of its own and no accepted transaction it serves is left out of an opened batch and named
While an item is `ready` and the go-ahead of the item is `withheld` and the item serves no transaction whose status is `accepted`, when the person opens a batch, the batches service shall not allocate the item and name the item.

### [r499] A ready item that serves a transaction its bounded context has accepted is allocated to an opened batch with no go-ahead of its own
While an item is `ready` and the item meets the readiness bar and the item has no dependency on an item whose status is not `delivered` and the item does not exceed the review limit and the item serves a transaction whose status is `accepted`, when the person opens a batch, the batches service shall allocate the item, keep a batch that holds the item, keep a batch plan of the batch and apply the item to the specification of the workspace of a task of the item.

### [r501] A ready item whose new line of no graph has a scenario that passes on the lay is reopened
While an item is `ready` and the item meets the readiness bar and a requirement in the item retires no requirement id and no graph declaration holds the requirement and a scenario of the item refers to the requirement id of the requirement and the scenario succeeds in a workspace of a batch, when the person opens the batch, the batches service shall reopen the item and name the scenario.

### [r502] A ready item whose new graph member line has a scenario that passes on the lay keeps its status, the line taken as built by the lay
While an item is `ready` and the item meets the readiness bar and a requirement in the item retires no requirement id and a graph declaration holds the requirement and a scenario of the item refers to the requirement id of the requirement and the scenario succeeds in a workspace of a batch, when the person opens the batch, the batches service shall set the progress of the requirement to `built` and name the requirement.

### [r504] A task whose finish is refused for a specification violating a rule, at most twice in a row, is repaired with its refused finishes and the batch brief
While a task of a batch has at most two refused finishes, if the batches service refuses the request to finish the task with the `specification violating a rule` reason, then the driver shall repair the task with the refused finishes of the task and the batch brief of the batch.
graph: batches.run

### [r506] A batch opened with an item that holds a model line lays a work structure page that does not differ from the work structure
While an item is `ready` and the item meets the readiness bar and the item holds a model line, when the person opens a batch, the batches service shall keep a task of the item whose workspace holds a work structure page that does not differ from the work structure.

### [r507] A task is not finished while a test breaks that reads a file a kept change of its batch touches, the lines commit among them, naming the test and the breaking scenario reason
While an item in a batch is `in-batch` and a task of the item is `running` and a kept change of the batch touches a file and a test reads the file and the test breaks, if a session finishes the task with the batch, then the batches service shall refuse the request and name the test and the `breaking scenario` reason.

### [r509] A task whose Python file exceeds the size limit is not finished, naming it, and its tests are not run
While an item in a batch is `in-batch` and a task of the item is `running` and a kept change in the workspace of the task touches a Python file and the Python file exceeds the `300` size limit and the workspace of the task holds a settings file that holds a size rule and a scenario of the item breaks in the workspace of the task, if a session finishes the task with the batch, then the batches service shall refuse the request, name the Python file and the `Python file exceeding the size limit` reason and keep no test run of the task.

### [r510] A task whose kept change cites no item and adds a finding is not finished, naming both, and its tests are not run
While an item in a batch is `in-batch` and a task of the item is `running` and a kept change of the task cites no item in the batch and the kept change touches a Python file and the Python file adds a finding of an analysis tool and the workspace of the task holds a settings file that holds a layout rule and a test reads the Python file and the test breaks, if a session finishes the task with the batch, then the batches service shall refuse the request, name the kept change, the `kept change citing no item` reason, the finding, the Python file and the `Python file adding a finding` reason and keep no test run of the task.

### [r508] A task whose kept change touches a file outside its chore is not finished, naming the file, and its tests are not run
While a task of an item is `running` and the item holds a chore and a kept change in the workspace of the task touches a file that is not in the chore and a test reads the file and the test breaks, if a session finishes the task, then the batches service shall refuse the request, name the file and the `file outside the chore` reason and keep no test run of the task.

### [r511] A refused submit of a batch is kept by the batches service, so any driver reads the count, and no review brief for the batch's head is kept
If the batches service refuses the request to submit a batch, then the batches service shall keep a refused submit of the batch that has a reason and keep no review brief for the head of the batch.
graph: batches.run

### [r512] A batch in review has a review brief for its head written, with no lint check, which finishing a task ran on the same head
While a batch is `in-review` and the batch has a head, when the driver briefs the batch, the batches service shall keep a review folder of the batch that holds a review brief for the head, keep no lint check in the review brief and return the review brief.

### [r513] A batch is opened while every other open batch awaits its merge
While a batch is `awaiting-merge` and no batch is `building` and no batch is `in-review`, when the person opens another batch, the batches service shall set the status of the batch to `building`.

### [r514] A batch is not opened while another batch is being built
While a batch is `building`, if the person opens another batch, then the batches service shall refuse the request and name a batch whose status is `building` and the `batch being built` reason.

### [r515] A batch is not opened while another batch is in review
While a batch is `in-review`, if the person opens another batch, then the batches service shall refuse the request and name a batch whose status is `in-review` and the `batch in review` reason.

### [r519] A task finishes while its workspace holds another item's requirement of its batch with no scenario
While an item in a batch is `in-batch` and a task of the item is `running` and a scenario of the item succeeds in the workspace of the task and the workspace of the task holds a capability and a requirement of the capability violates `v_s3` and another item in the batch holds the requirement, when a session finishes the task, the batches service shall set the status of the task to `done`.

### [r520] A task is not finished while its workspace holds its own item's requirement with no scenario, naming the requirement and v_s3
While an item in a batch is `in-batch` and a task of the item is `running` and the workspace of the task holds a capability and a requirement of the capability violates `v_s3` and the item holds the requirement, if a session finishes the task, then the batches service shall refuse the request and name the requirement, `v_s3` and the `specification violating a rule` reason.

### [r521] A task whose audit check breaks in its workspace is not finished, naming the audit check and the audit check breaking reason
While a task of an item is `running` and an audit check breaks in the workspace of the task, if a session finishes the task, then the batches service shall refuse the request and name the audit check and the `audit check breaking` reason.

### [r522] A task whose finish is refused for an audit check breaking, at most twice in a row, is repaired with its refused finishes and the batch brief
While a task of a batch has at most two refused finishes, if the batches service refuses the request to finish the task with the `audit check breaking` reason, then the driver shall repair the task with the refused finishes of the task and the batch brief of the batch.
graph: batches.run

### [r523] A batch is not opened while a capability is still in requirement groups, naming the capability
While an item is `ready` and a requirement group has a requirement of a capability, if the person opens a batch, then the batches service shall refuse the request and name the capability.

### [r524] A task whose kept change joins a requirement to an operation is not finished
While an item in a batch is `in-batch` and a task of the item is `running` and a kept change of the task joins a requirement, if a session finishes the task with the batch, then the batches service shall refuse the request and name the kept change and the `kept change joining a requirement` reason.

### [r525] An item holding a requirement that joins an operation with no graph declaration is reopened at batch opening, naming the requirement and the operation
While an item is `ready` and the item does not meet the readiness bar and the item holds a requirement that joins an operation that has no graph declaration, when the person opens a batch, the batches service shall reopen the item and name the requirement and the operation.

### [r526] A finish whose workspace specification holds a violation other than v_s3 of a requirement another item of the batch holds is refused, naming the rule, the violation detail and the specification violating a rule reason
While a task of an item is `running` and the specification of the workspace of the task holds a violation of a rule and the cause of the violation is not `requirement of another item`, if a session finishes the task, then the batches service shall refuse the request and name the rule, the violation detail of the violation and the `specification violating a rule` reason.

### [r527] A second ready item of an epic is taken into a batch after a ready item in no epic that comes later in the backlog
While a later item is in no epic and the later item is `ready` and the later item meets the readiness bar and the later item has no dependency on an item whose status is not `delivered` and the later item does not exceed the review limit and the go-ahead of the later item is `granted` and an epic holds an item and the item is `ready` and the item meets the readiness bar and the item has no dependency on an item whose status is not `delivered` and the item does not exceed the review limit and the go-ahead of the item is `granted` and the epic holds another item that follows the item and the item is `ready` and the item meets the readiness bar and the item has no dependency on an item whose status is not `delivered` and the item does not exceed the review limit and the go-ahead of the item is `granted` and the later item follows the item, when the person opens a batch, the batches service shall keep a task of the item that follows a task of the later item.

### [r528] A second ready item of an epic is taken into a batch after the first ready item of another epic
While a later item is in an epic and the later item follows no item in the epic and the later item is `ready` and the later item meets the readiness bar and the later item has no dependency on an item whose status is not `delivered` and the later item does not exceed the review limit and the go-ahead of the later item is `granted` and another epic holds an item and the item is `ready` and the item meets the readiness bar and the item has no dependency on an item whose status is not `delivered` and the item does not exceed the review limit and the go-ahead of the item is `granted` and the epic holds another item that follows the item and the item is `ready` and the item meets the readiness bar and the item has no dependency on an item whose status is not `delivered` and the item does not exceed the review limit and the go-ahead of the item is `granted` and the later item follows the item, when the person opens a batch, the batches service shall keep a task of the item that follows a task of the later item.

### [r529] A ready item that depends on an item of its epic taken into a batch is taken after a ready item in no epic all the same
While a later item is in no epic and the later item is `ready` and the later item meets the readiness bar and the later item has no dependency on an item whose status is not `delivered` and the later item does not exceed the review limit and the go-ahead of the later item is `granted` and an epic holds a prerequisite and the prerequisite is `ready` and the prerequisite meets the readiness bar and the prerequisite has no dependency on an item whose status is not `delivered` and the prerequisite does not exceed the review limit and the go-ahead of the prerequisite is `granted` and the epic holds an item that has a dependency on the prerequisite and the item follows the prerequisite and the item is `ready` and the item meets the readiness bar and the item does not exceed the review limit and the go-ahead of the item is `granted` and the later item follows the item, when the person opens a batch, the batches service shall keep a task of the item that follows a task of the later item.

### [r530] A finished task's features its workspace's own generator rewrites are kept in a change of the batch
While a task of a batch is `running` and the feature generator of the workspace of the task rewrites a feature, when a session finishes the task, the batches service shall keep a kept change of the batch that touches the feature.

### [r531] A finished task whose workspace's generator rewrites no feature changes no feature
While a task of a batch is `running` and the feature generator of the workspace of the task rewrites no feature, when a session finishes the task, the batches service shall change no feature that the workspace holds.

### [r532] A submitted batch's features its merged generator rewrites are kept in one change of the batch
While the feature generator of a workspace of a batch rewrites a feature, when the driver submits the batch, the batches service shall keep one kept change of the batch that touches the feature.

### [r533] A submitted batch whose merged generator rewrites no feature changes no feature
While the feature generator of a workspace of a batch rewrites no feature, when the driver submits the batch, the batches service shall change no feature that the workspace holds.

### [r534] A finish refused for a failed test run keeps each failed test with the first line of its error, the batch, the finish and the commit it ran on
While a test run of a task of a batch selects a test and the test breaks, if the batches service refuses the request to finish the task with the `breaking scenario` reason, then the batches service shall keep a test failure of the batch that has the test, set the batch operation of the test failure to `finish` and keep the error line of the test failure and the kept change of the test failure.
graph: batches.run

### [r535] A later finish that passes keeps the failed tests of its batch
While a batch has a test failure, when the batches service completes the request to finish a task of the batch, the batches service shall keep the test failure.
graph: batches.run

### [r548] An open question a task's build is refused with is settled, where the task has no answer yet
While a task of an item has no answer, if the implementers service refuses the request to build the task with an open question, then the driver shall settle the open question.
graph: batches.run

### [r549] An open question a task's repair is refused with is settled, where the task has no answer yet
While a task of an item has no answer, if the implementers service refuses the request to repair the task with an open question, then the driver shall settle the open question.
graph: batches.run

### [r550] An item whose task's build is refused with a second open question is parked with that question
While a task of an item has an answer, if the implementers service refuses the request to build the task with an open question, then the driver shall park the item with the open question.
graph: batches.run

### [r551] An item whose task's repair is refused with a second open question is parked with that question
While a task of an item has an answer, if the implementers service refuses the request to repair the task with an open question, then the driver shall park the item with the open question.
graph: batches.run

### [r536] A task whose open question is settled is repaired with the answer
When the settlers service completes the request to settle an open question on a task and returns an answer, the driver shall repair the task with the answer.
graph: batches.run

### [r538] An item whose task's open question needs a change outside the item first is parked with the question, naming that change
If the settlers service refuses the request to settle an open question on a task of an item with a prior change, then the driver shall park the item with the open question and name the prior change.
graph: batches.run

### [r540] An item whose task's open question is the person's to answer is parked with the question, naming that reason
If the settlers service refuses the request to settle an open question on a task of an item with the `answer for the person to give` reason, then the driver shall park the item with the open question and name the `answer for the person to give` reason.
graph: batches.run

### [r542] An item whose task's open question the settler fails to settle is parked with the question
If the settlers service fails the request to settle an open question on a task of an item, then the driver shall park the item with the open question.
graph: batches.run

### [r544] An open question settled on a task is kept on its item with the answer
When the settlers service completes the request to settle an open question on a task of an item and returns an answer, the batches service shall keep the open question on the item, keep the answer on the item and keep the task that has the answer.
graph: batches.run

### [r546] An item a settler corrects is amended in its batch
When the settlers service changes an item in a batch, the settlers service shall amend the item.

### [r547] A settler given an open question on a task changes no other item, no specification and no code
When the driver settles an open question on a task of an item, the settlers service shall change no item that does not have the task and change no specification and no file in the workspace of the task.

### [r552] A batch submitted writes each changelog entry of the tasks of its in-batch items into the changelog and keeps none of them
While an item in a batch is `in-batch` and a task of the item has a changelog entry, when the driver submits the batch, the batches service shall keep a changelog that holds the changelog entry and keep no changelog entry of a task of the batch.

### [r553] A task's change to its changelog entry after its batch's workspace gathered the entry is kept in the changelog at the next submit, while its item is in the batch
While an item in a batch is `in-batch` and a workspace of the batch holds a changelog that holds the changelog entry of a task of the item and a kept change of the task that the workspace does not hold touches the changelog entry, when the driver submits the batch, the batches service shall keep the kept change and a changelog that holds the changelog entry and keep no changelog entry of a task of the batch.

### [r557] An open question a finding's correction is refused with is settled, where the task of its item has no answer yet
While a batch has a task of an item and the task has no answer and a review finding on the proposed change of the batch cites the item, if the implementers service refuses the request to correct the review finding with an open question, then the driver shall settle the open question.
graph: batches.run

### [r558] An item whose finding's correction is refused with a second open question on its task is parked with that question
While a batch has a task of an item and the task has an answer and a review finding on the proposed change of the batch cites the item, if the implementers service refuses the request to correct the review finding with an open question, then the driver shall park the item with the open question.
graph: batches.run

### [r537] A review finding whose open question is settled is corrected with the answer
When the settlers service completes the request to settle an open question on a review finding and returns an answer, the driver shall correct the review finding with the answer.
graph: batches.run

### [r539] An item whose finding's open question needs a change outside the item first is parked with the question, naming that change
If the settlers service refuses the request to settle an open question on a review finding that cites an item with a prior change, then the driver shall park the item with the open question and name the prior change.
graph: batches.run

### [r541] An item whose finding's open question is the person's to answer is parked with the question, naming that reason
If the settlers service refuses the request to settle an open question on a review finding that cites an item with the `answer for the person to give` reason, then the driver shall park the item with the open question and name the `answer for the person to give` reason.
graph: batches.run

### [r543] An item whose finding's open question the settler fails to settle is parked with the question
If the settlers service fails the request to settle an open question on a review finding that cites an item, then the driver shall park the item with the open question.
graph: batches.run

### [r545] An open question settled on a review finding is kept on the item it cites with the answer
While a batch has a task of an item and a review finding on the proposed change of the batch cites the item, when the settlers service completes the request to settle an open question on the review finding and returns an answer, the batches service shall keep the open question on the item, keep the answer on the item and keep the task that has the answer.
graph: batches.run

### [r554] A settler given an open question on a review finding changes no other item, no specification and no code
While an item has a task, when the driver settles an open question on a review finding that cites the item, the settlers service shall change no item that does not have the task and change no specification and no file in the workspace of the task.

### [r555] A batch whose finding is corrected is submitted again, the task of its item done
While a batch has a task of an item and the task is `done` and a review finding on the proposed change of the batch cites the item, when the implementers service completes the request to correct the review finding, the driver shall submit the batch.
graph: batches.run

### [r559] Each done task of an item that depends on an amended item is set running again, waiting for it
While a prerequisite in a batch is `in-batch` and an item in the batch has a dependency on the prerequisite and the item is `in-batch` and a task of the item is `done`, when the person amends the prerequisite, the batches service shall set the status of the task to `running` and keep a reopened task of the item that waits for the prerequisite.

### [r560] A task an amendment reopened is finished again once the amended item's own task is finished
While a reopened task of an item in a batch is `running` and the reopened task waits for a prerequisite, when the batches service completes the request to finish a task of the prerequisite, the driver shall finish the reopened task.
graph: batches.run

### [r561] An item amended while the task workspace of an item that depends on it holds an uncommitted change is refused, naming that item
While a prerequisite in a batch is `in-batch` and an item in the batch has a dependency on the prerequisite and the item is `in-batch` and the workspace of a task of the item holds an uncommitted change, if the person amends the prerequisite, then the batches service shall refuse the request, name the item and change nothing.

### [r562] An open question whose item's amendment is refused for an uncommitted change in a dependent workspace is not settled, naming that reason
If the batches service refuses the request to amend an item with the `uncommitted change in a dependent workspace` reason, then the settlers service shall refuse the request to settle an open question on a task of the item and name the `uncommitted change in a dependent workspace` reason.

### [r563] An item whose amendment is refused for an uncommitted change in a dependent workspace is parked with the question, naming that reason
If the settlers service refuses the request to settle an open question on a task of an item with the `uncommitted change in a dependent workspace` reason, then the driver shall park the item with the open question and name the `uncommitted change in a dependent workspace` reason.
graph: batches.run

### [r564] An item whose task's open question goes to a settler that ends with no outcome is parked with the question
If the settlers service refuses the request to settle an open question on a task of an item with the `settler ending with no outcome` reason, then the driver shall park the item with the open question.
graph: batches.run

### [r565] An item whose task's open question the settler refuses with no reason is parked with the question
If the settlers service refuses the request to settle an open question on a task of an item with the `refusal with no reason` reason, then the driver shall park the item with the open question.
graph: batches.run

### [r566] The task whose kept change touches the file a context check watches is repaired with the file and the breaking test, while the batch's submit is refused at most twice in a row
While a batch has at most two refused submits and no scenario breaks in the workspace of the batch and an item in the batch is `in-batch` and a kept change of a task of the item touches a file and a context check watches the file and a test of the context check breaks, if the batches service refuses the request to submit the batch with the `breaking scenario` reason, then the driver shall repair the task with the file and the test and the batch brief of the batch.
graph: batches.run

### [r567] The item whose kept change touches the file a context check watches is parked, naming the reason, when the batch's submit is refused a third time in a row for a breaking test of the context check
While a batch has at least three refused submits and a refused submit of the batch has a reason and no scenario breaks in the workspace of the batch and an item in the batch is `in-batch` and a kept change of a task of the item touches a file and a context check watches the file and a test of the context check breaks, if the batches service refuses the request to submit the batch with the `breaking scenario` reason, then the driver shall park the item and name the reason.
graph: batches.run

### [r568] A task whose finish is refused for a kept change joining a requirement, at most twice in a row, is repaired with its refused finishes and the batch brief
While a task of a batch has at most two refused finishes, if the batches service refuses the request to finish the task with the `kept change joining a requirement` reason, then the driver shall repair the task with the refused finishes of the task and the batch brief of the batch.
graph: batches.run

### [r569] A task an amendment reopened is finished again once the amended item is parked, where it waits for no other item still being built
While a reopened task of an item in a batch is `running` and the reopened task waits for a prerequisite and the reopened task waits for no prerequisite whose status is `in-batch` that has a task whose status is not `done`, when the batches service completes the request to park the prerequisite, the driver shall finish the reopened task.
graph: batches.run

### [r570] A task an amendment set running again is finished once its item's finding is corrected and no other correction of the item is under way
While a batch has a task of an item and the task is `running` and a review finding on the proposed change of the batch cites the item and the review finding is `corrected` and no correction for a review finding whose status is `open` that cites the item exists, when the implementers service completes the request to correct the review finding, the driver shall finish the task.
graph: batches.run

### [r571] An item whose finding's open question is left unsettled for an uncommitted change in a dependent workspace is parked with the question, naming that reason
If the settlers service refuses the request to settle an open question on a review finding that cites an item with the `uncommitted change in a dependent workspace` reason, then the driver shall park the item with the open question and name the `uncommitted change in a dependent workspace` reason.
graph: batches.run

### [r572] An item whose finding's open question goes to a settler that ends with no outcome is parked with the question
If the settlers service refuses the request to settle an open question on a review finding that cites an item with the `settler ending with no outcome` reason, then the driver shall park the item with the open question.
graph: batches.run

### [r573] An item whose finding's open question the settler refuses with no reason is parked with the question
If the settlers service refuses the request to settle an open question on a review finding that cites an item with the `refusal with no reason` reason, then the driver shall park the item with the open question.
graph: batches.run

### [r574] A batch brief holds the whole text of each design-decision an item of the batch is linked to
While an item is `ready` and the item meets the readiness bar and the item refers to a design-decision, when the person opens a batch, the batches service shall keep a batch brief that holds the design-decision.

### [r575] A review brief holds each design-decision an item of the batch is linked to
While a batch is `in-review` and the batch has a head and an item in the batch is `in-batch` and the item refers to a design-decision, when the driver briefs the batch, the batches service shall keep a review brief that holds the design-decision.

### [r576] A review brief holds the summary of each accepted judgement decision that is for any code
While a batch is `in-review` and the batch has a head and the tier of a design-decision is `judgement` and the status of the design-decision is `accepted` and the audience of the design-decision is `any code`, when the driver briefs the batch, the batches service shall keep a review brief that holds the summary of the design-decision.

### [r577] A review brief holds no summary of a judgement decision that is not for any code and that no item of the batch is linked to
While a batch is `in-review` and the batch has a head and the tier of a design-decision is `judgement` and the audience of the design-decision is not `any code` and no item in the batch refers to the design-decision, when the driver briefs the batch, the batches service shall not keep a review brief that holds the summary of the design-decision.

### [r578] The summary of a merged batch gives no test run or opening time of another bounded context's batch of the same number
While a batch has a test run and the batch has an opening time and the batch shares a number with another batch, when the person merges the proposed change of the batch, the batches service shall return the batch summary of the batch, not return the duration of the test run and not return the opening time.

### [r579] A batch monitored gives no refused finish of another bounded context's batch of the same number
While a task of a batch has a refused finish and the batch shares a number with another batch, when the person monitors the batch, the batches service shall return the batch and not return the refused finish.

### [r580] A task finished runs again no test that broke in another bounded context's batch of the same number
While a test run of a batch selects a test and the test breaks and the batch shares a number with another batch and a task of an item in the batch is `running` and a scenario of the item succeeds in the workspace of the task, when a session finishes the task, the batches service shall set the status of the task to `done` and not keep a test run of the task that selects the test.

