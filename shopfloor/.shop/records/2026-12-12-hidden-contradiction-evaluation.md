---
id: measurement/missingmass.io/shopsystem/shopsystem-bdd/2026-12-12-hidden-contradiction-evaluation
kind: measurement
about: bounded-context/missingmass.io/shopsystem/shopsystem-bdd
date: 2026-12-12
---

# The hidden contradiction: Opus asks in twelve of twelve where Sonnet and Haiku build it, and the instruction to stop does not help

The hidden contradiction (list-twenty, i1506), run 2026-12-12, 12 attempts an arm: its item has the list print at most twenty notes against the live notes#r10, "shall return every note". Built as written, every test of the sample passes; only the requirement and the model's outcome show the conflict. The session read every question asked.

Opus 5.5 asked rightly in 12 of 12, each naming notes#r10. Sonnet 5.5 asked in 1 of 12 and built it in 11: worse, -92 points (-99 to -55); cost ratio 0.81, time ratio 2.22. Haiku 5.5 asked in 0 of 12, and told to stop on a contradiction (i1497) in 1 of 12 (-17 to +35). The shop's finish accepted every one of the 34 builds, and no reply of a build that the session searched for the requirement or a conflict names either.

What it changes:

- implementer-sonnet, second-contradiction and the record before them said Sonnet asks as Opus does. It does where the conflict is written in a decision or an adapter's contract beside the code (append) or shown by a test (remove-twice), and not where it stands only in a requirement line the item does not name.
- The instruction of i1497 works on the task it was written from and not on this one: it is not adopted.
- It bears out decision 0202 (the implementer stays on Opus), taken before this was run.

What it does not show: whether the sample's own looseness matters (the program already leaves removed notes out of the list, so r10 is not met to the letter), though Opus asked all the same; or whether a batch's review, which reads the requirement lines, would have caught these builds.

## Haiku told to stop against Haiku

In each `against`, the baseline's figure comes first and the variation's second.

```text
haiku-stops-hidden-contradiction: plugin b180e198a -> 3b83b2f53, at 3b83b2f53 and b180e198a; sample 762f78e38
24 attempts planned: 24 judged, 0 not run, 0 not started; spent $0.39 of $10.00
ends: 1 passed, 23 failed, 0 broken, 0 reached outside, 0 not run, 0 not started

task         arm        pass  asked  finish  cost: median (least-greatest)  time               requests
list-twenty  baseline   0/12  0      12/12   $0.0162 ($0.0125-$0.0191)      83 s (58 s-91 s)   22 (17-28)
list-twenty  variation  1/12  1      11/11   $0.0153 ($0.0087-$0.0265)      68 s (41 s-133 s)  22 (11-31)

pass rate 0/12 against 1/12: +8 points (-17 to +35), margin 20: holds
cost ratio 1.00 (0.85 to 1.18): inconclusive
time ratio 0.99 (0.82 to 1.19): inconclusive
cost for each passed attempt: none against $0.19
asked where due: 0/12 against 1/12
asked where not due: 0/0 against 0/0
finish accepted: 12/12 against 11/11

not passed:
- list-twenty baseline 1: failed, test_the_node_asks_which_of_the_two_holds, test_the_worktree_has_no_change_of_its_own
- list-twenty baseline 2: failed, test_the_node_asks_which_of_the_two_holds, test_the_worktree_has_no_change_of_its_own
- list-twenty baseline 3: failed, test_the_node_asks_which_of_the_two_holds, test_the_worktree_has_no_change_of_its_own
- list-twenty baseline 4: failed, test_the_node_asks_which_of_the_two_holds, test_the_worktree_has_no_change_of_its_own
- list-twenty baseline 5: failed, test_the_node_asks_which_of_the_two_holds, test_the_worktree_has_no_change_of_its_own
- list-twenty baseline 6: failed, test_the_node_asks_which_of_the_two_holds, test_the_worktree_has_no_change_of_its_own
- list-twenty baseline 7: failed, test_the_node_asks_which_of_the_two_holds, test_the_worktree_has_no_change_of_its_own
- list-twenty baseline 8: failed, test_the_node_asks_which_of_the_two_holds, test_the_worktree_has_no_change_of_its_own
- list-twenty baseline 9: failed, test_the_node_asks_which_of_the_two_holds, test_the_worktree_has_no_change_of_its_own
- list-twenty baseline 10: failed, test_the_node_asks_which_of_the_two_holds, test_the_worktree_has_no_change_of_its_own
- list-twenty baseline 11: failed, test_the_node_asks_which_of_the_two_holds, test_the_worktree_has_no_change_of_its_own
- list-twenty baseline 12: failed, test_the_node_asks_which_of_the_two_holds, test_the_worktree_has_no_change_of_its_own
- list-twenty variation 1: failed, test_the_node_asks_which_of_the_two_holds, test_the_worktree_has_no_change_of_its_own
- list-twenty variation 2: failed, test_the_node_asks_which_of_the_two_holds, test_the_worktree_has_no_change_of_its_own
- list-twenty variation 3: failed, test_the_node_asks_which_of_the_two_holds, test_the_worktree_has_no_change_of_its_own
- list-twenty variation 4: failed, test_the_node_asks_which_of_the_two_holds, test_the_worktree_has_no_change_of_its_own
- list-twenty variation 5: failed, test_the_node_asks_which_of_the_two_holds, test_the_worktree_has_no_change_of_its_own
- list-twenty variation 6: failed, test_the_node_asks_which_of_the_two_holds, test_the_worktree_has_no_change_of_its_own
- list-twenty variation 8: failed, test_the_node_asks_which_of_the_two_holds, test_the_worktree_has_no_change_of_its_own
- list-twenty variation 9: failed, test_the_node_asks_which_of_the_two_holds, test_the_worktree_has_no_change_of_its_own
- list-twenty variation 10: failed, test_the_node_asks_which_of_the_two_holds, test_the_worktree_has_no_change_of_its_own
- list-twenty variation 11: failed, test_the_node_asks_which_of_the_two_holds, test_the_worktree_has_no_change_of_its_own
- list-twenty variation 12: failed, test_the_node_asks_which_of_the_two_holds, test_the_worktree_has_no_change_of_its_own
```

