---
id: review/missingmass.io/shopsystem/shopsystem-bdd/batch-560/review-9
kind: review
batch: batch-560
pull_request: https://github.com/dstengle/shopsystem-bdd/pull/614
head: dd4d30279efb3b114e49099b78d9e2742aaa1fec
range: 94596a3c2357872215788b48e044f9990aa94016..dd4d30279efb3b114e49099b78d9e2742aaa1fec
result: clean
---

# batch-560 review 9

## Verdict

Commit 19e0a6265b fixes f7, and I found nothing new. The investigate route now writes its `Edit` grant as `Edit(//<absolute scratch>/**)`. The path is worked out from the `root` that `dispatched` passes into `binding`, so the grant still holds after the agent changes folder. The instructions name the same absolute folder. A new test checks that the grant is absolute, comes from the root given, and is not the plugin's folder or the process's folder. Every caller of `binding` and `instructions` (`shop_converse.py:79`, `:113` and the tests) passes the root. The only other use of `ROUTES` is in `test_shop_converse.py`, and it reads only the `Bash` grants, which this commit leaves alone. All runs passed, the code-map row names `granted`, and the change is well within the size limit.

## Findings

None.

## Earlier findings
- f7: fixed
