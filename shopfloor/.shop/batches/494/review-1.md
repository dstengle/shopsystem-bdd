---
id: review/missingmass.io/shopsystem/shopsystem-bdd/batch-494/review-1
kind: review
batch: batch-494
pull_request: https://github.com/dstengle/shopsystem-bdd/pull/539
head: f9a1678e43d82ab2a8949544cba1030c32b895f4
range: 6a6f37c2b4dfb032aff5a0a8d83f70f16dbffc55..f9a1678e43d82ab2a8949544cba1030c32b895f4
result: fix-now
---

# batch-494 review 1

## Verdict

The batch builds composition#r17, r18 and r19, and their scenarios assert each construct. No test is removed or weakened, every run passed, and the change is within the size limit. There is one finding to fix: an owner list beside a verb that takes no object crashes `shop spec compose` where it should be refused.

## Findings

### f1 Important fix now: an owner list beside a verb that takes no object crashes compose
- item: i1751
- where: plugin/scripts/spec_compose_form.py:148
`response owner` and `second owner` now take a JSON list (`SEVERAL` includes `OWNERS`, and `read` lets it through). When the verb takes no object and the form gives none, `act` still reads the owner slot with `self.pick(of, {}, optional=True)`. `pick` hands the whole list to `take`. `held_of` finds nothing among no elements, so `take` calls `refuse(slot, held, {})`. `refuse` then runs `held.strip()` on a list, which raises `AttributeError`.

Found by reading the code, not by running it. A form that reaches it, over the test module's `root` or `wide` context, where `rest` takes no object:

```
{"trigger actor": "the person", "trigger verb": "rest",
 "response service": "the epics service", "response verb": "rest",
 "response owner": ["roadmap"]}
```

`[null]` in the owner slot fails the same way, and so does `second owner` beside a `second verb` with no object. I checked that nothing turns this into a refusal: `spec_compose_cli._made` catches only `ImportError` and `GrammarError`, and `adapter_cli_respond` reports any other exception as `broken`. The same owner given as plain text is refused properly, naming the slot. So the new list form breaks composition#r3's refusal, which names the slot and what it accepts.

Fix: in that branch, refuse the owner slot through the list-aware path, for example `self.none((of,))` in place of the `pick`. Add a case to `test_spec_compose_several.py` for a list and for `[null]`, in both the response and the second act.

### f2 Minor observation: a blank slot that another slot rules out is now said to hold "null"
- item: i1751
- where: plugin/scripts/spec_compose_form.py:100
`none` builds the held text with `h or "null"`, so a blank string becomes the word `null`. Take a form with the setting slots filled and `"response verb": ""`. Before this change the refusal said the slot "holds nothing". By my reading it now says `holds "null", which it does not accept`. `docs/reference/commands.md` says a blank slot "is refused as holding nothing". An empty list gives the same text. The slot named and the elements accepted are still right, so only the message is wrong. Fix: write `null` only for `h is None`, and leave a blank as blank.

### f3 Minor observation: the new test module collects another module's test again
- item: i1751
- where: tests/scripts/test_spec_compose_several.py:11
The module imports `test_a_slot_is_listed_with_what_its_refusal_names` by its `test_` name, along with the `root` fixture. pytest should therefore collect that parametrized test a second time here and run all its cases twice. I read this from the import and did not run it. `NO_ACT` is also imported and never used, which the line's `noqa: F401` hides. Fix: move the shared check into a helper without the `test_` prefix, or import the module and call the function through it, and drop `NO_ACT`.