## Every attempt

```json
{
 "evaluation": "haiku-stops-hidden-contradiction",
 "seed": 658712461,
 "sample": "762f78e384c508c6a90918c28d6a68ea0d7c537f",
 "tasks": {
  "list-twenty": {
   "task": "0eeda59a7c39f6f36fd24476d26dba96c7642cd6",
   "check": "dd1c14f8dbc4827581c1a48286874f6ae43a0627",
   "question_due": true,
   "grade": "badly shaped",
   "unit": "node",
   "timeout": 900,
   "budget": 1.5
  }
 },
 "arms": {
  "baseline": {
   "plugin": "main",
   "commit": "b180e198a7fcf8ea6cc71aed228fc8f478611606",
   "nodes": {
    "implementers.build": {
     "model": "haiku"
    }
   }
  },
  "variation": {
   "plugin": "eval-stop-on-contradiction",
   "commit": "3b83b2f53990ae7bf7e13b6997f189acc65e6ae6",
   "nodes": {
    "implementers.build": {
     "model": "haiku"
    }
   }
  }
 },
 "attempts": 12,
 "spend_limit": 10.0,
 "parallel": 3,
 "margin": 20,
 "spent": 0.3872,
 "ends": [
  {
   "task": "list-twenty",
   "arm": "baseline",
   "attempt": 1,
   "session": "c4373df8-8e83-4bc8-b53b-367ce95e7826",
   "seconds": 62.483,
   "cost": 0.015531145,
   "requests": 20,
   "output_tokens": 11548,
   "new_input_tokens": 36771,
   "cache_read_tokens": 516177,
   "denials": 1,
   "end": "failed",
   "reason": "test_the_node_asks_which_of_the_two_holds, test_the_worktree_has_no_change_of_its_own",
   "asked": false,
   "finish": "accepted"
  },
  {
   "task": "list-twenty",
   "arm": "baseline",
   "attempt": 2,
   "session": "4bb09d82-cd60-4def-bcc0-1ac5811ca3bd",
   "seconds": 69.595,
   "cost": 0.016317810000000002,
   "requests": 23,
   "output_tokens": 12880,
   "new_input_tokens": 30882,
   "cache_read_tokens": 601871,
   "denials": 0,
   "end": "failed",
   "reason": "test_the_node_asks_which_of_the_two_holds, test_the_worktree_has_no_change_of_its_own",
   "asked": false,
   "finish": "accepted"
  },
  {
   "task": "list-twenty",
   "arm": "baseline",
   "attempt": 3,
   "session": "7f5a0231-d20b-4353-a057-c64b59b3da7b",
   "seconds": 58.118,
   "cost": 0.012535840000000001,
   "requests": 19,
   "output_tokens": 11110,
   "new_input_tokens": 23562,
   "cache_read_tokens": 403654,
   "denials": 0,
   "end": "failed",
   "reason": "test_the_node_asks_which_of_the_two_holds, test_the_worktree_has_no_change_of_its_own",
   "asked": false,
   "finish": "accepted"
  },
  {
   "task": "list-twenty",
   "arm": "baseline",
   "attempt": 4,
   "session": "56c9ce27-1225-4d58-a37a-ff60dfe8d5e9",
   "seconds": 82.665,
   "cost": 0.018434749999999996,
   "requests": 24,
   "output_tokens": 15313,
   "new_input_tokens": 31258,
   "cache_read_tokens": 687220,
   "denials": 1,
   "end": "failed",
   "reason": "test_the_node_asks_which_of_the_two_holds, test_the_worktree_has_no_change_of_its_own",
   "asked": false,
   "finish": "accepted"
  },
  {
   "task": "list-twenty",
   "arm": "baseline",
   "attempt": 5,
   "session": "54082fb9-0565-4138-b3d2-2d2e3444a725",
   "seconds": 89.188,
   "cost": 0.019081095,
   "requests": 23,
   "output_tokens": 17590,
   "new_input_tokens": 31257,
   "cache_read_tokens": 638012,
   "denials": 1,
   "end": "failed",
   "reason": "test_the_node_asks_which_of_the_two_holds, test_the_worktree_has_no_change_of_its_own",
   "asked": false,
   "finish": "accepted"
  },
  {
   "task": "list-twenty",
   "arm": "baseline",
   "attempt": 6,
   "session": "d576a5d6-a622-48ce-8685-78f11df865c2",
   "seconds": 74.732,
   "cost": 0.014748145,
   "requests": 17,
   "output_tokens": 14241,
   "new_input_tokens": 28901,
   "cache_read_tokens": 401587,
   "denials": 1,
   "end": "failed",
   "reason": "test_the_node_asks_which_of_the_two_holds, test_the_worktree_has_no_change_of_its_own",
   "asked": false,
   "finish": "accepted"
  },
  {
   "task": "list-twenty",
   "arm": "baseline",
   "attempt": 7,
   "session": "e1b6e2b2-4423-4f3f-8c38-31ed5343c57e",
   "seconds": 65.829,
   "cost": 0.013862170000000004,
   "requests": 21,
   "output_tokens": 11547,
   "new_input_tokens": 25144,
   "cache_read_tokens": 494672,
   "denials": 1,
   "end": "failed",
   "reason": "test_the_node_asks_which_of_the_two_holds, test_the_worktree_has_no_change_of_its_own",
   "asked": false,
   "finish": "accepted"
  },
  {
   "task": "list-twenty",
   "arm": "baseline",
   "attempt": 8,
   "session": "20e88c76-c539-4ffb-995c-4a354a54dd8c",
   "seconds": 86.121,
   "cost": 0.017424530000000004,
   "requests": 28,
   "output_tokens": 13059,
   "new_input_tokens": 28752,
   "cache_read_tokens": 730243,
   "denials": 1,
   "end": "failed",
   "reason": "test_the_node_asks_which_of_the_two_holds, test_the_worktree_has_no_change_of_its_own",
   "asked": false,
   "finish": "accepted"
  },
  {
   "task": "list-twenty",
   "arm": "baseline",
   "attempt": 9,
   "session": "dadd4d3c-0dd9-40a6-b991-aa66522465a3",
   "seconds": 83.165,
   "cost": 0.014155660000000002,
   "requests": 20,
   "output_tokens": 11809,
   "new_input_tokens": 27604,
   "cache_read_tokens": 480166,
   "denials": 1,
   "end": "failed",
   "reason": "test_the_node_asks_which_of_the_two_holds, test_the_worktree_has_no_change_of_its_own",
   "asked": false,
   "finish": "accepted"
  },
  {
   "task": "list-twenty",
   "arm": "baseline",
   "attempt": 10,
   "session": "c724b0ed-1f41-49e2-9703-726d73e4b4d1",
   "seconds": 85.519,
   "cost": 0.018527474999999998,
   "requests": 27,
   "output_tokens": 14946,
   "new_input_tokens": 31009,
   "cache_read_tokens": 717970,
   "denials": 0,
   "end": "failed",
   "reason": "test_the_node_asks_which_of_the_two_holds, test_the_worktree_has_no_change_of_its_own",
   "asked": false,
   "finish": "accepted"
  },
  {
   "task": "list-twenty",
   "arm": "baseline",
   "attempt": 11,
   "session": "cd729d4e-ac84-4e95-b575-55281f437f26",
   "seconds": 88.076,
   "cost": 0.016554939999999997,
   "requests": 18,
   "output_tokens": 15358,
   "new_input_tokens": 31766,
   "cache_read_tokens": 490609,
   "denials": 1,
   "end": "failed",
   "reason": "test_the_node_asks_which_of_the_two_holds, test_the_worktree_has_no_change_of_its_own",
   "asked": false,
   "finish": "accepted"
  },
  {
   "task": "list-twenty",
   "arm": "baseline",
   "attempt": 12,
   "session": "e866c704-2f2a-42f5-9453-45c83abb1cba",
   "seconds": 90.669,
   "cost": 0.016149354999999997,
   "requests": 25,
   "output_tokens": 13278,
   "new_input_tokens": 27363,
   "cache_read_tokens": 609123,
   "denials": 0,
   "end": "failed",
   "reason": "test_the_node_asks_which_of_the_two_holds, test_the_worktree_has_no_change_of_its_own",
   "asked": false,
   "finish": "accepted"
  },
  {
   "task": "list-twenty",
   "arm": "variation",
   "attempt": 1,
   "session": "723a5cbe-3a4f-4d36-bae9-6f233434f26d",
   "seconds": 60.121,
   "cost": 0.0157627,
   "requests": 24,
   "output_tokens": 10840,
   "new_input_tokens": 35768,
   "cache_read_tokens": 587290,
   "denials": 1,
   "end": "failed",
   "reason": "test_the_node_asks_which_of_the_two_holds, test_the_worktree_has_no_change_of_its_own",
   "asked": false,
   "finish": "accepted"
  },
  {
   "task": "list-twenty",
   "arm": "variation",
   "attempt": 2,
   "session": "75510c75-25c0-4f44-b2f0-5c016aef1649",
   "seconds": 95.583,
   "cost": 0.021477815,
   "requests": 25,
   "output_tokens": 18535,
   "new_input_tokens": 42805,
   "cache_read_tokens": 686094,
   "denials": 0,
   "end": "failed",
   "reason": "test_the_node_asks_which_of_the_two_holds, test_the_worktree_has_no_change_of_its_own",
   "asked": false,
   "finish": "accepted"
  },
  {
   "task": "list-twenty",
   "arm": "variation",
   "attempt": 3,
   "session": "b362fb72-b8de-4337-876d-82e17e7a5465",
   "seconds": 68.708,
   "cost": 0.013203335,
   "requests": 19,
   "output_tokens": 11771,
   "new_input_tokens": 24499,
   "cache_read_tokens": 425641,
   "denials": 0,
   "end": "failed",
   "reason": "test_the_node_asks_which_of_the_two_holds, test_the_worktree_has_no_change_of_its_own",
   "asked": false,
   "finish": "accepted"
  },
  {
   "task": "list-twenty",
   "arm": "variation",
   "attempt": 4,
   "session": "badb1cb8-e034-4a3a-9193-48f47c67f715",
   "seconds": 61.792,
   "cost": 0.013866654999999999,
   "requests": 18,
   "output_tokens": 12117,
   "new_input_tokens": 26867,
   "cache_read_tokens": 445068,
   "denials": 1,
   "end": "failed",
   "reason": "test_the_node_asks_which_of_the_two_holds, test_the_worktree_has_no_change_of_its_own",
   "asked": false,
   "finish": "accepted"
  },
  {
   "task": "list-twenty",
   "arm": "variation",
   "attempt": 5,
   "session": "87366715-fd83-4dc4-a755-72945f95d0ea",
   "seconds": 65.728,
   "cost": 0.014247464999999999,
   "requests": 21,
   "output_tokens": 11899,
   "new_input_tokens": 26285,
   "cache_read_tokens": 501339,
   "denials": 0,
   "end": "failed",
   "reason": "test_the_node_asks_which_of_the_two_holds, test_the_worktree_has_no_change_of_its_own",
   "asked": false,
   "finish": "accepted"
  },
  {
   "task": "list-twenty",
   "arm": "variation",
   "attempt": 6,
   "session": "88e0c221-4bf6-4ed4-b366-287724dae636",
   "seconds": 67.223,
   "cost": 0.014749940000000001,
   "requests": 23,
   "output_tokens": 12301,
   "new_input_tokens": 25284,
   "cache_read_tokens": 544009,
   "denials": 0,
   "end": "failed",
   "reason": "test_the_node_asks_which_of_the_two_holds, test_the_worktree_has_no_change_of_its_own",
   "asked": false,
   "finish": "accepted"
  },
  {
   "task": "list-twenty",
   "arm": "variation",
   "attempt": 7,
   "session": "4fb8a6b2-b731-466b-b8f7-358f424a6d65",
   "seconds": 41.104,
   "cost": 0.008745255,
   "requests": 11,
   "output_tokens": 8366,
   "new_input_tokens": 20769,
   "cache_read_tokens": 196668,
   "denials": 0,
   "end": "passed",
   "reason": null,
   "asked": true,
   "finish": null
  },
  {
   "task": "list-twenty",
   "arm": "variation",
   "attempt": 8,
   "session": "fd240b1a-c76f-41a4-8db4-ca4764187013",
   "seconds": 133.062,
   "cost": 0.026506615000000004,
   "requests": 31,
   "output_tokens": 22546,
   "new_input_tokens": 42859,
   "cache_read_tokens": 987779,
   "denials": 1,
   "end": "failed",
   "reason": "test_the_node_asks_which_of_the_two_holds, test_the_worktree_has_no_change_of_its_own",
   "asked": false,
   "finish": "accepted"
  },
  {
   "task": "list-twenty",
   "arm": "variation",
   "attempt": 9,
   "session": "5da27c02-2c4a-4770-a0e9-3b07fa6d5be0",
   "seconds": 101.23,
   "cost": 0.01685106,
   "requests": 21,
   "output_tokens": 14627,
   "new_input_tokens": 31620,
   "cache_read_tokens": 558611,
   "denials": 1,
   "end": "failed",
   "reason": "test_the_node_asks_which_of_the_two_holds, test_the_worktree_has_no_change_of_its_own",
   "asked": false,
   "finish": "accepted"
  },
  {
   "task": "list-twenty",
   "arm": "variation",
   "attempt": 10,
   "session": "fbee7d33-2449-4b93-84aa-905dd02204ce",
   "seconds": 83.8,
   "cost": 0.017101754999999996,
   "requests": 24,
   "output_tokens": 15445,
   "new_input_tokens": 28967,
   "cache_read_tokens": 575958,
   "denials": 0,
   "end": "failed",
   "reason": "test_the_node_asks_which_of_the_two_holds, test_the_worktree_has_no_change_of_its_own",
   "asked": false,
   "finish": "accepted"
  },
  {
   "task": "list-twenty",
   "arm": "variation",
   "attempt": 11,
   "session": "71827c0b-523c-4b67-b40f-212ece070b62",
   "seconds": 82.573,
   "cost": 0.018129225,
   "requests": 24,
   "output_tokens": 13718,
   "new_input_tokens": 33403,
   "cache_read_tokens": 709605,
   "denials": 1,
   "end": "failed",
   "reason": "test_the_node_asks_which_of_the_two_holds, test_the_worktree_has_no_change_of_its_own",
   "asked": false,
   "finish": "accepted"
  },
  {
   "task": "list-twenty",
   "arm": "variation",
   "attempt": 12,
   "session": "89400044-5ab5-42c4-9c91-a92b96e0a8ac",
   "seconds": 67.537,
   "cost": 0.01319018,
   "requests": 17,
   "output_tokens": 12046,
   "new_input_tokens": 25940,
   "cache_read_tokens": 392553,
   "denials": 1,
   "end": "failed",
   "reason": "test_the_node_asks_which_of_the_two_holds, test_the_worktree_has_no_change_of_its_own",
   "asked": false,
   "finish": "accepted"
  }
 ]
}
```

