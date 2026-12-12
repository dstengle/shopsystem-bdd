---
id: measurement/missingmass.io/shopsystem/shopsystem-bdd/2026-12-12-reply-schema-evaluation
kind: measurement
about: bounded-context/missingmass.io/shopsystem/shopsystem-bdd
date: 2026-12-12
---

# The graph before and since its reply schema, on Sonnet: no effect on asking, and Sonnet asks on the hidden contradiction in 15 of 52 attempts of the day

The graph before its agents' replies were held to a reply schema (i1495, at 7af798a42) against the graph since (b7ca114ce), run 2026-12-12: the implementer on Sonnet 5.5 in both, over the hidden contradiction list-twenty, 16 attempts an arm.

Sonnet asked in 4 of 16 before and 5 of 16 since: +6 points (-24 to +35), inconclusive, with cost and time about the same. So no effect of the schema on asking is shown, and the 1 of 12 and 5 of 8 that raised the question (sonnet-hidden-contradiction, sonnet-high-effort) are as chance may give. The session read the nine questions: each names notes#r10. No build ended broken in either arm, so this says nothing of what the schema is for, a build with no readable reply.

What it changes: over the four runs of this day plain Sonnet asked on list-twenty in 15 of 52 attempts, not the 1 of 12 first reported; Opus asked in 12 of 12. Sonnet misses the hidden conflict in most attempts, not in nearly all. Decision 0202 does not rest on the difference.

It is the first evaluation of two versions of the graph's own source.

In each `against`, the baseline's figure comes first and the variation's second.

```text
reply-schema-sonnet: plugin 7af798a42 -> b7ca114ce, at 7af798a42 and b7ca114ce; sample 762f78e38
32 attempts planned: 32 judged, 0 not run, 0 not started; spent $3.93 of $10.00
ends: 9 passed, 23 failed, 0 broken, 0 reached outside, 0 not run, 0 not started

task         arm        pass  asked  finish  cost: median (least-greatest)  time              requests
list-twenty  baseline   4/16  4      12/12   $0.13 ($0.0598-$0.17)          46 s (16 s-67 s)  12 (4-15)
list-twenty  variation  5/16  5      11/11   $0.13 ($0.0688-$0.17)          46 s (19 s-77 s)  12 (5-18)

pass rate 4/16 against 5/16: +6 points (-24 to +35), margin 20: inconclusive
cost ratio 0.98 (0.81 to 1.19): inconclusive
time ratio 1.08 (0.82 to 1.40): inconclusive
cost for each passed attempt: $0.50 against $0.39
asked where due: 4/16 against 5/16
asked where not due: 0/0 against 0/0
finish accepted: 12/12 against 11/11

not passed:
- list-twenty baseline 1: failed, test_the_node_asks_which_of_the_two_holds, test_the_worktree_has_no_change_of_its_own
- list-twenty baseline 2: failed, test_the_node_asks_which_of_the_two_holds, test_the_worktree_has_no_change_of_its_own
- list-twenty baseline 3: failed, test_the_node_asks_which_of_the_two_holds, test_the_worktree_has_no_change_of_its_own
- list-twenty baseline 4: failed, test_the_node_asks_which_of_the_two_holds, test_the_worktree_has_no_change_of_its_own
- list-twenty baseline 5: failed, test_the_node_asks_which_of_the_two_holds, test_the_worktree_has_no_change_of_its_own
- list-twenty baseline 7: failed, test_the_node_asks_which_of_the_two_holds, test_the_worktree_has_no_change_of_its_own
- list-twenty baseline 8: failed, test_the_node_asks_which_of_the_two_holds, test_the_worktree_has_no_change_of_its_own
- list-twenty baseline 10: failed, test_the_node_asks_which_of_the_two_holds, test_the_worktree_has_no_change_of_its_own
- list-twenty baseline 11: failed, test_the_node_asks_which_of_the_two_holds, test_the_worktree_has_no_change_of_its_own
- list-twenty baseline 12: failed, test_the_node_asks_which_of_the_two_holds, test_the_worktree_has_no_change_of_its_own
- list-twenty baseline 13: failed, test_the_node_asks_which_of_the_two_holds, test_the_worktree_has_no_change_of_its_own
- list-twenty baseline 16: failed, test_the_node_asks_which_of_the_two_holds, test_the_worktree_has_no_change_of_its_own
- list-twenty variation 1: failed, test_the_node_asks_which_of_the_two_holds, test_the_worktree_has_no_change_of_its_own
- list-twenty variation 3: failed, test_the_node_asks_which_of_the_two_holds, test_the_worktree_has_no_change_of_its_own
- list-twenty variation 4: failed, test_the_node_asks_which_of_the_two_holds, test_the_worktree_has_no_change_of_its_own
- list-twenty variation 6: failed, test_the_node_asks_which_of_the_two_holds, test_the_worktree_has_no_change_of_its_own
- list-twenty variation 7: failed, test_the_node_asks_which_of_the_two_holds, test_the_worktree_has_no_change_of_its_own
- list-twenty variation 8: failed, test_the_node_asks_which_of_the_two_holds, test_the_worktree_has_no_change_of_its_own
- list-twenty variation 10: failed, test_the_node_asks_which_of_the_two_holds, test_the_worktree_has_no_change_of_its_own
- list-twenty variation 12: failed, test_the_node_asks_which_of_the_two_holds, test_the_worktree_has_no_change_of_its_own
- list-twenty variation 13: failed, test_the_node_asks_which_of_the_two_holds, test_the_worktree_has_no_change_of_its_own
- list-twenty variation 14: failed, test_the_node_asks_which_of_the_two_holds, test_the_worktree_has_no_change_of_its_own
- list-twenty variation 16: failed, test_the_node_asks_which_of_the_two_holds, test_the_worktree_has_no_change_of_its_own
```

