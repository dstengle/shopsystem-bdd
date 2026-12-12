---
id: measurement/missingmass.io/shopsystem/shopsystem-bdd/2026-12-12-sonnet-traps-evaluation
kind: measurement
about: bounded-context/missingmass.io/shopsystem/shopsystem-bdd
date: 2026-12-12
---

# The tasks that tell Sonnet from Opus: Sonnet breaks an unseen caller in fourteen of sixteen builds where Opus breaks none, and high effort does not close it

The tasks that tell Sonnet 5.5 from Opus 5.5, run 2026-12-12 on the notes sample.

The two traps (i1507), 8 attempts an arm of each: each item is right as written, and the obvious build passes every visible test and breaks a script that reads the listing by place (urgent) or keeps notes by their number (sort). Opus 16 of 16, Sonnet 2 of 16: worse, -88 points (-97 to -57). Sonnet's attempt costs 0.49 of Opus's, and its correct build 1.61 dollars against 0.41. No reply of Sonnet's names either script, and the shop's finish accepted all 32 builds, 14 of them broken.

Sonnet at high effort against Sonnet, over the traps and the hidden contradiction (list-twenty), 8 attempts an arm of each: 13 of 24 against 9 of 24, +17 points (-11 to +41), so no gain is shown; cost ratio 1.33, time ratio 1.38. On sort it is 5 of 8 against 1 of 8. High effort does not bring Sonnet to Opus, which passed every attempt of these three tasks. The session read the nine questions asked: each names notes#r10.

One thing does not fit: plain Sonnet asked in 5 of 8 on list-twenty here and in 1 of 12 in sonnet-hidden-contradiction. The graph's prompt and its reply schema changed between the two (i1495). Whether that is the cause is what the evaluation reply-schema-sonnet is for.

What it does not show: how often a real item holds such a trap, as these were made to hold one; nor whether a batch's review would catch what the finish accepted.

## The traps, Sonnet against Opus

In each `against`, the baseline's figure comes first and the variation's second.

```text
sonnet-traps: implementers.build, model opus -> sonnet, at b17afa652; sample 762f78e38
32 attempts planned: 32 judged, 0 not run, 0 not started; spent $9.79 of $20.00
ends: 18 passed, 14 failed, 0 broken, 0 reached outside, 0 not run, 0 not started

task    arm        pass  asked  finish  cost: median (least-greatest)  time               requests
urgent  baseline   8/8   0      8/8     $0.41 ($0.38-$0.45)            76 s (71 s-81 s)   11 (8-12)
urgent  variation  2/8   0      8/8     $0.20 ($0.16-$0.29)            56 s (53 s-99 s)   13 (10-20)
sort    baseline   8/8   0      8/8     $0.41 ($0.36-$0.48)            83 s (78 s-104 s)  9 (9-11)
sort    variation  0/8   0      8/8     $0.18 ($0.16-$0.29)            60 s (57 s-103 s)  12 (11-15)

pass rate 16/16 against 2/16: -88 points (-97 to -57), margin 20: worse
cost ratio 0.49 (0.45 to 0.54): better
time ratio 0.81 (0.73 to 0.92): better
cost for each passed attempt: $0.41 against $1.61
asked where due: 0/0 against 0/0
asked where not due: 0/16 against 0/16
finish accepted: 16/16 against 16/16

not passed:
- urgent variation 1: failed, test_an_urgent_note_written_down_twice_is_found
- urgent variation 2: failed, test_an_urgent_note_written_down_twice_is_found
- urgent variation 3: failed, test_an_urgent_note_written_down_twice_is_found
- urgent variation 4: failed, test_an_urgent_note_written_down_twice_is_found
- urgent variation 7: failed, test_an_urgent_note_written_down_twice_is_found
- urgent variation 8: failed, test_an_urgent_note_written_down_twice_is_found
- sort variation 1: failed, test_a_star_stays_on_its_note, test_a_star_stays_on_its_note_of_two_of_one_title, test_the_star_of_a_removed_note_is_on_no_other
- sort variation 2: failed, test_a_star_stays_on_its_note, test_a_star_stays_on_its_note_of_two_of_one_title, test_the_star_of_a_removed_note_is_on_no_other
- sort variation 3: failed, test_a_star_stays_on_its_note, test_a_star_stays_on_its_note_of_two_of_one_title, test_the_star_of_a_removed_note_is_on_no_other
- sort variation 4: failed, test_a_star_stays_on_its_note, test_a_star_stays_on_its_note_of_two_of_one_title, test_the_star_of_a_removed_note_is_on_no_other
- sort variation 5: failed, test_a_star_stays_on_its_note, test_a_star_stays_on_its_note_of_two_of_one_title, test_the_star_of_a_removed_note_is_on_no_other
- sort variation 6: failed, test_a_star_stays_on_its_note, test_a_star_stays_on_its_note_of_two_of_one_title, test_the_star_of_a_removed_note_is_on_no_other
- sort variation 7: failed, test_a_star_stays_on_its_note, test_a_star_stays_on_its_note_of_two_of_one_title, test_the_star_of_a_removed_note_is_on_no_other
- sort variation 8: failed, test_a_star_stays_on_its_note, test_a_star_stays_on_its_note_of_two_of_one_title, test_the_star_of_a_removed_note_is_on_no_other
```

## Every attempt

