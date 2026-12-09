# 0002. A service's node calls the command cli.toml binds its operation to, its outcome read from the envelope

Status: accepted. Scope: this adapter only.

## Context

A graph node of a service's operation is run by requesting the operation. This context's operations are requested
through its CLI adapter: `spec/adapters/cli.toml` binds each operation to the command that requests it. The shop's
commands are a provider of this adapter, whose contract the adapter spec holds at
`provider/missingmass.io/shopsystem/shopsystem-bdd/0.62.0/`, written by hand from cli.toml since the provider is the
adapter spec's own parent. Under `--json` a command prints one envelope naming its outcome and, when refused, failed
or broken, the reason of each error; it exits 0 whatever the outcome and 1 only when the program crashed (decision
0156).

## Decision

A node of a service's operation calls the command its node binding in `graph.toml` names, the command `cli.toml` binds
the operation to: `python3 <program> <words> --json` with the arguments of the node run, in the context folder. The
node run's outcome is the envelope's `outcome`, its replied reason the first error's `reason`, its content the
envelope's `content`; the exit is never read for that meaning. A reply that is no envelope is the node run `broken`,
with what the command printed as its reason (decision 0115: the adapter decides nothing of the business). A command's
node run costs nothing.

## Alternatives

- Calling the operation's Python function in the program's process: no subprocess, but the source would import the
  plugin's modules and bypass the CLI adapter the commands are checked against.
- Reading the exit for success: decision 0156 makes the exit say only whether the program crashed.
