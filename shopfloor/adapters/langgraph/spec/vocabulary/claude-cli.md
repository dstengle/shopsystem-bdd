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
- **project instructions** (noun) → object project instructions. The text of each `CLAUDE.md` from the context folder up to its repository's root, outermost first, that a plugin agent is prompted with in its system prompt. Plural: project instructions.
- **context folder** (noun) → object context folder. The folder of the bounded context a graph is run in, where its plugin agents run. This: the context folder of the graph the request runs. Plural: context folders.
- **session-start text** (noun) → object session-start text. The text the hooks of the plugin add to a plugin agent's first prompt when its session starts: the live directives, the item names table and the rest. Plural: session-start texts.
- **prompt** (verb, action) → operation claude-cli.print. Forms: prompts, prompted. Frame: <actor> prompts <plugin agent>.
