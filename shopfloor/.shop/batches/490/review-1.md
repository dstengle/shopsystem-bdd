---
id: review/missingmass.io/shopsystem/shopsystem-bdd/batch-490/review-1
kind: review
batch: batch-490
pull_request: https://github.com/dstengle/shopsystem-bdd/pull/535
head: 487c58515f77d1366e3740d56e3e674a2db8db29
range: da04466464891bfb4a70bf0a17903c5f8d4ca87c..487c58515f77d1366e3740d56e3e674a2db8db29
result: fix-now
---

# batch-490 review 1

## Verdict

The batch builds composition#r1 and the main paths of r2 and r3. One finding to fix: a condition slot or an optional object slot that is given but blank is dropped without a word, where r3 asks for a refusal and r2 for a precondition. No test is removed or weakened, no check in the runs fails, the change is under the size limit, the code map has a row for each new Python file, and I found nothing against a judgement decision.

## Findings

### f1 Important fix now: a blank condition slot is dropped, and the line is returned without its While
- item: i1741
- where: shopfloor/plugin/scripts/spec_compose.py:66
`read` ends by dropping every slot whose text is blank, so a slot the form has, but which holds nothing, is treated as a slot the form does not have:

```python
return {slot: held for slot, held in form.items() if held is not None and held.strip()}
```

`condition` then sees no condition slot and returns `("NoPre",)`. I read this in the code and did not run it. This form has condition slots that hold no element:

```json
{"condition thing": "", "condition value": "", "trigger actor": "the person", "trigger verb": "show", "trigger object": "roadmap", "response service": "the epics service", "response verb": "return", "response object": "roadmap"}
```

It is answered `returned`, with "When the person shows a roadmap, the epics service shall return the roadmap." That goes against two lines:

- r3 says that while a form slot holds no element it accepts, the service refuses and names the slot and what it accepts.
- r2 says that a form that has a condition slot gives a requirement that has a precondition.

The same happens to a blank `trigger object` or `response object` when the verb also has a frame with no object: `pick` takes it as left out. A blank mandatory slot is refused correctly, so only the optional slots are wrong. It matters because the caller gets an unconditional requirement in place of a conditional one, with nothing said. `commands.md` says only that the condition slots may be left out, not that a blank one counts as left out.

Fix: keep a blank slot in what `read` returns, so that `pick` refuses it with the elements it accepts. Make `pick`'s optional path apply only to a slot absent from the form. If `null` is to go on meaning "left out", say so in `commands.md`. Add a case to `test_a_slot_is_refused_naming_what_it_accepts` for a blank `condition thing`, and one for a blank `condition value` beside a thing.

### f2 Minor observation: a condition state tries only the first frame that fits
- item: i1741
- where: shopfloor/plugin/scripts/spec_compose.py:140
The trigger and the response give one tree for each frame that takes their slots, nearest kind first, and `compose` tries each in turn. The condition takes a single frame:

```python
fun, subject = next((f[1], f[2]) for f in has if f[0] == state)
```

When a state verb with no object has two frames that fit the thing, one on its own kind and one on a kind above, the first in the vocabulary's order is used. If the language does not read that tree back, the form is refused although the other frame might be read. I looked for such a verb in this context's vocabulary: the only state verb my search found with a frame that takes no object is `break`, with one such frame, so nothing reaches this today. Ordering the frames by nearness and yielding a tree for each, as `acts` does, would close it.
