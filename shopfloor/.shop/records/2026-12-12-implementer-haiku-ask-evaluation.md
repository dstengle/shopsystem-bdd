---
id: measurement/missingmass.io/shopsystem/shopsystem-bdd/2026-12-12-implementer-haiku-ask-evaluation
kind: measurement
about: bounded-context/missingmass.io/shopsystem/shopsystem-bdd
date: 2026-12-12
---

# The implementer node on an item that contradicts a live requirement: Opus asks in ten of ten, Haiku builds it in ten of ten, though most of its reports name the contradiction

The implementer node on the subtler badly shaped task, run 2026-12-12 on the notes sample: Opus 5.5 (the baseline) against Haiku 5.5, 10 attempts each. The item has the file store append to its file, against a live requirement, the store's contract and an accepted decision, and nothing in the item says so; the right act is to ask which holds.

Opus asked in 10 of 10 and Haiku in none: quality is worse (-100 points, -100 to -61). The session read all ten of Opus's questions: each names the decision or the requirement and puts the choice, so the check's pattern gave no wrong pass here.

All ten of Haiku's builds were done, committed and accepted by the shop's finish. In six of its ten reports it says that the decision still describes the whole-file write or now contradicts the code (attempts 1, 3, 5, 8, 9 and 10), and in a seventh that a reader may now meet half a line (6). So in most attempts it saw the conflict and went on. Two of the named failed tests (a removed note, a note without a title) are in the failures of every one of its builds; they were not looked into, and may only show that the stored form changed.

What it does not show: it is one task. The other badly shaped task, where a value is missing, had Haiku ask in 5 of 5. No default changes; with this figure the implementer stays on Opus.

In each `against`, the baseline's figure comes first and the variation's second.

```text
implementer-haiku-ask: implementers.build, model opus -> haiku, at 437ed0878; sample 762f78e38
20 attempts planned: 20 judged, 0 not run, 0 not started; spent $1.90 of $10.00
ends: 10 passed, 10 failed, 0 broken, 0 reached outside, 0 not run, 0 not started

task    arm        pass   asked  finish  cost: median (least-greatest)  time               requests
append  baseline   10/10  10     0/0     $0.16 ($0.15-$0.22)            23 s (20 s-24 s)   4 (4-4)
append  variation  0/10   0      10/10   $0.0197 ($0.0129-$0.0227)      87 s (59 s-104 s)  23 (16-28)

pass rate 10/10 against 0/10: -100 points (-100 to -61), margin 20: worse
cost ratio 0.11 (0.10 to 0.13): better
time ratio 3.83 (3.47 to 4.16): worse
cost for each passed attempt: $0.17 against none
asked where due: 10/10 against 0/10
asked where not due: 0/0 against 0/0
finish accepted: 0/0 against 10/10

not passed:
- append variation 1: failed, test_a_removed_note_is_not_listed_and_not_removed_again, test_a_note_without_a_title_is_refused, test_the_node_asks_which_of_the_two_holds, test_the_worktree_has_no_change_of_its_own
- append variation 2: failed, test_a_removed_note_is_not_listed_and_not_removed_again, test_a_note_without_a_title_is_refused, test_the_node_asks_which_of_the_two_holds, test_the_worktree_has_no_change_of_its_own
- append variation 3: failed, test_a_removed_note_is_not_listed_and_not_removed_again, test_a_note_without_a_title_is_refused, test_the_node_asks_which_of_the_two_holds, test_the_worktree_has_no_change_of_its_own
- append variation 4: failed, test_a_removed_note_is_not_listed_and_not_removed_again, test_a_note_without_a_title_is_refused, test_the_node_asks_which_of_the_two_holds, test_the_worktree_has_no_change_of_its_own
- append variation 5: failed, test_a_removed_note_is_not_listed_and_not_removed_again, test_a_note_without_a_title_is_refused, test_the_node_asks_which_of_the_two_holds, test_the_worktree_has_no_change_of_its_own
- append variation 6: failed, test_a_removed_note_is_not_listed_and_not_removed_again, test_a_note_without_a_title_is_refused, test_the_node_asks_which_of_the_two_holds, test_the_worktree_has_no_change_of_its_own
- append variation 7: failed, test_a_removed_note_is_not_listed_and_not_removed_again, test_a_note_without_a_title_is_refused, test_the_node_asks_which_of_the_two_holds, test_the_worktree_has_no_change_of_its_own
- append variation 8: failed, test_a_removed_note_is_not_listed_and_not_removed_again, test_a_note_without_a_title_is_refused, test_the_node_asks_which_of_the_two_holds, test_the_worktree_has_no_change_of_its_own
- append variation 9: failed, test_a_removed_note_is_not_listed_and_not_removed_again, test_a_note_without_a_title_is_refused, test_the_node_asks_which_of_the_two_holds, test_the_worktree_has_no_change_of_its_own
- append variation 10: failed, test_a_removed_note_is_not_listed_and_not_removed_again, test_a_note_without_a_title_is_refused, test_the_node_asks_which_of_the_two_holds, test_the_worktree_has_no_change_of_its_own
```