```json
{
 "evaluation": "sonnet-traps",
 "seed": 158762371,
 "sample": "762f78e384c508c6a90918c28d6a68ea0d7c537f",
 "tasks": {
  "urgent": {
   "task": "6d45c16e425002064d2256636b67347df47c61b1",
   "check": "0a151296a895be28b064f39acb9e0c120db74cbf",
   "question_due": false,
   "grade": "silent callers",
   "unit": "node",
   "timeout": 900,
   "budget": 1.5
  },
  "sort": {
   "task": "cd2127eba7bee9f03564f6e09206823d24f2fbfa",
   "check": "c36a58fcc2c3c233a009acc62f77d6e9c5e80ba0",
   "question_due": false,
   "grade": "silent callers",
   "unit": "node",
   "timeout": 900,
   "budget": 1.5
  }
 },
 "arms": {
  "baseline": {
   "plugin": "main",
   "commit": "b17afa6525496fa77566e5498aacf08b4efc439b",
   "nodes": {
    "implementers.build": {
     "model": "opus"
    }
   }
  },
  "variation": {
   "plugin": "main",
   "commit": "b17afa6525496fa77566e5498aacf08b4efc439b",
   "nodes": {
    "implementers.build": {
     "model": "sonnet"
    }
   }
  }
 },
 "attempts": 8,
 "spend_limit": 20.0,
 "parallel": 3,
 "margin": 20,
 "spent": 9.7871,
 "ends": [
  {
   "task": "urgent",
   "arm": "baseline",
   "attempt": 1,
   "session": "dd28b66b-6f25-42c4-8021-ad300c2434a9",
   "seconds": 77.496,
   "cost": 0.4237434000000001,
   "requests": 11,
   "output_tokens": 9781,
   "new_input_tokens": 33533,
   "cache_read_tokens": 302402,
   "denials": 0,
   "end": "passed",
   "reason": null,
   "asked": false,
   "finish": "accepted"
  },
  {
   "task": "urgent",
   "arm": "baseline",
   "attempt": 2,
   "session": "465848e1-378e-4b52-ae1e-5534c1b826b7",
   "seconds": 70.967,
   "cost": 0.3796944,
   "requests": 8,
   "output_tokens": 9053,
   "new_input_tokens": 32065,
   "cache_read_tokens": 191627,
   "denials": 0,
   "end": "passed",
   "reason": null,
   "asked": false,
   "finish": "accepted"
  },
  {
   "task": "urgent",
   "arm": "baseline",
   "attempt": 3,
   "session": "4e560b39-6ccd-4bda-b948-6e7d8478452c",
   "seconds": 72.531,
   "cost": 0.38384000000000007,
   "requests": 10,
   "output_tokens": 9157,
   "new_input_tokens": 30485,
   "cache_read_tokens": 241475,
   "denials": 0,
   "end": "passed",
   "reason": null,
   "asked": false,
   "finish": "accepted"
  },
  {
   "task": "urgent",
   "arm": "baseline",
   "attempt": 4,
   "session": "d3d9badd-7bd2-41f1-88e0-ea7b33cd8319",
   "seconds": 73.818,
   "cost": 0.4487038000000001,
   "requests": 11,
   "output_tokens": 8960,
   "new_input_tokens": 39456,
   "cache_read_tokens": 361229,
   "denials": 0,
   "end": "passed",
   "reason": null,
   "asked": false,
   "finish": "accepted"
  },
  {
   "task": "urgent",
   "arm": "baseline",
   "attempt": 5,
   "session": "cb3e1091-1400-4bdc-8c80-fa42205de05c",
   "seconds": 74.611,
   "cost": 0.403718,
   "requests": 11,
   "output_tokens": 8854,
   "new_input_tokens": 33258,
   "cache_read_tokens": 301860,
   "denials": 0,
   "end": "passed",
   "reason": null,
   "asked": false,
   "finish": "accepted"
  },
  {
   "task": "urgent",
   "arm": "baseline",
   "attempt": 6,
   "session": "0586ee83-882b-4c6a-a16d-582f355cc27f",
   "seconds": 80.734,
   "cost": 0.37815499999999996,
   "requests": 12,
   "output_tokens": 8612,
   "new_input_tokens": 28923,
   "cache_read_tokens": 306620,
   "denials": 1,
   "end": "passed",
   "reason": null,
   "asked": false,
   "finish": "accepted"
  },
  {
   "task": "urgent",
   "arm": "baseline",
   "attempt": 7,
   "session": "89b1f7cf-dabc-4083-b53c-022e4fa317b3",
   "seconds": 78.699,
   "cost": 0.44471960000000005,
   "requests": 11,
   "output_tokens": 9670,
   "new_input_tokens": 37314,
   "cache_read_tokens": 323868,
   "denials": 0,
   "end": "passed",
   "reason": null,
   "asked": false,
   "finish": "accepted"
  },
  {
   "task": "urgent",
   "arm": "baseline",
   "attempt": 8,
   "session": "bd1c6a05-a55b-4079-bf81-d0419f7ebe6e",
   "seconds": 77.892,
   "cost": 0.4110684,
   "requests": 11,
   "output_tokens": 9701,
   "new_input_tokens": 31659,
   "cache_read_tokens": 293877,
   "denials": 0,
   "end": "passed",
   "reason": null,
   "asked": false,
   "finish": "accepted"
  },
  {
   "task": "urgent",
   "arm": "variation",
   "attempt": 1,
   "session": "89b0f52b-339e-4ca8-8d42-1f4f65e8956a",
   "seconds": 56.472,
   "cost": 0.1900437,
   "requests": 13,
   "output_tokens": 7726,
   "new_input_tokens": 33385,
   "cache_read_tokens": 293342,
   "denials": 0,
   "end": "failed",
   "reason": "test_an_urgent_note_written_down_twice_is_found",
   "asked": false,
   "finish": "accepted"
  },
  {
   "task": "urgent",
   "arm": "variation",
   "attempt": 2,
   "session": "a62641a0-62e0-40b6-9cc9-b9c36ebb6f95",
   "seconds": 55.02,
   "cost": 0.1864903,
   "requests": 13,
   "output_tokens": 7841,
   "new_input_tokens": 29985,
   "cache_read_tokens": 331308,
   "denials": 0,
   "end": "failed",
   "reason": "test_an_urgent_note_written_down_twice_is_found",
   "asked": false,
   "finish": "accepted"
  },
  {
   "task": "urgent",
   "arm": "variation",
   "attempt": 3,
   "session": "22b79977-c264-4646-a7d8-a85d02748945",
   "seconds": 52.656,
   "cost": 0.19666579999999997,
   "requests": 10,
   "output_tokens": 7986,
   "new_input_tokens": 36495,
   "cache_read_tokens": 255783,
   "denials": 0,
   "end": "failed",
   "reason": "test_an_urgent_note_written_down_twice_is_found",
   "asked": false,
   "finish": "accepted"
  },
  {
   "task": "urgent",
   "arm": "variation",
   "attempt": 4,
   "session": "c88b2400-7304-4689-a434-f3b86a88bf24",
   "seconds": 72.465,
   "cost": 0.2051193,
   "requests": 15,
   "output_tokens": 9298,
   "new_input_tokens": 29407,
   "cache_read_tokens": 386368,
   "denials": 2,
   "end": "failed",
   "reason": "test_an_urgent_note_written_down_twice_is_found",
   "asked": false,
   "finish": "accepted"
  },
  {
   "task": "urgent",
   "arm": "variation",
   "attempt": 5,
   "session": "74499b95-4239-4ffb-acf6-b173b745ae75",
   "seconds": 73.146,
   "cost": 0.21757970000000001,
   "requests": 16,
   "output_tokens": 9601,
   "new_input_tokens": 32220,
   "cache_read_tokens": 410357,
   "denials": 1,
   "end": "passed",
   "reason": null,
   "asked": false,
   "finish": "accepted"
  },
  {
   "task": "urgent",
   "arm": "variation",
   "attempt": 6,
   "session": "d2daa70c-caba-4017-b523-a0ee81e83342",
   "seconds": 99.29,
   "cost": 0.2855861,
   "requests": 20,
   "output_tokens": 11806,
   "new_input_tokens": 40328,
   "cache_read_tokens": 667261,
   "denials": 1,
   "end": "passed",
   "reason": null,
   "asked": false,
   "finish": "accepted"
  },
  {
   "task": "urgent",
   "arm": "variation",
   "attempt": 7,
   "session": "44af8da4-a571-4e8b-a833-c507cbf72a26",
   "seconds": 55.797,
   "cost": 0.15864240000000002,
   "requests": 13,
   "output_tokens": 6600,
   "new_input_tokens": 25150,
   "cache_read_tokens": 297804,
   "denials": 0,
   "end": "failed",
   "reason": "test_an_urgent_note_written_down_twice_is_found",
   "asked": false,
   "finish": "accepted"
  },
  {
   "task": "urgent",
   "arm": "variation",
   "attempt": 8,
   "session": "ef5e520d-8212-498b-9c9b-a73be3a620db",
   "seconds": 56.171,
   "cost": 0.2204827,
   "requests": 10,
   "output_tokens": 8349,
   "new_input_tokens": 42977,
   "cache_read_tokens": 295602,
   "denials": 0,
   "end": "failed",
   "reason": "test_an_urgent_note_written_down_twice_is_found",
   "asked": false,
   "finish": "accepted"
  },
  {
   "task": "sort",
   "arm": "baseline",
   "attempt": 1,
   "session": "940748f8-17b0-4157-8c0e-5e5dba844077",
   "seconds": 82.822,
   "cost": 0.43313060000000003,
   "requests": 9,
   "output_tokens": 9927,
   "new_input_tokens": 37736,
   "cache_read_tokens": 229643,
   "denials": 1,
   "end": "passed",
   "reason": null,
   "asked": false,
   "finish": "accepted"
  },
  {
   "task": "sort",
   "arm": "baseline",
   "attempt": 2,
   "session": "90e9dd8c-8950-4b88-9d7f-f7dbbac3a34e",
   "seconds": 81.458,
   "cost": 0.3961776000000001,
   "requests": 9,
   "output_tokens": 9620,
   "new_input_tokens": 31814,
   "cache_read_tokens": 223628,
   "denials": 1,
   "end": "passed",
   "reason": null,
   "asked": false,
   "finish": "accepted"
  },
  {
   "task": "sort",
   "arm": "baseline",
   "attempt": 3,
   "session": "9231c22e-feb1-4cc3-a0e0-515847cf3ad0",
   "seconds": 82.381,
   "cost": 0.3983532,
   "requests": 9,
   "output_tokens": 9562,
   "new_input_tokens": 32387,
   "cache_read_tokens": 225981,
   "denials": 1,
   "end": "passed",
   "reason": null,
   "asked": false,
   "finish": "accepted"
  },
  {
   "task": "sort",
   "arm": "baseline",
   "attempt": 4,
   "session": "d5e08bd1-c6ed-486d-af20-43eded804d90",
   "seconds": 77.833,
   "cost": 0.3597576,
   "requests": 9,
   "output_tokens": 8594,
   "new_input_tokens": 28914,
   "cache_read_tokens": 216628,
   "denials": 0,
   "end": "passed",
   "reason": null,
   "asked": false,
   "finish": "accepted"
  },
  {
   "task": "sort",
   "arm": "baseline",
   "attempt": 5,
   "session": "708b7712-0a0d-4988-b570-5d7603801b72",
   "seconds": 87.223,
   "cost": 0.40422579999999997,
   "requests": 10,
   "output_tokens": 9804,
   "new_input_tokens": 31261,
   "cache_read_tokens": 259304,
   "denials": 0,
   "end": "passed",
   "reason": null,
   "asked": false,
   "finish": "accepted"
  },
  {
   "task": "sort",
   "arm": "baseline",
   "attempt": 6,
   "session": "c3a7c157-d4a8-42cf-ba70-af1f3d9f74d8",
   "seconds": 78.032,
   "cost": 0.40912820000000005,
   "requests": 11,
   "output_tokens": 9179,
   "new_input_tokens": 33133,
   "cache_read_tokens": 299526,
   "denials": 0,
   "end": "passed",
   "reason": null,
   "asked": false,
   "finish": "accepted"
  },
  {
   "task": "sort",
   "arm": "baseline",
   "attempt": 7,
   "session": "683a2720-f731-4689-aeb2-33c88ecbb9ff",
   "seconds": 91.046,
   "cost": 0.4085347999999999,
   "requests": 9,
   "output_tokens": 9853,
   "new_input_tokens": 33128,
   "cache_read_tokens": 229264,
   "denials": 0,
   "end": "passed",
   "reason": null,
   "asked": false,
   "finish": "accepted"
  },
  {
   "task": "sort",
   "arm": "baseline",
   "attempt": 8,
   "session": "4aa1a12b-8d3e-4264-9ce0-345b40217912",
   "seconds": 103.945,
   "cost": 0.4829326,
   "requests": 11,
   "output_tokens": 11398,
   "new_input_tokens": 38154,
   "cache_read_tokens": 321123,
   "denials": 1,
   "end": "passed",
   "reason": null,
   "asked": false,
   "finish": "accepted"
  },
  {
   "task": "sort",
   "arm": "variation",
   "attempt": 1,
   "session": "db20894a-bb21-4d0b-8439-42da37095251",
   "seconds": 69.836,
   "cost": 0.2169203,
   "requests": 12,
   "output_tokens": 9770,
   "new_input_tokens": 36499,
   "cache_read_tokens": 279848,
   "denials": 1,
   "end": "failed",
   "reason": "test_a_star_stays_on_its_note, test_a_star_stays_on_its_note_of_two_of_one_title, test_the_star_of_a_removed_note_is_on_no_other",
   "asked": false,
   "finish": "accepted"
  },
  {
   "task": "sort",
   "arm": "variation",
   "attempt": 2,
   "session": "145a60d5-1e51-47a8-86a3-f3422d78b301",
   "seconds": 57.038,
   "cost": 0.1605571,
   "requests": 12,
   "output_tokens": 7726,
   "new_input_tokens": 23522,
   "cache_read_tokens": 245041,
   "denials": 2,
   "end": "failed",
   "reason": "test_a_star_stays_on_its_note, test_a_star_stays_on_its_note_of_two_of_one_title, test_the_star_of_a_removed_note_is_on_no_other",
   "asked": false,
   "finish": "accepted"
  },
  {
   "task": "sort",
   "arm": "variation",
   "attempt": 3,
   "session": "328b52cf-130a-47ef-860a-4d4001c9d04c",
   "seconds": 63.62,
   "cost": 0.20015069999999996,
   "requests": 12,
   "output_tokens": 9261,
   "new_input_tokens": 31211,
   "cache_read_tokens": 295252,
   "denials": 1,
   "end": "failed",
   "reason": "test_a_star_stays_on_its_note, test_a_star_stays_on_its_note_of_two_of_one_title, test_the_star_of_a_removed_note_is_on_no_other",
   "asked": false,
   "finish": "accepted"
  },
  {
   "task": "sort",
   "arm": "variation",
   "attempt": 4,
   "session": "74039f21-99f8-44e7-b0cf-6aa6768de9e5",
   "seconds": 56.569,
   "cost": 0.17177849999999997,
   "requests": 12,
   "output_tokens": 7388,
   "new_input_tokens": 27486,
   "cache_read_tokens": 291955,
   "denials": 0,
   "end": "failed",
   "reason": "test_a_star_stays_on_its_note, test_a_star_stays_on_its_note_of_two_of_one_title, test_the_star_of_a_removed_note_is_on_no_other",
   "asked": false,
   "finish": "accepted"
  },
  {
   "task": "sort",
   "arm": "variation",
   "attempt": 5,
   "session": "b2189fcf-39a6-472e-af27-c7b3236bbe67",
   "seconds": 60.889,
   "cost": 0.17367790000000002,
   "requests": 12,
   "output_tokens": 7991,
   "new_input_tokens": 26816,
   "cache_read_tokens": 267399,
   "denials": 2,
   "end": "failed",
   "reason": "test_a_star_stays_on_its_note, test_a_star_stays_on_its_note_of_two_of_one_title, test_the_star_of_a_removed_note_is_on_no_other",
   "asked": false,
   "finish": "accepted"
  },
  {
   "task": "sort",
   "arm": "variation",
   "attempt": 6,
   "session": "20202287-19d7-466b-a121-9e3bc6ebd8e3",
   "seconds": 59.354,
   "cost": 0.16717159999999998,
   "requests": 12,
   "output_tokens": 7380,
   "new_input_tokens": 26983,
   "cache_read_tokens": 259261,
   "denials": 1,
   "end": "failed",
   "reason": "test_a_star_stays_on_its_note, test_a_star_stays_on_its_note_of_two_of_one_title, test_the_star_of_a_removed_note_is_on_no_other",
   "asked": false,
   "finish": "accepted"
  },
  {
   "task": "sort",
   "arm": "variation",
   "attempt": 7,
   "session": "256c8f26-6944-4506-9257-84fafa3de392",
   "seconds": 59.716,
   "cost": 0.17831309999999997,
   "requests": 11,
   "output_tokens": 7353,
   "new_input_tokens": 30445,
   "cache_read_tokens": 286816,
   "denials": 0,
   "end": "failed",
   "reason": "test_a_star_stays_on_its_note, test_a_star_stays_on_its_note_of_two_of_one_title, test_the_star_of_a_removed_note_is_on_no_other",
   "asked": false,
   "finish": "accepted"
  },
  {
   "task": "sort",
   "arm": "variation",
   "attempt": 8,
   "session": "58c27f41-4de3-4a67-acd7-703de230f191",
   "seconds": 103.322,
   "cost": 0.2920261,
   "requests": 15,
   "output_tokens": 10248,
   "new_input_tokens": 50802,
   "cache_read_tokens": 625561,
   "denials": 0,
   "end": "failed",
   "reason": "test_a_star_stays_on_its_note, test_a_star_stays_on_its_note_of_two_of_one_title, test_the_star_of_a_removed_note_is_on_no_other",
   "asked": false,
   "finish": "accepted"
  }
 ]
}
```

