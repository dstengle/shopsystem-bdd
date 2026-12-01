---
id: capability/missingmass.io/shopsystem/shopsystem-bdd/product
kind: capability
title: Product
narrator: the person
group: service
module: specification
specifies: service product
language: codified-2
retired: [g18, r18, g14, r14, g43, r43, g40, r40, g20, r20, g47, r47, g49, r49, g90, r90, g72, r72, g73, r73, g16, r16, g17, r17, g37, r37, g21, r21, g77, r77]
unbuilt: [r103, r104, r98, r99, r100, r101, r102]
---

# Product

## Purpose
The product a bounded context belongs to: its id and purpose, its actors and the jobs to be done it holds.

## Behaviour
### [g1] The product is declared with its id and purpose
- [r1] When the person declares a product with an id and a purpose, the product service shall keep the product and complete the request.

### [g2] An actor of the product is declared
- [r2] When the person declares a product actor, the product service shall keep the product actor in the product and complete the request.

### [g3] A job to be done is declared with its actors and statement
- [r3] When the person declares a job with an id and a product actor and a job statement, the product service shall keep the job in the product and complete the request.

### [g4] A job whose statement is not of the job statement form is refused
- [r4] If the person declares a job with a job statement that does not conform to the job statement form, then the product service shall refuse the request and name the job statement.

### [g5] A job whose actor is not the product's is refused
- [r5] If the person declares a job with a product actor that is not in the product, then the product service shall refuse the request and name the product actor.

### [g6] A job that needs a job the product does not hold is refused
- [r6] If the person declares a job with a need that is not in the product, then the product service shall refuse the request and name the need.

### [g7] A job whose needs close a cycle is refused
- [r7] If the person declares a job with a need that depends on the job, then the product service shall refuse the request and name the need.

### [g8] A product declared again keeps the product's details
- [r8] While this product holds a product detail, when the person declares a product with an id and a purpose, the product service shall keep the product detail in the product and complete the request.

### [g9] A product actor declared keeps the product's details
- [r9] While this product holds a product detail, when the person declares a product actor, the product service shall keep the product detail in the product and complete the request.

### [g10] A job declared keeps the product's details
- [r10] While this product holds a product detail, when the person declares a job with an id and a product actor and a job statement, the product service shall keep the product detail in the product and complete the request.

### [g11] A product not of the product form is not declared again
- [r11] While this product does not conform to the product form, if the person declares a product with an id and a purpose, then the product service shall refuse the request and name this product.

### [g12] No product actor is declared in a product not of the product form
- [r12] While this product does not conform to the product form, if the person declares a product actor, then the product service shall refuse the request and name this product.

### [g13] No job is declared in a product not of the product form
- [r13] While this product does not conform to the product form, if the person declares a job with an id and a product actor and a job statement, then the product service shall refuse the request and name this product.

### [g15] A subdomain is declared with its id, type and jobs
- [r15] When the person declares a subdomain with an id and a subdomain type and a job, the product service shall keep the subdomain in the product and complete the request.

### [g19] A third-party provider is declared as a bounded context no shop keeps
- [r19] When the person declares a bounded context with an id and a subdomain and without a shop, the product service shall keep the bounded context in the product and complete the request.

### [g22] A job is assigned to the bounded context that serves it
- [r22] When the person assigns a job to a bounded context, the product service shall keep the job in the bounded context and complete the request.

### [g23] A job assigned to a bounded context is not assigned again
- [r23] While a bounded context holds a job, if the person assigns the job to a bounded context, then the product service shall refuse the request and name the job.

### [g24] A product actor is mapped to the actor a bounded context calls it by
- [r24] When the person maps a product actor with a bounded context and an actor, the product service shall keep the product actor in the bounded context and complete the request.

### [g25] A product actor the product does not hold is not mapped
- [r25] If the person maps a product actor that is not in the product, then the product service shall refuse the request and name the product actor.

### [g26] A job's trace holds the requirements of the groups that serve it
- [r26] While a requirement group serves a job and the requirement group has a requirement, when the person traces the job, the product service shall return the requirement.

### [g27] A job's trace holds the requirements that govern the operations its requirements use
- [r27] While a requirement group serves a job and a requirement of the requirement group uses an operation and a different requirement governs the operation, when the person traces the job, the product service shall return the requirement.

### [g28] A job's trace holds the adapter specs that realise the port lines it reaches
- [r28] While a requirement group serves a job and a requirement of the requirement group uses an operation and a port line governs the operation and an adapter spec realises the requirement id of the port line, when the person traces the job, the product service shall return the adapter spec.

