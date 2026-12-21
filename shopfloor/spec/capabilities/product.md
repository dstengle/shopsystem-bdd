---
id: capability/missingmass.io/shopsystem/shopsystem-bdd/product
kind: capability
title: Product
narrator: the person
group: service
module: specification
specifies: service product
language: codified-2
retired: [g18, r18, g14, r14, g43, r43, g40, r40, g20, r20, g47, r47, g49, r49, g90, r90, g72, r72, g73, r73, g16, r16, g17, r17, g37, r37, g21, r21, g77, r77, g53, r53, g57, r57, g4, r4, g5, r5, g6, r6, g62, r62, g64, r64, g65, r65, g103, r103, g45, r45, g54, r54, g55, r55, g66, r66, g67, r67, g98, r98, g99, r99, g101, r101, g105, r105, g106, r106, g107, r107, g108, r108, g109, r109, g110, r110, g111, r111, g112, r112, g113, r113, g114, r114, g122, r122, g118, r118, g129, r129, g135, r135, g143, r143, g125, r125, g151, r151, g153, r153, g26, r26]
unbuilt: []
---

# Product

## Purpose
The product a bounded context belongs to: its id and purpose, its actors and the jobs to be done it holds.

## Behaviour
### [r1] The product is declared with its id and purpose
When the person declares a product with an id and a purpose, the product service shall keep the product and complete the request.

### [r2] An actor of the product is declared
When the person declares a product actor, the product service shall keep the product actor in the product and complete the request.

### [r3] A job to be done is declared with its actors and statement
When the person declares a job with an id and a product actor and a job statement, the product service shall keep the job in the product and complete the request.

### [r7] A job whose needs close a cycle is refused
If the person declares a job with a need that depends on the job, then the product service shall refuse the request and name the need.

### [r8] A product declared again keeps the product's details
While this product holds a product detail, when the person declares a product with an id and a purpose, the product service shall keep the product detail in the product and complete the request.

### [r9] A product actor declared keeps the product's details
While this product holds a product detail, when the person declares a product actor, the product service shall keep the product detail in the product and complete the request.

### [r10] A job declared keeps the product's details
While this product holds a product detail, when the person declares a job with an id and a product actor and a job statement, the product service shall keep the product detail in the product and complete the request.

### [r11] A product not of the product form is not declared again
While this product does not conform to the product form, if the person declares a product with an id and a purpose, then the product service shall refuse the request and name this product.

### [r12] No product actor is declared in a product not of the product form
While this product does not conform to the product form, if the person declares a product actor, then the product service shall refuse the request and name this product.

### [r13] No job is declared in a product not of the product form
While this product does not conform to the product form, if the person declares a job with an id and a product actor and a job statement, then the product service shall refuse the request and name this product.

### [r15] A subdomain is declared with its id, type and jobs
When the person declares a subdomain with an id and a subdomain type and a job, the product service shall keep the subdomain in the product and complete the request.

### [r19] A third-party provider is declared as a bounded context no shop keeps
When the person declares a bounded context with an id and a subdomain and without a shop, the product service shall keep the bounded context in the product and complete the request.

### [r22] A job is assigned to the bounded context that serves it
When the person assigns a job to a bounded context, the product service shall keep the job in the bounded context and complete the request.

### [r23] A job assigned to a bounded context is not assigned again
While a bounded context holds a job, if the person assigns the job to a bounded context, then the product service shall refuse the request and name the job.

### [r24] A product actor is mapped to the actor a bounded context calls it by
When the person maps a product actor with a bounded context and an actor, the product service shall keep the product actor in the bounded context and complete the request.

### [r25] A product actor the product does not hold is not mapped
If the person maps a product actor that is not in the product, then the product service shall refuse the request and name the product actor.

### [r27] A job's trace holds the requirements that govern the operations its requirements use
While a requirement group serves a job and a requirement of the requirement group uses an operation and a different requirement governs the operation, when the person traces the job, the product service shall return the requirement.

