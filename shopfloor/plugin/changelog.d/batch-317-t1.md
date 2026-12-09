- **`spec compile --operation batches.run` no longer refuses batches r289 and r290** (i1332, graphs r64 retiring r63,
  graph-runner r14, r15): a member line's shared referent of a kind the graph's operation does not take is inherited
  by its transition from the node it leaves, and a run binds it to the read object that node's run took, so the
  transition is taken only while that thing satisfies its precondition; a test compiles batches.run with the graph
  and langgraph targets.
