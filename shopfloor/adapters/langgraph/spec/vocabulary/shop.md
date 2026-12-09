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
- **call** (verb, action) → operation shop.request. Forms: calls, called. Frame: <actor> calls <command>.
