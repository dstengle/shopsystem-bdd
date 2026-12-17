---
id: record/missingmass.io/shopsystem/shopsystem-bdd/2026-12-17-rewording-graph-runner-r38-so-a-person-can-read-it-three-personas-suggestions-checked-against-grammar-4
kind: analysis
about: bounded-context/missingmass.io/shopsystem/shopsystem-bdd
date: 2026-12-17
---

# Rewording graph-runner r38 so a person can read it: three personas' suggestions checked against grammar 4

## Why r38 reads badly

First, a correction: the line is **graph-runner#r38** (spec/capabilities/graph-runner.md:60). `spec explain graphs#r38` refuses that id, and the browser link should resolve to graph-runner#r38.

The line packs six conditions into one While, all joined by a flat "and". They come in the order things are stored: adapter contract, then settings file, then graph. So the thing the line is about, the graph node, only appears in the sixth condition. The reader has to hold "an operation" open for about 50 words before learning that it only links the node to its binding. The binding, role and model take three clauses that each point back to the one before. The key condition is a negation with a relative clause inside it: "no node setting that has an agent model overrides …". Its "an agent model" is a different model from the "the agent model" around it, and the line does not show that. The ending is ambiguous: "the graph node that has the agent model" could be about the node or the run. Finally, the rule itself is an order of precedence: the node setting wins, otherwise the role's model in the settings file, otherwise opus. That order is spread over r31, r38 and r30, and each of them repeats the same lookup of about 40 words.

## Suggestions and checks

| Persona | Wording (short) | Parses today | Meaning kept |
|---|---|---|---|
| Architect A | Graph node first; "an agent role that has an agent model" | yes | no (drops the settings-file condition, so it clashes with r30) |
| Architect B | Default When line plus an If line for the node setting | yes | no as written; yes once the settings-file condition is put back |
| Architect C | "a graph node whose node binding …" (derived relation) | no | no (also drops the settings-file condition) |
| Architect D | Derived "effective model" plus a precedence block of 3 lines | no | n/a (needs new grammar) |
| Product owner 1 | Reorder: graph node first, drops "adapter contract holds" | yes | almost (loses `in(binding, adapter contract)`; putting it back gives exactly r38) |
| Product owner 2 | "the graph node runs as an agent role …" | no | n/a |
| Product owner 3 | "chosen agent model" plus definitional lines | no | n/a |
| Product owner 4 | "… unless a node setting of the graph node has an agent model" | no | n/a |
| Linguist A | Reorder and fold: "a settings file holds an agent role of the node binding", "a node run **for** the graph node" | yes | **yes** (same form; `for` is more exact than `of`) |
| Linguist B | Derived graph node to agent role, and graph node to node setting | no | n/a |
| Linguist C | "the role model of the graph node", plus "unless" and "each" | no | n/a |
| Linguist D | "the first of: setting's model, role's model, opus" | no | n/a |

## Best options, ranked

### 1. Reorder and fold (the linguist's A, with the override turned round). Parses today, same meaning

> While a graph holds a graph node for an operation and an adapter contract holds a node binding for the operation and a settings file holds the agent role of the node binding and the agent role has an agent model and no node setting that overrides the node binding has an agent model, when the specification service runs the graph, the graph runner shall keep a node run for the graph node that has the agent model.

- **Parses:** yes, outcome done. It has the same atoms as r38: the conditions are only reordered and the variables renumbered.
- **What it fixes:**
  - The graph node comes first.
  - The chain reads in the order of the lookup: node, operation, binding, role, model.
  - It has one condition fewer.
  - "for the graph node" removes the attachment ambiguity at the end.
  - "no node setting that overrides the node binding has an agent model" avoids misreading the inner model as the same model.
- **Cost:** none in the model or grammar. It is still about 70 words and still has a negation.
- **Elsewhere:** the same reordering applies by hand to the 16 other lines with this preamble: graph-runner r26–r36, graphs r79/r80, checking r201–r203. Each would be a retire-and-replace.

### 2. Precedence as a default line and an If line (architect B, corrected). Parses today

> While a graph holds a graph node for an operation and an adapter contract holds a node binding for the operation and the node binding has an agent role that a settings file holds and the agent role has an agent model, when the specification service runs the graph, the graph runner shall keep a node run of the graph node that has the agent model.
>
> While a graph holds a graph node for an operation and an adapter contract holds a node binding for the operation and a node setting that has an agent model overrides the node binding, if the specification service runs the graph, then the graph runner shall keep a node run of the graph node that has the agent model.

- **Parses:** yes, both lines.
- **How the precedence works:** check.lp records `takes(I,W)`, which means the If line replaces the When line where its state holds. The negation leaves the surface text and becomes a precedence the checker can see.
- **Cost:**
  - Retires r38 and r31 and replaces them with two new ids.
  - r30 keeps its negation unless it is also made a When line under an If.
  - In EARS, "If" normally marks unwanted behaviour. Here it would mark configuration precedence, so a reader has to be told.
  - Not verified: `spec check` on the pair, which needs the spec written.
- **Elsewhere:** agent effort (r32/r34) and plugin agent (r33/r35/r36) would split the same way.

### 3. Name the path from a graph node to its binding (a model change). Does not parse today

After the change, the line would read:

> While a graph holds a graph node that has an agent role and a settings file holds the agent role and the agent role has an agent model and no node setting of the graph node has an agent model, when the specification service runs the graph, the graph runner shall keep a node run for the graph node that has the agent model.

- **Model change** (spec/modules/specification.md and the vocabulary), two derived relations:
  - `graph node has → agent role (one, optional, derived)`: the agent role of the node binding that the adapter contract holds for the graph node's operation.
  - `graph node has → node setting (one, optional, derived)`: the node setting that overrides that binding.
  - Do not use the verb "run as". "run" is already the action graph runner.run, and the parser refuses it in a While.
  - The model already has derived relations (for example `has → job (many, derived)`), so this needs no new grammar construct.
- **Meaning:** the same as r38 only if each derivation is defined exactly as r38's chain. In particular, "node setting of the graph node" must mean the one that overrides the node's binding.
- **Cost:**
  - The compiler has to expand each derived relation into the full path, so that the forms stay comparable with r38 and with the existing scenarios.
  - It shortens all 17 lines with this preamble by about 25 words each (graph-runner r26–r36 and r38, graphs r79/r80, checking r201–r203).
  - Nothing should break: the old lines still parse, but each one re-worded is a retire.

Not ranked: the product owner's "chosen agent model" (PO-3), the linguist's "the first of:" (D), and "unless" (PO-4, linguist C). They read best, but each needs a new grammar construct: a definitional line with no trigger and no actor, an ordered-fallback list, or an "unless" clause. Each also needs "each", or "every" with a per-member scope. None of these can be checked until it exists.

## Recommendation

1. **Now:** retire r38 for option 1. It is a reword only, parses today and keeps the meaning. Do the same for r30 and r31 so the three lines read in precedence order: node setting, then role in a settings file, then opus.
2. **As its own item (model change):** option 3, the derived graph node → agent role and graph node → node setting relations. It is worth an item because it shortens 17 lines in three capabilities, not just r38.
3. **Candidate idea, not yet an item:** a grammar construct that states precedence as precedence. Either option 2's If pairing, written as an explicit "in place of" form, or the "chosen agent model" definitional line. Raise it only if, after option 3, the trio is still hard to read in the browser. It is the costliest change, and r30, r31, r38, r32, r34 and r33, r35, r36 are the only lines known to need it.