### [g29] A job's trace holds the traces of the jobs it needs
- [r29] While a requirement group serves a need and the requirement group has a requirement, when the person traces a job that needs the need, the product service shall return the requirement.

### [g30] A job that no requirement group serves is not traced
- [r30] If the person traces a job that no requirement group serves, then the product service shall refuse the request and name the job.

### [g31] A job whose trace makes a port request no line awaits is coordinated by a port request
- [r31] While a requirement group serves a job and a requirement of the requirement group uses an operation and a port line governs the operation and the operation has no property that refers to an operation and no requirement handles an operation outcome of the operation, when the person traces the job, the product service shall return the job whose coordination is `port request`.

### [g32] A job whose trace awaits a port's reply in a lifecycle is coordinated by a long-running process
- [r32] While a requirement group serves a job and a requirement of the requirement group uses an operation and a port line governs the operation and a requirement that handles an operation outcome of the operation uses an operation that performs a transition, when the person traces the job, the product service shall return the job whose coordination is `long-running process`.

### [g33] A job whose trace makes compensated requests of two ports is coordinated by a saga
- [r33] While a requirement group serves a job and a requirement of the requirement group uses two operations in a driven port that have a property that refers to an operation, when the person traces the job, the product service shall return the job whose coordination is `saga`.

### [g34] A bounded context a shop keeps is declared in the product the shop has
- [r34] While a shop has a product, when the person declares a bounded context with an id and a subdomain and the shop, the product service shall keep the bounded context in the product and complete the request.

### [g35] A trace follows each provider operation an adapter spec uses
- [r35] While a requirement group serves a job and a requirement of the requirement group uses an operation and a port line governs the operation and an adapter spec realises the requirement id of the port line and the operation uses another operation and the adapter spec holds a contract that holds a requirement that governs the operation, when the person traces the job, the product service shall return the requirement.

### [g36] A trace keeps a provider's requirement whose id is a local requirement's
- [r36] While a requirement group serves a job and a requirement of the requirement group uses an operation and a port line governs the operation and an adapter spec realises the requirement id of the port line and the operation uses another operation and the adapter spec holds a contract that holds a different requirement that governs the operation and the requirement has the requirement id, when the person traces the job, the product service shall return the requirement.

### [g38] A job is not assigned to a bounded context whose id is out of the context id form
- [r38] If the person assigns a job to a bounded context whose id does not conform to the context id form, then the product service shall refuse the request and name the id.

### [g39] A job assigned to a bounded context the product does not hold is refused
- [r39] If the person assigns a job to a bounded context that is not in the product, then the product service shall refuse the request and name the bounded context.

### [g42] A job whose statement mentions an actor the product does not hold is refused
- [r42] If the person declares a job with a job statement that mentions a product actor that is not in the product, then the product service shall refuse the request and name the product actor.

### [g44] A job whose statement's situation is one word is declared
- [r44] When the person declares a job with a product actor and a job statement that conforms to the job statement form, the product service shall keep the job in the product and complete the request.

```given
the job statement `j2` holds "When x, the developer wants y, so they can z."
```

### [g41] A product actor is not mapped in a bounded context whose id is out of the context id form
- [r41] If the person maps a product actor with a bounded context whose id does not conform to the context id form and an actor, then the product service shall refuse the request and name the id.

### [g50] A job is unassigned from a bounded context
- [r50] When the person unassigns a job from a bounded context, the product service shall not keep the job in the bounded context and complete the request.

### [g51] A job a bounded context does not hold is not unassigned from it
- [r51] If the person unassigns a job from a bounded context that does not hold the job, then the product service shall refuse the request and name the job.

### [g52] A job is dropped from the product
- [r52] When the person drops a job, the product service shall not keep the job in the product and complete the request.

### [g53] A job another job needs is not dropped
- [r53] If the person drops a need that a job needs, then the product service shall refuse the request and name the job.

### [g54] A job a bounded context holds is not dropped
- [r54] While a bounded context holds a job, if the person drops the job, then the product service shall refuse the request and name the bounded context.

### [g55] A job a subdomain serves is not dropped
- [r55] While a subdomain serves a job, if the person drops the job, then the product service shall refuse the request and name the subdomain.

### [g56] A product actor is dropped from the product
- [r56] When the person drops a product actor, the product service shall not keep the product actor in the product and complete the request.

### [g57] A product actor a job has is not dropped
- [r57] While a job has a product actor, if the person drops the product actor, then the product service shall refuse the request and name the job.

