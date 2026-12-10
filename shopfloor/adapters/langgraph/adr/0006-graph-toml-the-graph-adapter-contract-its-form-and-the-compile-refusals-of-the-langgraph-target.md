# 0006. graph.toml, the graph adapter contract: where it lives, its form, and what the langgraph target refuses

Status: superseded by adapter decision 0010 (i1384). Scope: this adapter only.

## Context

The langgraph target of `spec compile` (adapter decision 0001) writes a program from the graph the graph target
compiles and from what runs each node and reads each thing a precondition is of. That second part is this adapter's,
not the core's (decision 0189): graphs r33, r35, r40 and r45, the compile's refusals with the langgraph target, were
retired from the core by i1318 with no home here, and the core spec says nothing of where the contract lives or of
its form. A read binding's command, run with no argument and its whole reply taken as its things, bound the run's
shared referent to nothing (i1265 run 1, defect 2): the binding needs the thing the run's request names and where
in the reply its things are.

## Decision

**Where it lives.** The graph adapter contract is `spec/adapters/graph.toml` of the context whose specification is
compiled, beside its `cli.toml` (`spec_program.CONTRACT`, read by `spec_program.contract`). A context with no such
file has no node bindings and no read bindings. This context, shopsystem-bdd, holds none on `main` today: a program
is compiled from a contract the run's experiment writes, and the scenarios write their own.

**Its form.** TOML, UTF-8, two tables:

    [nodes."<service>.<operation>"]
    command = "<the command cli.toml binds the operation to>"     # a service's node (adapter decision 0002), or
    agent = "<plugin agent>"                                      # an agent's node (adapter decision 0003)
    permission_mode = "<mode>"                                    # an agent's grants, both optional
    allowed_tools = ["<tool>", ...]
    [reads.<object>]
    operation = "<service>.<operation>"     # the declared operation that returns the object in its model form
    command = "<the command that reads it>"
    supplies = ["<object>.<attribute>", ...]   # one model attribute or more
    reply_path = "<key>.<key>"              # where its things are in the command's reply, optional

A read binding is read through the shop's read (`shop.read` of the shop's provider contract): its command is called
with the id of each thing the run's request names (r8), and its read objects are those at its `reply_path` in the
envelope's content, each key a step into it, a list its things, one object itself, nothing none, the whole content
when it has no reply path (r9), as `work batch status --json` gives a batch's tasks at `batch.tasks`. A read object
without a model attribute its binding supplies fails the run (r10) with the outcome `broken`, the reason `read object
without a model attribute the read binding supplies` and the names `reads.<object>`, the object's id and the
attribute, with the node runs that already ran: the adapter fails as broken where its provider cannot answer what it
asks, never refuses (decision 0115).

**What the langgraph target refuses.** `spec compile --target langgraph` refuses the request, before it writes
anything, and names:

- a line of the contract out of that form (not UTF-8, not TOML, a node binding with no command nor agent or granting
  a permission mode or allowed tools with no agent or out of their form, a read binding without its operation, its
  command or its supplies' list, or whose reply path is no text), as `<the contract's path>:<line>` (formerly graphs
  r40);
- among those, a read binding whose supplies' list supplies no model attribute, its line (formerly graphs r45);
- an operation a member line requests that has no node binding, every operation that line requests (formerly graphs
  r33);
- a model attribute a precondition of a member line refers to that no read binding supplies, the model attribute
  (formerly graphs r35).

These are refusals of the compile's request, which the compiler answers from the contract alone, reaching no
provider; a failure of a run, where a provider's reply is what is missing, is broken.

## Alternatives

- The four compile refusals as realisation lines of this spec: the run's lines are the graph runner's, whose port
  operation is run, not compile; the compile target is the adapter's code, so its refusals are written with its form.
- A read binding given the whole reply and left to find its things: the batch's status reply is one object with no
  id, so a referent bound to the batch bound to nothing (i1265 run 1, defect 2).
- A read object without a supplied attribute refusing the run: an adapter never refuses (decision 0115); the
  request is the port's, and the provider's reply is what fell short.
