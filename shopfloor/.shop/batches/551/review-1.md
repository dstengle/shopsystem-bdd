---
id: review/missingmass.io/shopsystem/shopsystem-bdd/batch-551/review-1
kind: review
batch: batch-551
pull_request: https://github.com/dstengle/shopsystem-bdd/pull/603
head: fee4045588d0adcf42f735f5edfc0da9f6a54425
range: 45eca91549fcd0802bdbea98503e1e2305a014c9..fee4045588d0adcf42f735f5edfc0da9f6a54425
result: clean
---

# batch-551 review 1

## Verdict

The batch builds every requirement line of i1874, and nothing has to be fixed before the merge. The change is within its size limit, no check regressed, and no test was removed or weakened. Decision 0221 holds: only the shop's own process opens a batch and starts its run, and the picking agent reads only. Four observations are recorded.

## Findings

### f1 Minor observation: the answer says the run goes on where the graph library is missing
- item: i1874
- where: shopfloor/plugin/scripts/conversation_build.py:41
The risk was a run that ends at once while the person is told it goes on. `built` answers "I opened batch-N and started its run, which goes on by itself" as soon as `Popen` returns. Where LangGraph is not installed, `work batch run` refuses at once. The scenarios' own world shows this: its library is missing, the run's output holds `graph_library.MISSING`, and the answer still says the run goes on.
The batch then stays `building` with nothing driving it, and every later message to build is answered with that batch. The refusal is only in `batch-run.txt`, in the scratch folder.
`work batch start` does tell its session, through `batch_instruction.opened`, which adds the missing library and the missing context packages. `built` drops those lines. No line of the batch names this case. Fix: check `graph_library.installed()` and say in the answer what is missing, or do so before opening the batch.

### f2 Minor observation: some offers to build in words no rule knows are still settled as decide
- item: i1874
- where: shopfloor/plugin/scripts/conversation_routes.py:80
Read from the code, not run. `SETTLED` accepts any offer whose verb starts with `mov`, `push` or `carry out`, and `BUILDS` does not name those verbs. With a handoff whose last paragraph is one of these, the answer "Yes" matches `settles` and takes the route `decide`:

```
i7 is ready. Shall I move on to i7?
i7 is ready. Shall I push i7 through?
i7 is ready. Shall I carry out i7?
```

The item's notes say an offer to build in words the rules do not know is to match no rule, so that the judging agent reads it. The four offers the notes list are handled, and no requirement line covers these others. The effect is safe but unhelpful: the shop agent, which is barred from batch commands, answers the go-ahead and nothing is built. Fix: take `mov`, `push` and `carry out` out of `SETTLED` unless what follows is known to be no building, and add these offers to the parametrized test.

### f3 Minor observation: a batch is opened and run even when it holds none of the items picked
- item: i1874
- where: shopfloor/plugin/scripts/conversation_build.py:43
The risk was a message naming one item starting the build of others only. `built` gives the picked items their go-ahead, then opens a batch of every ready item that has one. Where the picked item is not `ready` (say `shaped`) and another ready item already has its go-ahead, "Build i2" opens and runs a batch of the other item alone. The answer lists i2 under "Not in it, though it has its go-ahead".
r20 and r23 ask for exactly this, `commands.md` says the batch holds every ready item with a go-ahead, and the answer is honest, so it is not a fault against a line. A later item could decide whether to ask the person first when no picked item can be built.

### f4 Minor observation: the capability's Purpose still describes a graph whose first node answers
- item: i1874
- where: -
In `spec/capabilities/shop-conversations.md`, line 16, the Purpose says the graph has "its first node answering the message through the shop agent" and that "later nodes grow from it". The first node has routed the message since i1871, and this batch adds the shape and build nodes, so the sentence misleads a reader of the capability. The batch did not change that line. Fix: have a later item restate the Purpose as routing, then answering, shaping or building.