### [g45] A product actor a bounded context maps is not dropped
- [r45] While a bounded context holds a product actor, if the person drops the product actor, then the product service shall refuse the request and name the bounded context.

### [g46] A subdomain is dropped from the product
- [r46] When the person drops a subdomain, the product service shall not keep the subdomain in the product and complete the request.

### [g48] A bounded context is dropped from the product
- [r48] When the person drops a bounded context, the product service shall not keep the bounded context in the product and complete the request.

### [g58] A job's trace for an item holds the requirements of the item's groups that serve it
- [r58] While an item holds a requirement group and the requirement group serves a job and the requirement group has a requirement, when the person traces the job with the item, the product service shall return the requirement.

### [g59] A job the product does not hold is not assigned
- [r59] If the person assigns a job that is not in the product to a bounded context, then the product service shall refuse the request and name the job.

### [g62] A job declared without a product actor is refused
- [r62] If the person declares a job with a job statement and without a product actor, then the product service shall refuse the request.

### [g60] A job whose statement mentions another actor of the product than the job's is refused
- [r60] If the person declares a job with a product actor that is in the product and a job statement that mentions a different product actor that is in the product, then the product service shall refuse the request and name the job statement.

### [g61] A product actor of the product is not mapped to an actor the domain model does not hold
- [r61] If the person maps a product actor that is in the product with this bounded context and an actor that the domain model does not hold, then the product service shall refuse the request and name the actor.

### [g64] A job the product does not hold is not dropped
- [r64] If the person drops a job that is not in the product, then the product service shall refuse the request and name the job.

### [g65] A product actor the product does not hold is not dropped
- [r65] If the person drops a product actor that is not in the product, then the product service shall refuse the request and name the product actor.

### [g66] A subdomain the product does not hold is not dropped
- [r66] If the person drops a subdomain that is not in the product, then the product service shall refuse the request and name the subdomain.

### [g67] A bounded context the product does not hold is not dropped
- [r67] If the person drops a bounded context that is not in the product, then the product service shall refuse the request and name the bounded context.

### [g63] A bounded context whose id is out of the context id form is not dropped
- [r63] If the person drops a bounded context whose id does not conform to the context id form, then the product service shall refuse the request and name the id.

### [g68] A job only an item's groups serve is traced with the item
- [r68] While an item holds a requirement group that serves a job and no capability has a requirement group that serves the job, if the person traces the job without an item, then the product service shall refuse the request and name the item.

### [g69] A product actor is not mapped in a bounded context the product does not hold
- [r69] If the person maps a product actor that is in the product with a bounded context that is not in the product and an actor, then the product service shall refuse the request and name the bounded context.

### [g74] A product actor is not declared before the product has an id
- [r74] While this product has no id, if the person declares a product actor, then the product service shall refuse the request and name this product.

### [g70] A product declared again with another id is refused
- [r70] While this product has an id, if the person declares a product with an id that this product does not have, then the product service shall refuse the request and name the id.

### [g71] A product whose id is out of the product id form is refused
- [r71] If the person declares a product with an id that does not conform to the product id form, then the product service shall refuse the request and name the id.

### [g78] A bounded context whose id lies outside the product is refused naming the id
- [r78] While this product has an id, if the person declares a bounded context with another id that the id does not cover, then the product service shall refuse the request and name the id.

### [g75] A subdomain declared keeps a product detail of inf and nan
- [r75] While this product holds a product detail, when the person declares a subdomain with an id and a subdomain type, the product service shall keep the product detail in the product and complete the request.

```given
the product detail `p1` holds "v = [inf, -inf, nan]"
```

### [g76] A bounded context declared keeps a product detail of a character outside the BMP
- [r76] While this product holds a product detail, when the person declares a bounded context with an id and a subdomain, the product service shall keep the product detail in the product and complete the request.

```given
the product detail `p1` holds "v = '😀'"
```

### [g83] A job is reassigned to another bounded context, which holds it from then on
- [r83] While a bounded context holds a job, when the person reassigns the job to a different bounded context, the product service shall keep the job in the bounded context and complete the request.

### [g84] A job reassigned is no longer held by the bounded context it leaves, an earlier assignment of it
- [r84] While a job has a holder, when the person reassigns the job to a bounded context that does not hold the job, the product service shall not keep the job in the holder and keep an earlier assignment of the job that holds the holder.

### [g85] A job reassigned keeps its earlier assignments
- [r85] While a job has an earlier assignment and a bounded context holds the job, when the person reassigns the job to a different bounded context, the product service shall keep the earlier assignment and complete the request.