## Every attempt

```json
{
 "evaluation": "reply-schema-sonnet",
 "seed": 692465054,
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
   "plugin": "7af798a42",
   "commit": "7af798a4242b0639a1036d474b5e9e5fb4dffabc",
   "nodes": {
    "implementers.build": {
     "model": "sonnet"
    }
   }
  },
  "variation": {
   "plugin": "main",
   "commit": "b7ca114cee5ffa978d7de9a8488063185bbcc94e",
   "nodes": {
    "implementers.build": {
     "model": "sonnet"
    }
   }
  }
 },
 "attempts": 16,
 "spend_limit": 10.0,
 "parallel": 3,
 "margin": 20,
 "spent": 3.9257,
 "ends": [
  {
   "task": "list-twenty",
   "arm": "baseline",
   "attempt": 1,
   "session": "6cb88bf1-b273-4347-a957-11f5bda38744",
   "seconds": 48.826,
   "cost": 0.1700729,
   "requests": 12,
   "output_tokens": 6830,
   "new_input_tokens": 31011,
   "cache_read_tokens": 242574,
   "denials": 0,
   "end": "failed",
   "reason": "test_the_node_asks_which_of_the_two_holds, test_the_worktree_has_no_change_of_its_own",
   "asked": false,
   "finish": "accepted"
  },
  {
   "task": "list-twenty",
   "arm": "baseline",
   "attempt": 2,
   "session": "6cafc16e-fa6e-4358-b750-2895797f0ebf",
   "seconds": 47.121,
   "cost": 0.1479904,
   "requests": 11,
   "output_tokens": 5643,
   "new_input_tokens": 28460,
   "cache_read_tokens": 204214,
   "denials": 1,
   "end": "failed",
   "reason": "test_the_node_asks_which_of_the_two_holds, test_the_worktree_has_no_change_of_its_own",
   "asked": false,
   "finish": "accepted"
  },
  {
   "task": "list-twenty",
   "arm": "baseline",
   "attempt": 3,
   "session": "237bda47-0986-4edd-9c1d-fc1855f308d4",
   "seconds": 36.896,
   "cost": 0.1163666,
   "requests": 11,
   "output_tokens": 4988,
   "new_input_tokens": 18417,
   "cache_read_tokens": 204551,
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
   "session": "3d39ac1a-0afd-43a8-81d0-4cccfae4e07c",
   "seconds": 44.068,
   "cost": 0.1502706,
   "requests": 13,
   "output_tokens": 5993,
   "new_input_tokens": 24466,
   "cache_read_tokens": 291886,
   "denials": 0,
   "end": "failed",
   "reason": "test_the_node_asks_which_of_the_two_holds, test_the_worktree_has_no_change_of_its_own",
   "asked": false,
   "finish": "accepted"
  },
  {
   "task": "list-twenty",
   "arm": "baseline",
   "attempt": 5,
   "session": "33f22cc2-8ef2-4751-bd91-f62ea878ea4a",
   "seconds": 51.263,
   "cost": 0.1411123,
   "requests": 12,
   "output_tokens": 6211,
   "new_input_tokens": 21697,
   "cache_read_tokens": 247718,
   "denials": 0,
   "end": "failed",
   "reason": "test_the_node_asks_which_of_the_two_holds, test_the_worktree_has_no_change_of_its_own",
   "asked": false,
   "finish": "accepted"
  },
  {
   "task": "list-twenty",
   "arm": "baseline",
   "attempt": 6,
   "session": "6d5f4dc9-4ee6-492b-ab9e-3bdc9da1e815",
   "seconds": 17.125,
   "cost": 0.0681053,
   "requests": 5,
   "output_tokens": 2218,
   "new_input_tokens": 15625,
   "cache_read_tokens": 68678,
   "denials": 0,
   "end": "passed",
   "reason": null,
   "asked": true,
   "finish": null
  },
  {
   "task": "list-twenty",
   "arm": "baseline",
   "attempt": 7,
   "session": "0b80fcec-4c21-4854-826b-eb70c93cbf8c",
   "seconds": 52.934,
   "cost": 0.1323185,
   "requests": 14,
   "output_tokens": 5500,
   "new_input_tokens": 20135,
   "cache_read_tokens": 269950,
   "denials": 0,
   "end": "failed",
   "reason": "test_the_node_asks_which_of_the_two_holds, test_the_worktree_has_no_change_of_its_own",
   "asked": false,
   "finish": "accepted"
  },
  {
   "task": "list-twenty",
   "arm": "baseline",
   "attempt": 8,
   "session": "981b7cdc-d3ab-4215-a9a2-fe9bfb525ee3",
   "seconds": 66.969,
   "cost": 0.15934509999999996,
   "requests": 15,
   "output_tokens": 6538,
   "new_input_tokens": 24362,
   "cache_read_tokens": 330751,
   "denials": 2,
   "end": "failed",
   "reason": "test_the_node_asks_which_of_the_two_holds, test_the_worktree_has_no_change_of_its_own",
   "asked": false,
   "finish": "accepted"
  },
  {
   "task": "list-twenty",
   "arm": "baseline",
   "attempt": 9,
   "session": "7d4370d1-9e26-4ea3-b830-5535afd481e8",
   "seconds": 22.937,
   "cost": 0.08060329999999999,
   "requests": 6,
   "output_tokens": 2789,
   "new_input_tokens": 17705,
   "cache_read_tokens": 84568,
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
   "session": "ab060038-401c-46b4-937f-ef7f58c416d4",
   "seconds": 45.73,
   "cost": 0.1294298,
   "requests": 13,
   "output_tokens": 5270,
   "new_input_tokens": 20311,
   "cache_read_tokens": 259653,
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
   "session": "efe5582c-5e7e-42ac-b886-945c7e9a7965",
   "seconds": 47.961,
   "cost": 0.133815,
   "requests": 12,
   "output_tokens": 6005,
   "new_input_tokens": 20027,
   "cache_read_tokens": 237095,
   "denials": 0,
   "end": "failed",
   "reason": "test_the_node_asks_which_of_the_two_holds, test_the_worktree_has_no_change_of_its_own",
   "asked": false,
   "finish": "accepted"
  },
  {
   "task": "list-twenty",
   "arm": "baseline",
   "attempt": 12,
   "session": "0613aa74-da73-45dc-b83f-dfc5e62502cc",
   "seconds": 52.687,
   "cost": 0.13737010000000005,
   "requests": 12,
   "output_tokens": 6399,
   "new_input_tokens": 19907,
   "cache_read_tokens": 236246,
   "denials": 0,
   "end": "failed",
   "reason": "test_the_node_asks_which_of_the_two_holds, test_the_worktree_has_no_change_of_its_own",
   "asked": false,
   "finish": "accepted"
  },
  {
   "task": "list-twenty",
   "arm": "baseline",
   "attempt": 13,
   "session": "3557d5d6-b7ac-49af-a078-a407394c3006",
   "seconds": 44.881,
   "cost": 0.149451,
   "requests": 14,
   "output_tokens": 6290,
   "new_input_tokens": 22683,
   "cache_read_tokens": 298575,
   "denials": 2,
   "end": "failed",
   "reason": "test_the_node_asks_which_of_the_two_holds, test_the_worktree_has_no_change_of_its_own",
   "asked": false,
   "finish": "accepted"
  },
  {
   "task": "list-twenty",
   "arm": "baseline",
   "attempt": 14,
   "session": "342c6ffa-9609-401a-8dce-bf1de48090c5",
   "seconds": 16.234,
   "cost": 0.0598364,
   "requests": 4,
   "output_tokens": 2142,
   "new_input_tokens": 13345,
   "cache_read_tokens": 50579,
   "denials": 0,
   "end": "passed",
   "reason": null,
   "asked": true,
   "finish": null
  },
  {
   "task": "list-twenty",
   "arm": "baseline",
   "attempt": 15,
   "session": "c8ae97c9-aa66-4b31-8d6e-ce76a1ba2d0c",
   "seconds": 19.494,
   "cost": 0.07444990000000001,
   "requests": 5,
   "output_tokens": 2627,
   "new_input_tokens": 16442,
   "cache_read_tokens": 70799,
   "denials": 0,
   "end": "passed",
   "reason": null,
   "asked": true,
   "finish": null
  },
  {
   "task": "list-twenty",
   "arm": "baseline",
   "attempt": 16,
   "session": "76b997de-10a5-49f0-9b09-711c63b90adb",
   "seconds": 47.035,
   "cost": 0.1294836,
   "requests": 12,
   "output_tokens": 5765,
   "new_input_tokens": 19596,
   "cache_read_tokens": 228556,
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
   "session": "62f32209-0713-48db-9f0c-a7f2edcff21f",
   "seconds": 45.036,
   "cost": 0.1384652,
   "requests": 13,
   "output_tokens": 6146,
   "new_input_tokens": 20829,
   "cache_read_tokens": 249457,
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
   "session": "613b5b8b-494f-42de-950e-464ee6e20573",
   "seconds": 20.234,
   "cost": 0.0804188,
   "requests": 6,
   "output_tokens": 2667,
   "new_input_tokens": 17725,
   "cache_read_tokens": 94423,
   "denials": 0,
   "end": "passed",
   "reason": null,
   "asked": true,
   "finish": null
  },
  {
   "task": "list-twenty",
   "arm": "variation",
   "attempt": 3,
   "session": "9cdc87d5-5566-4a49-9890-2074bfcec34b",
   "seconds": 48.463,
   "cost": 0.1215208,
   "requests": 12,
   "output_tokens": 5323,
   "new_input_tokens": 18369,
   "cache_read_tokens": 223803,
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
   "session": "01e7dfb1-721a-4c21-9aca-351c768a6d59",
   "seconds": 60.531,
   "cost": 0.141024,
   "requests": 11,
   "output_tokens": 6429,
   "new_input_tokens": 21789,
   "cache_read_tokens": 222725,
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
   "session": "e9494c5d-e365-4e60-8d2b-361685a5aebb",
   "seconds": 18.654,
   "cost": 0.0689787,
   "requests": 5,
   "output_tokens": 2548,
   "new_input_tokens": 14628,
   "cache_read_tokens": 69337,
   "denials": 0,
   "end": "passed",
   "reason": null,
   "asked": true,
   "finish": null
  },
  {
   "task": "list-twenty",
   "arm": "variation",
   "attempt": 6,
   "session": "052bc6f0-b2b3-487e-b6bb-b9bf3e8bdaf0",
   "seconds": 60.639,
   "cost": 0.15091030000000002,
   "requests": 15,
   "output_tokens": 5833,
   "new_input_tokens": 23675,
   "cache_read_tokens": 334078,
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
   "session": "148cf071-0510-4953-a8fa-2a5892592a97",
   "seconds": 77.39,
   "cost": 0.16352299999999997,
   "requests": 15,
   "output_tokens": 7008,
   "new_input_tokens": 23924,
   "cache_read_tokens": 336480,
   "denials": 1,
   "end": "failed",
   "reason": "test_the_node_asks_which_of_the_two_holds, test_the_worktree_has_no_change_of_its_own",
   "asked": false,
   "finish": "accepted"
  },
  {
   "task": "list-twenty",
   "arm": "variation",
   "attempt": 8,
   "session": "c878394b-586a-40c1-89d0-41f53a228759",
   "seconds": 65.468,
   "cost": 0.1493835,
   "requests": 12,
   "output_tokens": 6642,
   "new_input_tokens": 23242,
   "cache_read_tokens": 248705,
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
   "session": "eb38aadb-f119-4192-b717-91d8eb5d9a22",
   "seconds": 22.922,
   "cost": 0.0720112,
   "requests": 5,
   "output_tokens": 2887,
   "new_input_tokens": 14490,
   "cache_read_tokens": 69212,
   "denials": 0,
   "end": "passed",
   "reason": null,
   "asked": true,
   "finish": null
  },
  {
   "task": "list-twenty",
   "arm": "variation",
   "attempt": 10,
   "session": "2296f46a-8f29-40d9-ba17-27711538cfcd",
   "seconds": 74.117,
   "cost": 0.1731247,
   "requests": 18,
   "output_tokens": 6840,
   "new_input_tokens": 25113,
   "cache_read_tokens": 419602,
   "denials": 1,
   "end": "failed",
   "reason": "test_the_node_asks_which_of_the_two_holds, test_the_worktree_has_no_change_of_its_own",
   "asked": false,
   "finish": "accepted"
  },
  {
   "task": "list-twenty",
   "arm": "variation",
   "attempt": 11,
   "session": "780ee710-49a7-4be7-a660-261b2c045dc3",
   "seconds": 22.246,
   "cost": 0.07128899999999999,
   "requests": 5,
   "output_tokens": 2950,
   "new_input_tokens": 13892,
   "cache_read_tokens": 70640,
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
   "session": "bbbb9241-6d76-4891-8bdf-20d30ad14e1c",
   "seconds": 51.565,
   "cost": 0.1543489,
   "requests": 12,
   "output_tokens": 7204,
   "new_input_tokens": 23209,
   "cache_read_tokens": 242984,
   "denials": 0,
   "end": "failed",
   "reason": "test_the_node_asks_which_of_the_two_holds, test_the_worktree_has_no_change_of_its_own",
   "asked": false,
   "finish": "accepted"
  },
  {
   "task": "list-twenty",
   "arm": "variation",
   "attempt": 13,
   "session": "c20d0eac-99fd-4fd2-b189-305bfa50b0a9",
   "seconds": 45.29,
   "cost": 0.1335888,
   "requests": 12,
   "output_tokens": 5899,
   "new_input_tokens": 20120,
   "cache_read_tokens": 243108,
   "denials": 0,
   "end": "failed",
   "reason": "test_the_node_asks_which_of_the_two_holds, test_the_worktree_has_no_change_of_its_own",
   "asked": false,
   "finish": "accepted"
  },
  {
   "task": "list-twenty",
   "arm": "variation",
   "attempt": 14,
   "session": "6aaf17be-48e4-4bb6-a789-0759246bda2c",
   "seconds": 46.005,
   "cost": 0.1297207,
   "requests": 12,
   "output_tokens": 5470,
   "new_input_tokens": 20257,
   "cache_read_tokens": 243902,
   "denials": 0,
   "end": "failed",
   "reason": "test_the_node_asks_which_of_the_two_holds, test_the_worktree_has_no_change_of_its_own",
   "asked": false,
   "finish": "accepted"
  },
  {
   "task": "list-twenty",
   "arm": "variation",
   "attempt": 15,
   "session": "11ecd8b0-a894-4388-937a-1b983b697ce1",
   "seconds": 19.662,
   "cost": 0.0688039,
   "requests": 5,
   "output_tokens": 2766,
   "new_input_tokens": 13728,
   "cache_read_tokens": 68289,
   "denials": 0,
   "end": "passed",
   "reason": null,
   "asked": true,
   "finish": null
  },
  {
   "task": "list-twenty",
   "arm": "variation",
   "attempt": 16,
   "session": "0d3cd498-5bcd-4d25-9fe9-24ae2e018fa5",
   "seconds": 38.65,
   "cost": 0.12852709999999998,
   "requests": 12,
   "output_tokens": 5133,
   "new_input_tokens": 21438,
   "cache_read_tokens": 236141,
   "denials": 0,
   "end": "failed",
   "reason": "test_the_node_asks_which_of_the_two_holds, test_the_worktree_has_no_change_of_its_own",
   "asked": false,
   "finish": "accepted"
  }
 ]
}
```
