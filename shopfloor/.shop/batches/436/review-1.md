---
id: review/missingmass.io/shopsystem/shopsystem-bdd/batch-436/review-1
kind: review
batch: batch-436
pull_request: https://github.com/dstengle/shopsystem-bdd/pull/454
head: 203f93236c9d3ba6e3cc9cd4fb69b38db69e7cb7
range: 204602724446312220916a3c8a423e0214f65451..203f93236c9d3ba6e3cc9cd4fb69b38db69e7cb7
result: fix-now
---

# batch-436 review 1

## Verdict

The batch builds shop r29, r31 and r32. It builds r30 only when the project folder has no index file yet: a context purpose given for a context kept already is dropped without a word. The batch also adds a refusal that no line asks for. Two findings to fix, one observation.

## Findings

### f1 Important fix now: --purpose is silently dropped when the project folder already holds an index file
- item: i1652
- where: shopfloor/plugin/scripts/shop_project.py:88
shop#r30 has no While. When the person entrusts a bounded context with an id, a project folder and a context purpose, the shop service shall keep an index file in the project folder that has the context purpose. `founded` takes the purpose only through `scaffolded`, and a scaffold file is written only when its path does not exist. When the index file exists, the code writes `completed(text, name)`, which adds only `title:` and `imports:` and never the purpose. The request still completes.

This is the state i1652 was raised for: a context founded the short way (the messaging context) and completed with `shop work context keep <id> --project messaging --purpose "..."`. The result is "done" and an index with no `## Purpose` text, which is a wrong answer against r30.

The r30 scenario does not catch it because its handler (`runs` in shop_handlers_shopfile_scaffold.py) only exercises a project folder that has no index yet.

Fix: when a purpose is given and the existing index has no purpose text, write it under `## Purpose`, adding the heading if it is missing. Add a case to the r32 handlers that keeps an index without a purpose again, with `--purpose`, and asserts the purpose is there.

### f2 Important fix now: a refusal no line asks for, an id kept already under another project folder
- item: i1652
- where: shopfloor/plugin/scripts/shop_project.py:78
`founded` refuses with reason `id kept already` when the id is kept and the shop file lists its name under a folder other than the one given:

```
if ident in ids and data.get("contexts", {}).get(name, rel) != rel:
    raise Refused(... "is kept already in this shop in the project folder %s" ...)
```

No line of the batch asks for this, and no line of the capability does either. shop#r31 refuses a kept id only when no project folder is given. shop#r32 covers the kept id with the project folder its shop file holds. shop#r29, which has no While, says that with a project folder the service keeps the context and completes. So this refusal contradicts r29 in the very state it handles, and it is an observable refusal with no line behind it.

The guard may well be the right behaviour. If so, it needs its own requirement line, something like "While a bounded context that has an id is in the shop and a shop file holds a project folder, if the person entrusts a bounded context with the id and another project folder, then the shop service shall refuse the request and name the id", plus its scenario. Otherwise remove the refusal.

### f3 Minor observation: the code map still gives shop_handlers_shopfile.py the retired r21
- item: -
- where: shopfloor/docs/reference/code-map.md:484
This batch retired shop r21 and r3 and removed their scenarios. The row for `tests/scenarios/shop_handlers_shopfile.py` still says "shop file scenarios (r18-r21)" and "r21's `shop work context keep <id> --project <folder>`". Its scenario is now r29's, g32. The row should name r29 (and the r30/r32 scenarios it serves through `ours`) in place of r21.

No test run appears in `## Runs`. I checked the new scenarios' handlers only by reading them, not by their outcome.
