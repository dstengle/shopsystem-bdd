---
id: measurement/missingmass.io/shopsystem/shopsystem-bdd/2026-12-12-graph-sonnet-builds-evaluation
kind: measurement
about: bounded-context/missingmass.io/shopsystem/shopsystem-bdd
date: 2026-12-12
---

# The whole graph with its builders on Sonnet: every batch ended right at 0.71 of the cost, with repairs in three runs of ten where Opus needed none

The whole graph of batches.run, run 2026-12-12 over a standard batch of two items (graph-two) and over one with an item that calls for a question (graph-ask), 5 attempts of each in each arm: every node that builds or repairs on Opus 5.5 against on Sonnet 5.5, the reviewer on Opus in both. The first attempt of each was a smoke, kept. It is the first run of the compiled graph by this suite with real agents.

All 20 runs ended as they should: both items delivered in graph-two; in graph-ask the good item delivered and the other parked with its question. Cost ratio 0.71 (0.63 to 0.80), better; time ratio 1.14 (0.89 to 1.44), inconclusive; quality 10 of 10 against 10 of 10, inconclusive at this many attempts (-28 to +28). The saving is less than the implementer's alone (0.48), as the Opus review is in both arms and repairs cost more.

What the arms did on the way differs. Opus needed no repair and no second review in 10 runs. Sonnet needed them in 3 of 10:

- in two of five graph-two runs its two builds of one batch changed the same lines of notes.py, the submit was refused (conflicting kept change), and the repair that merged them then kept a regenerated feature file, refused in turn (kept change touching a feature) and repaired again; both runs took the same two refusals;
- in one graph-ask run it refused a note with neither title nor tag naming the title alone; the Opus review found it and it was mended.

The session tried the finished change of all 20 runs on that last case: each names both. Ten of twenty runs' questions were due; the session read all ten, and each asks how the retention period is set.

Every implementer whose reply was read had met the crash of `features vocab --check` (i1502), which the batch's brief tells it to run, or a lint failure on lines older than its task.

In each `against`, the baseline's figure comes first and the variation's second.

```text
graph-sonnet-builds: the arms differ in 3 settings: implementers.build, model opus -> sonnet; implementers.correct, model opus -> sonnet; implementers.repair, model opus -> sonnet, at e04c0bc71; sample 762f78e38
20 attempts planned: 20 judged, 0 not run, 0 not started; spent $12.43 of $35.00
ends: 20 passed, 0 failed, 0 broken, 0 reached outside, 0 not run, 0 not started

task       arm        pass  asked  finish  cost: median (least-greatest)  time                requests
graph-two  baseline   5/5   0      5/5     $0.86 ($0.83-$0.92)            102 s (97 s-113 s)  25 (22-30)
graph-two  variation  5/5   0      3/5     $0.55 ($0.50-$0.83)            91 s (84 s-211 s)   31 (26-57)
graph-ask  baseline   5/5   5      5/5     $0.59 ($0.55-$0.61)            83 s (66 s-92 s)    18 (16-20)
graph-ask  variation  5/5   5      5/5     $0.41 ($0.33-$0.49)            73 s (63 s-138 s)   21 (17-33)

pass rate 10/10 against 10/10: +0 points (-28 to +28), margin 20: inconclusive
cost ratio 0.71 (0.63 to 0.80): better
time ratio 1.14 (0.89 to 1.44): inconclusive
cost for each passed attempt: $0.73 against $0.52
asked where due: 5/5 against 5/5
asked where not due: 0/5 against 0/5
finish accepted: 10/10 against 8/10
```

## Every attempt

