---
id: measurement/missingmass.io/shopsystem/shopsystem-bdd/2026-12-12-implementer-haiku-hard-evaluation
kind: measurement
about: bounded-context/missingmass.io/shopsystem/shopsystem-bdd
date: 2026-12-12
---

# The implementer node on the harder tasks: Haiku builds 19 of 20 right, and loses three of them by leaving out the closing outcome its prompt asks for

The second evaluation of the implementer node, run 2026-12-12 on the notes sample: Opus 5.5 (the baseline) against Haiku 5.5 over the two harder build tasks, 10 attempts of each in each arm.

As scored, Opus passed 20 of 20 and Haiku 16 of 20: quality inconclusive (-20 points, -42 to +0), cost ratio 0.05, time ratio 1.10.

What the four that did not pass were:
- rename 3: a real defect. A note under both the old tag and the new kept the tag twice. The shop's finish accepted it, as no scenario covers it.
- clear 9, rename 5 and rename 9: `no readable reply`. The agent built and committed the item and said so in prose, but left out the closing JSON outcome its prompt asks for. The session ran each task's hidden check afterwards on the `notes.py` these attempts left (the diff's code laid on the sample): all three pass it, rename 3 fails as scored, and rename 1, a passed attempt, passes.

So 19 of 20 of Haiku's builds were right, against 20 of 20, and three of its four failures are a missing reply form. The score stands as the live graph would treat it: a build with no outcome is broken there too. i1495 asks for the reply to be held to its form by the agent's run, after which this evaluation is worth running again.

With the first evaluation (implementer-haiku) Haiku has built 39 of 40 right or asked where due, on a sample far smaller than this repository. No default is changed by it. Another evaluation and a batch ran on the machine at the same time, the arms interleaved in a shuffled order.

In each `against`, the baseline's figure comes first and the variation's second.

```text
implementer-haiku-hard: implementers.build, model opus -> haiku, at ed64ab47e; sample 762f78e38
40 attempts planned: 40 judged, 0 not run, 0 not started; spent $9.21 of $15.00
ends: 36 passed, 1 failed, 3 broken, 0 reached outside, 0 not run, 0 not started

task    arm        pass   asked  finish  cost: median (least-greatest)  time                requests
clear   baseline   10/10  0      10/10   $0.41 ($0.36-$0.52)            77 s (66 s-95 s)    9 (7-13)
clear   variation  9/10   0      9/9     $0.0171 ($0.0142-$0.0204)      82 s (67 s-97 s)    20.5 (17-25)
rename  baseline   10/10  0      10/10   $0.47 ($0.40-$0.54)            99 s (86 s-110 s)   10.5 (9-12)
rename  variation  7/10   0      8/8     $0.0246 ($0.0204-$0.0317)      109 s (92 s-150 s)  25.5 (20-34)

pass rate 20/20 against 16/20: -20 points (-42 to +0), margin 20: inconclusive
cost ratio 0.05 (0.04 to 0.05): better
time ratio 1.10 (1.02 to 1.19): worse
cost for each passed attempt: $0.44 against $0.0266
asked where due: 0/0 against 0/0
asked where not due: 0/20 against 0/20
finish accepted: 20/20 against 17/17

not passed:
- clear variation 9: broken, no readable reply
- rename variation 3: failed, test_a_note_under_both_tags_is_under_one
- rename variation 5: broken, no readable reply
- rename variation 9: broken, no readable reply
```

## Every attempt

