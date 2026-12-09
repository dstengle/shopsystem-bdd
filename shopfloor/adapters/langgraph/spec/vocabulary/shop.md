---
id: vocabulary/missingmass.io/shopsystem/shopsystem-bdd/adapter/langgraph/shop
kind: vocabulary
module: shop
---

# The words of shop

## Terms

- **the shop** (proper noun) → service shop. The shop's own commands, as `spec/adapters/cli.toml` binds each operation of shopsystem-bdd to one.
- **command** (noun) → object command. The command `spec/adapters/cli.toml` binds a graph node's operation to. Plural: commands.
- **envelope** (noun) → object envelope. The JSON response a command prints under `--json`: its outcome, its content and its errors, each with a reason. Plural: envelopes.
- **error** (noun) → object error. One of an envelope's `errors`, given when its outcome is refused, failed or broken: its reason and the names it names. Plural: errors.
- **call** (verb, action) → operation shop.request. Forms: calls, called. Frame: <actor> calls <command>.
- **read** (verb, action) → operation shop.read. A read binding's command called with the id of each thing the run's request names that its operation takes, and no other, and the things at its reply path in the envelope's content. Forms: reads, read. Frame: <actor> reads <read binding>.
