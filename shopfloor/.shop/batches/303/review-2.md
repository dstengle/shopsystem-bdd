---
id: review/missingmass.io/shopsystem/shopsystem-bdd/batch-303/review-2
kind: review
batch: batch-303
pull_request: https://github.com/dstengle/shopsystem-bdd/pull/325
head: d72afd31c6511c52ff4ba7695938984cfeef7fd3
range: d72afd31c6511c52ff4ba7695938984cfeef7fd3..d72afd31c6511c52ff4ba7695938984cfeef7fd3
result: fix-now
---

# batch-303 review 2

## Verdict

The person decided not to merge this batch (quote-238: rewrite first): the graphs lines it adds name implementation (a read binding's command, a reply path, work batch status --json) that belongs in an adapter spec, not in core lines (quote-237, design-decision 0124).

## Findings

### f3 Important fix now: the lines name implementation the person wants out of the core lines
- item: i1284
- where: -
graphs r62-r64 name read bindings, reply paths and a command in given data; the person chose to rewrite first (quote-238).

### f4 Important fix now: the lines name implementation the person wants out of the core lines
- item: i1294
- where: -
graphs r60-r61 extend the program runtime's refusals, which i1295 rewrites in the model's terms (quote-238).