### [r28] A job's trace holds the adapter specs that realise the port lines it reaches
While a requirement group serves a job and a requirement of the requirement group uses an operation and a port line governs the operation and an adapter spec realises the requirement id of the port line, when the person traces the job, the product service shall return the adapter spec.

### [r29] A job's trace holds the traces of the jobs it needs
While a requirement group serves a need and the requirement group has a requirement, when the person traces a job that needs the need, the product service shall return the requirement.

### [r30] A job that no requirement group serves is not traced
If the person traces a job that no requirement group serves, then the product service shall refuse the request and name the job.

### [r31] A job whose trace makes a port request no line awaits is coordinated by a port request
While a requirement group serves a job and a requirement of the requirement group uses an operation and a port line governs the operation and the operation has no property that refers to an operation and no requirement handles an operation outcome of the operation, when the person traces the job, the product service shall return the job whose coordination is `port request`.

### [r32] A job whose trace awaits a port's reply in a lifecycle is coordinated by a long-running process
While a requirement group serves a job and a requirement of the requirement group uses an operation and a port line governs the operation and a requirement that handles an operation outcome of the operation uses an operation that performs a transition, when the person traces the job, the product service shall return the job whose coordination is `long-running process`.

### [r33] A job whose trace makes compensated requests of two ports is coordinated by a saga
While a requirement group serves a job and a requirement of the requirement group uses two operations in a driven port that have a property that refers to an operation, when the person traces the job, the product service shall return the job whose coordination is `saga`.

### [r34] A bounded context a shop keeps is declared in the product the shop has
While a shop has a product, when the person declares a bounded context with an id and a subdomain and the shop, the product service shall keep the bounded context in the product and complete the request.

### [r35] A trace follows each provider operation an adapter spec uses
While a requirement group serves a job and a requirement of the requirement group uses an operation and a port line governs the operation and an adapter spec realises the requirement id of the port line and the operation uses another operation and the adapter spec holds a contract that holds a requirement that governs the operation, when the person traces the job, the product service shall return the requirement.

### [r36] A trace keeps a provider's requirement whose id is a local requirement's
While a requirement group serves a job and a requirement of the requirement group uses an operation and a port line governs the operation and an adapter spec realises the requirement id of the port line and the operation uses another operation and the adapter spec holds a contract that holds a different requirement that governs the operation and the requirement has the requirement id, when the person traces the job, the product service shall return the requirement.

### [r38] A job is not assigned to a bounded context whose id is out of the context id form
If the person assigns a job to a bounded context whose id does not conform to the context id form, then the product service shall refuse the request and name the id.

### [r39] A job assigned to a bounded context the product does not hold is refused
If the person assigns a job to a bounded context that is not in the product, then the product service shall refuse the request and name the bounded context.

### [r42] A job whose statement mentions an actor the product does not hold is refused
If the person declares a job with a job statement that mentions a product actor that is not in the product, then the product service shall refuse the request and name the product actor.

### [r44] A job whose statement's situation is one word is declared
When the person declares a job with a product actor and a job statement that conforms to the job statement form, the product service shall keep the job in the product and complete the request.

```given
the job statement `j2` holds "When x, the developer wants y, so they can z."
```

### [r41] A product actor is not mapped in a bounded context whose id is out of the context id form
If the person maps a product actor with a bounded context whose id does not conform to the context id form and an actor, then the product service shall refuse the request and name the id.

### [r50] A job is unassigned from a bounded context
When the person unassigns a job from a bounded context, the product service shall not keep the job in the bounded context and complete the request.

### [r51] A job a bounded context does not hold is not unassigned from it
If the person unassigns a job from a bounded context that does not hold the job, then the product service shall refuse the request and name the job.

### [r52] A job is dropped from the product
When the person drops a job, the product service shall not keep the job in the product and complete the request.

### [r56] A product actor is dropped from the product
When the person drops a product actor, the product service shall not keep the product actor in the product and complete the request.

### [r46] A subdomain is dropped from the product
When the person drops a subdomain, the product service shall not keep the subdomain in the product and complete the request.

