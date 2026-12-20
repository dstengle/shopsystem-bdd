---
id: review/missingmass.io/shopsystem/shopsystem-bdd/batch-496/review-1
kind: review
batch: batch-496
pull_request: https://github.com/dstengle/shopsystem-bdd/pull/541
head: 874b5c74099c3229b58fe87dfabc0f148aa35eb0
range: d27d034486839c17e167f0e0d56867c2cdcd8a30..874b5c74099c3229b58fe87dfabc0f148aa35eb0
result: clean
---

# batch-496 review 1

## Verdict

The batch builds the five lines of i1746, and nothing has to be fixed before the merge. There are three observations.

I read r26-r30 against `Condition`, `_Lister` and the facts they share. Two conditions give `AndCond`, the negation slot gives `PNeg`, and the member and container slots give `_Holds` and `_In`. The second condition's slots are narrowed by its own thing. The fixtures and cases moved to `world_composition.py` are the old ones plus g26-g30 and the epic's `holds` relation, and no test is removed or weakened. The Python files I counted stay under 300 lines, the code map has a row for each new file, and the change is under the size limit. The brief's runs hold no pytest run, so I checked the new tests by reading them only.

## Findings

### f1 Minor observation: a negated relation can be listed as required on a member slot that accepts nothing
- item: i1746
- where: plugin/scripts/spec_compose_condition.py:66
`said_by` picks the slot that says a condition from `self.related(thing, True)`, which ignores the negation. The slot's elements come from `others`, which keeps only the things the line has already named when the condition is negated.

Read from the code, not run: take a thing with no valued attribute and no state that may both hold things and be held, such as the test's `epic`. Suppose the first condition names only a shelf, by a value of an attribute the shelf would have. The second condition is then `second condition thing: epic` and `second condition negation: not`.

- `shop spec slots` lists `second condition member` as required and accepting nothing.
- It lists `second condition container` as optional and accepting `shelf`, which is the slot that would complete the line.
- `shop spec compose` refuses naming the member slot, with "it accepts: nothing".

The form can still be completed by filling the container, so no line is broken, but the listing and the refusal point at a dead end. Fix: choose the fallback slot from what `others` gives for the owner and the negation, not from `related`.

### f2 Minor observation: the skills do not say that a negated relation to an unnamed thing needs a sentence
- item: i1746
- where: -
The item's title gives "an item in no epic" as an example, and the form cannot say it. `others` refuses a negated member or container unless the line has already named that thing. That is right for the language, whose rule R4 refuses "does not V a K" in a While clause. The changelog and `commands.md` both explain the limit, and no requirement line of the batch asks for more.

`plugin/skills/shaping-items/SKILL.md` (step 2) and `plugin/agents/item-shaper.md` list the constructs that fall back to a sentence: a duration, a default, an order, a format, a count, a given. The skill adds that a sentence is "never because a slot refused a word". A shaper who writes `condition negation` with `condition container: epic` gets a refusal accepting nothing, and the skill tells them not to fall back. Fix: add "a relation to no thing ('is in no epic')" to those lists, and to the same list in `plugin/skills/raising-a-request/SKILL.md`.

### f3 Minor observation: drafting_handlers_line_form still reads the context through composition_handlers
- item: i1746
- where: tests/scenarios/composition_handlers.py:24
The code map's new row and the docstring of `world_composition.py` say `drafting_handlers_line_form.py` reads `world_composition`. That file is unchanged. It still finds the module whose file name ends in `composition_handlers.py`, and its docstring still says "composition_handlers' context".

The risk I checked was a name lost in the split. Every name it uses (`FORMS`, `FORM`, `LINES`, `MODULE`, `build`, `SLOT`, `ACCEPTED`, `OTHER`) is re-exported by `composition_handlers.py`, so it still works. Fix: have it read `sys.modules["shop_world_composition"]` and correct its docstring.