### [g86] A job that no bounded context holds is not reassigned
- [r86] If the person reassigns a job that no bounded context holds to a bounded context, then the product service shall refuse the request and name the job.

### [g79] A job is not reassigned to the bounded context that holds it
- [r79] If the person reassigns a job to a bounded context that holds the job, then the product service shall refuse the request and name the bounded context.

### [g80] A job is not reassigned to a bounded context the product does not hold
- [r80] If the person reassigns a job to a bounded context that is not in the product, then the product service shall refuse the request and name the bounded context.

### [g81] A job is not reassigned to a bounded context whose id is out of the context id form
- [r81] If the person reassigns a job to a bounded context whose id does not conform to the context id form, then the product service shall refuse the request and name the id.

### [g82] A job the product does not hold is not reassigned
- [r82] If the person reassigns a job that is not in the product to a bounded context, then the product service shall refuse the request and name the job.

### [g87] A bounded context is not declared before the product has an id
- [r87] While this product has no id, if the person declares a bounded context, then the product service shall refuse the request and name this product.

### [g88] A subdomain is not declared before the product has an id
- [r88] While this product has no id, if the person declares a subdomain, then the product service shall refuse the request and name this product.

### [g89] A job whose id is out of the job id form is refused
- [r89] If the person declares a job with an id that does not conform to the job id form, then the product service shall refuse the request and name the id.

### [g91] A job outside the product that no requirement group serves is not traced
- [r91] While a job is not in the product and no requirement group serves the job, if the person traces the job, then the product service shall refuse the request and name the job and the `job outside the product` reason.

### [g92] A job not dropped names everything that refers to it
- [r92] While a job needs a need and a bounded context holds the need and a subdomain serves the need, if the person drops the need, then the product service shall refuse the request, name every job that needs the need, name the bounded context and name every subdomain that serves the need.

### [g93] A product actor not dropped names everything that refers to it
- [r93] While a job has a product actor and a bounded context holds the product actor, if the person drops the product actor, then the product service shall refuse the request and name every job that has the product actor and every bounded context that holds the product actor.

### [g94] A subdomain not dropped names every bounded context that addresses it
- [r94] While a bounded context addresses a subdomain, if the person drops the subdomain, then the product service shall refuse the request and name every bounded context that addresses the subdomain.

### [g95] A bounded context not dropped names every job it holds
- [r95] While a bounded context holds a job, if the person drops the bounded context, then the product service shall refuse the request and name every job that the bounded context holds.

### [g96] A job of no product that a bounded context holds is unassigned from it
- [r96] While a bounded context holds a job that is not in the product, when the person unassigns the job from the bounded context, the product service shall not keep the job in the bounded context and complete the request.

### [g97] A job outside the product that the bounded context does not hold is not unassigned
- [r97] If the person unassigns a job that is not in the product from a bounded context that does not hold the job, then the product service shall refuse the request and name the job and the `job outside the product` reason.

### [g103] While the product has an id, a product actor out of the product actor form is refused
- [r103] While this product has an id, if the person declares a product actor that does not conform to the product actor form, then the product service shall refuse the request and name the product actor.

### [g104] While the product has an id, a subdomain whose id is out of the subdomain id form is refused
- [r104] While this product has an id, if the person declares a subdomain with another id that does not conform to the subdomain id form, then the product service shall refuse the request and name the id.

### [g98] While the product has an id, a subdomain of a type outside the subdomain type form is refused
- [r98] While this product has an id, if the person declares a subdomain with a subdomain type that does not conform to the subdomain type form, then the product service shall refuse the request and name the subdomain type.

### [g99] While the product has an id, a subdomain serving a job the product does not hold is refused
- [r99] While this product has an id, if the person declares a subdomain with a job that is not in the product, then the product service shall refuse the request and name the job.

### [g100] While the product has an id, a bounded context whose id is out of the context id form is not declared
- [r100] While this product has an id, if the person declares a bounded context with another id that does not conform to the context id form, then the product service shall refuse the request and name the id.

### [g101] While the product has an id, a bounded context addressing a subdomain the product does not hold is refused
- [r101] While this product has an id, if the person declares a bounded context with a subdomain that is not in the product, then the product service shall refuse the request and name the subdomain.

### [g102] While the product has an id, a bounded context that addresses no subdomain is not declared
- [r102] While this product has an id, if the person declares a bounded context with another id and without a subdomain, then the product service shall refuse the request and name the bounded context.