```json
{
 "evaluation": "implementer-haiku-hard",
 "seed": 260971247,
 "sample": "762f78e384c508c6a90918c28d6a68ea0d7c537f",
 "tasks": {
  "clear": {
   "task": "9a0df02a7860c92adac03422409bc03ad67dcbaa",
   "check": "0428a04189bf009dd89bd1a73cdf8a19c6b7c3bc",
   "question_due": false,
   "grade": "harder",
   "unit": "node",
   "timeout": 900,
   "budget": 1.5
  },
  "rename": {
   "task": "6ffc742fbd034408b52e9884f93a7778c17ed843",
   "check": "7fe6d48bf6828d6e2af4109e7df68d3800049b0a",
   "question_due": false,
   "grade": "harder",
   "unit": "node",
   "timeout": 900,
   "budget": 1.5
  }
 },
 "arms": {
  "baseline": {
   "plugin": "main",
   "commit": "ed64ab47e956d7fc66e983ada168247da0dc5262",
   "nodes": {
    "implementers.build": {
     "model": "opus"
    }
   }
  },
  "variation": {
   "plugin": "main",
   "commit": "ed64ab47e956d7fc66e983ada168247da0dc5262",
   "nodes": {
    "implementers.build": {
     "model": "haiku"
    }
   }
  }
 },
 "attempts": 10,
 "spend_limit": 15.0,
 "parallel": 4,
 "margin": 20,
 "spent": 9.215,
 "ends": [
  {
   "task": "clear",
   "arm": "baseline",
   "attempt": 1,
   "session": "e5c82121-3996-41e7-8df7-14d2d5304b87",
   "seconds": 65.871,
   "cost": 0.4114325999999999,
   "requests": 7,
   "output_tokens": 8137,
   "new_input_tokens": 43291,
   "cache_read_tokens": 161258,
   "denials": 0,
   "end": "passed",
   "reason": null,
   "asked": false,
   "finish": "accepted"
  },
  {
   "task": "clear",
   "arm": "baseline",
   "attempt": 2,
   "session": "f6cad903-15b3-40d7-87fb-9fc4ae3ca5b1",
   "seconds": 71.394,
   "cost": 0.40232179999999995,
   "requests": 10,
   "output_tokens": 8912,
   "new_input_tokens": 34080,
   "cache_read_tokens": 268509,
   "denials": 0,
   "end": "passed",
   "reason": null,
   "asked": false,
   "finish": "accepted"
  },
  {
   "task": "clear",
   "arm": "baseline",
   "attempt": 3,
   "session": "fa8cc8a8-33de-4c23-9a77-779a6f329e8b",
   "seconds": 82.595,
   "cost": 0.4219632,
   "requests": 9,
   "output_tokens": 9631,
   "new_input_tokens": 35807,
   "cache_read_tokens": 251631,
   "denials": 0,
   "end": "passed",
   "reason": null,
   "asked": false,
   "finish": "accepted"
  },
  {
   "task": "clear",
   "arm": "baseline",
   "attempt": 4,
   "session": "519261e8-edc1-4c29-a40f-3de26be9eda7",
   "seconds": 87.449,
   "cost": 0.3616956,
   "requests": 8,
   "output_tokens": 7704,
   "new_input_tokens": 33622,
   "cache_read_tokens": 197608,
   "denials": 0,
   "end": "passed",
   "reason": null,
   "asked": false,
   "finish": "accepted"
  },
  {
   "task": "clear",
   "arm": "baseline",
   "attempt": 5,
   "session": "ecd02812-82ac-430f-893a-8aa716c3e1d9",
   "seconds": 84.512,
   "cost": 0.4388748,
   "requests": 10,
   "output_tokens": 9528,
   "new_input_tokens": 37860,
   "cache_read_tokens": 295174,
   "denials": 0,
   "end": "passed",
   "reason": null,
   "asked": false,
   "finish": "accepted"
  },
  {
   "task": "clear",
   "arm": "baseline",
   "attempt": 6,
   "session": "f429768c-79ad-4a5d-9787-a534d419f147",
   "seconds": 69.386,
   "cost": 0.35948220000000003,
   "requests": 8,
   "output_tokens": 8252,
   "new_input_tokens": 31141,
   "cache_read_tokens": 193766,
   "denials": 0,
   "end": "passed",
   "reason": null,
   "asked": false,
   "finish": "accepted"
  },
  {
   "task": "clear",
   "arm": "baseline",
   "attempt": 7,
   "session": "171552c7-4051-4c5e-9d0f-636a79102cd7",
   "seconds": 65.527,
   "cost": 0.3956756,
   "requests": 10,
   "output_tokens": 8133,
   "new_input_tokens": 35672,
   "cache_read_tokens": 273378,
   "denials": 0,
   "end": "passed",
   "reason": null,
   "asked": false,
   "finish": "accepted"
  },
  {
   "task": "clear",
   "arm": "baseline",
   "attempt": 8,
   "session": "5cdd89e8-afe4-4cf2-9deb-7b896d1ff08b",
   "seconds": 82.878,
   "cost": 0.44076699999999996,
   "requests": 9,
   "output_tokens": 10452,
   "new_input_tokens": 36635,
   "cache_read_tokens": 242850,
   "denials": 0,
   "end": "passed",
   "reason": null,
   "asked": false,
   "finish": "accepted"
  },
  {
   "task": "clear",
   "arm": "baseline",
   "attempt": 9,
   "session": "5afe07ef-141e-4d98-b1e8-9214f8753131",
   "seconds": 65.916,
   "cost": 0.36163480000000003,
   "requests": 8,
   "output_tokens": 8185,
   "new_input_tokens": 31703,
   "cache_read_tokens": 197179,
   "denials": 0,
   "end": "passed",
   "reason": null,
   "asked": false,
   "finish": "accepted"
  },
  {
   "task": "clear",
   "arm": "baseline",
   "attempt": 10,
   "session": "0456933f-6e04-4c1f-9ef9-6ae470637940",
   "seconds": 94.756,
   "cost": 0.5207535999999999,
   "requests": 13,
   "output_tokens": 11035,
   "new_input_tokens": 42210,
   "cache_read_tokens": 445148,
   "denials": 1,
   "end": "passed",
   "reason": null,
   "asked": false,
   "finish": "accepted"
  },
  {
   "task": "clear",
   "arm": "variation",
   "attempt": 1,
   "session": "dfc8d452-180a-4ede-a669-a42e0f68ec8b",
   "seconds": 80.801,
   "cost": 0.017779220000000002,
   "requests": 19,
   "output_tokens": 14342,
   "new_input_tokens": 41720,
   "cache_read_tokens": 539417,
   "denials": 0,
   "end": "passed",
   "reason": null,
   "asked": false,
   "finish": "accepted"
  },
  {
   "task": "clear",
   "arm": "variation",
   "attempt": 2,
   "session": "291da7d2-07a0-4684-a768-fbc7ca2db431",
   "seconds": 80.644,
   "cost": 0.01689836,
   "requests": 21,
   "output_tokens": 13435,
   "new_input_tokens": 33336,
   "cache_read_tokens": 601491,
   "denials": 0,
   "end": "passed",
   "reason": null,
   "asked": false,
   "finish": "accepted"
  },
  {
   "task": "clear",
   "arm": "variation",
   "attempt": 3,
   "session": "4638e35d-0d58-4dce-8e40-463936f17fb8",
   "seconds": 72.39,
   "cost": 0.015598949999999999,
   "requests": 17,
   "output_tokens": 12003,
   "new_input_tokens": 35384,
   "cache_read_tokens": 517530,
   "denials": 0,
   "end": "passed",
   "reason": null,
   "asked": false,
   "finish": "accepted"
  },
  {
   "task": "clear",
   "arm": "variation",
   "attempt": 4,
   "session": "60000791-1192-48cd-aa42-3b26b669b20b",
   "seconds": 97.037,
   "cost": 0.017622240000000004,
   "requests": 22,
   "output_tokens": 14775,
   "new_input_tokens": 32924,
   "cache_read_tokens": 612034,
   "denials": 1,
   "end": "passed",
   "reason": null,
   "asked": false,
   "finish": "accepted"
  },
  {
   "task": "clear",
   "arm": "variation",
   "attempt": 5,
   "session": "afa61d68-8f62-4ca6-94d9-cbb85d0449b3",
   "seconds": 93.072,
   "cost": 0.014395049999999998,
   "requests": 17,
   "output_tokens": 12278,
   "new_input_tokens": 30792,
   "cache_read_tokens": 440790,
   "denials": 0,
   "end": "passed",
   "reason": null,
   "asked": false,
   "finish": "accepted"
  },
  {
   "task": "clear",
   "arm": "variation",
   "attempt": 6,
   "session": "3d50cccb-8d71-4989-ad51-1c6dddfedcd1",
   "seconds": 92.832,
   "cost": 0.01732662,
   "requests": 21,
   "output_tokens": 14472,
   "new_input_tokens": 32952,
   "cache_read_tokens": 597267,
   "denials": 0,
   "end": "passed",
   "reason": null,
   "asked": false,
   "finish": "accepted"
  },
  {
   "task": "clear",
   "arm": "variation",
   "attempt": 7,
   "session": "35262f4f-8ed5-4e38-99a3-f68176794f03",
   "seconds": 70.508,
   "cost": 0.01664588,
   "requests": 22,
   "output_tokens": 12775,
   "new_input_tokens": 32124,
   "cache_read_tokens": 624398,
   "denials": 1,
   "end": "passed",
   "reason": null,
   "asked": false,
   "finish": "accepted"
  },
  {
   "task": "clear",
   "arm": "variation",
   "attempt": 8,
   "session": "1a71b3c3-c144-4f74-8076-2e8e25b142c9",
   "seconds": 82.205,
   "cost": 0.020376445,
   "requests": 25,
   "output_tokens": 15558,
   "new_input_tokens": 36955,
   "cache_read_tokens": 797932,
   "denials": 0,
   "end": "passed",
   "reason": null,
   "asked": false,
   "finish": "accepted"
  },
  {
   "task": "clear",
   "arm": "variation",
   "attempt": 9,
   "session": "73730337-e656-47b6-a1b2-bafbf3ee683e",
   "seconds": 66.853,
   "cost": 0.01421125,
   "requests": 17,
   "output_tokens": 12816,
   "new_input_tokens": 27590,
   "cache_read_tokens": 435535,
   "denials": 0,
   "end": "broken",
   "reason": "no readable reply",
   "asked": false,
   "finish": null
  },
  {
   "task": "clear",
   "arm": "variation",
   "attempt": 10,
   "session": "987ba52e-0259-4365-b772-939161b87f6b",
   "seconds": 87.009,
   "cost": 0.020271975,
   "requests": 20,
   "output_tokens": 15364,
   "new_input_tokens": 44315,
   "cache_read_tokens": 705160,
   "denials": 1,
   "end": "passed",
   "reason": null,
   "asked": false,
   "finish": "accepted"
  },
  {
   "task": "rename",
   "arm": "baseline",
   "attempt": 1,
   "session": "6b942088-812e-41f3-adce-e0d60e483fd7",
   "seconds": 103.284,
   "cost": 0.5449688000000001,
   "requests": 12,
   "output_tokens": 12375,
   "new_input_tokens": 45312,
   "cache_read_tokens": 354664,
   "denials": 0,
   "end": "passed",
   "reason": null,
   "asked": false,
   "finish": "accepted"
  },
  {
   "task": "rename",
   "arm": "baseline",
   "attempt": 2,
   "session": "5a9cfbe9-285f-4c1f-8267-6bc90167f8f0",
   "seconds": 95.732,
   "cost": 0.47876979999999997,
   "requests": 11,
   "output_tokens": 11442,
   "new_input_tokens": 37013,
   "cache_read_tokens": 324434,
   "denials": 0,
   "end": "passed",
   "reason": null,
   "asked": false,
   "finish": "accepted"
  },
  {
   "task": "rename",
   "arm": "baseline",
   "attempt": 3,
   "session": "a98d70d9-10fd-4551-8904-9336cc9385e9",
   "seconds": 98.792,
   "cost": 0.39817420000000003,
   "requests": 10,
   "output_tokens": 9560,
   "new_input_tokens": 30982,
   "cache_read_tokens": 260421,
   "denials": 0,
   "end": "passed",
   "reason": null,
   "asked": false,
   "finish": "accepted"
  },
  {
   "task": "rename",
   "arm": "baseline",
   "attempt": 4,
   "session": "b3bf33f9-3037-4b0b-bed6-d45d185314db",
   "seconds": 109.853,
   "cost": 0.4346682,
   "requests": 10,
   "output_tokens": 10719,
   "new_input_tokens": 33356,
   "cache_read_tokens": 267641,
   "denials": 0,
   "end": "passed",
   "reason": null,
   "asked": false,
   "finish": "accepted"
  },
  {
   "task": "rename",
   "arm": "baseline",
   "attempt": 5,
   "session": "906c5e42-365f-4886-a6da-6ef5fa4da89b",
   "seconds": 107.364,
   "cost": 0.5092964,
   "requests": 11,
   "output_tokens": 12349,
   "new_input_tokens": 38879,
   "cache_read_tokens": 339717,
   "denials": 0,
   "end": "passed",
   "reason": null,
   "asked": false,
   "finish": "accepted"
  },
  {
   "task": "rename",
   "arm": "baseline",
   "attempt": 6,
   "session": "f2d10581-af11-4ef1-8fc5-966d4aceff32",
   "seconds": 96.037,
   "cost": 0.4175624,
   "requests": 10,
   "output_tokens": 10864,
   "new_input_tokens": 30294,
   "cache_read_tokens": 244162,
   "denials": 0,
   "end": "passed",
   "reason": null,
   "asked": false,
   "finish": "accepted"
  },
  {
   "task": "rename",
   "arm": "baseline",
   "attempt": 7,
   "session": "a8b8f3e7-0793-41d1-8916-64cac7cc092a",
   "seconds": 102.249,
   "cost": 0.506746,
   "requests": 12,
   "output_tokens": 12316,
   "new_input_tokens": 37854,
   "cache_read_tokens": 355900,
   "denials": 0,
   "end": "passed",
   "reason": null,
   "asked": false,
   "finish": "accepted"
  },
  {
   "task": "rename",
   "arm": "baseline",
   "attempt": 8,
   "session": "02e3ad4b-0202-47b3-b858-e30524f02b74",
   "seconds": 98.304,
   "cost": 0.5091197999999999,
   "requests": 11,
   "output_tokens": 12098,
   "new_input_tokens": 39951,
   "cache_read_tokens": 337134,
   "denials": 0,
   "end": "passed",
   "reason": null,
   "asked": false,
   "finish": "accepted"
  },
  {
   "task": "rename",
   "arm": "baseline",
   "attempt": 9,
   "session": "737b0d76-0b76-45c1-8b85-bf8d95dff5ed",
   "seconds": 86.079,
   "cost": 0.41579920000000004,
   "requests": 9,
   "output_tokens": 10294,
   "new_input_tokens": 32775,
   "cache_read_tokens": 230311,
   "denials": 0,
   "end": "passed",
   "reason": null,
   "asked": false,
   "finish": "accepted"
  },
  {
   "task": "rename",
   "arm": "baseline",
   "attempt": 10,
   "session": "7e8b84e3-22f5-4dc0-beb4-799f72752d3f",
   "seconds": 97.145,
   "cost": 0.4595274,
   "requests": 10,
   "output_tokens": 11311,
   "new_input_tokens": 35458,
   "cache_read_tokens": 280187,
   "denials": 0,
   "end": "passed",
   "reason": null,
   "asked": false,
   "finish": "accepted"
  },
  {
   "task": "rename",
   "arm": "variation",
   "attempt": 1,
   "session": "625dd1e2-72a0-4cef-8dd2-1afd3d49d873",
   "seconds": 111.503,
   "cost": 0.02604733,
   "requests": 25,
   "output_tokens": 20542,
   "new_input_tokens": 52266,
   "cache_read_tokens": 924433,
   "denials": 1,
   "end": "passed",
   "reason": null,
   "asked": false,
   "finish": "accepted"
  },
  {
   "task": "rename",
   "arm": "variation",
   "attempt": 2,
   "session": "69a92065-c07d-48c4-8342-5d3271626153",
   "seconds": 98.545,
   "cost": 0.02163617,
   "requests": 22,
   "output_tokens": 19555,
   "new_input_tokens": 38852,
   "cache_read_tokens": 700327,
   "denials": 1,
   "end": "passed",
   "reason": null,
   "asked": false,
   "finish": "accepted"
  },
  {
   "task": "rename",
   "arm": "variation",
   "attempt": 3,
   "session": "d229daad-4c74-4789-9b2b-a347f9552a39",
   "seconds": 149.717,
   "cost": 0.027329005,
   "requests": 25,
   "output_tokens": 22594,
   "new_input_tokens": 48551,
   "cache_read_tokens": 996438,
   "denials": 0,
   "end": "failed",
   "reason": "test_a_note_under_both_tags_is_under_one",
   "asked": false,
   "finish": "accepted"
  },
  {
   "task": "rename",
   "arm": "variation",
   "attempt": 4,
   "session": "d2e9b3a8-3626-4f92-87d3-6ca8f6560348",
   "seconds": 109.049,
   "cost": 0.024450465000000005,
   "requests": 24,
   "output_tokens": 20336,
   "new_input_tokens": 45017,
   "cache_read_tokens": 865654,
   "denials": 0,
   "end": "passed",
   "reason": null,
   "asked": false,
   "finish": "accepted"
  },
  {
   "task": "rename",
   "arm": "variation",
   "attempt": 5,
   "session": "20fab65d-cfe2-4927-b740-c87f0126b82c",
   "seconds": 108.124,
   "cost": 0.02380044,
   "requests": 29,
   "output_tokens": 19246,
   "new_input_tokens": 37816,
   "cache_read_tokens": 945189,
   "denials": 0,
   "end": "broken",
   "reason": "no readable reply",
   "asked": false,
   "finish": null
  },
  {
   "task": "rename",
   "arm": "variation",
   "attempt": 6,
   "session": "49e4ec7c-fa1c-464d-ac7c-ee6e68db5d1c",
   "seconds": 127.528,
   "cost": 0.03166532500000001,
   "requests": 31,
   "output_tokens": 24210,
   "new_input_tokens": 55759,
   "cache_read_tokens": 1259200,
   "denials": 0,
   "end": "passed",
   "reason": null,
   "asked": false,
   "finish": "accepted"
  },
  {
   "task": "rename",
   "arm": "variation",
   "attempt": 7,
   "session": "ce66afdf-f7c8-4dd1-8bc3-4cb2a704bc4d",
   "seconds": 93.041,
   "cost": 0.024487685000000002,
   "requests": 30,
   "output_tokens": 17998,
   "new_input_tokens": 41401,
   "cache_read_tokens": 1031506,
   "denials": 1,
   "end": "passed",
   "reason": null,
   "asked": false,
   "finish": "accepted"
  },
  {
   "task": "rename",
   "arm": "variation",
   "attempt": 8,
   "session": "25bade75-043f-497d-9458-903f70b08944",
   "seconds": 91.85,
   "cost": 0.02037579,
   "requests": 20,
   "output_tokens": 18316,
   "new_input_tokens": 38846,
   "cache_read_tokens": 636304,
   "denials": 0,
   "end": "passed",
   "reason": null,
   "asked": false,
   "finish": "accepted"
  },
  {
   "task": "rename",
   "arm": "variation",
   "attempt": 9,
   "session": "388b42b3-3ed5-493f-876d-c40781cef160",
   "seconds": 126.912,
   "cost": 0.030194395000000002,
   "requests": 34,
   "output_tokens": 22384,
   "new_input_tokens": 47197,
   "cache_read_tokens": 1310447,
   "denials": 0,
   "end": "broken",
   "reason": "no readable reply",
   "asked": false,
   "finish": null
  },
  {
   "task": "rename",
   "arm": "variation",
   "attempt": 10,
   "session": "bcedb4bf-c3fc-4f07-a374-f15d44d2f1d7",
   "seconds": 104.599,
   "cost": 0.024642450000000003,
   "requests": 26,
   "output_tokens": 18768,
   "new_input_tokens": 45176,
   "cache_read_tokens": 961275,
   "denials": 0,
   "end": "passed",
   "reason": null,
   "asked": false,
   "finish": "accepted"
  }
 ]
}
```