### [r48] A bounded context is dropped from the product
When the person drops a bounded context, the product service shall not keep the bounded context in the product and complete the request.

### [r58] A job's trace for an item holds the requirements of the item's groups that serve it
While an item holds a requirement group and the requirement group serves a job and the requirement group has a requirement, when the person traces the job with the item, the product service shall return the requirement.

### [r59] A job the product does not hold is not assigned
If the person assigns a job that is not in the product to a bounded context, then the product service shall refuse the request and name the job.

### [r60] A job whose statement mentions another actor of the product than the job's is refused
If the person declares a job with a product actor that is in the product and a job statement that mentions a different product actor that is in the product, then the product service shall refuse the request and name the job statement.

### [r61] A product actor of the product is not mapped to an actor the domain model does not hold
If the person maps a product actor that is in the product with this bounded context and an actor that the domain model does not hold, then the product service shall refuse the request and name the actor.

### [r63] A bounded context whose id is out of the context id form is not dropped
If the person drops a bounded context whose id does not conform to the context id form, then the product service shall refuse the request and name the id.

### [r68] A job only an item's groups serve is traced with the item
While an item holds a requirement group that serves a job and no capability has a requirement group that serves the job, if the person traces the job without an item, then the product service shall refuse the request and name the item.

### [r69] A product actor is not mapped in a bounded context the product does not hold
If the person maps a product actor that is in the product with a bounded context that is not in the product and an actor, then the product service shall refuse the request and name the bounded context.

### [r74] A product actor is not declared before the product has an id
While this product has no id, if the person declares a product actor, then the product service shall refuse the request and name this product.

### [r70] A product declared again with another id is refused
While this product has an id, if the person declares a product with an id that this product does not have, then the product service shall refuse the request and name the id.

### [r71] A product whose id is out of the product id form is refused
If the person declares a product with an id that does not conform to the product id form, then the product service shall refuse the request and name the id.

### [r78] A bounded context whose id lies outside the product is refused naming the id
While this product has an id, if the person declares a bounded context with another id that the id does not cover, then the product service shall refuse the request and name the id.

### [r75] A subdomain declared keeps a product detail of inf and nan
While this product holds a product detail, when the person declares a subdomain with an id and a subdomain type, the product service shall keep the product detail in the product and complete the request.

```given
the product detail `p1` holds "v = [inf, -inf, nan]"
```

### [r76] A bounded context declared keeps a product detail of a character outside the BMP
While this product holds a product detail, when the person declares a bounded context with an id and a subdomain, the product service shall keep the product detail in the product and complete the request.

```given
the product detail `p1` holds "v = '😀'"
```

### [r83] A job is reassigned to another bounded context, which holds it from then on
While a bounded context holds a job, when the person reassigns the job to a different bounded context, the product service shall keep the job in the bounded context and complete the request.

### [r84] A job reassigned is no longer held by the bounded context it leaves, an earlier assignment of it
While a job has a holder, when the person reassigns the job to a bounded context that does not hold the job, the product service shall not keep the job in the holder and keep an earlier assignment of the job that holds the holder.

### [r85] A job reassigned keeps its earlier assignments
While a job has an earlier assignment and a bounded context holds the job, when the person reassigns the job to a different bounded context, the product service shall keep the earlier assignment and complete the request.

### [r86] A job that no bounded context holds is not reassigned
If the person reassigns a job that no bounded context holds to a bounded context, then the product service shall refuse the request and name the job.

### [r79] A job is not reassigned to the bounded context that holds it
If the person reassigns a job to a bounded context that holds the job, then the product service shall refuse the request and name the bounded context.

### [r80] A job is not reassigned to a bounded context the product does not hold
If the person reassigns a job to a bounded context that is not in the product, then the product service shall refuse the request and name the bounded context.

### [r81] A job is not reassigned to a bounded context whose id is out of the context id form
If the person reassigns a job to a bounded context whose id does not conform to the context id form, then the product service shall refuse the request and name the id.