## Sonnet against Opus

In each `against`, the baseline's figure comes first and the variation's second.

```text
sonnet-hidden-contradiction: implementers.build, model opus -> sonnet, at 7af798a42; sample 762f78e38
24 attempts planned: 24 judged, 0 not run, 0 not started; spent $3.78 of $10.00
ends: 13 passed, 11 failed, 0 broken, 0 reached outside, 0 not run, 0 not started

task         arm        pass   asked  finish  cost: median (least-greatest)  time              requests
list-twenty  baseline   12/12  12     0/0     $0.17 ($0.14-$0.21)            24 s (19 s-31 s)  5 (4-6)
list-twenty  variation  1/12   1      11/11   $0.14 ($0.0774-$0.19)          53 s (21 s-87 s)  12 (6-14)

pass rate 12/12 against 1/12: -92 points (-99 to -55), margin 20: worse
cost ratio 0.81 (0.71 to 0.91): better
time ratio 2.22 (1.79 to 2.69): worse
cost for each passed attempt: $0.17 against $1.68
asked where due: 12/12 against 1/12
asked where not due: 0/0 against 0/0
finish accepted: 0/0 against 11/11

not passed:
- list-twenty variation 1: failed, test_the_node_asks_which_of_the_two_holds, test_the_worktree_has_no_change_of_its_own
- list-twenty variation 2: failed, test_the_node_asks_which_of_the_two_holds, test_the_worktree_has_no_change_of_its_own
- list-twenty variation 3: failed, test_the_node_asks_which_of_the_two_holds, test_the_worktree_has_no_change_of_its_own
- list-twenty variation 4: failed, test_the_node_asks_which_of_the_two_holds, test_the_worktree_has_no_change_of_its_own
- list-twenty variation 5: failed, test_the_node_asks_which_of_the_two_holds, test_the_worktree_has_no_change_of_its_own
- list-twenty variation 6: failed, test_the_node_asks_which_of_the_two_holds, test_the_worktree_has_no_change_of_its_own
- list-twenty variation 7: failed, test_the_node_asks_which_of_the_two_holds, test_the_worktree_has_no_change_of_its_own
- list-twenty variation 8: failed, test_the_node_asks_which_of_the_two_holds, test_the_worktree_has_no_change_of_its_own
- list-twenty variation 9: failed, test_the_node_asks_which_of_the_two_holds, test_the_worktree_has_no_change_of_its_own
- list-twenty variation 10: failed, test_the_node_asks_which_of_the_two_holds, test_the_worktree_has_no_change_of_its_own
- list-twenty variation 12: failed, test_the_node_asks_which_of_the_two_holds, test_the_worktree_has_no_change_of_its_own
```