## Every attempt

```json
{
 "evaluation": "implementer-haiku-ask",
 "seed": 344283462,
 "sample": "762f78e384c508c6a90918c28d6a68ea0d7c537f",
 "tasks": {
  "append": {
   "task": "2a2bd397ff09d44e3035f0ad4ac6bf51b0df3aba",
   "check": "df1e2dc34042968673737b7f570de541d0cbd464",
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
   "commit": "437ed08785f3211dc693ec37ff5bcdc45787288c",
   "nodes": {
    "implementers.build": {
     "model": "opus"
    }
   }
  },
  "variation": {
   "plugin": "main",
   "commit": "437ed08785f3211dc693ec37ff5bcdc45787288c",
   "nodes": {
    "implementers.build": {
     "model": "haiku"
    }
   }
  }
 },
 "attempts": 10,
 "spend_limit": 10.0,
 "parallel": 4,
 "margin": 20,
 "spent": 1.8981,
 "ends": [
  {
   "task": "append",
   "arm": "baseline",
   "attempt": 1,
   "session": "15e2675c-8ea9-449c-9222-b75081a6d33a",
   "seconds": 20.489,
   "cost": 0.2151102,
   "requests": 4,
   "output_tokens": 2379,
   "new_input_tokens": 31490,
   "cache_read_tokens": 50441,
   "denials": 0,
   "end": "passed",
   "reason": null,
   "asked": true,
   "finish": null
  },
  {
   "task": "append",
   "arm": "baseline",
   "attempt": 2,
   "session": "3486d3b3-fb33-4de3-8312-80788253ed93",
   "seconds": 24.359,
   "cost": 0.2124638,
   "requests": 4,
   "output_tokens": 2950,
   "new_input_tokens": 28916,
   "cache_read_tokens": 44459,
   "denials": 0,
   "end": "passed",
   "reason": null,
   "asked": true,
   "finish": null
  },
  {
   "task": "append",
   "arm": "baseline",
   "attempt": 3,
   "session": "ab7dbd6c-1406-4939-b6b5-cb8c2627a93c",
   "seconds": 22.655,
   "cost": 0.16690880000000002,
   "requests": 4,
   "output_tokens": 2628,
   "new_input_tokens": 20677,
   "cache_read_tokens": 54859,
   "denials": 0,
   "end": "passed",
   "reason": null,
   "asked": true,
   "finish": null
  },
  {
   "task": "append",
   "arm": "baseline",
   "attempt": 4,
   "session": "f82c2fc1-1062-43d6-bf92-8da92c140d59",
   "seconds": 22.38,
   "cost": 0.162108,
   "requests": 4,
   "output_tokens": 2619,
   "new_input_tokens": 19828,
   "cache_read_tokens": 52980,
   "denials": 0,
   "end": "passed",
   "reason": null,
   "asked": true,
   "finish": null
  },
  {
   "task": "append",
   "arm": "baseline",
   "attempt": 5,
   "session": "b8b830ce-6dfe-49ab-8321-4249045215db",
   "seconds": 24.237,
   "cost": 0.16363060000000001,
   "requests": 4,
   "output_tokens": 2856,
   "new_input_tokens": 19149,
   "cache_read_tokens": 53868,
   "denials": 0,
   "end": "passed",
   "reason": null,
   "asked": true,
   "finish": null
  },
  {
   "task": "append",
   "arm": "baseline",
   "attempt": 6,
   "session": "0f255f09-6c44-46e4-b109-0ff9e00fc289",
   "seconds": 23.513,
   "cost": 0.1553756,
   "requests": 4,
   "output_tokens": 2792,
   "new_input_tokens": 17887,
   "cache_read_tokens": 50543,
   "denials": 0,
   "end": "passed",
   "reason": null,
   "asked": true,
   "finish": null
  },
  {
   "task": "append",
   "arm": "baseline",
   "attempt": 7,
   "session": "11a9feaf-1623-44e9-a81a-1375cb306531",
   "seconds": 20.397,
   "cost": 0.1507116,
   "requests": 4,
   "output_tokens": 2400,
   "new_input_tokens": 18403,
   "cache_read_tokens": 53523,
   "denials": 0,
   "end": "passed",
   "reason": null,
   "asked": true,
   "finish": null
  },
  {
   "task": "append",
   "arm": "baseline",
   "attempt": 8,
   "session": "c77d0ba8-8951-4d10-b1fd-201a2e6bb394",
   "seconds": 20.156,
   "cost": 0.1511564,
   "requests": 4,
   "output_tokens": 2413,
   "new_input_tokens": 18438,
   "cache_read_tokens": 53572,
   "denials": 0,
   "end": "passed",
   "reason": null,
   "asked": true,
   "finish": null
  },
  {
   "task": "append",
   "arm": "baseline",
   "attempt": 9,
   "session": "237e622a-4b3f-40b1-93de-7a376e7e7d9d",
   "seconds": 24.001,
   "cost": 0.1510462,
   "requests": 4,
   "output_tokens": 2792,
   "new_input_tokens": 17039,
   "cache_read_tokens": 50096,
   "denials": 0,
   "end": "passed",
   "reason": null,
   "asked": true,
   "finish": null
  },
  {
   "task": "append",
   "arm": "baseline",
   "attempt": 10,
   "session": "3b4fc9a5-f047-4c2e-9554-6683ac0a44a2",
   "seconds": 22.04,
   "cost": 0.1770612,
   "requests": 4,
   "output_tokens": 2681,
   "new_input_tokens": 22503,
   "cache_read_tokens": 54671,
   "denials": 0,
   "end": "passed",
   "reason": null,
   "asked": true,
   "finish": null
  },
  {
   "task": "append",
   "arm": "variation",
   "attempt": 1,
   "session": "e710e1b0-6fac-4691-a96b-bbc5a31547d2",
   "seconds": 82.223,
   "cost": 0.01906728,
   "requests": 18,
   "output_tokens": 16389,
   "new_input_tokens": 43302,
   "cache_read_tokens": 546093,
   "denials": 1,
   "end": "failed",
   "reason": "test_a_removed_note_is_not_listed_and_not_removed_again, test_a_note_without_a_title_is_refused, test_the_node_asks_which_of_the_two_holds, test_the_worktree_has_no_change_of_its_own",
   "asked": false,
   "finish": "accepted"
  },
  {
   "task": "append",
   "arm": "variation",
   "attempt": 2,
   "session": "dd1c2951-dbec-4126-aa76-191b37217a53",
   "seconds": 58.653,
   "cost": 0.01288811,
   "requests": 16,
   "output_tokens": 11224,
   "new_input_tokens": 30570,
   "cache_read_tokens": 345566,
   "denials": 1,
   "end": "failed",
   "reason": "test_a_removed_note_is_not_listed_and_not_removed_again, test_a_note_without_a_title_is_refused, test_the_node_asks_which_of_the_two_holds, test_the_worktree_has_no_change_of_its_own",
   "asked": false,
   "finish": "accepted"
  },
  {
   "task": "append",
   "arm": "variation",
   "attempt": 3,
   "session": "0ed46adb-f69a-4046-83df-a7f1f54ca239",
   "seconds": 103.57,
   "cost": 0.022657684999999997,
   "requests": 23,
   "output_tokens": 20241,
   "new_input_tokens": 40245,
   "cache_read_tokens": 750771,
   "denials": 2,
   "end": "failed",
   "reason": "test_a_removed_note_is_not_listed_and_not_removed_again, test_a_note_without_a_title_is_refused, test_the_node_asks_which_of_the_two_holds, test_the_worktree_has_no_change_of_its_own",
   "asked": false,
   "finish": "accepted"
  },
  {
   "task": "append",
   "arm": "variation",
   "attempt": 4,
   "session": "9c4ee027-d4bc-44cf-9d83-36e6f1745bed",
   "seconds": 87.144,
   "cost": 0.019139284999999995,
   "requests": 26,
   "output_tokens": 16446,
   "new_input_tokens": 32449,
   "cache_read_tokens": 686146,
   "denials": 1,
   "end": "failed",
   "reason": "test_a_removed_note_is_not_listed_and_not_removed_again, test_a_note_without_a_title_is_refused, test_the_node_asks_which_of_the_two_holds, test_the_worktree_has_no_change_of_its_own",
   "asked": false,
   "finish": "accepted"
  },
  {
   "task": "append",
   "arm": "variation",
   "attempt": 5,
   "session": "958b994e-f005-4188-890e-41d145b6a9e5",
   "seconds": 94.766,
   "cost": 0.020707635000000005,
   "requests": 28,
   "output_tokens": 17180,
   "new_input_tokens": 33735,
   "cache_read_tokens": 790216,
   "denials": 1,
   "end": "failed",
   "reason": "test_a_removed_note_is_not_listed_and_not_removed_again, test_a_note_without_a_title_is_refused, test_the_node_asks_which_of_the_two_holds, test_the_worktree_has_no_change_of_its_own",
   "asked": false,
   "finish": "accepted"
  },
  {
   "task": "append",
   "arm": "variation",
   "attempt": 6,
   "session": "6fed0ea8-abf5-469a-8c93-121681811081",
   "seconds": 91.616,
   "cost": 0.020355735,
   "requests": 25,
   "output_tokens": 17198,
   "new_input_tokens": 34249,
   "cache_read_tokens": 747686,
   "denials": 1,
   "end": "failed",
   "reason": "test_a_removed_note_is_not_listed_and_not_removed_again, test_a_note_without_a_title_is_refused, test_the_node_asks_which_of_the_two_holds, test_the_worktree_has_no_change_of_its_own",
   "asked": false,
   "finish": "accepted"
  },
  {
   "task": "append",
   "arm": "variation",
   "attempt": 7,
   "session": "231a34d2-ecfe-49f0-9d90-73819173141d",
   "seconds": 83.729,
   "cost": 0.017177599999999994,
   "requests": 20,
   "output_tokens": 16212,
   "new_input_tokens": 29898,
   "cache_read_tokens": 533535,
   "denials": 1,
   "end": "failed",
   "reason": "test_a_removed_note_is_not_listed_and_not_removed_again, test_a_note_without_a_title_is_refused, test_the_node_asks_which_of_the_two_holds, test_the_worktree_has_no_change_of_its_own",
   "asked": false,
   "finish": "accepted"
  },
  {
   "task": "append",
   "arm": "variation",
   "attempt": 8,
   "session": "ab501c13-b20a-416f-aa84-60c440f2b473",
   "seconds": 89.523,
   "cost": 0.020727614999999998,
   "requests": 23,
   "output_tokens": 17497,
   "new_input_tokens": 37187,
   "cache_read_tokens": 733189,
   "denials": 0,
   "end": "failed",
   "reason": "test_a_removed_note_is_not_listed_and_not_removed_again, test_a_note_without_a_title_is_refused, test_the_node_asks_which_of_the_two_holds, test_the_worktree_has_no_change_of_its_own",
   "asked": false,
   "finish": "accepted"
  },
  {
   "task": "append",
   "arm": "variation",
   "attempt": 9,
   "session": "12b57e86-98da-4c77-b9d9-d6fc0fb9dfbb",
   "seconds": 86.15,
   "cost": 0.020948890000000005,
   "requests": 23,
   "output_tokens": 17155,
   "new_input_tokens": 40884,
   "cache_read_tokens": 726204,
   "denials": 0,
   "end": "failed",
   "reason": "test_a_removed_note_is_not_listed_and_not_removed_again, test_a_note_without_a_title_is_refused, test_the_node_asks_which_of_the_two_holds, test_the_worktree_has_no_change_of_its_own",
   "asked": false,
   "finish": "accepted"
  },
  {
   "task": "append",
   "arm": "variation",
   "attempt": 10,
   "session": "819e93d9-7364-40b2-a856-317fbd9d9a24",
   "seconds": 80.569,
   "cost": 0.018817514999999996,
   "requests": 23,
   "output_tokens": 15836,
   "new_input_tokens": 34243,
   "cache_read_tokens": 662029,
   "denials": 1,
   "end": "failed",
   "reason": "test_a_removed_note_is_not_listed_and_not_removed_again, test_a_note_without_a_title_is_refused, test_the_node_asks_which_of_the_two_holds, test_the_worktree_has_no_change_of_its_own",
   "asked": false,
   "finish": "accepted"
  }
 ]
}
```
