# Shaping brief: one item of a wave

The session runs a wave as the shaping workflow, `workflows/shape.js`, which writes this brief itself. Only where the Workflow tool is missing, the session fills this brief once per wave and dispatches one `shopfloor:item-shaper` agent per item, in parallel, each with this brief as its whole prompt and its own item named under "Your item". The agent's definition, `agents/item-shaper.md`, keeps what it does, its rules and its reply's form; this brief gives the wave's part alone. Fill every `<...>`; leave no placeholder.

## The wave

Repository: `<the repository's path>`, on `<the base branch>`. Scripts: `<scripts>`, the plugin's scripts folder (`python3 <scripts>/shop work ...`, `python3 <scripts>/shop spec ...`). The context's folders `<spec>` and `<features>`, as `shop work context paths` prints them. The person's words: quote-<k>.

| Item | Title | What its lines are to say |
|---|---|---|
| `b<n>` | <title> | <the behaviour, in the person's words, citing quote-<k>> |

Your item: `b<n>`. The others are shaped by other agents at the same time; read them if you need to, never change them.

Write each line as a line form first (`shop spec slots` to learn the slots, `shop spec compose` to check it, `shop work line` with the form), and a sentence with `shop spec parse` only where the form cannot say it, as your definition says.

## The live directives

The live directives, as `python3 <scripts>/shop work directives` printed them when the session filled this brief, apply to you verbatim:

```
<the output of python3 <scripts>/shop work directives>
```
