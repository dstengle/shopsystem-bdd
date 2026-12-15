---
id: review/missingmass.io/shopsystem/shopsystem-bdd/batch-430/review-1
kind: review
batch: batch-430
pull_request: https://github.com/dstengle/shopsystem-bdd/pull/448
head: 76a7d78873d4c4c816b1c9b502d18e092b82c280
range: 11669257095b05525deb301312e12945f71e32ed..76a7d78873d4c4c816b1c9b502d18e092b82c280
result: clean
---

# batch-430 review 1

## Verdict

The batch builds both lines of i1636. `consistency#r69`: `_said` in `plugin/scripts/spec_lf_member.py` now reads a not box where more than one item says the thing. It says those items under the outer polarity and puts them in one group marked with the flipped polarity. That keeps the meaning "not (kept by a session and version is v)" and does not split it into two separate negations. Before, `spec logic` refused this case as "no translation of a negated restriction". `scenarios#r57`: the new key in `RETURNED` and the new row in `ROWS` both come before the shorter `holds-exactly`/`rc-object` entries. The superset match therefore picks the new line, so the generated scenario has a step that uses `not-condition`.

The two scenarios came from `shop features generate`: its `--check` run passed. The constructs catalogue's "Cited by" lists, `cli.toml` and the corpus readings were updated to match, and `requested.py` now maps `consistency#g69` too. No test was removed or weakened, and no Python file was added. Size is 13 files, +102 −11, well under the 1000-line limit. All five runs passed at `Head:` and at the base.

## Findings

None.
