# 0007. The langgraph target refuses a condition's referent whose kind no read binding returns

Status: accepted, no longer carried out. Scope: this adapter only. Adds to adapter decision 0006's refusals, which stands
as it is. Since i1383 (decision 0193) the program evaluates no condition and reads nothing, so the langgraph target no
longer refuses a referent of a kind no read binding returns; i1384 retires this decision.

## Context

Adapter decision 0006 lists what `spec compile --target langgraph` refuses, among them a model attribute a
precondition of a member line refers to that no read binding supplies. A precondition can range over a referent and
read none of its attributes: batches r273's While clause ranges over a file, a kind no read binding of graph.toml
returned, and its program compiled. The program ranges each referent of a condition over the read objects of its kind
(`spec_program_runtime.assignments`), so a kind no read binding returns has no objects, and the condition could never
hold: the run waited on it with nothing said (i1265 run 2, defect 7), until `[reads.file]` was added by hand.

## Decision

`spec compile --target langgraph` refuses the request, before it writes anything, for each referent of a member
line's precondition, of its While box or of a box within it (a body's or a scope's), whose kind no read binding
returns, that is, graph.toml holds no `[reads.<kind>]` of that kind: the reason `referent of a kind no read binding
returns`, naming each such kind once, in the order the conditions say them (`spec_program.unreturned`). It is checked
after the model attributes no read binding supplies (0006's fourth refusal), so a contract lacking both is refused
for the attribute first, as before.

Like 0006's refusals it is the compile's, answered from the contract alone, reaching no provider.

## Alternatives

- Leaving it to the run: the condition silently never holds, so the run stalls or takes another transition, and
  nothing names the missing read.
- Counting a read binding of a kind the referent's kind is a kind of: the runtime reads objects by the binding's kind
  exactly, so such a binding would still give the referent no objects.
