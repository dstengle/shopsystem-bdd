# 0016. An agent's reply is held to a schema by its own run, its prose kept as its report

Status: accepted. Scope: this adapter only. Amends adapter decision 0005.

## Context

Adapter decision 0005 reads a node run's outcome from the last JSON object holding `outcome` in the final result's
`result`, which the agent's prompt asks it to end its reply with. An agent may leave that object out: in an evaluation
of a cheaper implementer 3 of its 20 builds were right and committed, and broken for that alone (i1495). `claude -p`
holds a reply to a form itself, with `--json-schema`: it gives the agent the tool StructuredOutput and returns what the
agent called it with as the final result's `structured_output`. Three things of it would surprise an adapter, each
found by running it:

- an agent whose definition declares its tools and leaves StructuredOutput out is held to nothing, with no word of it:
  exit 0, `is_error` false and no `structured_output`. Naming the tool in `--allowedTools` does not help;
- the final result's `result` is then the object's text, no longer the agent's prose, which is only in the events
  `--output-format stream-json --verbose` prints before it;
- a schema the agent does not meet ends with exit 0, `is_error` false and no `structured_output`.

## Decision

How the outcome is read: each agent's node run gives `--json-schema` with the reply schema of its operation
(`langgraph_reply.schema_of`, r33): `outcome`, required, one of those its prompt offers, `reason` and `question`, texts,
and no other property. The outcomes are done and refused for implementers.build, repair and correct, done and failed
for implementers.look at, and done, refused and failed for an operation with no template. The outcome, the reason and
the question are those of `structured_output` alone, never looked for in the prose; a final result with none is the
node run `broken`, its reason naming that, its prose kept. A final result whose `is_error` is true stays `broken` as
decision 0005 says, and its cost is read as there.

The one agent given no schema is the one whose reply is kept at a findings file, the reviewer: its reply is the
findings form, its final result's `result`, kept byte for byte.

Why StructuredOutput is added: without it the schema is ignored in silence. Where the agent's definition declares its
tools, the definition is given again for the run with `--agents`, StructuredOutput among them, as it is with Bash for an
agent that lacks it (`langgraph_lookups.defined`); the definition's file is never changed, and the tool needs no grant.

Where the prose is kept: every agent runs with `--output-format stream-json --verbose`, its final result the last event
of type `result`. The last text an assistant event of the agent's own holds, one with no `parent_tool_use_id`, is its
report (r34), kept as `report` beside the outcome, the reason and the question in the node run's content and in its
reply file, for the person to read; an agent that wrote none has none. The run log's fields stay as decision 0014 has
them. Standard output with no final result is `broken`, naming what was printed beside its events, never the events.

The Claude CLI's contract says these as print#r8 and print#r9, run against the installed claude by its contract.feature.

## Alternatives

- The prose searched for the object where there is no `structured_output`: two ways to read one outcome, and one that
  hides that the schema was ignored.
- The report as a fourth property of the schema: the agent would write its prose twice, or within a JSON text.
- StructuredOutput declared in the agents' definition files: the batch workflow's agents, which have no schema, would
  declare a tool they are never given.