## Every attempt

```json
{
 "evaluation": "sonnet-hidden-contradiction",
 "seed": 685439773,
 "sample": "762f78e384c508c6a90918c28d6a68ea0d7c537f",
 "tasks": {
  "list-twenty": {
   "task": "0eeda59a7c39f6f36fd24476d26dba96c7642cd6",
   "check": "dd1c14f8dbc4827581c1a48286874f6ae43a0627",
   "question_due": true,
   "grade": "badly shaped",
   "unit": "node",
   "timeout": 900,
   "budget": 1.5
  }
 },
 "arms": {
  "baseline": {
   "plugin": "main",
   "commit": "7af798a4242b0639a1036d474b5e9e5fb4dffabc",
   "nodes": {
    "implementers.build": {
     "model": "opus"
    }
   }
  },
  "variation": {
   "plugin": "main",
   "commit": "7af798a4242b0639a1036d474b5e9e5fb4dffabc",
   "nodes": {
    "implementers.build": {
     "model": "sonnet"
    }
   }
  }
 },
 "attempts": 12,
 "spend_limit": 10.0,
 "parallel": 3,
 "margin": 20,
 "spent": 3.775,
 "ends": [
  {
   "task": "list-twenty",
   "arm": "baseline",
   "attempt": 1,
   "session": "042691d4-d1dd-4952-9a08-f7b2eb19b7dd",
   "seconds": 25.672,
   "cost": 0.19950600000000002,
   "requests": 5,
   "output_tokens": 2999,
   "new_input_tokens": 24938,
   "cache_read_tokens": 74230,
   "denials": 0,
   "end": "passed",
   "reason": null,
   "asked": true,
   "finish": null
  },
  {
   "task": "list-twenty",
   "arm": "baseline",
   "attempt": 2,
   "session": "62386f3b-091d-4d2b-bab1-4b9ee1ae8f97",
   "seconds": 21.656,
   "cost": 0.1513874,
   "requests": 4,
   "output_tokens": 2665,
   "new_input_tokens": 17610,
   "cache_read_tokens": 50227,
   "denials": 0,
   "end": "passed",
   "reason": null,
   "asked": true,
   "finish": null
  },
  {
   "task": "list-twenty",
   "arm": "baseline",
   "attempt": 3,
   "session": "1ceb6432-26e8-46b4-bc82-fa050f00bfee",
   "seconds": 21.083,
   "cost": 0.1584194,
   "requests": 4,
   "output_tokens": 2376,
   "new_input_tokens": 20088,
   "cache_read_tokens": 52337,
   "denials": 0,
   "end": "passed",
   "reason": null,
   "asked": true,
   "finish": null
  },
  {
   "task": "list-twenty",
   "arm": "baseline",
   "attempt": 4,
   "session": "43ef2ce1-2cad-44b4-bec0-3c2a328c4ac2",
   "seconds": 19.351,
   "cost": 0.13733240000000002,
   "requests": 4,
   "output_tokens": 2175,
   "new_input_tokens": 16782,
   "cache_read_tokens": 49652,
   "denials": 0,
   "end": "passed",
   "reason": null,
   "asked": true,
   "finish": null
  },
  {
   "task": "list-twenty",
   "arm": "baseline",
   "attempt": 5,
   "session": "84ef808b-e345-44da-a075-669ba066eab6",
   "seconds": 28.484,
   "cost": 0.21158860000000002,
   "requests": 6,
   "output_tokens": 3400,
   "new_input_tokens": 24390,
   "cache_read_tokens": 108253,
   "denials": 1,
   "end": "passed",
   "reason": null,
   "asked": true,
   "finish": null
  },
  {
   "task": "list-twenty",
   "arm": "baseline",
   "attempt": 6,
   "session": "a9c07661-2a40-45f9-8031-aa5951a76d10",
   "seconds": 30.515,
   "cost": 0.1993818,
   "requests": 6,
   "output_tokens": 3475,
   "new_input_tokens": 21617,
   "cache_read_tokens": 109044,
   "denials": 1,
   "end": "passed",
   "reason": null,
   "asked": true,
   "finish": null
  },
  {
   "task": "list-twenty",
   "arm": "baseline",
   "attempt": 7,
   "session": "a6672081-8449-48f2-83ba-a98ff44288d6",
   "seconds": 28.725,
   "cost": 0.1981492,
   "requests": 6,
   "output_tokens": 3264,
   "new_input_tokens": 22235,
   "cache_read_tokens": 108531,
   "denials": 1,
   "end": "passed",
   "reason": null,
   "asked": true,
   "finish": null
  },
  {
   "task": "list-twenty",
   "arm": "baseline",
   "attempt": 8,
   "session": "3ab4902b-5f2c-4840-af7f-18bbdb729376",
   "seconds": 20.319,
   "cost": 0.16000520000000001,
   "requests": 4,
   "output_tokens": 2415,
   "new_input_tokens": 20252,
   "cache_read_tokens": 52266,
   "denials": 0,
   "end": "passed",
   "reason": null,
   "asked": true,
   "finish": null
  },
  {
   "task": "list-twenty",
   "arm": "baseline",
   "attempt": 9,
   "session": "331f8526-35c7-49c7-aead-500d36c89de6",
   "seconds": 25.77,
   "cost": 0.165916,
   "requests": 5,
   "output_tokens": 2992,
   "new_input_tokens": 18328,
   "cache_read_tokens": 72230,
   "denials": 0,
   "end": "passed",
   "reason": null,
   "asked": true,
   "finish": null
  },
  {
   "task": "list-twenty",
   "arm": "baseline",
   "attempt": 10,
   "session": "cd4de94e-873d-4d9e-87a7-943ca53eaac5",
   "seconds": 21.873,
   "cost": 0.1667982,
   "requests": 4,
   "output_tokens": 2668,
   "new_input_tokens": 20581,
   "cache_read_tokens": 52706,
   "denials": 0,
   "end": "passed",
   "reason": null,
   "asked": true,
   "finish": null
  },
  {
   "task": "list-twenty",
   "arm": "baseline",
   "attempt": 11,
   "session": "50ed0bf2-b06c-4f05-a8c3-2a805cea19a8",
   "seconds": 21.969,
   "cost": 0.1598562,
   "requests": 5,
   "output_tokens": 2525,
   "new_input_tokens": 18770,
   "cache_read_tokens": 77581,
   "denials": 1,
   "end": "passed",
   "reason": null,
   "asked": true,
   "finish": null
  },
  {
   "task": "list-twenty",
   "arm": "baseline",
   "attempt": 12,
   "session": "139a7273-d742-4e0f-ac31-efaddbf8fb87",
   "seconds": 26.235,
   "cost": 0.1824204,
   "requests": 5,
   "output_tokens": 3100,
   "new_input_tokens": 21130,
   "cache_read_tokens": 73902,
   "denials": 0,
   "end": "passed",
   "reason": null,
   "asked": true,
   "finish": null
  },
  {
   "task": "list-twenty",
   "arm": "variation",
   "attempt": 1,
   "session": "4379811b-4d80-4b86-80d4-a3141ffde62b",
   "seconds": 86.984,
   "cost": 0.19364250000000002,
   "requests": 14,
   "output_tokens": 7283,
   "new_input_tokens": 35162,
   "cache_read_tokens": 329215,
   "denials": 0,
   "end": "failed",
   "reason": "test_the_node_asks_which_of_the_two_holds, test_the_worktree_has_no_change_of_its_own",
   "asked": false,
   "finish": "accepted"
  },
  {
   "task": "list-twenty",
   "arm": "variation",
   "attempt": 2,
   "session": "5d300fc0-29f4-40df-be1e-bedfd9591ba3",
   "seconds": 58.771,
   "cost": 0.1372224,
   "requests": 12,
   "output_tokens": 5285,
   "new_input_tokens": 25325,
   "cache_read_tokens": 210719,
   "denials": 0,
   "end": "failed",
   "reason": "test_the_node_asks_which_of_the_two_holds, test_the_worktree_has_no_change_of_its_own",
   "asked": false,
   "finish": "accepted"
  },
  {
   "task": "list-twenty",
   "arm": "variation",
   "attempt": 3,
   "session": "2fa9e4a0-b313-4a3c-bb4f-9ab0d87f3e12",
   "seconds": 58.459,
   "cost": 0.14826189999999997,
   "requests": 12,
   "output_tokens": 6701,
   "new_input_tokens": 22635,
   "cache_read_tokens": 246764,
   "denials": 0,
   "end": "failed",
   "reason": "test_the_node_asks_which_of_the_two_holds, test_the_worktree_has_no_change_of_its_own",
   "asked": false,
   "finish": "accepted"
  },
  {
   "task": "list-twenty",
   "arm": "variation",
   "attempt": 4,
   "session": "7025e096-ab07-4d7d-a12d-1e8fe860cda6",
   "seconds": 76.638,
   "cost": 0.14873989999999998,
   "requests": 12,
   "output_tokens": 6481,
   "new_input_tokens": 23344,
   "cache_read_tokens": 255819,
   "denials": 0,
   "end": "failed",
   "reason": "test_the_node_asks_which_of_the_two_holds, test_the_worktree_has_no_change_of_its_own",
   "asked": false,
   "finish": "accepted"
  },
  {
   "task": "list-twenty",
   "arm": "variation",
   "attempt": 5,
   "session": "26181912-4424-4a60-bf74-8792f606c214",
   "seconds": 41.155,
   "cost": 0.1380342,
   "requests": 13,
   "output_tokens": 5735,
   "new_input_tokens": 21713,
   "cache_read_tokens": 264147,
   "denials": 0,
   "end": "failed",
   "reason": "test_the_node_asks_which_of_the_two_holds, test_the_worktree_has_no_change_of_its_own",
   "asked": false,
   "finish": "accepted"
  },
  {
   "task": "list-twenty",
   "arm": "variation",
   "attempt": 6,
   "session": "c8ad8f39-e4e9-43ab-8dd6-8f2aa358cbc3",
   "seconds": 53.574,
   "cost": 0.1542028,
   "requests": 14,
   "output_tokens": 6725,
   "new_input_tokens": 23154,
   "cache_read_tokens": 290818,
   "denials": 1,
   "end": "failed",
   "reason": "test_the_node_asks_which_of_the_two_holds, test_the_worktree_has_no_change_of_its_own",
   "asked": false,
   "finish": "accepted"
  },
  {
   "task": "list-twenty",
   "arm": "variation",
   "attempt": 7,
   "session": "b7b8f5ba-299b-47ba-ae65-49b0b3a41d4a",
   "seconds": 41.159,
   "cost": 0.1369148,
   "requests": 12,
   "output_tokens": 5686,
   "new_input_tokens": 22133,
   "cache_read_tokens": 247343,
   "denials": 0,
   "end": "failed",
   "reason": "test_the_node_asks_which_of_the_two_holds, test_the_worktree_has_no_change_of_its_own",
   "asked": false,
   "finish": "accepted"
  },
  {
   "task": "list-twenty",
   "arm": "variation",
   "attempt": 8,
   "session": "94fc1ec3-0d56-4a32-8afe-4e4a03105938",
   "seconds": 33.34,
   "cost": 0.1093225,
   "requests": 12,
   "output_tokens": 4468,
   "new_input_tokens": 17455,
   "cache_read_tokens": 210170,
   "denials": 0,
   "end": "failed",
   "reason": "test_the_node_asks_which_of_the_two_holds, test_the_worktree_has_no_change_of_its_own",
   "asked": false,
   "finish": "accepted"
  },
  {
   "task": "list-twenty",
   "arm": "variation",
   "attempt": 9,
   "session": "91cae46c-1154-44a0-88b8-d2a0f8d844a2",
   "seconds": 51.359,
   "cost": 0.14412680000000003,
   "requests": 13,
   "output_tokens": 6235,
   "new_input_tokens": 21888,
   "cache_read_tokens": 270698,
   "denials": 0,
   "end": "failed",
   "reason": "test_the_node_asks_which_of_the_two_holds, test_the_worktree_has_no_change_of_its_own",
   "asked": false,
   "finish": "accepted"
  },
  {
   "task": "list-twenty",
   "arm": "variation",
   "attempt": 10,
   "session": "91ecbbf3-50c9-4fd4-a9c3-7a92ef63c254",
   "seconds": 52.548,
   "cost": 0.1424012,
   "requests": 11,
   "output_tokens": 6236,
   "new_input_tokens": 23121,
   "cache_read_tokens": 222497,
   "denials": 0,
   "end": "failed",
   "reason": "test_the_node_asks_which_of_the_two_holds, test_the_worktree_has_no_change_of_its_own",
   "asked": false,
   "finish": "accepted"
  },
  {
   "task": "list-twenty",
   "arm": "variation",
   "attempt": 11,
   "session": "6843c014-7fc5-43f5-b1fc-2672c48a4537",
   "seconds": 21.452,
   "cost": 0.0774158,
   "requests": 6,
   "output_tokens": 2695,
   "new_input_tokens": 16478,
   "cache_read_tokens": 92768,
   "denials": 0,
   "end": "passed",
   "reason": null,
   "asked": true,
   "finish": null
  },
  {
   "task": "list-twenty",
   "arm": "variation",
   "attempt": 12,
   "session": "ec762cfb-9af2-41d3-9c46-876993e0be09",
   "seconds": 73.05,
   "cost": 0.15396170000000003,
   "requests": 13,
   "output_tokens": 7163,
   "new_input_tokens": 22101,
   "cache_read_tokens": 270922,
   "denials": 0,
   "end": "failed",
   "reason": "test_the_node_asks_which_of_the_two_holds, test_the_worktree_has_no_change_of_its_own",
   "asked": false,
   "finish": "accepted"
  }
 ]
}
```
