---
id: vocabulary/missingmass.io/shopsystem/shopsystem-bdd/adapter/langgraph/claude-cli
kind: vocabulary
module: claude-cli
---

# The words of claude-cli

## Terms

- **the Claude CLI** (proper noun) → service claude-cli. The command-line tool that runs a plugin agent headless and replies with its final result.
- **plugin agent** (noun) → object plugin agent. An agent of the plugin the Claude CLI runs for a graph node. Plural: plugin agents.
- **final result** (noun) → object final result. The JSON object the Claude CLI's reply ends with: whether it is an error, its text and its cost. Plural: final results.
- **prompt** (verb, action) → operation claude-cli.print. Forms: prompts, prompted. Frame: <actor> prompts <plugin agent>.
