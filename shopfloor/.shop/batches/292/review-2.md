---
id: review/missingmass.io/shopsystem/shopsystem-bdd/batch-292/review-2
kind: review
batch: batch-292
pull_request: https://github.com/dstengle/shopsystem-bdd/pull/314
head: d965178e342a71ace9d0760699a4dd21c7566707
range: 555d236ca780be2737f34c6daf52418b8f32bdf4..d965178e342a71ace9d0760699a4dd21c7566707
result: fix-now
---

# batch-292 review 2

## Verdict

The fix closes f1. A While clause that compares a model attribute is now refused when no read binding supplies that attribute (r35), and the runtime evaluates it in the attribute's value order (r34). The fix has one new defect of its own: `refers` now reads every `cmp` atom, including the three-argument one from a time clause. One observation is recorded on the two-thing comparison, which is still not handled.

## Findings

### f6 Minor fix now: refers reads a time clause's three-argument cmp as an attribute named after its operator
- item: i1244
- where: shopfloor/plugin/scripts/spec_program.py:106
The fix widened the test in `refers` to `a.pred in ("attr", "cmp")` but did not check how many arguments the atom has. spec_lf_time.py:81 and :84 also build `cmp` atoms, with three arguments: `Atom("cmp", (r[0], "after", bound))` and `Atom("cmp", (r[0], op, r[1]))`. Their first argument is the referent `nps.np` gives, so `refers` returns `"<kind>.after"` or `"<kind>.before"` as a model attribute. `unread` then refuses the compile naming `<kind>.after`, which is not a model attribute, so the refusal r35 asks for names the wrong thing.

The fix's own `orders` (spec_program.py:124) and the runtime's `atom` (spec_program_runtime.py:148) both guard with `len(a.args) == 4`; `refers` does not. I checked where `cmp` atoms are built: spec_lf_order.py:100, :108 and :123 build them with four arguments, spec_lf_time.py:81 and :84 with three.

Fix: test `len(a.args) == 4` for `cmp` in `refers`, as `orders` does. Add a case to test_spec_program.py where a three-argument `cmp` refers to nothing.

### f7 Minor observation: a comparison of two things' values (cmp2) is neither checked for a read binding nor evaluated
- item: -
- where: shopfloor/plugin/scripts/spec_program_runtime.py:149
spec_lf_compare.py:19 and :42 write a comparison of one thing's attribute with another's as a separate atom, `cmp2`: `Atom("cmp2", (x, term, op, y))`. `refers` skips it. At run time, `atom` raises `ValueError("the program cannot evaluate cmp2")`. So a While clause such as "a note whose priority is after the priority of another note" would compile without a read-binding check and then crash when the program runs. f1 named only `cmp`, and no line of the batch has a `cmp2` While today, so this is recorded and does not hold the merge.

## Earlier findings
- f1: fixed