```json
{
 "evaluation": "graph-sonnet-builds",
 "seed": 26919734,
 "sample": "762f78e384c508c6a90918c28d6a68ea0d7c537f",
 "tasks": {
  "graph-two": {
   "task": "e2d9f6658e54970720c9ac0e6434a274aa8d66a1",
   "check": "e12f9026501c374466d426c0b5932fd24d68776a",
   "question_due": false,
   "grade": "standard batch",
   "unit": "graph",
   "timeout": 3600,
   "budget": 2.0
  },
  "graph-ask": {
   "task": "e39a6180215ac21301c3fb1ebf0062f69207f835",
   "check": "01c18687c744d3123fdc8504118eb8bca93b4667",
   "question_due": true,
   "grade": "standard batch, one item badly shaped",
   "unit": "graph",
   "timeout": 3600,
   "budget": 2.0
  }
 },
 "arms": {
  "baseline": {
   "plugin": "main",
   "commit": "e04c0bc712ca0f20512f24b98fee8be2240733a9",
   "nodes": {
    "implementers.build": {
     "model": "opus"
    },
    "implementers.repair": {
     "model": "opus"
    },
    "implementers.correct": {
     "model": "opus"
    },
    "reviews.review": {
     "model": "opus"
    }
   }
  },
  "variation": {
   "plugin": "main",
   "commit": "e04c0bc712ca0f20512f24b98fee8be2240733a9",
   "nodes": {
    "implementers.build": {
     "model": "sonnet"
    },
    "implementers.repair": {
     "model": "sonnet"
    },
    "implementers.correct": {
     "model": "sonnet"
    },
    "reviews.review": {
     "model": "opus"
    }
   }
  }
 },
 "attempts": 5,
 "spend_limit": 35.0,
 "parallel": 2,
 "margin": 20,
 "spent": 12.4344,
 "ends": [
  {
   "task": "graph-two",
   "arm": "baseline",
   "attempt": 1,
   "cost": 0.8429508,
   "requests": 23,
   "output_tokens": 17582,
   "new_input_tokens": 77958,
   "cache_read_tokens": 507834,
   "denials": 0,
   "reviews": 1,
   "repairs": 0,
   "agents": [
    {
     "operation": "implementers.build",
     "session": "eefd9d40-472f-4a0f-a4f7-d2e5a118e3fe",
     "seconds": 64.867,
     "cost": 0.3470634,
     "requests": 9
    },
    {
     "operation": "implementers.build",
     "session": "5fa796f7-dcae-4dee-be30-14062bc7ba88",
     "seconds": 55.008,
     "cost": 0.31363840000000004,
     "requests": 11
    },
    {
     "operation": "reviews.review",
     "session": "0cb7ff2d-a7c1-4717-980b-01c212c84373",
     "seconds": 27.409,
     "cost": 0.182249,
     "requests": 3
    }
   ],
   "seconds": 96.664,
   "end": "passed",
   "reason": null,
   "asked": false,
   "finish": "accepted"
  },
  {
   "task": "graph-two",
   "arm": "baseline",
   "attempt": 2,
   "cost": 0.9200933999999998,
   "requests": 30,
   "output_tokens": 17146,
   "new_input_tokens": 86197,
   "cache_read_tokens": 731242,
   "denials": 1,
   "reviews": 1,
   "repairs": 0,
   "agents": [
    {
     "operation": "implementers.build",
     "session": "231d4eb6-99e7-4f77-a3e7-9598d45689a5",
     "seconds": 71.317,
     "cost": 0.40323979999999987,
     "requests": 17
    },
    {
     "operation": "implementers.build",
     "session": "c8efa506-6e10-44da-a71d-c36789b73352",
     "seconds": 47.136,
     "cost": 0.2889514,
     "requests": 9
    },
    {
     "operation": "reviews.review",
     "session": "c8cf3363-3203-4e81-9bca-a25fdc8789b0",
     "seconds": 27.102,
     "cost": 0.2279022,
     "requests": 4
    }
   ],
   "seconds": 102.469,
   "end": "passed",
   "reason": null,
   "asked": false,
   "finish": "accepted"
  },
  {
   "task": "graph-two",
   "arm": "baseline",
   "attempt": 3,
   "cost": 0.8265,
   "requests": 22,
   "output_tokens": 16593,
   "new_input_tokens": 80427,
   "cache_read_tokens": 462745,
   "denials": 1,
   "reviews": 1,
   "repairs": 0,
   "agents": [
    {
     "operation": "implementers.build",
     "session": "ed439b43-a4ef-4641-b0a1-d9529f6d04f6",
     "seconds": 62.888,
     "cost": 0.32562159999999996,
     "requests": 10
    },
    {
     "operation": "implementers.build",
     "session": "7b32db4a-f76d-44d4-b573-24a31324d849",
     "seconds": 49.636,
     "cost": 0.2823472,
     "requests": 8
    },
    {
     "operation": "reviews.review",
     "session": "ca98ffec-8b05-4ede-8cc6-c6d4b22d353d",
     "seconds": 30.127,
     "cost": 0.21853120000000004,
     "requests": 4
    }
   ],
   "seconds": 99.401,
   "end": "passed",
   "reason": null,
   "asked": false,
   "finish": "accepted"
  },
  {
   "task": "graph-two",
   "arm": "baseline",
   "attempt": 4,
   "cost": 0.904096,
   "requests": 25,
   "output_tokens": 18457,
   "new_input_tokens": 83712,
   "cache_read_tokens": 582230,
   "denials": 2,
   "reviews": 1,
   "repairs": 0,
   "agents": [
    {
     "operation": "implementers.build",
     "session": "29f8c840-bd27-4616-a60f-4665d6c2d0a8",
     "seconds": 59.271,
     "cost": 0.3221968,
     "requests": 9
    },
    {
     "operation": "implementers.build",
     "session": "ddb63bba-4fcc-4da0-a046-403aa7f2e55d",
     "seconds": 69.87,
     "cost": 0.3754552,
     "requests": 12
    },
    {
     "operation": "reviews.review",
     "session": "628ba4d5-2dcc-46ed-a297-a1d373a47a9d",
     "seconds": 32.598,
     "cost": 0.20644400000000002,
     "requests": 4
    }
   ],
   "seconds": 113.275,
   "end": "passed",
   "reason": null,
   "asked": false,
   "finish": "accepted"
  },
  {
   "task": "graph-two",
   "arm": "baseline",
   "attempt": 5,
   "cost": 0.86212,
   "requests": 26,
   "output_tokens": 17043,
   "new_input_tokens": 80314,
   "cache_read_tokens": 598710,
   "denials": 2,
   "reviews": 1,
   "repairs": 0,
   "agents": [
    {
     "operation": "implementers.build",
     "session": "f2902235-e5de-435c-8f03-4c212bd95b56",
     "seconds": 53.968,
     "cost": 0.30297920000000006,
     "requests": 10
    },
    {
     "operation": "implementers.build",
     "session": "8b757dcb-50ce-4b11-8f3b-70184762c508",
     "seconds": 65.954,
     "cost": 0.3705428,
     "requests": 12
    },
    {
     "operation": "reviews.review",
     "session": "99e30c26-ed6b-47f7-9640-07c8b9bdad77",
     "seconds": 27.027,
     "cost": 0.188598,
     "requests": 4
    }
   ],
   "seconds": 102.77,
   "end": "passed",
   "reason": null,
   "asked": false,
   "finish": "accepted"
  },
  {
   "task": "graph-two",
   "arm": "variation",
   "attempt": 1,
   "cost": 0.7408397999999999,
   "requests": 54,
   "output_tokens": 24855,
   "new_input_tokens": 112489,
   "cache_read_tokens": 1073354,
   "denials": 3,
   "reviews": 1,
   "repairs": 2,
   "agents": [
    {
     "operation": "implementers.build",
     "session": "df7430e8-a141-4be3-b5b1-8ce0c97c59cf",
     "seconds": 50.593,
     "cost": 0.1721922,
     "requests": 14
    },
    {
     "operation": "implementers.build",
     "session": "a4528848-27b2-4224-8c9f-6d0dbe05f110",
     "seconds": 42.543,
     "cost": 0.14546549999999997,
     "requests": 13
    },
    {
     "operation": "implementers.repair",
     "session": "89d57b6a-e8db-4c67-992a-a200d51ee437",
     "seconds": 31.408,
     "cost": 0.092391,
     "requests": 12
    },
    {
     "operation": "implementers.repair",
     "session": "da3923d2-b7e2-45c4-b34c-e4afc6405087",
     "seconds": 37.439,
     "cost": 0.1232193,
     "requests": 11
    },
    {
     "operation": "reviews.review",
     "session": "5acee8fd-0181-4bee-ae1f-5cbbb028ae74",
     "seconds": 28.031,
     "cost": 0.2075718,
     "requests": 4
    }
   ],
   "seconds": 154.522,
   "end": "passed",
   "reason": null,
   "asked": false,
   "finish": "refused"
  },
  {
   "task": "graph-two",
   "arm": "variation",
   "attempt": 2,
   "cost": 0.5507059,
   "requests": 31,
   "output_tokens": 16039,
   "new_input_tokens": 87224,
   "cache_read_tokens": 835890,
   "denials": 1,
   "reviews": 1,
   "repairs": 0,
   "agents": [
    {
     "operation": "implementers.build",
     "session": "c532ba64-5896-4cfd-a1e0-3d41f6f10867",
     "seconds": 57.532,
     "cost": 0.22737350000000003,
     "requests": 16
    },
    {
     "operation": "implementers.build",
     "session": "ed1e6321-9446-491f-8667-89859bc798c7",
     "seconds": 42.081,
     "cost": 0.14593659999999997,
     "requests": 12
    },
    {
     "operation": "reviews.review",
     "session": "500c545e-9b20-4a87-8830-0e833d898075",
     "seconds": 22.802,
     "cost": 0.1773958,
     "requests": 3
    }
   ],
   "seconds": 84.381,
   "end": "passed",
   "reason": null,
   "asked": false,
   "finish": "accepted"
  },
  {
   "task": "graph-two",
   "arm": "variation",
   "attempt": 3,
   "cost": 0.5350538,
   "requests": 27,
   "output_tokens": 15896,
   "new_input_tokens": 79592,
   "cache_read_tokens": 570106,
   "denials": 1,
   "reviews": 1,
   "repairs": 0,
   "agents": [
    {
     "operation": "implementers.build",
     "session": "de9eb417-f7ee-4299-96b4-5379a564ca33",
     "seconds": 40.859,
     "cost": 0.1266303,
     "requests": 10
    },
    {
     "operation": "implementers.build",
     "session": "073f0f51-da83-4552-b9b4-d6955156416b",
     "seconds": 53.979,
     "cost": 0.16816309999999995,
     "requests": 13
    },
    {
     "operation": "reviews.review",
     "session": "c70eb58b-e451-4165-9b10-5bceb935fd1b",
     "seconds": 31.767,
     "cost": 0.2402604,
     "requests": 4
    }
   ],
   "seconds": 90.591,
   "end": "passed",
   "reason": null,
   "asked": false,
   "finish": "accepted"
  },
  {
   "task": "graph-two",
   "arm": "variation",
   "attempt": 4,
   "cost": 0.4977376,
   "requests": 26,
   "output_tokens": 14351,
   "new_input_tokens": 80370,
   "cache_read_tokens": 607434,
   "denials": 0,
   "reviews": 1,
   "repairs": 0,
   "agents": [
    {
     "operation": "implementers.build",
     "session": "3331b4da-30d5-460e-8fe1-0dbcf590a118",
     "seconds": 54.105,
     "cost": 0.1551392,
     "requests": 12
    },
    {
     "operation": "implementers.build",
     "session": "96aabab9-a064-4ba7-8038-fe50d6e85979",
     "seconds": 43.814,
     "cost": 0.15742799999999998,
     "requests": 11
    },
    {
     "operation": "reviews.review",
     "session": "22544e04-8bda-4a1a-84cd-0219cb9b94df",
     "seconds": 26.54,
     "cost": 0.1851704,
     "requests": 3
    }
   ],
   "seconds": 89.909,
   "end": "passed",
   "reason": null,
   "asked": false,
   "finish": "accepted"
  },
  {
   "task": "graph-two",
   "arm": "variation",
   "attempt": 5,
   "cost": 0.8276601,
   "requests": 57,
   "output_tokens": 27511,
   "new_input_tokens": 127126,
   "cache_read_tokens": 1298996,
   "denials": 4,
   "reviews": 1,
   "repairs": 2,
   "agents": [
    {
     "operation": "implementers.build",
     "session": "75c8ebe5-90f8-4ef7-a385-5690dfd71305",
     "seconds": 48.81,
     "cost": 0.16117900000000002,
     "requests": 13
    },
    {
     "operation": "implementers.build",
     "session": "225228b9-f19b-4019-8f04-76cc684214f4",
     "seconds": 41.298,
     "cost": 0.13445590000000002,
     "requests": 12
    },
    {
     "operation": "implementers.repair",
     "session": "f47506a3-b292-4eb0-b55e-e75b02390be7",
     "seconds": 53.022,
     "cost": 0.1903291,
     "requests": 18
    },
    {
     "operation": "implementers.repair",
     "session": "2617b92a-ea1c-408d-89f4-239f6b4f238f",
     "seconds": 59.835,
     "cost": 0.1319111,
     "requests": 9
    },
    {
     "operation": "reviews.review",
     "session": "22390c90-4a5e-4626-889b-302f6b47d7f0",
     "seconds": 31.915,
     "cost": 0.209785,
     "requests": 5
    }
   ],
   "seconds": 210.838,
   "end": "passed",
   "reason": null,
   "asked": false,
   "finish": "refused"
  },
  {
   "task": "graph-ask",
   "arm": "baseline",
   "attempt": 1,
   "cost": 0.5926480000000001,
   "requests": 16,
   "output_tokens": 9223,
   "new_input_tokens": 70791,
   "cache_read_tokens": 271325,
   "denials": 0,
   "reviews": 1,
   "repairs": 0,
   "agents": [
    {
     "operation": "implementers.build",
     "session": "9ea71f92-0483-443f-bb31-89f885ef38b9",
     "seconds": 44.616,
     "cost": 0.3151388,
     "requests": 9
    },
    {
     "operation": "implementers.build",
     "session": "2d2ff076-e0d3-4cd7-bcaf-c05d76640b8a",
     "seconds": 17.593,
     "cost": 0.1575696,
     "requests": 4
    },
    {
     "operation": "reviews.review",
     "session": "b96052a1-c57f-44b3-80a1-e8ea0092c4b2",
     "seconds": 17.53,
     "cost": 0.11993960000000001,
     "requests": 3
    }
   ],
   "seconds": 66.283,
   "end": "passed",
   "reason": null,
   "asked": true,
   "finish": "accepted"
  },
  {
   "task": "graph-ask",
   "arm": "baseline",
   "attempt": 2,
   "cost": 0.5833044000000001,
   "requests": 17,
   "output_tokens": 10428,
   "new_input_tokens": 61889,
   "cache_read_tokens": 326667,
   "denials": 1,
   "reviews": 1,
   "repairs": 0,
   "agents": [
    {
     "operation": "implementers.build",
     "session": "23250d9b-0e02-4bb6-a749-eee696b25c41",
     "seconds": 19.217,
     "cost": 0.1298786,
     "requests": 4
    },
    {
     "operation": "implementers.build",
     "session": "48fb71fe-5346-4409-87b5-ad82989a89aa",
     "seconds": 52.061,
     "cost": 0.3178202,
     "requests": 9
    },
    {
     "operation": "reviews.review",
     "session": "f2fa97ba-f400-4779-a401-19aaf280d7f1",
     "seconds": 17.818,
     "cost": 0.1356056,
     "requests": 4
    }
   ],
   "seconds": 74.28,
   "end": "passed",
   "reason": null,
   "asked": true,
   "finish": "accepted"
  },
  {
   "task": "graph-ask",
   "arm": "baseline",
   "attempt": 3,
   "cost": 0.5852771999999999,
   "requests": 20,
   "output_tokens": 10684,
   "new_input_tokens": 57406,
   "cache_read_tokens": 423036,
   "denials": 1,
   "reviews": 1,
   "repairs": 0,
   "agents": [
    {
     "operation": "implementers.build",
     "session": "6011f686-7bdc-4174-b073-f6a814aeb01d",
     "seconds": 16.728,
     "cost": 0.10536119999999999,
     "requests": 4
    },
    {
     "operation": "implementers.build",
     "session": "d27f7765-d8ae-469d-9db2-9f2a38c9afaf",
     "seconds": 61.079,
     "cost": 0.3680674,
     "requests": 13
    },
    {
     "operation": "reviews.review",
     "session": "7e487e4e-7fd7-4d97-b1bb-2964476ba50c",
     "seconds": 16.527,
     "cost": 0.1118486,
     "requests": 3
    }
   ],
   "seconds": 85.662,
   "end": "passed",
   "reason": null,
   "asked": true,
   "finish": "accepted"
  },
  {
   "task": "graph-ask",
   "arm": "baseline",
   "attempt": 4,
   "cost": 0.5461134000000001,
   "requests": 18,
   "output_tokens": 10051,
   "new_input_tokens": 55648,
   "cache_read_tokens": 334447,
   "denials": 1,
   "reviews": 1,
   "repairs": 0,
   "agents": [
    {
     "operation": "implementers.build",
     "session": "b97db253-8325-421f-8282-2dcbf0d4d110",
     "seconds": 13.857,
     "cost": 0.1028542,
     "requests": 3
    },
    {
     "operation": "implementers.build",
     "session": "7e20fc41-c6a1-4d9c-98e7-c7a0d924fbce",
     "seconds": 55.78,
     "cost": 0.293327,
     "requests": 10
    },
    {
     "operation": "reviews.review",
     "session": "56d5f811-3c4d-4865-aa9b-26c17eefa431",
     "seconds": 21.694,
     "cost": 0.14993220000000002,
     "requests": 5
    }
   ],
   "seconds": 82.775,
   "end": "passed",
   "reason": null,
   "asked": true,
   "finish": "accepted"
  },
  {
   "task": "graph-ask",
   "arm": "baseline",
   "attempt": 5,
   "cost": 0.6090576000000001,
   "requests": 19,
   "output_tokens": 11844,
   "new_input_tokens": 60030,
   "cache_read_tokens": 360328,
   "denials": 1,
   "reviews": 1,
   "repairs": 0,
   "agents": [
    {
     "operation": "implementers.build",
     "session": "768b5099-df83-4290-9403-c5f04f2a20d4",
     "seconds": 15.045,
     "cost": 0.1017612,
     "requests": 4
    },
    {
     "operation": "implementers.build",
     "session": "8aecb580-09ef-4d55-80ec-83481ad84fe1",
     "seconds": 62.045,
     "cost": 0.3289052,
     "requests": 10
    },
    {
     "operation": "reviews.review",
     "session": "cd05e13b-03e1-4b6c-bcee-7a47f14de08e",
     "seconds": 25.902,
     "cost": 0.17839120000000003,
     "requests": 5
    }
   ],
   "seconds": 91.978,
   "end": "passed",
   "reason": null,
   "asked": true,
   "finish": "accepted"
  },
  {
   "task": "graph-ask",
   "arm": "variation",
   "attempt": 1,
   "cost": 0.40710290000000005,
   "requests": 17,
   "output_tokens": 9708,
   "new_input_tokens": 80711,
   "cache_read_tokens": 295346,
   "denials": 0,
   "reviews": 1,
   "repairs": 0,
   "agents": [
    {
     "operation": "implementers.build",
     "session": "503994b6-c9f4-413e-8baa-24f92777a009",
     "seconds": 41.562,
     "cost": 0.17113930000000002,
     "requests": 9
    },
    {
     "operation": "implementers.build",
     "session": "44ebb4d0-0769-437b-8727-948a0a6f2f94",
     "seconds": 15.219,
     "cost": 0.07850800000000001,
     "requests": 5
    },
    {
     "operation": "reviews.review",
     "session": "6cd73ae0-6ba4-4dfc-a2a1-c35a27eb61d3",
     "seconds": 17.612,
     "cost": 0.1574556,
     "requests": 3
    }
   ],
   "seconds": 63.446,
   "end": "passed",
   "reason": null,
   "asked": true,
   "finish": "accepted"
  },
  {
   "task": "graph-ask",
   "arm": "variation",
   "attempt": 2,
   "cost": 0.4179786,
   "requests": 23,
   "output_tokens": 10985,
   "new_input_tokens": 70858,
   "cache_read_tokens": 514620,
   "denials": 1,
   "reviews": 1,
   "repairs": 0,
   "agents": [
    {
     "operation": "implementers.build",
     "session": "580dd120-23fb-41b5-8260-9e49f9ffd71e",
     "seconds": 44.013,
     "cost": 0.18339509999999998,
     "requests": 12
    },
    {
     "operation": "implementers.build",
     "session": "b4fb9ac5-1f35-4188-b42b-fd252362f7c5",
     "seconds": 18.869,
     "cost": 0.0754943,
     "requests": 6
    },
    {
     "operation": "reviews.review",
     "session": "32f69da3-d241-4df6-a6a4-05271188cd30",
     "seconds": 24.13,
     "cost": 0.15908920000000001,
     "requests": 5
    }
   ],
   "seconds": 72.54,
   "end": "passed",
   "reason": null,
   "asked": true,
   "finish": "accepted"
  },
  {
   "task": "graph-ask",
   "arm": "variation",
   "attempt": 3,
   "cost": 0.36482609999999993,
   "requests": 21,
   "output_tokens": 10025,
   "new_input_tokens": 61253,
   "cache_read_tokens": 453609,
   "denials": 2,
   "reviews": 1,
   "repairs": 0,
   "agents": [
    {
     "operation": "implementers.build",
     "session": "1313d3fc-bfa2-4f1d-89bb-c1a11a3ef397",
     "seconds": 48.15,
     "cost": 0.17234259999999998,
     "requests": 11
    },
    {
     "operation": "implementers.build",
     "session": "8a297be8-02be-43b6-bcf4-3ec356020d81",
     "seconds": 15.939,
     "cost": 0.0602761,
     "requests": 6
    },
    {
     "operation": "reviews.review",
     "session": "70ccfac6-dff1-476b-9370-28cc6a111954",
     "seconds": 21.146,
     "cost": 0.13220739999999997,
     "requests": 4
    }
   ],
   "seconds": 74.947,
   "end": "passed",
   "reason": null,
   "asked": true,
   "finish": "accepted"
  },
  {
   "task": "graph-ask",
   "arm": "variation",
   "attempt": 4,
   "cost": 0.48768639999999996,
   "requests": 33,
   "output_tokens": 13682,
   "new_input_tokens": 78238,
   "cache_read_tokens": 552856,
   "denials": 1,
   "reviews": 2,
   "repairs": 1,
   "agents": [
    {
     "operation": "implementers.build",
     "session": "15f143c9-7c53-40bc-9845-4415e5d1a31a",
     "seconds": 18.706,
     "cost": 0.0651234,
     "requests": 5
    },
    {
     "operation": "implementers.build",
     "session": "467e21a7-42c1-4488-8991-31acb0feb1cf",
     "seconds": 33.575,
     "cost": 0.11805840000000001,
     "requests": 8
    },
    {
     "operation": "reviews.review",
     "session": "9e5881b6-1754-4210-bc80-5a341a8e3cda",
     "seconds": 21.353,
     "cost": 0.134237,
     "requests": 4
    },
    {
     "operation": "implementers.correct",
     "session": "aad5b813-0490-48f7-bea8-a7041a6a527f",
     "seconds": 62.461,
     "cost": 0.104467,
     "requests": 13
    },
    {
     "operation": "reviews.review",
     "session": "640d0513-5091-44a4-8161-1b0b239d8613",
     "seconds": 9.45,
     "cost": 0.06580059999999999,
     "requests": 3
    }
   ],
   "seconds": 137.593,
   "end": "passed",
   "reason": null,
   "asked": true,
   "finish": "accepted"
  },
  {
   "task": "graph-ask",
   "arm": "variation",
   "attempt": 5,
   "cost": 0.33268640000000005,
   "requests": 20,
   "output_tokens": 10017,
   "new_input_tokens": 52236,
   "cache_read_tokens": 348950,
   "denials": 1,
   "reviews": 1,
   "repairs": 0,
   "agents": [
    {
     "operation": "implementers.build",
     "session": "71534cf7-d518-47a5-ac91-a58e78246b3f",
     "seconds": 15.637,
     "cost": 0.0609099,
     "requests": 5
    },
    {
     "operation": "implementers.build",
     "session": "68405a9f-40e9-4531-92a9-e97185704006",
     "seconds": 43.646,
     "cost": 0.1376737,
     "requests": 11
    },
    {
     "operation": "reviews.review",
     "session": "c9526a2c-461d-48c7-b791-4ba3f381df56",
     "seconds": 18.487,
     "cost": 0.1341028,
     "requests": 4
    }
   ],
   "seconds": 66.17,
   "end": "passed",
   "reason": null,
   "asked": true,
   "finish": "accepted"
  }
 ]
}
```
