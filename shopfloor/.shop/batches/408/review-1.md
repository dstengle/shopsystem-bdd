---
id: review/missingmass.io/shopsystem/shopsystem-bdd/batch-408/review-1
kind: review
batch: batch-408
pull_request: https://github.com/dstengle/shopsystem-bdd/pull/428
head: 8b69c5cd9fc63cb4810ffed63cbca1639ce7412d
range: 2dcbefaae068cdf10ec1ea0e3ae373d368e39261..8b69c5cd9fc63cb4810ffed63cbca1639ce7412d
result: fix-now
---

# batch-408 review 1

## Verdict

The batch builds every requirement line of i1599, and no test is removed or weakened. One finding to fix: a derived requirement contradicts itself when the operation's frame already says the other element.

## Findings

### f1 Important fix now: a derived requirement contradicts itself when the frame already says the linked element
- item: i1599
- where: shopfloor/plugin/scripts/spec_derive.py:161
`Words.asks` fills every slot of the operation's frame, then appends the `extra` or `without` phrase. It never looks at whether the frame already has a slot for that other element. With a use case that adds a note, a relation from note to shelf of `one`, and the frame `<actor> files <note> under <shelf>`, it gives:

```
If the person files a note under a shelf without a shelf, then ...
If the person files a note under a shelf with a shelf that no library holds, then ...
```

The first trigger can never happen. The second speaks of two shelves and does not say that the one filed under is the missing one. The same happens to a `form` requirement of an element outside the aggregate.

The batch's own test pins such a sentence, at tests/scripts/test_spec_derive.py:91. There the frame's slot is the required note and the part added is the tag:

```
If the person labels a note with a tag and without a note, then the notes service shall refuse the request.
```

Why it matters: r4 asks for a requirement whose basis is `cardinality`, which the vocabulary defines as "Adding a thing without another that it requires is refused". This sentence does not say that. It still parses, so `by_form` keys it by the wrong logical form. A correct hand-written restatement is then missed by `v_restates_derived` (checking r212). The item says i1600 makes scenarios from these same sentences. Frames with a second slot are common in this context, for example `<actor> assigns <job> to <bounded context>`.

What I verified: I read `asks`, its callers in `_added`, the domain-model fixture's `label` frame and the test. I ran nothing; the shelf sentences are traced from the code.

Fix: tell `asks` which element the extra or missing parameter is.
- For `reference` and `form`, when the frame has a slot for it, put the qualified phrase in that slot: "files a note under a shelf that no library holds".
- For `cardinality`, leave that slot and its preposition out of the frame. Where the slot is the verb's direct object, use a wording that does not introduce the element.
- Correct the expected text in the test, and add a case of a two-slot frame for each of the three bases.

### f2 Minor observation: the actor has no article when the model declares no "the person" and the operation no `by`
- item: i1599
- where: shopfloor/plugin/scripts/spec_derive.py:83
The `by` branch of `Words.actor` wraps the noun in `_a`, but the fallback to the first declared actor returns the bare noun. A model whose only actor is `actor librarian`, with an operation that has no `by`, gives "If librarian adds a note ...". That lacks its article, so it is not the grammar's sentence, and `by_form` would skip it if it does not parse. Every actor declared in this repository's modules, docs and fixtures is named "the ...", so nothing here reaches it today. Fix: wrap that return in `_a` too, which leaves a "the ..." name as it is.

### f3 Minor observation: a published contract loses an object's form
- item: i1599
- where: shopfloor/plugin/scripts/domain_model_parse.py:174
The parser now splits `kind of text in the link form` into `kind_of` and `form`. `_object` in plugin/scripts/contract_form.py, which this batch does not change, writes `kind_of` and not `form`. Its docstring says each value is "written as the model block writes it". A contract prepared from a model that uses the new syntax therefore says `kind_of = "text"` and drops the form silently. `_named` in plugin/scripts/domain_model.py likewise collects `kind_of` and not `form`, where the batch did add `form` to spec_coupling's `_references`. No line of the batch asks for either, and no object of this context's model has a form yet.

### f4 Minor observation: a derived requirement that does not parse is skipped without a word
- item: i1599
- where: shopfloor/plugin/scripts/spec_derive.py:208
`by_form` drops each derived requirement whose text has no parse, and `spec derive` prints it as if it were in the grammar. The batch's test shows one: "While a link seen by a tag, if the person peels the tag, ...", for a relation with no vocabulary entry. `spec check` cannot find a restatement of such a requirement, and nothing tells the person that a word is missing. The docstring states the skip, so it is deliberate. A note beside the line in `spec derive`'s output would make it visible.

### f5 Minor observation: the change is over the size limit
- item: i1599
- where: -
The range changes 36 files, +1070 -32, against a limit of 1000 changed lines. i1599 is the batch's only item and makes all of it. The largest parts are the new plugin/scripts/spec_derive.py (212 lines), tests/scenarios/aggregates_handlers.py (153 lines), tests/scripts/test_spec_derive.py (122 lines) and the generated corpus and feature files.
