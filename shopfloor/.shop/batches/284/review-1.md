---
id: review/missingmass.io/shopsystem/shopsystem-bdd/batch-284/review-1
kind: review
batch: batch-284
pull_request: https://github.com/dstengle/shopsystem-bdd/pull/306
head: d56910fa66145fa803eed12ace1f94e3e8e22e0e
range: 5d52d4f757516e69b654999aee51aa8a2d9441ce..d56910fa66145fa803eed12ace1f94e3e8e22e0e
result: clean
---

# batch-284 review 1

## Verdict

The batch builds i1223's fourteen graphs lines. `shop spec compile` reads each line's logical form into nodes, transitions and gaps, and renders the result as text, JSON or a Mermaid flowchart. The runs are clean, every new Python file is under 300 lines, and the code map has rows for the three new files. Nothing has to be fixed before the merge. There are three observations: gaps reported wrongly when one capability is compiled, gaps reported for a node no line asks to be checked, and the change being over the size limit. `## Runs` has no pytest run of `tests/scenarios/test_graphs.py`, so this review did not see the scenarios pass.

## Findings

### f1 Minor observation: with --capability, the gaps count only that capability's lines, so they name outcomes and operations other capabilities handle or request
- item: i1223
- where: plugin/scripts/spec_graph.py:787
`compiled(root, capability)` passes only the capability's `Line`s to `gaps`. Two lists come out wrong:
- `handled` holds only the outcomes this capability's lines are on, so an outcome another capability's line handles is still listed under `unhandled`.
- `requested` holds only this capability's response requests, so an operation another capability requests is still listed under `unreached`.

Lines r10, r11 and r14 say "no requirement handles" and "no requirement requests" of a specification compiled whole, and r13 asks only for nodes. So no line is broken, but `shop spec compile --capability batches` (the use the CHANGELOG and commands.md give) will report false gaps in its notices and in the Mermaid `unhandled` and `gap` marks. Reproduction from the code: suppose one capability holds a line that requests an operation, and another holds the line that handles one of its outcomes. Compiling the first capability alone names that outcome. Fix: work out `handled` and `requested` from every line of the specification, and keep only the nodes scoped to the capability.

### f2 Minor observation: an operation that is only a replied operation still gets its outcomes named as unhandled
- item: i1223
- where: plugin/scripts/spec_graph.py:797
`gaps` lists every unhandled outcome of every node. That includes a node made only because a line replies to the operation (r3), where no line requests or governs it. r10 asks for outcomes of a requested operation and r14 for a governed one; no line asks for this case. In a whole specification a replied operation is nearly always requested somewhere, so this mostly shows up together with the `--capability` scoping above. Fix: keep `unhandled` to nodes whose operation some line requests or governs.

### f3 Minor observation: the change is over the size limit
- item: i1223
- where: -
The range changes 16 files, +1192 -3, against a limit of 1000. All of it is i1223's, the batch's only item. Most of it is generated or spec text: `features/graphs.feature` (250 lines), `grammar/corpus/spec/graphs.md` (275), the capability file and the cli.toml table. The rest is the handlers (252) and the two scripts (164 and 94).
