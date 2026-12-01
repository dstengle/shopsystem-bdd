---
id: review/missingmass.io/shopsystem/shopsystem-bdd/batch-205/review-1
kind: review
batch: batch-205
pull_request: https://github.com/dstengle/shopsystem-bdd/pull/226
head: 430434aad8ccd1f982a1994fea447c335042dca7
range: ec069f9f7dcaf249a9d088ee8fd58a2dfe2b7954..430434aad8ccd1f982a1994fea447c335042dca7
result: clean
---

# batch-205 review 1

## Verdict

The batch builds every line of b842 (product#r88 to r95). The retired r47 and r49 are covered by r94 and r95, no test is weakened, and the runs pass. The size is under the limit. Nothing to fix; one observation.

## Findings

### f1 Minor observation: a job a bounded context holds but the product does not declare can no longer be unassigned
- item: b842
- where: scripts/product_drop.py:29
Risk checked: a product file kept before `assign` refused an undeclared job (b809), or one merged by hand, may list a job under a bounded context's `jobs` that is not among the product's jobs. Found by reading the code; not run.

`unassign` now calls `outside` before it looks at what the bounded context holds, so it refuses that job. Before this change the same call took the job out. r90's text asks for the refusal, so this is not a wrong answer against the line.

The other ways back are closed too:

- `drop_context` refuses the bounded context and tells the person to unassign the job first.
- `drop_job` refuses the job as outside the product.

Declaring the job and then unassigning it still works when its id is of the job id form. When it is not (as `Take_Repair`), `declare_job` refuses it under r89, so no command clears the entry.

Reproduction: a product file with no such job, and `jobs = ["Take_Repair"]` under a bounded context. Run `shop spec unassign Take_Repair --from <context>`, `shop spec drop context <context>` and `shop spec job Take_Repair ...`; each is refused.

Possible follow-up: a line that lets a job a bounded context holds be unassigned whether or not the product declares it, with r90 limited to a job the bounded context does not hold.
