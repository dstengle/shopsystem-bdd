# 0012. An agent's node is prompted with its context's project instructions, its grants still its node's

Status: accepted. Scope: this adapter only. Amends adapter decision 0003.

## Context

Adapter decision 0003 runs an agent's node with `claude -p --setting-sources ""`, so that no user or project
settings grant it anything beyond its node's grants. That also drops the project instructions, each `CLAUDE.md`, that
every other session of the context works by: in i1265's run 10 the batch workflow's implementer, with its context's
`CLAUDE.md` (weigh lines' clarity and checkability first), parked a line the program's builder, with none, built
(i1271). A program's agents worked without the rules the usual ones keep, and a cost comparison of the two (i1451) was
not like for like.

## Decision

`langgraph_nodes.run_agent` passes the text of each `CLAUDE.md` from the context folder up to its repository's root
(the first folder up holding a `.git`), outermost first, a blank line between them, as `--append-system-prompt`
(`instructions`, r24); outside a repository the context folder's own alone, and nothing where there is none. It keeps
`--setting-sources ""` and passes only the node's `--permission-mode` and `--allowedTools`, so the project instructions
come in as text and no user or project settings' permissions with them: adapter decision 0003 stands. The Claude CLI's
contract says so as print#r4.

## Alternatives

- `--setting-sources project`: reads `CLAUDE.md`, and the project's settings with their permissions, so a node's
  grants in graph.toml would no longer be what its agent can do.
- The instructions in the prompt itself: the template of an operation is batch.js's text (adapter decision 0009), and
  the usual agents have them in their system prompt, not their brief.
