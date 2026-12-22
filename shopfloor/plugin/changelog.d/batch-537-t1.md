- **A question the correction of a review finding stops on is settled before its item is parked** (i1820). It goes to
  the `question-settler` agent, as a question on a task does, and the same finding is corrected with the answer; the
  question and its answer are kept in the item's notes. The item is parked only when the answer is yours to give, when
  a change outside the item must come first (the question names it), when the settler fails, or when its task already
  had a question settled in the batch. When the settler amended the item, its task is finished again before the batch is
  submitted, and the amendment's own commit does not count as the finding's correction until that correction completes,
  which may need no further commit.