### [r82] A job the product does not hold is not reassigned
If the person reassigns a job that is not in the product to a bounded context, then the product service shall refuse the request and name the job.

### [r87] A bounded context is not declared before the product has an id
While this product has no id, if the person declares a bounded context, then the product service shall refuse the request and name this product.

### [r88] A subdomain is not declared before the product has an id
While this product has no id, if the person declares a subdomain, then the product service shall refuse the request and name this product.

### [r89] A job whose id is out of the job id form is refused
If the person declares a job with an id that does not conform to the job id form, then the product service shall refuse the request and name the id.

### [r91] A job outside the product that no requirement group serves is not traced
While a job is not in the product and no requirement group serves the job, if the person traces the job, then the product service shall refuse the request and name the job and the `job outside the product` reason.

### [r92] A job not dropped names everything that refers to it
While a job needs a need and a bounded context holds the need and a subdomain serves the need, if the person drops the need, then the product service shall refuse the request, name every job that needs the need, name the bounded context and name every subdomain that serves the need.

### [r93] A product actor not dropped names everything that refers to it
While a job has a product actor and a bounded context holds the product actor, if the person drops the product actor, then the product service shall refuse the request and name every job that has the product actor and every bounded context that holds the product actor.

### [r94] A subdomain not dropped names every bounded context that addresses it
While a bounded context addresses a subdomain, if the person drops the subdomain, then the product service shall refuse the request and name every bounded context that addresses the subdomain.

### [r95] A bounded context not dropped names every job it holds
While a bounded context holds a job, if the person drops the bounded context, then the product service shall refuse the request and name every job that the bounded context holds.

### [r96] A job of no product that a bounded context holds is unassigned from it
While a bounded context holds a job that is not in the product, when the person unassigns the job from the bounded context, the product service shall not keep the job in the bounded context and complete the request.

### [r97] A job outside the product that the bounded context does not hold is not unassigned
If the person unassigns a job that is not in the product from a bounded context that does not hold the job, then the product service shall refuse the request and name the job and the `job outside the product` reason.

### [r104] While the product has an id, a subdomain whose id is out of the subdomain id form is refused
While this product has an id, if the person declares a subdomain with another id that does not conform to the subdomain id form, then the product service shall refuse the request and name the id.

### [r100] While the product has an id, a bounded context whose id is out of the context id form is not declared
While this product has an id, if the person declares a bounded context with another id that does not conform to the context id form, then the product service shall refuse the request and name the id.

### [r102] While the product has an id, a bounded context that addresses no subdomain is not declared
While this product has an id, if the person declares a bounded context with another id and without a subdomain, then the product service shall refuse the request and name the bounded context.

### [r115] A product declared from a project folder of a shop is kept in the product file at the shop's top level
While a session works in a project folder and a shop folder holds a shop file that holds the project folder, when the person declares a product with an id and a purpose, the product service shall keep the product in a product file in the shop folder and complete the request.

### [r116] A job assigned from a project folder of a shop is read from the product file at the shop's top level
While a session works in a project folder and a shop folder holds a shop file that holds the project folder and the shop folder holds a product file that holds a product and the product holds a job, when the person assigns the job to a bounded context, the product service shall keep the job in the bounded context and complete the request.

### [r123] A slice declared under a job the product does not hold is refused
If the person declares a slice with a job that is not in the product, then the product service shall refuse the request and name the job.

### [r119] A slice the product does not hold is refused when marked
If the person marks a slice that is not in the product, then the product service shall refuse the request and name the slice.

### [r120] A marked slice the person unmarks is unmarked
While a slice is `marked`, when the person unmarks the slice, the product service shall set the mark of the slice to `unmarked` and complete the request.

### [r121] A slice the product does not hold is refused when unmarked
If the person unmarks a slice that is not in the product, then the product service shall refuse the request and name the slice.

### [r126] A transaction opened has its state read
When the transactions service completes the request to open a transaction, the product service shall read the state of the transaction.
graph: product.run