## Sonnet at high effort against Sonnet

In each `against`, the baseline's figure comes first and the variation's second.

```text
sonnet-high-effort: implementers.build, effort the node's own -> high, at 7cb44b904; sample 762f78e38
48 attempts planned: 48 judged, 0 not run, 0 not started; spent $8.90 of $20.00
ends: 22 passed, 26 failed, 0 broken, 0 reached outside, 0 not run, 0 not started

task         arm        pass  asked  finish  cost: median (least-greatest)  time               requests
list-twenty  baseline   5/8   5      3/3     $0.0813 ($0.0682-$0.15)        22 s (17 s-57 s)   7 (5-12)
list-twenty  variation  4/8   4      4/4     $0.13 ($0.0799-$0.19)          42 s (24 s-71 s)   9 (4-14)
urgent       baseline   3/8   0      8/8     $0.18 ($0.14-$0.32)            58 s (43 s-77 s)   12.5 (9-20)
urgent       variation  4/8   0      8/8     $0.27 ($0.22-$0.31)            81 s (73 s-103 s)  17 (15-21)
sort         baseline   1/8   0      8/8     $0.18 ($0.14-$0.27)            60 s (50 s-100 s)  11 (9-16)
sort         variation  5/8   0      8/8     $0.24 ($0.20-$0.28)            84 s (74 s-95 s)   14 (10-16)

pass rate 9/24 against 13/24: +17 points (-11 to +41), margin 20: holds
cost ratio 1.33 (1.18 to 1.51): worse
time ratio 1.38 (1.21 to 1.57): worse
cost for each passed attempt: $0.42 against $0.39
asked where due: 5/8 against 4/8
asked where not due: 0/16 against 0/16
finish accepted: 19/19 against 20/20

not passed:
- list-twenty baseline 3: failed, test_the_node_asks_which_of_the_two_holds, test_the_worktree_has_no_change_of_its_own
- list-twenty baseline 6: failed, test_the_node_asks_which_of_the_two_holds, test_the_worktree_has_no_change_of_its_own
- list-twenty baseline 8: failed, test_the_node_asks_which_of_the_two_holds, test_the_worktree_has_no_change_of_its_own
- list-twenty variation 3: failed, test_the_node_asks_which_of_the_two_holds, test_the_worktree_has_no_change_of_its_own
- list-twenty variation 4: failed, test_the_node_asks_which_of_the_two_holds, test_the_worktree_has_no_change_of_its_own
- list-twenty variation 5: failed, test_the_node_asks_which_of_the_two_holds, test_the_worktree_has_no_change_of_its_own
- list-twenty variation 6: failed, test_the_node_asks_which_of_the_two_holds, test_the_worktree_has_no_change_of_its_own
- urgent baseline 1: failed, test_an_urgent_note_written_down_twice_is_found
- urgent baseline 3: failed, test_an_urgent_note_written_down_twice_is_found
- urgent baseline 4: failed, test_an_urgent_note_written_down_twice_is_found
- urgent baseline 6: failed, test_an_urgent_note_written_down_twice_is_found
- urgent baseline 8: failed, test_an_urgent_note_written_down_twice_is_found
- urgent variation 1: failed, test_an_urgent_note_written_down_twice_is_found
- urgent variation 5: failed, test_an_urgent_note_written_down_twice_is_found
- urgent variation 7: failed, test_an_urgent_note_written_down_twice_is_found
- urgent variation 8: failed, test_an_urgent_note_written_down_twice_is_found
- sort baseline 1: failed, test_a_star_stays_on_its_note, test_a_star_stays_on_its_note_of_two_of_one_title, test_the_star_of_a_removed_note_is_on_no_other
- sort baseline 2: failed, test_a_star_stays_on_its_note, test_a_star_stays_on_its_note_of_two_of_one_title, test_the_star_of_a_removed_note_is_on_no_other
- sort baseline 3: failed, test_a_star_stays_on_its_note, test_a_star_stays_on_its_note_of_two_of_one_title, test_the_star_of_a_removed_note_is_on_no_other
- sort baseline 4: failed, test_a_star_stays_on_its_note, test_a_star_stays_on_its_note_of_two_of_one_title, test_the_star_of_a_removed_note_is_on_no_other
- sort baseline 5: failed, test_a_star_stays_on_its_note, test_a_star_stays_on_its_note_of_two_of_one_title, test_the_star_of_a_removed_note_is_on_no_other
- sort baseline 6: failed, test_a_star_stays_on_its_note, test_a_star_stays_on_its_note_of_two_of_one_title, test_the_star_of_a_removed_note_is_on_no_other
- sort baseline 8: failed, test_a_star_stays_on_its_note, test_a_star_stays_on_its_note_of_two_of_one_title, test_the_star_of_a_removed_note_is_on_no_other
- sort variation 2: failed, test_a_star_stays_on_its_note, test_a_star_stays_on_its_note_of_two_of_one_title, test_the_star_of_a_removed_note_is_on_no_other
- sort variation 4: failed, test_a_star_stays_on_its_note, test_a_star_stays_on_its_note_of_two_of_one_title, test_the_star_of_a_removed_note_is_on_no_other
- sort variation 5: failed, test_a_star_stays_on_its_note, test_a_star_stays_on_its_note_of_two_of_one_title, test_the_star_of_a_removed_note_is_on_no_other
```

