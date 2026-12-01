---
id: review/missingmass.io/shopsystem/shopsystem-bdd/batch-200/review-1
kind: review
batch: batch-200
pull_request: https://github.com/dstengle/shopsystem-bdd/pull/221
head: 387b7518bd57b9c294343c8717990a736d975a48
range: 81e691341e8419542b216ceec9ed9754dd2dbaef..387b7518bd57b9c294343c8717990a736d975a48
result: clean
---

# batch-200 review 1

## Verdict

The batch builds all five lines, its recorded runs passed at Head and at the base, and nothing needs fixing before the merge. There are six observations. The main one is that b682 does not write the successor that decision 0143 asks of the item that checks it. The brief's runs hold no pytest run of the scenarios, so I checked the tests by reading them only.

## Findings

### f1 Important observation: b682 does not write decision 0143's successor
- item: b682
- where: spec/decisions/0143-a-third-party-provider-is-a-bounded-context-of-the-domain-map-that-no-shop-hosts.md:19
Judgement decision 0143 says "Until the item that checks it is delivered this decision is a judgement; that item writes its successor at its own tier, naming its enforcer." b682's notes say the batch writes it with `work decision` (tier requirement, `enforced_by` checking#r181).

I searched the Tree's `spec/decisions/`. 0143 is still `accepted` at tier `judgement`, the last decision is 0158, and nothing supersedes 0143. No commit of the range writes one, and the base checkout has no superseding decision either.

Once this merges, the decision is checked by `w_core_provider` but still reads as a judgement with no enforcer. No requirement line asks for the successor, so this does not hold the merge. Fix: run `shop work decision ... --supersedes` 0143 with tier requirement, enforced by checking#r181 (and product#r19 for the context with no shop), on b682's branch or straight after the merge.

### f2 Minor observation: a context declared while the product has no id is still refused, and no line asks for it
- item: b681
- where: scripts/product_map.py:59
`covers` returns False for a product with no id, so `declare_context` refuses with "lies outside the product's id (none declared)". product#r78 asks for the refusal only "While this product has an id", while r19 and r34 say the context is kept, with no such condition.

Reproduction, from reading the code: in a shop with no product id, `declare_subdomain` does not check for one, so `shop spec subdomain s --type core` is kept. `shop spec context bounded-context/example.org/x --addresses s` is then refused.

The code is unchanged, and the retired r20 also read the product's id as existing, so this is not a regression. Fix: an item with a line that refuses while the product has no id, as the product actor's refusal does.

### f3 Minor observation: the refusal of an id out of form names `parameter:id`, where shop.keep's other refusals name the id itself
- item: b650
- where: scripts/shop_contexts.py:55
`keep` calls `conformed(ident, "parameter:id")`, so the refusal's reference is `parameter:id`. The refusals for an id outside the product and for an id kept already use `id:<ident>` (line 56).

The message does hold the id, so shop#r7 is met. A `--json` reader of the names, however, gets the value for r3 and r6 and only the parameter's name for r7. Fix: compute `names` first and pass `"id:%s" % ident`. The message would then repeat the id, because `conformed` formats it after `{names}`, so its wording needs a small change too.

### f4 Minor observation: `pcontext/1` is not `#defined` in model.lp
- item: b681
- where: scripts/model.lp:64
The change adds `#defined psub_type/2` and `#defined hosted/1` for the new rules' facts. It does not add `pcontext/1`, which `w_unaddressing_ctx` reads and which is absent in a shop whose product holds no bounded context.

I checked the risk of solver noise: model_check builds its Control with `--warn=none`, so nothing is printed and the result is right. Fix: add `#defined pcontext/1.` beside the others.

### f5 Minor observation: the changelog does not mention b650 or b682
- item: b650
- where: CHANGELOG.md:35
The Unreleased section has an entry for b681 only. `shop work context keep` now refuses ids it used to keep while no product is declared (b650), and `shop spec check` has the new warning `w_core_provider` (b682). Both are visible to a consumer. Fix: one entry for each, or extend the entry for b681.

### f6 Minor observation: the declared-again and dropped-subdomain tests check less than they could
- item: b681
- where: tests/scripts/test_product_map.py:30
`test_a_context_declared_again_with_no_subdomain_is_refused` asserts only that some `Refused` is raised, so a refusal for another reason would pass it. The scenario for g78 cannot tell the declared id from the product's id as the reference either, since the message says both. The parametrized test in this file does check the references, so r78 is covered. Fix: assert the reason `bounded context with no subdomain` in the second test.
