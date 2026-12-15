---
id: review/missingmass.io/shopsystem/shopsystem-bdd/batch-415/review-1
kind: review
batch: batch-415
pull_request: https://github.com/dstengle/shopsystem-bdd/pull/435
head: f7e43e9b36bad7829b821c619ce376db2634c1cf
range: 921323a7c3df26b7d093a112c4c5e44ba1217b83..f7e43e9b36bad7829b821c619ce376db2634c1cf
result: clean
---

# batch-415 review 1

## Verdict

The batch builds all seven requirement lines of i1611. `shop spec feature` keeps a product feature that has an id, a job, and a use case name or a query name (r105, r106). It refuses one with neither and names the product feature (r107). `shop spec drop feature` takes a product feature out (r108). `shop work feature` writes `feature:` in the item, replacing any feature named before (r139, r141), and refuses a product feature the product file does not hold, naming it (r140). Every check in `## Runs` passed, at `Head:` and at the base. No test is removed or weakened. The code map has a row for each new Python file and the size is under the limit. There are two observations and nothing to fix now.

## Findings

### f1 Minor observation: the domain model leaves out two refusals that declare feature makes
- item: i1611
- where: -
In shopfloor/spec/modules/specification.md, the line the change adds for `operation declare feature` lists its refusals as only `job outside the product` and `product feature with no use case name and no query name`. But `declare_feature` in shopfloor/plugin/scripts/product_feature.py makes two more, with reasons the model does not declare:

- `id not in the product feature id form`
- `product feature with no job`

The model does declare `object product feature id form`, but no relation puts a product feature's id in that form. So no `form` requirement is derived for it, and no scenario checks the id form refusal. The `cardinality` requirement for the id is derived and has a scenario.

For comparison, `declare subdomain` in the same file lists `id not in the subdomain id form`, and its code gives the same reason.

Fix: add both reasons to the operation's outcomes, and say in the model that a product feature's id is of the product feature id form. The derived form requirement then covers the id check.

### f2 Minor observation: one refusal hides the other when a product feature has neither a job nor a use case nor a query
- item: i1611
- where: -
`declare_feature` in shopfloor/plugin/scripts/product_feature.py checks for a missing job before it checks for missing use cases and queries. So a declaration with no `--job`, no `--use-case` and no `--query` is refused naming only `--job`. It never names the product feature, as r107's refusal would.

Each refusal is right for its own case, and no line says which comes first. But someone who runs the command again with `--job` added is then refused a second time. Other drop operations name everything wrong at once (`_free` in product_drop).

Reproduction: run `shop spec feature browse-items` with no options. It names `--job` only.
