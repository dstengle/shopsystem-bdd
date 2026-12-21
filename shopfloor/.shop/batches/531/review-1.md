---
id: review/missingmass.io/shopsystem/shopsystem-bdd/batch-531/review-1
kind: review
batch: batch-531
pull_request: https://github.com/dstengle/shopsystem-bdd/pull/577
head: 8c70372b78f1f3c0c54af23e1eb16530263c01e0
range: 3758e4e4a02ab4716ffde5b736a522ad3cf16689..8c70372b78f1f3c0c54af23e1eb16530263c01e0
result: clean
---

# batch-531 review 1

## Verdict

The batch builds the requirement lines of its three items; nothing to fix before the merge, one observation.

## Findings

### f1 Minor observation: an interface word said only in a comparison or in the perfect is not named
- item: i1803
- where: plugin/scripts/spec_interface_words.py:35
The risk was that a requirement uses an interface word and the check stays silent (checking r256, r257), or leaves it out of the count (r255). `used` reads only the (category, word) pairs that `uses` in `plugin/scripts/model_domain.py` gives. By reading, not by a run: `uses` takes an attribute from an `attr` atom alone, and a verb from `event`, `request` and `state` atoms alone.

Two forms of a line are therefore missed:

- An attribute that is only compared. `spec_lf_order.py` and `spec_lf_compare.py` make `cmp` and `cmp2` atoms, whose attribute is a plain string that `uses` drops, as in "the column of a card is after the column of another card".
- An act said in the perfect. `spec_lf_time.py` makes a `history` atom, whose verb is dropped too, as in "the person has clicked a note".

No line is missed for this today: a search of the entries in `spec/vocabulary/` found no attribute named by an interface word, and no verb `click`, `scroll`, `hover` or `tap`. A context that adds one would get no `w_interface_word` for such a line. Fix, when taken up: have `uses` also give the attribute of `cmp` and `cmp2` and the verb of `history`, with a case for each in `tests/scripts/test_spec_interface_words.py`. `foreign_term` (v_m1) reads the same pairs, so its findings would widen as well and need checking.
