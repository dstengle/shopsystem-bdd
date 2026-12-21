- **A question a batch's task stops on is settled before its item is parked** (i1815). When the agent building or
  repairing a task asks an open question, the batch's run now gives it to a fresh agent, `question-settler`, which
  answers it from the item, the specification and the code, corrects and amends the item where it was wrong, and has
  the same task carry on in its worktree with the answer. The question and its answer are kept in the item's notes. The
  item is parked only when the answer is yours to give, when a change outside the item must come first (the question
  names it), when the settler fails, or when the task asks a second time. `[agents] settler` sets the model it runs on.
