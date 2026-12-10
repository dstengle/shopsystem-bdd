# 0010. graph.toml, the graph adapter contract, holds the node bindings and nothing read

Status: accepted. Scope: this adapter only. Supersedes adapter decision 0006.

## Context

Adapter decision 0006 gave the graph adapter contract two tables: `[nodes]`, what runs each node, and `[reads]`, the
read bindings that read each thing a precondition is of, with the compile refusals of both and of a model attribute
no read binding supplies. Since decision 0193 a run evaluates no condition and reads nothing (i1383, adapter decision
0008): the route command decides every next request, so a read binding has nothing to answer.

## Decision

**Where it lives.** The graph adapter contract is `spec/adapters/graph.toml` of the context whose specification is
compiled, beside its `cli.toml` (`langgraph_target.CONTRACT`, read by `langgraph_target.contract`). A context with no
such file has no node bindings.

**Its form.** TOML, UTF-8, one table:

    [nodes."<service>.<operation>"]
    command = "<the command cli.toml binds the operation to>"     # a service's node (adapter decision 0002), or
    agent = "<plugin agent>"                                      # an agent's node (adapter decision 0003)
    permission_mode = "<mode>"                                    # an agent's grants, both optional
    allowed_tools = ["<tool>", ...]

It holds nothing read: no read binding, no reply path, no model attribute supplied.

**What the langgraph target refuses.** `spec compile --target langgraph` refuses the request, before it writes
anything, and names:

- a line of the contract out of that form (not UTF-8, not TOML, a node binding with no command nor agent, or granting
  a permission mode or allowed tools with no agent or out of their form), as `<the contract's path>:<line>`;
- an operation a member line requests that has no node binding, every operation that line requests.

These are refusals of the compile's request, which the compiler answers from the contract alone, reaching no
provider.

## Alternatives

- Keeping `[reads]` checked for its form until a later use: a table nothing reads, whose form check and refusals
  mislead every reader of the contract.
