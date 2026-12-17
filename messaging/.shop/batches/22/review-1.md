---
id: review/missingmass.io/shopsystem/messaging/batch-22/review-1
kind: review
batch: batch-22
pull_request: https://github.com/dstengle/shopsystem-bdd/pull/513
head: 252914086eedb4f3bfc37161abc05b9db7f9fa8d
range: bfd3c175175980f51e175593b1bb4dadfecd91e6..252914086eedb4f3bfc37161abc05b9db7f9fa8d
result: clean
---

# batch-22 review 1

## Verdict

The batch builds both of i20's lines. When no repository is registered and a shop file lists this bounded context, `mailboxes.repository` gives the shop the context folder of the shop file's record context, so `runs._repository` keeps the run there (r23). A registered repository is still read first and wins (r24). The scenarios for g23 and g24 were generated, and `features generate --check` passed. They check both lines, and the g24 scenario also checks that the run is not in the record context's folder. No test was removed or weakened, and every file stays under 300 lines. Nothing needs fixing now; there are two observations.

## Findings

### f1 Minor observation: a non-string `record` in shop.toml crashes the start of a run instead of falling back
- item: i20
- where: messaging/scripts/shop_file.py:43
`record_folder` passes `shop.get("record")` straight to a dict's `get`. A shop.toml whose `record` is a TOML array or table (for example `record = ["shopfloor"]`) raises `TypeError: unhashable type`. That error is raised inside `mailboxes.repository`, so `runs.start` and `answering.answer` crash; `answering` catches only `AgentError` and `Refused`. Each caller of `mailboxes.repository` crashes the same way (`threads`, `notice_store`, `transaction_store`, `mail_client`).

Reproduction: put that shop.toml above a context folder it lists, then start a run on a conversation with the shop.

Hardening: treat a `record` that is not a string as no record context and return None.

A related edge is a `record` naming a context whose folder does not exist. `runs._keep` then makes that folder with `mkdir(parents=True)`, so a run is kept in a folder nothing else holds. No line names either case.

### f2 Minor observation: conversations with the shop are now answered through the shop agent whenever a shop file lists messaging
- item: i20
- where: messaging/scripts/mailboxes.py:77
The risk: `mailboxes.repository(root, "shop")` is now truthy whenever a shop file lists this context, and `answering.answer` (answering.py:22) uses that to decide whether to answer a conversation with the shop through a run and the shop agent or through the plain agent. In this repository's shop.toml, `record = "shopfloor"` lists `messaging`, so every conversation with the shop now goes through a run in `shopfloor/`. Before, that happened only once a repository was registered. This matches the item's title ("knows the shop's repository with no setup") and the routing r22 builds on, so it is not code no line asks for. Still, it changes how answering behaves in this repository, and no scenario of this batch covers it. It is recorded so the change is seen at merge.
