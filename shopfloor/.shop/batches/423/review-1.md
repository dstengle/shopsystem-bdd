---
id: review/missingmass.io/shopsystem/shopsystem-bdd/batch-423/review-1
kind: review
batch: batch-423
pull_request: https://github.com/dstengle/shopsystem-bdd/pull/443
head: d9417dc77a9e9c0b081d4e022bb5de9a11129686
range: f7641640fa4cf8a30b7109b4530db58adb938e0e..d9417dc77a9e9c0b081d4e022bb5de9a11129686
result: clean
---

# batch-423 review 1

## Verdict

The batch builds both items. i1532: `work batch start` now names only the graph runner. When LangGraph is missing it names the package, its pinned version and the toolchain's install command. The driver setting, its inspection and the fallback of a refused or broken graph run to the batch workflow are gone, and the retired lines, handlers, docs, skill text and code-map rows went with them. i1633: `v17` now accepts the issue of a request taken in from another context as its origin. Every run passed at `Head:` as at the base. The tests that were removed or rewritten covered only behaviour that i1532 retires (r428-r431, r458, r459, shop r28). Two observations, nothing to fix now.

## Findings

### f1 Minor observation: the v17 origin from a request's issue does not check the request addresses this context, and knows only one spelling of this context's own asker
- item: i1633
- where: plugin/scripts/model_requests.py:40
r218's condition is a request that addresses this bounded context and does not originate from it. The new guard, `data.get("issue") and str(data["asker"]).strip() not in ("internal", self.context)`, never reads `upstream`. It also compares the asker only with `self.context` (`bounded-context/<path>`). Other code accepts three spellings of this context's own asker: its path, its last part and its bounded-context id (`request_moves.own_askers`, used by `request_side.received`). So a request this context sent to an upstream, with an issue and its asker spelled `shopsystem-bdd` or by its bare path, gets `req_issue`. That counts as citing an origin, so `v17` is silenced on a request r218 does not cover. What I checked: requests sent through `gate` today carry a thread or a `raised_for`, so they pass `v17` anyway, and only an older sent request with neither is exposed. Hardening: reuse `request_side.received(root, text)`, or the same test on `upstream` and `own_askers`, so the fact follows the line's two conditions.

### f2 Minor observation: the change is over the review limit
- item: -
- where: -
`## Size` gives 37 files, +423 -595: 1018 changed lines against a limit of 1000. Most of it is i1532: the regenerated `features/batches.feature` and `grammar/corpus/spec/batches.md`, the rewritten building-a-batch step 2, `driver_setting.py` and `shop_handlers_inspect_driver.py` deleted, and the rewritten `test_batch_instruction.py`. i1633 adds under 150 lines.