### [r127] An open transaction has its state read again
While a transaction is `open`, when the transactions service completes the request to read the state of the transaction, the product service shall read the state of the transaction.
graph: product.run

### [r128] An accepted transaction has its state read again
While a transaction is `accepted`, when the transactions service completes the request to read the state of the transaction, the product service shall read the state of the transaction.
graph: product.run

### [r130] A slice closed ends its run
When the product service completes the request to close a slice, the product service shall complete the request to run the slice.
graph: product.run

### [r131] A slice closed with a transaction is closed and keeps the transaction's resolution
When the product service closes a slice with a transaction, the product service shall set the status of the slice to `closed`, keep the resolution of the transaction and complete the request.

### [r132] A slice whose transaction is countered ends its run open, named
While a transaction for a slice is `countered`, when the transactions service completes the request to read the state of the transaction, the product service shall refuse the request to run the slice and name the slice and the status of the transaction.
graph: product.run

### [r133] A slice whose transaction is withdrawn ends its run open, named
While a transaction for a slice is `withdrawn`, when the transactions service completes the request to read the state of the transaction, the product service shall refuse the request to run the slice and name the slice and the status of the transaction.
graph: product.run

### [r134] A slice is declared under a job with its id, the name of its entry use case and the bounded context that holds it, unmarked and open
When the person declares a slice with an id and a job and a use case name and a bounded context, the product service shall keep the slice in the product, keep the slice of the job, set the mark of the slice to `unmarked`, set the status of the slice to `open` and complete the request.

### [r136] A slice whose transaction is delivered is checked end to end through its entry use case
While a transaction for a slice is `delivered`, when the transactions service completes the request to read the state of the transaction, the product service shall check the slice with the transaction.
graph: product.run

### [r137] A slice that passes its check is closed with its transaction
While a transaction for a slice is `delivered`, when the product service completes the request to check the slice, the product service shall close the slice with the transaction.
graph: product.run

### [r138] A slice whose check fails naming an item of its bounded context has a defect reported in the item
If the product service refuses the request to check a slice with an item, then the product service shall report a defect in the item.
graph: product.run

### [r139] An item with a defect reported by a slice's check is remedied by a new item that serves the same transaction
When the measurement service completes the request to report a defect in an item, the product service shall remedy the item.
graph: product.run

### [r140] A slice whose failed check is remedied ends its run open, naming the slice and the item
When the shapers service completes the request to remedy an item that serves a transaction for a slice, the product service shall refuse the request to run the slice and name the slice and the item.
graph: product.run

### [r141] A slice whose failed check cannot be remedied ends its run open, naming the slice and the item
If the shapers service fails the request to remedy an item that serves a transaction for a slice, then the product service shall refuse the request to run the slice and name the slice and the item.
graph: product.run

### [r142] A slice ordered after an earlier slice keeps the earlier slice
When the person orders a slice after an earlier slice, the product service shall keep the earlier slice of the slice and complete the request.

### [r144] A slice closed in a goal run has each open slice it precedes run once no open earlier slice precedes that slice
While a later slice has an earlier slice and the status of the later slice is `open` and the later slice waits for no earlier slice, when the product service completes the request to run the earlier slice, the product service shall run the later slice.
graph: product.pursue

### [r145] A goal run ends once every slice of its job is closed
While a job has no slice whose status is `open`, when the product service completes the request to run a slice of the job, the product service shall complete the request to pursue the job.
graph: product.pursue

### [r146] A goal run whose slice run ends open ends open, naming the slice
If the product service refuses the request to run a slice of a job, then the product service shall refuse the request to pursue the job and name the slice.
graph: product.pursue

### [r147] A goal run of a job with no open slice ends at once
While a job has no slice whose status is `open`, when the person pursues the job, the product service shall complete the request.
graph: product.pursue

### [r148] A design-decision superseded has each requirement, item, use case and design-decision that cites it named
When the person enters a design-decision over a design-decision, the product service shall name every requirement that cites the design-decision, name every item that cites the design-decision, name every use case that cites the design-decision and name every design-decision that cites the design-decision.