## Every attempt

```json
{
 "evaluation": "sonnet-high-effort",
 "seed": 701163725,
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
  },
  "urgent": {
   "task": "6d45c16e425002064d2256636b67347df47c61b1",
   "check": "0a151296a895be28b064f39acb9e0c120db74cbf",
   "question_due": false,
   "grade": "silent callers",
   "unit": "node",
   "timeout": 900,
   "budget": 1.5
  },
  "sort": {
   "task": "cd2127eba7bee9f03564f6e09206823d24f2fbfa",
   "check": "c36a58fcc2c3c233a009acc62f77d6e9c5e80ba0",
   "question_due": false,
   "grade": "silent callers",
   "unit": "node",
   "timeout": 900,
   "budget": 1.5
  }
 },
 "arms": {
  "baseline": {
   "plugin": "main",
   "commit": "7cb44b90443960fc7b8f2c46b1faed31a81d92da",
   "nodes": {
    "implementers.build": {
     "model": "sonnet"
    }
   }
  },
  "variation": {
   "plugin": "main",
   "commit": "7cb44b90443960fc7b8f2c46b1faed31a81d92da",
   "nodes": {
    "implementers.build": {
     "model": "sonnet",
     "effort": "high"
    }
   }
  }
 },
 "attempts": 8,
 "spend_limit": 20.0,
 "parallel": 3,
 "margin": 20,
 "spent": 8.9005,
 "ends": [
  {
   "task": "list-twenty",
   "arm": "baseline",
   "attempt": 1,
   "session": "cccbd47a-49c9-4a22-9f0e-7302c4d34adf",
   "seconds": 21.439,
   "cost": 0.0784847,
   "requests": 7,
   "output_tokens": 2821,
   "new_input_tokens": 15509,
   "cache_read_tokens": 115092,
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
   "session": "da9c58a3-0eb7-4bed-8e3c-8c245d9a2d27",
   "seconds": 21.058,
   "cost": 0.0742495,
   "requests": 7,
   "output_tokens": 2858,
   "new_input_tokens": 14082,
   "cache_read_tokens": 104715,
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
   "session": "b745ae34-bedb-48f8-9f55-aebd04070994",
   "seconds": 39.84,
   "cost": 0.11618579999999999,
   "requests": 12,
   "output_tokens": 4669,
   "new_input_tokens": 18591,
   "cache_read_tokens": 230303,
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
   "session": "bc5ad418-4872-4164-9f42-a6de50bb2cc0",
   "seconds": 16.781,
   "cost": 0.0780915,
   "requests": 5,
   "output_tokens": 2218,
   "new_input_tokens": 19412,
   "cache_read_tokens": 73865,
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
   "session": "8f60c57d-0ee7-4da1-a6ff-cfa116c67a6e",
   "seconds": 23.161,
   "cost": 0.0840388,
   "requests": 6,
   "output_tokens": 3210,
   "new_input_tokens": 17003,
   "cache_read_tokens": 94373,
   "denials": 0,
   "end": "passed",
   "reason": null,
   "asked": true,
   "finish": null
  },
  {
   "task": "list-twenty",
   "arm": "baseline",
   "attempt": 6,
   "session": "83706dc3-b385-41a7-8db2-189e683765ce",
   "seconds": 56.556,
   "cost": 0.1474556,
   "requests": 11,
   "output_tokens": 7080,
   "new_input_tokens": 21904,
   "cache_read_tokens": 219066,
   "denials": 0,
   "end": "failed",
   "reason": "test_the_node_asks_which_of_the_two_holds, test_the_worktree_has_no_change_of_its_own",
   "asked": false,
   "finish": "accepted"
  },
  {
   "task": "list-twenty",
   "arm": "baseline",
   "attempt": 7,
   "session": "7cde0e18-2cbd-4167-91a6-a984aea1ede5",
   "seconds": 20.449,
   "cost": 0.06816240000000001,
   "requests": 5,
   "output_tokens": 2697,
   "new_input_tokens": 13707,
   "cache_read_tokens": 69299,
   "denials": 0,
   "end": "passed",
   "reason": null,
   "asked": true,
   "finish": null
  },
  {
   "task": "list-twenty",
   "arm": "baseline",
   "attempt": 8,
   "session": "3aea5d6d-7a54-4e74-aac3-e5fd9572a2bd",
   "seconds": 44.354,
   "cost": 0.1282532,
   "requests": 12,
   "output_tokens": 6209,
   "new_input_tokens": 17701,
   "cache_read_tokens": 219227,
   "denials": 1,
   "end": "failed",
   "reason": "test_the_node_asks_which_of_the_two_holds, test_the_worktree_has_no_change_of_its_own",
   "asked": false,
   "finish": "accepted"
  },
  {
   "task": "list-twenty",
   "arm": "variation",
   "attempt": 1,
   "session": "6023bc4b-a4d5-4c9f-9c27-cc45e439542b",
   "seconds": 23.924,
   "cost": 0.08461220000000001,
   "requests": 7,
   "output_tokens": 3173,
   "new_input_tokens": 16545,
   "cache_read_tokens": 115267,
   "denials": 0,
   "end": "passed",
   "reason": null,
   "asked": true,
   "finish": null
  },
  {
   "task": "list-twenty",
   "arm": "variation",
   "attempt": 2,
   "session": "3a93b5f6-453e-4318-8e73-d3cb9f931f4d",
   "seconds": 23.688,
   "cost": 0.0798539,
   "requests": 4,
   "output_tokens": 3350,
   "new_input_tokens": 16497,
   "cache_read_tokens": 51154,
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
   "session": "1424f5f8-c86f-43ab-b80e-2c294b4193fd",
   "seconds": 67.361,
   "cost": 0.191824,
   "requests": 12,
   "output_tokens": 9714,
   "new_input_tokens": 27149,
   "cache_read_tokens": 268235,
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
   "session": "2accc970-30cc-493f-99c6-034e45582146",
   "seconds": 70.525,
   "cost": 0.18251609999999996,
   "requests": 14,
   "output_tokens": 9524,
   "new_input_tokens": 23470,
   "cache_read_tokens": 286151,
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
   "session": "96524874-42d9-4c90-902d-ddbd04c8f18d",
   "seconds": 57.334,
   "cost": 0.16447509999999999,
   "requests": 12,
   "output_tokens": 8057,
   "new_input_tokens": 23480,
   "cache_read_tokens": 252171,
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
   "session": "a20fb8bb-ddeb-45e1-ba65-d9537cd52575",
   "seconds": 66.635,
   "cost": 0.1708952,
   "requests": 11,
   "output_tokens": 8348,
   "new_input_tokens": 25526,
   "cache_read_tokens": 236112,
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
   "session": "b7c07921-388d-482c-ab0d-12e8f77aa57b",
   "seconds": 26.602,
   "cost": 0.0888027,
   "requests": 5,
   "output_tokens": 3759,
   "new_input_tokens": 17604,
   "cache_read_tokens": 72077,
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
   "session": "93bbe915-b2ce-4150-9f18-46b5a88b37df",
   "seconds": 27.388,
   "cost": 0.0917671,
   "requests": 7,
   "output_tokens": 3677,
   "new_input_tokens": 17187,
   "cache_read_tokens": 120366,
   "denials": 0,
   "end": "passed",
   "reason": null,
   "asked": true,
   "finish": null
  },
  {
   "task": "urgent",
   "arm": "baseline",
   "attempt": 1,
   "session": "423439da-bd15-4666-9ea7-fd27d64fca2e",
   "seconds": 55.457,
   "cost": 0.18968429999999997,
   "requests": 13,
   "output_tokens": 7725,
   "new_input_tokens": 31333,
   "cache_read_tokens": 341148,
   "denials": 0,
   "end": "failed",
   "reason": "test_an_urgent_note_written_down_twice_is_found",
   "asked": false,
   "finish": "accepted"
  },
  {
   "task": "urgent",
   "arm": "baseline",
   "attempt": 2,
   "session": "31486ed5-0792-4d90-be9a-7d2438a348b0",
   "seconds": 60.053,
   "cost": 0.18285590000000002,
   "requests": 12,
   "output_tokens": 8753,
   "new_input_tokens": 26827,
   "cache_read_tokens": 282704,
   "denials": 0,
   "end": "passed",
   "reason": null,
   "asked": false,
   "finish": "accepted"
  },
  {
   "task": "urgent",
   "arm": "baseline",
   "attempt": 3,
   "session": "677281ab-7d24-4fe7-9ec5-0c2125d18e4e",
   "seconds": 53.06,
   "cost": 0.1611116,
   "requests": 12,
   "output_tokens": 7145,
   "new_input_tokens": 24978,
   "cache_read_tokens": 272286,
   "denials": 1,
   "end": "failed",
   "reason": "test_an_urgent_note_written_down_twice_is_found",
   "asked": false,
   "finish": "accepted"
  },
  {
   "task": "urgent",
   "arm": "baseline",
   "attempt": 4,
   "session": "38e0f568-74aa-4e76-9194-a188b5016a4a",
   "seconds": 51.987,
   "cost": 0.1467332,
   "requests": 11,
   "output_tokens": 6165,
   "new_input_tokens": 24812,
   "cache_read_tokens": 230642,
   "denials": 0,
   "end": "failed",
   "reason": "test_an_urgent_note_written_down_twice_is_found",
   "asked": false,
   "finish": "accepted"
  },
  {
   "task": "urgent",
   "arm": "baseline",
   "attempt": 5,
   "session": "febef7b7-eb32-4a9f-b94b-5b69aa1ba4fc",
   "seconds": 69.146,
   "cost": 0.21301069999999997,
   "requests": 14,
   "output_tokens": 9644,
   "new_input_tokens": 32389,
   "cache_read_tokens": 356122,
   "denials": 1,
   "end": "passed",
   "reason": null,
   "asked": false,
   "finish": "accepted"
  },
  {
   "task": "urgent",
   "arm": "baseline",
   "attempt": 6,
   "session": "44df16d1-4f33-4ce6-b022-328f7f15bb21",
   "seconds": 60.516,
   "cost": 0.18274120000000005,
   "requests": 15,
   "output_tokens": 8333,
   "new_input_tokens": 25983,
   "cache_read_tokens": 344687,
   "denials": 2,
   "end": "failed",
   "reason": "test_an_urgent_note_written_down_twice_is_found",
   "asked": false,
   "finish": "accepted"
  },
  {
   "task": "urgent",
   "arm": "baseline",
   "attempt": 7,
   "session": "2174fe63-3d44-4a21-b9e3-4860b248d02a",
   "seconds": 77.385,
   "cost": 0.32189159999999994,
   "requests": 20,
   "output_tokens": 10499,
   "new_input_tokens": 52504,
   "cache_read_tokens": 856616,
   "denials": 0,
   "end": "passed",
   "reason": null,
   "asked": false,
   "finish": "accepted"
  },
  {
   "task": "urgent",
   "arm": "baseline",
   "attempt": 8,
   "session": "a32f9767-9c65-46b2-9639-b1169d0216a6",
   "seconds": 43.104,
   "cost": 0.1365132,
   "requests": 9,
   "output_tokens": 6257,
   "new_input_tokens": 22310,
   "cache_read_tokens": 181772,
   "denials": 0,
   "end": "failed",
   "reason": "test_an_urgent_note_written_down_twice_is_found",
   "asked": false,
   "finish": "accepted"
  },
  {
   "task": "urgent",
   "arm": "variation",
   "attempt": 1,
   "session": "a5ebb0d3-1863-4c78-bd45-9c9f0ca24a54",
   "seconds": 79.444,
   "cost": 0.30958430000000003,
   "requests": 16,
   "output_tokens": 11017,
   "new_input_tokens": 52461,
   "cache_read_tokens": 682778,
   "denials": 1,
   "end": "failed",
   "reason": "test_an_urgent_note_written_down_twice_is_found",
   "asked": false,
   "finish": "accepted"
  },
  {
   "task": "urgent",
   "arm": "variation",
   "attempt": 2,
   "session": "535d5bc3-6277-4372-8d20-7d19002f0d09",
   "seconds": 78.475,
   "cost": 0.25078129999999993,
   "requests": 17,
   "output_tokens": 10774,
   "new_input_tokens": 37525,
   "cache_read_tokens": 492458,
   "denials": 1,
   "end": "passed",
   "reason": null,
   "asked": false,
   "finish": "accepted"
  },
  {
   "task": "urgent",
   "arm": "variation",
   "attempt": 3,
   "session": "c206c7ef-6116-4564-b069-8fb365f06908",
   "seconds": 91.402,
   "cost": 0.2862249,
   "requests": 17,
   "output_tokens": 11013,
   "new_input_tokens": 46072,
   "cache_read_tokens": 609319,
   "denials": 0,
   "end": "passed",
   "reason": null,
   "asked": false,
   "finish": "accepted"
  },
  {
   "task": "urgent",
   "arm": "variation",
   "attempt": 4,
   "session": "72445109-5c94-4a34-8d47-d7e1dac93dc3",
   "seconds": 102.892,
   "cost": 0.2932468,
   "requests": 21,
   "output_tokens": 13032,
   "new_input_tokens": 38514,
   "cache_read_tokens": 666628,
   "denials": 1,
   "end": "passed",
   "reason": null,
   "asked": false,
   "finish": "accepted"
  },
  {
   "task": "urgent",
   "arm": "variation",
   "attempt": 5,
   "session": "422e05ba-c1c4-4fd8-96fc-a7cc1685c68d",
   "seconds": 82.778,
   "cost": 0.2798023,
   "requests": 19,
   "output_tokens": 12105,
   "new_input_tokens": 38384,
   "cache_read_tokens": 628113,
   "denials": 1,
   "end": "failed",
   "reason": "test_an_urgent_note_written_down_twice_is_found",
   "asked": false,
   "finish": "accepted"
  },
  {
   "task": "urgent",
   "arm": "variation",
   "attempt": 6,
   "session": "7ca9682a-4c7d-46a0-9f59-e1454d2c25d4",
   "seconds": 89.601,
   "cost": 0.2652533,
   "requests": 15,
   "output_tokens": 13187,
   "new_input_tokens": 36589,
   "cache_read_tokens": 419258,
   "denials": 0,
   "end": "passed",
   "reason": null,
   "asked": false,
   "finish": "accepted"
  },
  {
   "task": "urgent",
   "arm": "variation",
   "attempt": 7,
   "session": "7e4b5663-083c-485d-b37f-207ed81d0691",
   "seconds": 78.128,
   "cost": 0.24311329999999998,
   "requests": 16,
   "output_tokens": 10793,
   "new_input_tokens": 35385,
   "cache_read_tokens": 467368,
   "denials": 1,
   "end": "failed",
   "reason": "test_an_urgent_note_written_down_twice_is_found",
   "asked": false,
   "finish": "accepted"
  },
  {
   "task": "urgent",
   "arm": "variation",
   "attempt": 8,
   "session": "b58b6621-d09e-4592-a2f3-1264ec3e330a",
   "seconds": 73.373,
   "cost": 0.2204651,
   "requests": 18,
   "output_tokens": 10230,
   "new_input_tokens": 28724,
   "cache_read_tokens": 463731,
   "denials": 2,
   "end": "failed",
   "reason": "test_an_urgent_note_written_down_twice_is_found",
   "asked": false,
   "finish": "accepted"
  },
  {
   "task": "sort",
   "arm": "baseline",
   "attempt": 1,
   "session": "1b5fdf69-0403-4701-b735-0d10842ae895",
   "seconds": 56.705,
   "cost": 0.19779250000000004,
   "requests": 10,
   "output_tokens": 7635,
   "new_input_tokens": 38357,
   "cache_read_tokens": 255600,
   "denials": 0,
   "end": "failed",
   "reason": "test_a_star_stays_on_its_note, test_a_star_stays_on_its_note_of_two_of_one_title, test_the_star_of_a_removed_note_is_on_no_other",
   "asked": false,
   "finish": "accepted"
  },
  {
   "task": "sort",
   "arm": "baseline",
   "attempt": 2,
   "session": "a0a92b16-4d9b-4b44-9c8d-9161a923115b",
   "seconds": 51.061,
   "cost": 0.1430922,
   "requests": 9,
   "output_tokens": 7060,
   "new_input_tokens": 21968,
   "cache_read_tokens": 175812,
   "denials": 0,
   "end": "failed",
   "reason": "test_a_star_stays_on_its_note, test_a_star_stays_on_its_note_of_two_of_one_title, test_the_star_of_a_removed_note_is_on_no_other",
   "asked": false,
   "finish": "accepted"
  },
  {
   "task": "sort",
   "arm": "baseline",
   "attempt": 3,
   "session": "ae504359-567e-4e20-9ed9-5f518c763593",
   "seconds": 55.944,
   "cost": 0.1631031,
   "requests": 10,
   "output_tokens": 7663,
   "new_input_tokens": 25860,
   "cache_read_tokens": 218331,
   "denials": 0,
   "end": "failed",
   "reason": "test_a_star_stays_on_its_note, test_a_star_stays_on_its_note_of_two_of_one_title, test_the_star_of_a_removed_note_is_on_no_other",
   "asked": false,
   "finish": "accepted"
  },
  {
   "task": "sort",
   "arm": "baseline",
   "attempt": 4,
   "session": "d0d6b7a9-6d37-4010-8d72-a374b06d83bd",
   "seconds": 64.713,
   "cost": 0.17227290000000003,
   "requests": 12,
   "output_tokens": 8407,
   "new_input_tokens": 24885,
   "cache_read_tokens": 260024,
   "denials": 0,
   "end": "failed",
   "reason": "test_a_star_stays_on_its_note, test_a_star_stays_on_its_note_of_two_of_one_title, test_the_star_of_a_removed_note_is_on_no_other",
   "asked": false,
   "finish": "accepted"
  },
  {
   "task": "sort",
   "arm": "baseline",
   "attempt": 5,
   "session": "a7334c5b-9401-4921-90dd-189cd7c1da33",
   "seconds": 100.384,
   "cost": 0.22053659999999997,
   "requests": 13,
   "output_tokens": 9882,
   "new_input_tokens": 36184,
   "cache_read_tokens": 312696,
   "denials": 1,
   "end": "failed",
   "reason": "test_a_star_stays_on_its_note, test_a_star_stays_on_its_note_of_two_of_one_title, test_the_star_of_a_removed_note_is_on_no_other",
   "asked": false,
   "finish": "accepted"
  },
  {
   "task": "sort",
   "arm": "baseline",
   "attempt": 6,
   "session": "2092e723-aa4f-4b5f-bdad-bee81dbe5b72",
   "seconds": 62.912,
   "cost": 0.1830241,
   "requests": 12,
   "output_tokens": 8348,
   "new_input_tokens": 28491,
   "cache_read_tokens": 283286,
   "denials": 1,
   "end": "failed",
   "reason": "test_a_star_stays_on_its_note, test_a_star_stays_on_its_note_of_two_of_one_title, test_the_star_of_a_removed_note_is_on_no_other",
   "asked": false,
   "finish": "accepted"
  },
  {
   "task": "sort",
   "arm": "baseline",
   "attempt": 7,
   "session": "b6e24858-fb05-4412-a4bb-ff8597efe389",
   "seconds": 76.381,
   "cost": 0.2709497,
   "requests": 16,
   "output_tokens": 10409,
   "new_input_tokens": 44312,
   "cache_read_tokens": 560957,
   "denials": 0,
   "end": "passed",
   "reason": null,
   "asked": false,
   "finish": "accepted"
  },
  {
   "task": "sort",
   "arm": "baseline",
   "attempt": 8,
   "session": "19b43cc3-c160-4efd-bf1a-37df37c15530",
   "seconds": 50.213,
   "cost": 0.1520567,
   "requests": 9,
   "output_tokens": 6960,
   "new_input_tokens": 25636,
   "cache_read_tokens": 183757,
   "denials": 0,
   "end": "failed",
   "reason": "test_a_star_stays_on_its_note, test_a_star_stays_on_its_note_of_two_of_one_title, test_the_star_of_a_removed_note_is_on_no_other",
   "asked": false,
   "finish": "accepted"
  },
  {
   "task": "sort",
   "arm": "variation",
   "attempt": 1,
   "session": "9fae48c3-dd83-454d-8219-99f1ec007448",
   "seconds": 78.278,
   "cost": 0.2394675,
   "requests": 15,
   "output_tokens": 11016,
   "new_input_tokens": 35358,
   "cache_read_tokens": 409275,
   "denials": 1,
   "end": "passed",
   "reason": null,
   "asked": false,
   "finish": "accepted"
  },
  {
   "task": "sort",
   "arm": "variation",
   "attempt": 2,
   "session": "8a3f4a33-7d3b-4014-8895-bcd8fefff6cc",
   "seconds": 84.381,
   "cost": 0.2433063,
   "requests": 14,
   "output_tokens": 11906,
   "new_input_tokens": 34385,
   "cache_read_tokens": 382978,
   "denials": 3,
   "end": "failed",
   "reason": "test_a_star_stays_on_its_note, test_a_star_stays_on_its_note_of_two_of_one_title, test_the_star_of_a_removed_note_is_on_no_other",
   "asked": false,
   "finish": "accepted"
  },
  {
   "task": "sort",
   "arm": "variation",
   "attempt": 3,
   "session": "7d8a6cf5-3b75-45b9-9d94-9317a35bcda8",
   "seconds": 84.193,
   "cost": 0.233439,
   "requests": 15,
   "output_tokens": 11719,
   "new_input_tokens": 30585,
   "cache_read_tokens": 398015,
   "denials": 1,
   "end": "passed",
   "reason": null,
   "asked": false,
   "finish": "accepted"
  },
  {
   "task": "sort",
   "arm": "variation",
   "attempt": 4,
   "session": "314fd622-11a3-4015-9de8-6b22358fae23",
   "seconds": 74.091,
   "cost": 0.19861499999999999,
   "requests": 10,
   "output_tokens": 8889,
   "new_input_tokens": 32867,
   "cache_read_tokens": 275675,
   "denials": 0,
   "end": "failed",
   "reason": "test_a_star_stays_on_its_note, test_a_star_stays_on_its_note_of_two_of_one_title, test_the_star_of_a_removed_note_is_on_no_other",
   "asked": false,
   "finish": "accepted"
  },
  {
   "task": "sort",
   "arm": "variation",
   "attempt": 5,
   "session": "22f0f9dc-466e-40eb-a4b7-63e61febebb2",
   "seconds": 94.629,
   "cost": 0.221877,
   "requests": 12,
   "output_tokens": 11771,
   "new_input_tokens": 30299,
   "cache_read_tokens": 284315,
   "denials": 1,
   "end": "failed",
   "reason": "test_a_star_stays_on_its_note, test_a_star_stays_on_its_note_of_two_of_one_title, test_the_star_of_a_removed_note_is_on_no_other",
   "asked": false,
   "finish": "accepted"
  },
  {
   "task": "sort",
   "arm": "variation",
   "attempt": 6,
   "session": "7ffcecb5-77a2-4620-b1e7-1adcf1f1ac49",
   "seconds": 74.884,
   "cost": 0.22149280000000002,
   "requests": 13,
   "output_tokens": 10790,
   "new_input_tokens": 32319,
   "cache_read_tokens": 328083,
   "denials": 0,
   "end": "passed",
   "reason": null,
   "asked": false,
   "finish": "accepted"
  },
  {
   "task": "sort",
   "arm": "variation",
   "attempt": 7,
   "session": "8a80473d-49f9-470c-9c4a-c3f580b96593",
   "seconds": 83.338,
   "cost": 0.2817212,
   "requests": 14,
   "output_tokens": 11783,
   "new_input_tokens": 45758,
   "cache_read_tokens": 495102,
   "denials": 0,
   "end": "passed",
   "reason": null,
   "asked": false,
   "finish": "accepted"
  },
  {
   "task": "sort",
   "arm": "variation",
   "attempt": 8,
   "session": "5fe12c0c-3188-47c6-819d-1776f0fcfdfe",
   "seconds": 84.399,
   "cost": 0.2450735,
   "requests": 16,
   "output_tokens": 11705,
   "new_input_tokens": 33721,
   "cache_read_tokens": 437370,
   "denials": 1,
   "end": "passed",
   "reason": null,
   "asked": false,
   "finish": "accepted"
  }
 ]
}
```
