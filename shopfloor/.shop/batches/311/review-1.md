---
id: review/missingmass.io/shopsystem/shopsystem-bdd/batch-311/review-1
kind: review
batch: batch-311
pull_request: https://github.com/dstengle/shopsystem-bdd/pull/333
head: 1b71a1054f58125c5187b612c3d4fa44e91d1cd6
range: e71e74236dc7dce7a682cb0db88c4c1373ad6d52..1b71a1054f58125c5187b612c3d4fa44e91d1cd6
result: clean
---

# batch-311 review 1

## Verdict

The batch builds both items. i1320 adds the LangGraph adapter's r8-r10 with their scenarios, `shop.read`, graph.toml's `reply_path` and adapter decision 0006. Decision 0006 also covers the four compile refusals and says where graph.toml lives. The runtime read path is tested both in-process and as a program run alone. i1305 makes `batch.js` read an implementer's own-words question in build, repair and fix. Every check passes, no test is weakened, and the change is within the size limit. Nothing to fix now; three observations.

## Findings

### f1 Minor observation: a read binding's command that refuses or breaks gives no read objects, and the run goes on silently
- item: i1320
- where: plugin/scripts/spec_program_runtime_reads.py:40
The risk: a read that fails is taken as an empty reply. I checked `read` and `run_script` in spec_program_runtime_nodes.py:27-37. `read` never looks at `said["outcome"]`. If the command refuses (say, an unknown batch id) or prints no JSON (`reply("broken", ...)`, content None), `at` returns `[]`. `seeded` then binds the shared referent to `None`. A condition is evaluated over nothing, and a `not` box holds vacuously. That is the failure i1265's defect 2 was about, reached by another path. No line names this case: r10 covers only an object that lacks a supplied attribute. Hardening: under decision 0115, a read whose command does not answer `returned` should fail the run as `broken`, naming `reads.<kind>`.

### f2 Minor observation: every read binding is given the id of every shared referent kind the program binds
- item: i1320
- where: plugin/scripts/spec_program_runtime_reads.py:25
`referents` collects the ids of every kind that any transition binds, and `objects` passes all of them to every read binding's command as positional words. A program whose transitions bind two kinds (a batch and a note) would call each read command with both ids. A command that takes one id would then refuse or misread, and by the observation above the run would go on with nothing. r8's scenario has one shared referent, so no line covers this today. Possible fix: give each binding only the ids of the kinds its command takes, from its operation's parameters.

### f3 Minor observation: an own-words question is told by a sha in the text, not by a commit on the task's branch
- item: i1305
- where: plugin/workflows/batch.js:62
The notes on i1305 say a reply ending in a question "with no new commit on the task's branch". `ownQuestion` instead checks whether the text contains something shaped like a sha (`COMMIT`). This goes wrong two ways:
- An implementer that cannot go on but quotes a sha (for example the base's) in a closing question is not parked, which is the batch-305 loop again.
- One that committed but names no sha, and ends its report with a question, is parked.

The implementer prompts ask for "your commits", so the common case works. Repro: a build reply `{"report": "Base e71e742 or main?"}` gives `asked` → `[]`.
