---
id: vocabulary/missingmass.io/shopsystem/shopsystem-bdd/transactions
kind: vocabulary
module: transactions
---

# The words of transactions

## Terms

- **transaction** (noun) → object transaction. What one shop asks of another for a slice: the use case name it asks, the bounded context that holds the use case and, once delivered, its resolution, kept through the transactions service (decision 0219). Plural: transactions.
- **the transactions service** (proper noun) → service transactions. The driven port through which shops exchange transactions, whose first adapter keeps each transaction as messaging keeps a thread, in messaging's file mailbox.
- **open** (verb, action) → operation transactions.open. A shop asks the bounded context that holds a use case for that use case, for the slice the transaction serves. Forms: opens, opened. Frame: <actor> opens <transaction>.
- **read** (verb, action) → operation transactions.read state. A shop asks for the state of a transaction, the only thing it reads of the other side. Forms: reads, read. Frame: <actor> reads the state of <transaction>.
- **status** (attribute) → attribute transaction.status. Where a transaction stands: open until the bounded context asked answers it, accepted or countered by its answer, delivered once that bounded context delivers it, or withdrawn.
- **asker** (attribute) → attribute transaction.asker. The id of what opens the transaction, the product for a slice's transaction.
- **open** (adjective) → value transaction.status open. A transaction not yet answered.
- **accepted** (adjective) → value transaction.status accepted. A transaction its bounded context has accepted and not yet delivered.
- **countered** (adjective) → value transaction.status countered. A transaction its bounded context has answered with a counter in place of an acceptance.
- **delivered** (adjective) → value transaction.status delivered. A transaction its bounded context has delivered with its resolution.
- **withdrawn** (adjective) → value transaction.status withdrawn. A transaction taken back before its delivery.
- **answer** (verb, action) → operation transactions.answer. The bounded context a transaction asks accepts the open transaction, or counters it with a reason. Forms: answers, answered. Frame: <actor> answers <transaction>.
- **deliver** (verb, action) → operation transactions.deliver. The bounded context a transaction asks resolves the accepted transaction with its resolution, the requirement ids and the version that hold its use case. Forms: delivers, delivered. Frame: <actor> delivers <transaction>.
- **need** (verb, state) → relation transaction.needs. A transaction a bounded context runs needs each transaction its run opens to an upstream context for a use case its design-decision names, and is shaped once every such transaction is accepted, and delivered once every such transaction is delivered and integrated (decision 0219). Forms: needs, needed. Frame: <transaction> needs <transaction>.
- **test double** (noun) → object test double. What stands in for an upstream context's port in a bounded context's build, drawn from the contract of the transaction the upstream accepted, until the upstream delivers it (decision 0219). Plural: test doubles.
- **mode** (attribute) → attribute transaction.mode. Whether the context run of a transaction is involved or delegated, delegated unless the person chooses involved when the bounded context receives it.
- **involved** (adjective) → value transaction.mode involved. A transaction whose context run has the technical design of its use case wait for the person.
- **delegated** (adjective) → value transaction.mode delegated. A transaction whose context run has the system make the technical design of its use case and keep it as a design-decision with its reasons.
- **the questions service** (proper noun) → service questions. The driven port through which a run puts a call that is the person's to them as a question in a conversation and waits for their answer, whose first adapter asks it through messaging's questions service (messaging decision 0001).
- **ask** (verb, action) → operation questions.ask about slice. The run of an involved slice puts the behaviour of the slice's entry use case to the person as a question in a conversation, waits for their answer and keeps it as a design-decision. Forms: asks, asked. Frame: <actor> asks the person about <slice>.
- **ask** (verb, action) → operation questions.ask about transaction. The run of a transaction whose design-decision names an external dependency that its bounded context does not hold puts the design-decision to the person in a conversation, involved or delegated, waits for their answer and keeps it as a design-decision. Forms: asks, asked. Frame: <actor> asks the person about <transaction>.
- **tell** (verb, action) → operation questions.tell about transaction. The run of a transaction shows the person the design-decision of the transaction in a conversation and goes on without waiting for an answer. Forms: tells, told. Frame: <actor> tells the person about <transaction>.
