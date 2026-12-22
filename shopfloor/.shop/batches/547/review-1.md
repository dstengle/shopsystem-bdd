---
id: review/missingmass.io/shopsystem/shopsystem-bdd/batch-547/review-1
kind: review
batch: batch-547
pull_request: https://github.com/dstengle/shopsystem-bdd/pull/599
head: 47589932b376969bafa9f7cc132d56f2419ef66d
range: 3b70c4dc3cc3e67ac101b86946fca2cca03b0959..47589932b376969bafa9f7cc132d56f2419ef66d
result: fix-now
---

# batch-547 review 1

## Verdict

The change routes every message before it is answered, falls back to `answer` when the judging agent fails, and grants that agent only reading tools. Four findings to fix: three route rules that settle messages wrongly, and a conversation route that is never kept in the store.

## Findings

### f1 Important fix now: a go-ahead to a proposal that only mentions a batch or a start is routed to build
- item: i1871
- where: shopfloor/plugin/scripts/conversation_routes.py:67
`BUILDING` matches the bare words `batch` and `start` anywhere in the open question, so an assent takes `build` when the proposal is not to build. Read against the patterns, each of these handoff endings with the message "Yes" or "Go ahead" gives `build`:

```
Shall I merge batch-547?
Should I hold the batch?
Shall I start the analysis?
Shall I start shaping i7?
```

The vocabulary gives `build` to an assent to "a proposal that names building", and `decide` to any other assent. Decision 0221 says the same, and that no node merges a batch. "Should I hold the batch?" is routed to the opposite of what was agreed. Once the build node replaces the answer node, this rule would start a batch run nobody agreed to. The rule matches, so r8's judging agent never sees the message and cannot correct it.

Fix: require the offer's own verb to be building, as "build ...", "start a batch" or "start i7", directly after the offering words. Let the rest fall to `decide` or to no rule, and add the four cases above to the tests.

### f2 Important fix now: a question about the state of a batch is settled as discuss
- item: i1871
- where: shopfloor/plugin/scripts/conversation_routes.py:62
The rule takes any clause that starts "how is", "how are" or "how does". "How is batch-547 going?", "How are the batches doing?" and "How is the release going?" are therefore all kept as `discuss`. They ask about the state of the shop, which the vocabulary gives to `recall`. These are common messages, and the module says a mistaken rule is worse than none.

Fix: leave "how is" and "how are" out of the discuss rule, so the judging agent decides, or add a narrower `recall` rule for "how is/are ... going/doing" and exclude it here. Add a test case.

### f3 Important fix now: a second request joined by "and" is ignored, though the module says no rule then matches
- item: i1871
- where: shopfloor/plugin/scripts/conversation_routes.py:90
`matching` needs only one clause of each sentence to match a rule, and drops the clauses that match none. "Start i7 and remember that I am away tomorrow" is settled as `build`, while the test asserts that the same message written as two sentences matches no rule. "Merge batch-5 and build i7" is settled as `build` too, though its first request is another one, and the judging agent is told to take the first.

The module's docstring says a message that asks for two things, or adds words no rule knows, is matched by none and left to the judging agent. Under r8 these messages should be judged.

Fix: require every clause of a sentence to match a rule, allowing a clause made only of lead words such as "go ahead" (needed by exchange R13). Add both messages to the unclear cases.

### f4 Important fix now: the conversation route is printed in the response and never kept
- item: i1871
- where: shopfloor/plugin/scripts/shop_converse.py:106
r6, r9 and r10 say the shop service shall keep the conversation route. The request pack (`plugin/grammar/packs/request.md`) defines keep as "a service records a thing durably in the store". Here the route is only a field of the command's response. Without `--json` the command prints the answer alone, so the route is lost, and with `--json` it exists only in the caller's output. Nothing under the shop's folder holds it afterwards.

The judging node run of r8 is not recorded either: `dispatched` returns the reply text and `shop_converse.py` never calls the run log (`langgraph_log.log_node_run`). The answering node run was already unrecorded before this batch.

The scenario handler passes because it reads the route from the envelope and the node run from the stand-in's words.

Fix: record the message's route, with its node runs, in the shop's store when it is settled, before the answer is asked for, and have the Then steps read it from there. If keeping it only in the response is what is meant, the lines need another verb, through a new id.

### f5 Minor observation: the capability's Purpose still says the first node answers the message
- item: i1871
- where: -
`shopfloor/spec/capabilities/shop-conversations.md` line 17 says "its first node answering the message through the shop agent". Since r5 the first step routes the message, and answering comes after. The batch changed the lines below the Purpose but left that sentence.

### f6 Minor observation: no scenario runs `work converse` without a handoff any more
- item: i1871
- where: shopfloor/tests/scenarios/shop_conversations_handlers.py:97
The handler used to pass `--handoff` only where a step named one, and asserted that the prompt left it out otherwise. It now always passes `--handoff`. The option is still optional in the command's synopsis, and the first message of a conversation may have none. The new script tests pass an empty handoff to `matching` and `judge`, but nothing runs the command with the option left out.