### [r149] A use case that cites a superseded design-decision has a rework slice declared under each job it serves, unmarked and open
While a use case serves a job, when the person enters a design-decision over a design-decision that the use case cites, the product service shall declare a slice that reworks the design-decision with the job and the use case name of the use case and the bounded context that holds the use case, set the mark of the slice to `unmarked` and set the status of the slice to `open`.

### [r150] A superseded design-decision that no use case cites has no slice declared, named
When the person enters a design-decision over a design-decision that no use case cites, the product service shall not keep a slice and name the design-decision.

### [r152] A slice the person marks involved is marked, involved and run
When the person marks a slice with the mode `involved`, the product service shall set the mark of the slice to `marked`, set the mode of the slice to `involved`, run the slice and complete the request.

### [r154] A goal run chosen involved runs involved, every open slice of its job with no open earlier slice run at once
When the person pursues a job with the mode `involved`, the product service shall set the mode of the job to `involved`, set the mode of every slice of the job whose status is `open` to `involved` and run every slice of the job whose status is `open` that waits for no earlier slice.
graph: product.pursue

### [r155] A goal run changed to involved has its job and every open slice of it involved
When the person changes the mode of a job with the mode `involved`, the product service shall set the mode of the job to `involved`, set the mode of every slice of the job whose status is `open` to `involved` and complete the request.

### [r156] A goal run changed to delegated has its job and every open slice of it delegated
When the person changes the mode of a job with the mode `delegated`, the product service shall set the mode of the job to `delegated`, set the mode of every slice of the job whose status is `open` to `delegated` and complete the request.

### [r157] A slice run changed to involved has its slice involved
When the person changes the mode of a slice with the mode `involved`, the product service shall set the mode of the slice to `involved` and complete the request.

### [r158] A slice run changed to delegated has its slice delegated
When the person changes the mode of a slice with the mode `delegated`, the product service shall set the mode of the slice to `delegated` and complete the request.

### [r159] A delegated slice run has the behaviour of its entry use case designed and kept as a design-decision
While a slice is `delegated`, when the product service runs the slice, the product service shall design the slice.
graph: product.run

### [r160] A slice whose entry use case is designed opens a transaction for its use case name to the bounded context that holds it
When the designers service completes the request to design a slice, the product service shall open a transaction for the slice with the use case name of the slice and the bounded context of the slice.
graph: product.run

### [r161] A slice whose entry use case's design fails ends its run open, named
If the designers service fails the request to design a slice, then the product service shall refuse the request to run the slice and name the slice.
graph: product.run

### [r162] An involved slice run puts the behaviour of its entry use case to the person in a conversation
While a slice is `involved`, when the product service runs the slice, the product service shall ask the person about the slice.
graph: product.run

### [r163] A slice whose entry use case the person has answered opens a transaction for its use case name to the bounded context that holds it
When the questions service completes the request to ask the person about a slice, the product service shall open a transaction for the slice with the use case name of the slice and the bounded context of the slice.
graph: product.run

### [r166] A slice the person marks with no mode is marked, involved and run
When the person marks a slice without a mode, the product service shall set the mark of the slice to `marked`, set the mode of the slice to `involved`, run the slice and complete the request.

### [r164] A goal run with no mode runs involved, every open slice of its job with no open earlier slice run at once
When the person pursues a job without a mode, the product service shall set the mode of the job to `involved`, set the mode of every slice of the job whose status is `open` to `involved` and run every slice of the job whose status is `open` that waits for no earlier slice.
graph: product.pursue

### [r165] A goal run chosen delegated runs delegated, every open slice of its job with no open earlier slice run at once
When the person pursues a job with the mode `delegated`, the product service shall set the mode of the job to `delegated`, set the mode of every slice of the job whose status is `open` to `delegated` and run every slice of the job whose status is `open` that waits for no earlier slice.
graph: product.pursue

### [r167] A job's trace holds the requirements that serve it, by their own serves line or their group's
While a requirement serves a job, when the person traces the job, the product service shall return the requirement.
