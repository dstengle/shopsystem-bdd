---
id: review/missingmass.io/shopsystem/shopsystem-bdd/batch-303/review-1
kind: review
batch: batch-303
pull_request: https://github.com/dstengle/shopsystem-bdd/pull/325
head: d72afd31c6511c52ff4ba7695938984cfeef7fd3
range: 11c2e219a59add21ab33f167848d697e3e4c2571..d72afd31c6511c52ff4ba7695938984cfeef7fd3
result: clean
---

# batch-303 review 1

## Verdict

The batch builds both items. i1294 (r60, r61): `Refusal` now gets `state` at both fan-out refusals and at a refusal from a read, and the scenarios check every node run with its outcome and cost. i1284 (r62-r64): the new `spec_program_runtime_reads.py` gives each read command the run's shared referents, takes the objects at `reply_path` and refuses an object that lacks a supplied attribute. r58/r59 are retired properly as r60/r61. The code map has rows for the two new files. Every run passed, and the change is under the size limit. No pytest run is in `## Runs`, so I checked the scenario helpers by reading them: `earlier`, `named`, `kind` and `CLAUDE` all exist in the untaken module. I found no test removed or weakened: the `lambda *_` edits only follow the new `objects` signature. Two observations, nothing to fix now.

## Findings

### f1 Minor observation: read bindings are read only when a transition has a condition or a fan-out, not on every run with a shared referent
- item: i1284
- where: plugin/scripts/spec_program_runtime.py:246
r63 says that when the person runs a program with a shared referent, the runtime reads every read binding in the program. `objects(...)` is called only inside `router` for a transition that has a `condition` or `fan-outs`. A program whose contract has `[reads.*]` entries but no such transition never runs those commands, and neither does one that ends before reaching such a transition. No program compiled today has read bindings but no condition or fan-out: `spec_program.program` copies every contract read binding, but a read binding exists to back a condition. So this is hardening. The scenario for r63 runs through a fan-out, so it does not show the gap.

### f2 Minor observation: every read command is given the ids of all bound shared-referent kinds, after a forced `--json`
- item: i1284
- where: plugin/scripts/spec_program_runtime_reads.py:23
`referents` collects the id of every kind that any transition binds and passes all of them as positional words to every read binding's command. `run_script` places them after its own `--json`. The vocabulary's `read` entry says the command runs "with the id of the shared referent the run's request names". With two bound kinds, for example a batch and a task, a command that takes one positional, such as `work batch status <batch>`, gets two and may refuse. The given block's command `work batch status --json` also ends up with `--json` twice. Neither happens with today's single-kind programs. A fix is to pass only the referents of the kind the binding's operation takes, or to record that kind in the contract.
