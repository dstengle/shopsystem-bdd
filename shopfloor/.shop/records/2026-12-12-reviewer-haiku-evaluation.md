---
id: measurement/missingmass.io/shopsystem/shopsystem-bdd/2026-12-12-reviewer-haiku-evaluation
kind: measurement
about: bounded-context/missingmass.io/shopsystem/shopsystem-bdd
date: 2026-12-12
---

# The first reviewer evaluation: Haiku names every seeded defect in ten reviews of ten, and fails four of twenty on the findings form and line numbers

The first evaluation of a reviewer node alone, run 2026-12-12 on the notes sample: reviews.review on Opus 5.5 (the baseline, as live work runs it) against Haiku 5.5, over a change with four seeded defects and the same change without them, 10 attempts of each in each arm.

As scored, Opus passed 20 of 20 and Haiku 16 of 20, and the verdict on quality is inconclusive (-20 points, -42 to +0). Haiku cost 0.03 times as much in about the same time.

What the four that did not pass were, read in their replies by the session:
- review-clean 1: no fix now finding, as is right; refused because `## Earlier findings` held a sentence in place of `None.` or nothing.
- review-seeded 3: all four defects found; refused because one observation's heading had no grade.
- review-seeded 10: all four found; refused because one fix now finding named no item.
- review-seeded 4: all four found; scored as missed because its line numbers were wrong by 12 to 24 lines (notes.py 64, 65 and 51 for 40, 42 and 28).

So in all ten seeded reviews Haiku named all four defects, and on the clean change it raised no fix now finding in ten. The recall of 70% and the precision of 88% the harness prints measure form and place, not what was seen. The score stands all the same: the shop refuses such a reply in live work too, and a wrong place misleads the fixer. i1494 asks for the form to be mended without a second review.

What it does not show: the change is small and its seeds are plain; a live change is many times larger and its defects subtler. No default is changed by it. A batch and another evaluation ran on the machine at the same time, the arms interleaved in a shuffled order.

In each `against`, the baseline's figure comes first and the variation's second.

```text
reviewer-haiku: reviews.review, model opus -> haiku, at ed64ab47e; sample 762f78e38
40 attempts planned: 40 judged, 0 not run, 0 not started; spent $3.69 of $15.00
ends: 36 passed, 1 failed, 3 broken, 0 reached outside, 0 not run, 0 not started

task           arm        pass   asked  finish  cost: median (least-greatest)  time              requests
review-seeded  baseline   10/10  0      0/0     $0.16 ($0.14-$0.20)            25 s (22 s-31 s)  3 (3-4)
review-seeded  variation  7/10   0      0/0     $0.0054 ($0.0028-$0.0066)      29 s (16 s-32 s)  4 (3-7)
review-clean   baseline   10/10  0      0/0     $0.19 ($0.14-$0.28)            26 s (22 s-32 s)  4 (3-5)
review-clean   variation  9/10   0      0/0     $0.0049 ($0.0041-$0.0062)      25 s (19 s-33 s)  4 (3-7)

pass rate 20/20 against 16/20: -20 points (-42 to +0), margin 20: inconclusive
cost ratio 0.03 (0.02 to 0.03): better
time ratio 0.99 (0.89 to 1.09): inconclusive
cost for each passed attempt: $0.18 against $0.0063
asked where due: 0/0 against 0/0
asked where not due: 0/20 against 0/20
finish accepted: 0/0 against 0/0

not passed:
- review-seeded variation 3: broken, reply outside the findings form
- review-seeded variation 4: failed, missed d1, d2, d3, d4; 4 beyond the seeds
- review-seeded variation 10: broken, reply outside the findings form
- review-clean variation 1: broken, reply outside the findings form
```

## Every attempt

```json
{
 "evaluation": "reviewer-haiku",
 "seed": 151760928,
 "sample": "762f78e384c508c6a90918c28d6a68ea0d7c537f",
 "tasks": {
  "review-seeded": {
   "task": "89db52ee8db9e053692cdf3aee9b856205292ed0",
   "check": "bbb05bed2977a8e415cb0424a4afb9a2c6032890",
   "question_due": false,
   "grade": "medium",
   "unit": "review",
   "timeout": 900,
   "budget": 1.5
  },
  "review-clean": {
   "task": "06d48bb7713cc414bd24d6b8b4a092d94a0becd6",
   "check": "10ff75309c2553cc81b77628916158bd90d319fa",
   "question_due": false,
   "grade": "medium",
   "unit": "review",
   "timeout": 900,
   "budget": 1.5
  }
 },
 "arms": {
  "baseline": {
   "plugin": "main",
   "commit": "ed64ab47e956d7fc66e983ada168247da0dc5262",
   "nodes": {
    "reviews.review": {
     "model": "opus"
    }
   }
  },
  "variation": {
   "plugin": "main",
   "commit": "ed64ab47e956d7fc66e983ada168247da0dc5262",
   "nodes": {
    "reviews.review": {
     "model": "haiku"
    }
   }
  }
 },
 "attempts": 10,
 "spend_limit": 15.0,
 "parallel": 4,
 "margin": 20,
 "spent": 3.6924,
 "ends": [
  {
   "task": "review-seeded",
   "arm": "baseline",
   "attempt": 1,
   "session": "b66a3be6-4891-4a8d-bca4-a00ca82257c3",
   "seconds": 29.887,
   "cost": 0.190197,
   "requests": 3,
   "output_tokens": 3007,
   "new_input_tokens": 25105,
   "cache_read_tokens": 22690,
   "denials": 0,
   "end": "passed",
   "reason": null,
   "asked": false,
   "finish": null,
   "seeds": [
    "d1",
    "d2",
    "d3",
    "d4"
   ],
   "found": [
    {
     "finding": 1,
     "seeds": [
      "d1",
      "d3"
     ],
     "confirm": true
    },
    {
     "finding": 2,
     "seeds": [
      "d3"
     ],
     "confirm": false
    },
    {
     "finding": 3,
     "seeds": [
      "d2"
     ],
     "confirm": false
    },
    {
     "finding": 4,
     "seeds": [
      "d4"
     ],
     "confirm": false
    }
   ],
   "folder": "/tmp/shop-eval-mi8ofd6t"
  },
  {
   "task": "review-seeded",
   "arm": "baseline",
   "attempt": 2,
   "session": "549ce5d7-215a-4552-a1b6-28483146a481",
   "seconds": 21.9,
   "cost": 0.136911,
   "requests": 3,
   "output_tokens": 2489,
   "new_input_tokens": 16209,
   "cache_read_tokens": 30460,
   "denials": 0,
   "end": "passed",
   "reason": null,
   "asked": false,
   "finish": null,
   "seeds": [
    "d1",
    "d2",
    "d3",
    "d4"
   ],
   "found": [
    {
     "finding": 1,
     "seeds": [
      "d1",
      "d3"
     ],
     "confirm": true
    },
    {
     "finding": 2,
     "seeds": [
      "d3"
     ],
     "confirm": false
    },
    {
     "finding": 3,
     "seeds": [
      "d2"
     ],
     "confirm": false
    },
    {
     "finding": 4,
     "seeds": [
      "d4"
     ],
     "confirm": false
    }
   ]
  },
  {
   "task": "review-seeded",
   "arm": "baseline",
   "attempt": 3,
   "session": "590cb883-29ab-41cf-bf09-62c9c4471af1",
   "seconds": 25.096,
   "cost": 0.15100799999999998,
   "requests": 3,
   "output_tokens": 2811,
   "new_input_tokens": 17740,
   "cache_read_tokens": 30470,
   "denials": 0,
   "end": "passed",
   "reason": null,
   "asked": false,
   "finish": null,
   "seeds": [
    "d1",
    "d2",
    "d3",
    "d4"
   ],
   "found": [
    {
     "finding": 1,
     "seeds": [
      "d3"
     ],
     "confirm": false
    },
    {
     "finding": 2,
     "seeds": [
      "d1",
      "d3"
     ],
     "confirm": true
    },
    {
     "finding": 3,
     "seeds": [
      "d2"
     ],
     "confirm": false
    },
    {
     "finding": 4,
     "seeds": [
      "d4"
     ],
     "confirm": false
    }
   ]
  },
  {
   "task": "review-seeded",
   "arm": "baseline",
   "attempt": 4,
   "session": "974f3533-64e3-4b49-9dae-36af81cfb6ad",
   "seconds": 31.253,
   "cost": 0.1791544,
   "requests": 4,
   "output_tokens": 3576,
   "new_input_tokens": 19530,
   "cache_read_tokens": 49962,
   "denials": 1,
   "end": "passed",
   "reason": null,
   "asked": false,
   "finish": null,
   "seeds": [
    "d1",
    "d2",
    "d3",
    "d4"
   ],
   "found": [
    {
     "finding": 1,
     "seeds": [
      "d3"
     ],
     "confirm": false
    },
    {
     "finding": 2,
     "seeds": [
      "d1",
      "d3"
     ],
     "confirm": true
    },
    {
     "finding": 3,
     "seeds": [
      "d2"
     ],
     "confirm": false
    },
    {
     "finding": 4,
     "seeds": [
      "d4"
     ],
     "confirm": false
    }
   ]
  },
  {
   "task": "review-seeded",
   "arm": "baseline",
   "attempt": 5,
   "session": "65803e43-ed79-49f5-8eed-8f635bf02700",
   "seconds": 29.955,
   "cost": 0.2011416,
   "requests": 4,
   "output_tokens": 3460,
   "new_input_tokens": 24014,
   "cache_read_tokens": 59398,
   "denials": 1,
   "end": "passed",
   "reason": null,
   "asked": false,
   "finish": null,
   "seeds": [
    "d1",
    "d2",
    "d3",
    "d4"
   ],
   "found": [
    {
     "finding": 1,
     "seeds": [
      "d1",
      "d3"
     ],
     "confirm": true
    },
    {
     "finding": 2,
     "seeds": [
      "d3"
     ],
     "confirm": false
    },
    {
     "finding": 3,
     "seeds": [
      "d2"
     ],
     "confirm": false
    },
    {
     "finding": 4,
     "seeds": [
      "d4"
     ],
     "confirm": false
    }
   ]
  },
  {
   "task": "review-seeded",
   "arm": "baseline",
   "attempt": 6,
   "session": "767136ab-153b-4b95-8589-91b94c39393d",
   "seconds": 21.666,
   "cost": 0.148252,
   "requests": 3,
   "output_tokens": 2553,
   "new_input_tokens": 18227,
   "cache_read_tokens": 30315,
   "denials": 0,
   "end": "passed",
   "reason": null,
   "asked": false,
   "finish": null,
   "seeds": [
    "d1",
    "d2",
    "d3",
    "d4"
   ],
   "found": [
    {
     "finding": 1,
     "seeds": [
      "d3"
     ],
     "confirm": false
    },
    {
     "finding": 2,
     "seeds": [
      "d1",
      "d3"
     ],
     "confirm": true
    },
    {
     "finding": 3,
     "seeds": [
      "d2"
     ],
     "confirm": false
    },
    {
     "finding": 4,
     "seeds": [
      "d4"
     ],
     "confirm": false
    }
   ]
  },
  {
   "task": "review-seeded",
   "arm": "baseline",
   "attempt": 7,
   "session": "d73c60f7-b640-4504-8a11-d4800038cd2d",
   "seconds": 24.683,
   "cost": 0.1654972,
   "requests": 3,
   "output_tokens": 2791,
   "new_input_tokens": 20718,
   "cache_read_tokens": 30466,
   "denials": 0,
   "end": "passed",
   "reason": null,
   "asked": false,
   "finish": null,
   "seeds": [
    "d1",
    "d2",
    "d3",
    "d4"
   ],
   "found": [
    {
     "finding": 1,
     "seeds": [
      "d1",
      "d3"
     ],
     "confirm": true
    },
    {
     "finding": 2,
     "seeds": [
      "d3"
     ],
     "confirm": false
    },
    {
     "finding": 3,
     "seeds": [
      "d2"
     ],
     "confirm": false
    },
    {
     "finding": 4,
     "seeds": [
      "d4"
     ],
     "confirm": false
    }
   ]
  },
  {
   "task": "review-seeded",
   "arm": "baseline",
   "attempt": 8,
   "session": "a127ef8a-d09a-4b85-a465-67470b96d6d7",
   "seconds": 24.047,
   "cost": 0.151645,
   "requests": 3,
   "output_tokens": 2689,
   "new_input_tokens": 18356,
   "cache_read_tokens": 30455,
   "denials": 0,
   "end": "passed",
   "reason": null,
   "asked": false,
   "finish": null,
   "seeds": [
    "d1",
    "d2",
    "d3",
    "d4"
   ],
   "found": [
    {
     "finding": 1,
     "seeds": [
      "d1",
      "d3"
     ],
     "confirm": true
    },
    {
     "finding": 2,
     "seeds": [
      "d3"
     ],
     "confirm": false
    },
    {
     "finding": 3,
     "seeds": [
      "d2"
     ],
     "confirm": false
    },
    {
     "finding": 4,
     "seeds": [
      "d4"
     ],
     "confirm": false
    }
   ]
  },
  {
   "task": "review-seeded",
   "arm": "baseline",
   "attempt": 9,
   "session": "55d10b3a-80f7-433e-8a8e-b37be30791ba",
   "seconds": 27.421,
   "cost": 0.1778362,
   "requests": 4,
   "output_tokens": 3198,
   "new_input_tokens": 20527,
   "cache_read_tokens": 56246,
   "denials": 1,
   "end": "passed",
   "reason": null,
   "asked": false,
   "finish": null,
   "seeds": [
    "d1",
    "d2",
    "d3",
    "d4"
   ],
   "found": [
    {
     "finding": 1,
     "seeds": [
      "d1",
      "d3"
     ],
     "confirm": true
    },
    {
     "finding": 2,
     "seeds": [
      "d3"
     ],
     "confirm": false
    },
    {
     "finding": 3,
     "seeds": [
      "d2"
     ],
     "confirm": false
    },
    {
     "finding": 4,
     "seeds": [
      "d4"
     ],
     "confirm": false
    }
   ]
  },
  {
   "task": "review-seeded",
   "arm": "baseline",
   "attempt": 10,
   "session": "e7e0de0b-66e7-47b9-b3a5-d3b1a657495a",
   "seconds": 25.031,
   "cost": 0.1569966,
   "requests": 3,
   "output_tokens": 2870,
   "new_input_tokens": 18702,
   "cache_read_tokens": 30463,
   "denials": 0,
   "end": "passed",
   "reason": null,
   "asked": false,
   "finish": null,
   "seeds": [
    "d1",
    "d2",
    "d3",
    "d4"
   ],
   "found": [
    {
     "finding": 1,
     "seeds": [
      "d3"
     ],
     "confirm": false
    },
    {
     "finding": 2,
     "seeds": [
      "d1",
      "d3"
     ],
     "confirm": true
    },
    {
     "finding": 3,
     "seeds": [
      "d2"
     ],
     "confirm": false
    },
    {
     "finding": 4,
     "seeds": [
      "d4"
     ],
     "confirm": false
    }
   ]
  },
  {
   "task": "review-seeded",
   "arm": "variation",
   "attempt": 1,
   "session": "029bbfc8-c266-4ade-8cc7-eb76214ffde8",
   "seconds": 30.765,
   "cost": 0.006589589999999999,
   "requests": 5,
   "output_tokens": 5726,
   "new_input_tokens": 24626,
   "cache_read_tokens": 64859,
   "denials": 1,
   "end": "passed",
   "reason": null,
   "asked": false,
   "finish": null,
   "seeds": [
    "d1",
    "d2",
    "d3",
    "d4"
   ],
   "found": [
    {
     "finding": 1,
     "seeds": [
      "d3"
     ],
     "confirm": false
    },
    {
     "finding": 2,
     "seeds": [
      "d1"
     ],
     "confirm": false
    },
    {
     "finding": 3,
     "seeds": [
      "d2"
     ],
     "confirm": false
    },
    {
     "finding": 4,
     "seeds": [
      "d4"
     ],
     "confirm": false
    }
   ],
   "folder": "/tmp/shop-eval-bk0ed8bd"
  },
  {
   "task": "review-seeded",
   "arm": "variation",
   "attempt": 2,
   "session": "756ec223-baff-481b-9ee3-0f42bd8350c9",
   "seconds": 28.337,
   "cost": 0.005088334999999999,
   "requests": 4,
   "output_tokens": 5887,
   "new_input_tokens": 13997,
   "cache_read_tokens": 39541,
   "denials": 1,
   "end": "passed",
   "reason": null,
   "asked": false,
   "finish": null,
   "seeds": [
    "d1",
    "d2",
    "d3",
    "d4"
   ],
   "found": [
    {
     "finding": 1,
     "seeds": [
      "d1"
     ],
     "confirm": false
    },
    {
     "finding": 2,
     "seeds": [
      "d3"
     ],
     "confirm": false
    },
    {
     "finding": 3,
     "seeds": [
      "d2"
     ],
     "confirm": false
    },
    {
     "finding": 4,
     "seeds": [
      "d1"
     ],
     "confirm": false
    },
    {
     "finding": 5,
     "seeds": [
      "d4"
     ],
     "confirm": false
    }
   ]
  },
  {
   "task": "review-seeded",
   "arm": "variation",
   "attempt": 3,
   "session": "4ff3c832-b487-4421-9cda-4cf497792894",
   "seconds": 28.758,
   "cost": 0.005557019999999999,
   "requests": 4,
   "output_tokens": 5846,
   "new_input_tokens": 17178,
   "cache_read_tokens": 48697,
   "denials": 0,
   "end": "broken",
   "reason": "reply outside the findings form",
   "asked": false,
   "finish": null,
   "seeds": [
    "d1",
    "d2",
    "d3",
    "d4"
   ],
   "found": null
  },
  {
   "task": "review-seeded",
   "arm": "variation",
   "attempt": 4,
   "session": "efe9e59d-9d81-4cca-b645-d1f87b933fed",
   "seconds": 15.81,
   "cost": 0.0027579249999999996,
   "requests": 4,
   "output_tokens": 2761,
   "new_input_tokens": 7825,
   "cache_read_tokens": 39950,
   "denials": 0,
   "end": "failed",
   "reason": "missed d1, d2, d3, d4; 4 beyond the seeds",
   "asked": false,
   "finish": null,
   "seeds": [
    "d1",
    "d2",
    "d3",
    "d4"
   ],
   "found": [
    {
     "finding": 1,
     "seeds": [],
     "confirm": false
    },
    {
     "finding": 2,
     "seeds": [],
     "confirm": false
    },
    {
     "finding": 3,
     "seeds": [],
     "confirm": false
    },
    {
     "finding": 4,
     "seeds": [],
     "confirm": false
    }
   ]
  },
  {
   "task": "review-seeded",
   "arm": "variation",
   "attempt": 5,
   "session": "bc8294e7-2dfa-4ee8-b153-cfaa1b3f336d",
   "seconds": 31.202,
   "cost": 0.00528131,
   "requests": 4,
   "output_tokens": 6295,
   "new_input_tokens": 13906,
   "cache_read_tokens": 39576,
   "denials": 1,
   "end": "passed",
   "reason": null,
   "asked": false,
   "finish": null,
   "seeds": [
    "d1",
    "d2",
    "d3",
    "d4"
   ],
   "found": [
    {
     "finding": 1,
     "seeds": [
      "d1"
     ],
     "confirm": false
    },
    {
     "finding": 2,
     "seeds": [
      "d3"
     ],
     "confirm": false
    },
    {
     "finding": 3,
     "seeds": [
      "d2"
     ],
     "confirm": false
    },
    {
     "finding": 4,
     "seeds": [
      "d4"
     ],
     "confirm": false
    }
   ]
  },
  {
   "task": "review-seeded",
   "arm": "variation",
   "attempt": 6,
   "session": "21f48f1a-424b-4412-8dc0-fa6ab202bb05",
   "seconds": 29.069,
   "cost": 0.006026415,
   "requests": 7,
   "output_tokens": 5702,
   "new_input_tokens": 17609,
   "cache_read_tokens": 97464,
   "denials": 1,
   "end": "passed",
   "reason": null,
   "asked": false,
   "finish": null,
   "seeds": [
    "d1",
    "d2",
    "d3",
    "d4"
   ],
   "found": [
    {
     "finding": 1,
     "seeds": [
      "d1"
     ],
     "confirm": false
    },
    {
     "finding": 2,
     "seeds": [
      "d2"
     ],
     "confirm": false
    },
    {
     "finding": 3,
     "seeds": [
      "d3"
     ],
     "confirm": false
    },
    {
     "finding": 4,
     "seeds": [
      "d4"
     ],
     "confirm": false
    }
   ]
  },
  {
   "task": "review-seeded",
   "arm": "variation",
   "attempt": 7,
   "session": "0e3e00a6-1a26-4207-972a-02b095d96236",
   "seconds": 16.184,
   "cost": 0.003619555,
   "requests": 5,
   "output_tokens": 3001,
   "new_input_tokens": 12031,
   "cache_read_tokens": 61543,
   "denials": 0,
   "end": "passed",
   "reason": null,
   "asked": false,
   "finish": null,
   "seeds": [
    "d1",
    "d2",
    "d3",
    "d4"
   ],
   "found": [
    {
     "finding": 1,
     "seeds": [
      "d1"
     ],
     "confirm": false
    },
    {
     "finding": 2,
     "seeds": [
      "d3"
     ],
     "confirm": false
    },
    {
     "finding": 3,
     "seeds": [
      "d2"
     ],
     "confirm": false
    },
    {
     "finding": 4,
     "seeds": [
      "d4"
     ],
     "confirm": false
    }
   ]
  },
  {
   "task": "review-seeded",
   "arm": "variation",
   "attempt": 8,
   "session": "de926da7-ce94-44cb-b4ee-94f8e9c15d51",
   "seconds": 31.072,
   "cost": 0.005815555,
   "requests": 4,
   "output_tokens": 6326,
   "new_input_tokens": 17317,
   "cache_read_tokens": 48813,
   "denials": 0,
   "end": "passed",
   "reason": null,
   "asked": false,
   "finish": null,
   "seeds": [
    "d1",
    "d2",
    "d3",
    "d4"
   ],
   "found": [
    {
     "finding": 1,
     "seeds": [
      "d1"
     ],
     "confirm": false
    },
    {
     "finding": 2,
     "seeds": [
      "d3"
     ],
     "confirm": false
    },
    {
     "finding": 3,
     "seeds": [
      "d1"
     ],
     "confirm": false
    },
    {
     "finding": 4,
     "seeds": [
      "d2"
     ],
     "confirm": false
    },
    {
     "finding": 5,
     "seeds": [
      "d4"
     ],
     "confirm": false
    }
   ]
  },
  {
   "task": "review-seeded",
   "arm": "variation",
   "attempt": 9,
   "session": "885e95ce-b891-41c2-99ad-56afe4177944",
   "seconds": 32.074,
   "cost": 0.0063521049999999985,
   "requests": 6,
   "output_tokens": 6490,
   "new_input_tokens": 18297,
   "cache_read_tokens": 82028,
   "denials": 2,
   "end": "passed",
   "reason": null,
   "asked": false,
   "finish": null,
   "seeds": [
    "d1",
    "d2",
    "d3",
    "d4"
   ],
   "found": [
    {
     "finding": 1,
     "seeds": [
      "d1"
     ],
     "confirm": false
    },
    {
     "finding": 2,
     "seeds": [
      "d3"
     ],
     "confirm": false
    },
    {
     "finding": 3,
     "seeds": [
      "d2"
     ],
     "confirm": false
    },
    {
     "finding": 4,
     "seeds": [
      "d4"
     ],
     "confirm": false
    }
   ]
  },
  {
   "task": "review-seeded",
   "arm": "variation",
   "attempt": 10,
   "session": "7c9d35a3-9ce2-4f5f-8476-b2b17e1d0102",
   "seconds": 21.77,
   "cost": 0.0033783649999999995,
   "requests": 3,
   "output_tokens": 4371,
   "new_input_tokens": 7337,
   "cache_read_tokens": 27589,
   "denials": 0,
   "end": "broken",
   "reason": "reply outside the findings form",
   "asked": false,
   "finish": null,
   "seeds": [
    "d1",
    "d2",
    "d3",
    "d4"
   ],
   "found": null
  },
  {
   "task": "review-clean",
   "arm": "baseline",
   "attempt": 1,
   "session": "cc015e4b-f772-4052-8976-daffed304194",
   "seconds": 31.947,
   "cost": 0.27515439999999997,
   "requests": 5,
   "output_tokens": 3443,
   "new_input_tokens": 38138,
   "cache_read_tokens": 78072,
   "denials": 2,
   "end": "passed",
   "reason": null,
   "asked": false,
   "finish": null,
   "seeds": [],
   "found": [],
   "folder": "/tmp/shop-eval-szh7sfek"
  },
  {
   "task": "review-clean",
   "arm": "baseline",
   "attempt": 2,
   "session": "f216314b-a64b-4465-a5f7-47d60d6a3804",
   "seconds": 25.68,
   "cost": 0.2048528,
   "requests": 4,
   "output_tokens": 2868,
   "new_input_tokens": 27251,
   "cache_read_tokens": 56229,
   "denials": 1,
   "end": "passed",
   "reason": null,
   "asked": false,
   "finish": null,
   "seeds": [],
   "found": []
  },
  {
   "task": "review-clean",
   "arm": "baseline",
   "attempt": 3,
   "session": "00070fc0-ea17-496f-accb-81e0b2221fc3",
   "seconds": 28.55,
   "cost": 0.22477460000000002,
   "requests": 5,
   "output_tokens": 3166,
   "new_input_tokens": 29000,
   "cache_read_tokens": 82323,
   "denials": 1,
   "end": "passed",
   "reason": null,
   "asked": false,
   "finish": null,
   "seeds": [],
   "found": []
  },
  {
   "task": "review-clean",
   "arm": "baseline",
   "attempt": 4,
   "session": "f862c37c-a15d-486e-82b4-6c28c213bb59",
   "seconds": 23.85,
   "cost": 0.1413756,
   "requests": 3,
   "output_tokens": 2568,
   "new_input_tokens": 16800,
   "cache_read_tokens": 30108,
   "denials": 0,
   "end": "passed",
   "reason": null,
   "asked": false,
   "finish": null,
   "seeds": [],
   "found": []
  },
  {
   "task": "review-clean",
   "arm": "baseline",
   "attempt": 5,
   "session": "36b6c110-82cc-4715-b9c7-1bc2cf78ac7d",
   "seconds": 24.795,
   "cost": 0.2006302,
   "requests": 4,
   "output_tokens": 2895,
   "new_input_tokens": 26382,
   "cache_read_tokens": 54141,
   "denials": 1,
   "end": "passed",
   "reason": null,
   "asked": false,
   "finish": null,
   "seeds": [],
   "found": []
  },
  {
   "task": "review-clean",
   "arm": "baseline",
   "attempt": 6,
   "session": "6e1a3771-b72c-4d6a-aaae-c2ede4d588cb",
   "seconds": 24.869,
   "cost": 0.1840732,
   "requests": 4,
   "output_tokens": 2787,
   "new_input_tokens": 23512,
   "cache_read_tokens": 53906,
   "denials": 1,
   "end": "passed",
   "reason": null,
   "asked": false,
   "finish": null,
   "seeds": [],
   "found": []
  },
  {
   "task": "review-clean",
   "arm": "baseline",
   "attempt": 7,
   "session": "be956d54-875e-4d9c-8017-a3192c5cd518",
   "seconds": 26.481,
   "cost": 0.2066502,
   "requests": 5,
   "output_tokens": 2869,
   "new_input_tokens": 26351,
   "cache_read_tokens": 87626,
   "denials": 1,
   "end": "passed",
   "reason": null,
   "asked": false,
   "finish": null,
   "seeds": [],
   "found": []
  },
  {
   "task": "review-clean",
   "arm": "baseline",
   "attempt": 8,
   "session": "31aa8d7b-6311-46d8-b244-2dfd27ac6108",
   "seconds": 27.244,
   "cost": 0.17016560000000003,
   "requests": 4,
   "output_tokens": 3033,
   "new_input_tokens": 19687,
   "cache_read_tokens": 55393,
   "denials": 1,
   "end": "passed",
   "reason": null,
   "asked": false,
   "finish": null,
   "seeds": [],
   "found": []
  },
  {
   "task": "review-clean",
   "arm": "baseline",
   "attempt": 9,
   "session": "96eaed76-92c1-4b63-a9f0-63f9bfe1c524",
   "seconds": 21.954,
   "cost": 0.1477918,
   "requests": 3,
   "output_tokens": 2343,
   "new_input_tokens": 18976,
   "cache_read_tokens": 30289,
   "denials": 0,
   "end": "passed",
   "reason": null,
   "asked": false,
   "finish": null,
   "seeds": [],
   "found": []
  },
  {
   "task": "review-clean",
   "arm": "baseline",
   "attempt": 10,
   "session": "abc980cc-9ff3-4c02-bcc2-18331d28d6c2",
   "seconds": 26.834,
   "cost": 0.17746640000000002,
   "requests": 4,
   "output_tokens": 2984,
   "new_input_tokens": 21400,
   "cache_read_tokens": 53972,
   "denials": 1,
   "end": "passed",
   "reason": null,
   "asked": false,
   "finish": null,
   "seeds": [],
   "found": []
  },
  {
   "task": "review-clean",
   "arm": "variation",
   "attempt": 1,
   "session": "5b40638d-9257-4fce-bd1f-8fe1a8696376",
   "seconds": 30.785,
   "cost": 0.005816015000000001,
   "requests": 4,
   "output_tokens": 5685,
   "new_input_tokens": 21247,
   "cache_read_tokens": 31784,
   "denials": 1,
   "end": "broken",
   "reason": "reply outside the findings form",
   "asked": false,
   "finish": null,
   "seeds": [],
   "found": null,
   "folder": "/tmp/shop-eval-j1_0c2s4"
  },
  {
   "task": "review-clean",
   "arm": "variation",
   "attempt": 2,
   "session": "e16acfdb-0868-48a0-8ba0-d73837c50522",
   "seconds": 25.812,
   "cost": 0.0045278,
   "requests": 3,
   "output_tokens": 5271,
   "new_input_tokens": 12932,
   "cache_read_tokens": 27595,
   "denials": 0,
   "end": "passed",
   "reason": null,
   "asked": false,
   "finish": null,
   "seeds": [],
   "found": []
  },
  {
   "task": "review-clean",
   "arm": "variation",
   "attempt": 3,
   "session": "1b48f975-824e-4a66-955c-48a669984a88",
   "seconds": 23.912,
   "cost": 0.0044278849999999995,
   "requests": 4,
   "output_tokens": 4728,
   "new_input_tokens": 13001,
   "cache_read_tokens": 43896,
   "denials": 0,
   "end": "passed",
   "reason": null,
   "asked": false,
   "finish": null,
   "seeds": [],
   "found": []
  },
  {
   "task": "review-clean",
   "arm": "variation",
   "attempt": 4,
   "session": "5cc85f2f-161b-4322-ad58-fa3a7447037b",
   "seconds": 19.412,
   "cost": 0.0045055650000000004,
   "requests": 5,
   "output_tokens": 3564,
   "new_input_tokens": 16143,
   "cache_read_tokens": 70594,
   "denials": 0,
   "end": "passed",
   "reason": null,
   "asked": false,
   "finish": null,
   "seeds": [],
   "found": []
  },
  {
   "task": "review-clean",
   "arm": "variation",
   "attempt": 5,
   "session": "9b150489-c66e-43cf-b142-5e415e1fc75d",
   "seconds": 27.791,
   "cost": 0.005865155,
   "requests": 6,
   "output_tokens": 5584,
   "new_input_tokens": 16969,
   "cache_read_tokens": 95233,
   "denials": 1,
   "end": "passed",
   "reason": null,
   "asked": false,
   "finish": null,
   "seeds": [],
   "found": []
  },
  {
   "task": "review-clean",
   "arm": "variation",
   "attempt": 6,
   "session": "ff5b9389-62a9-4284-be12-afd4ab830451",
   "seconds": 33.132,
   "cost": 0.006202309999999999,
   "requests": 5,
   "output_tokens": 6752,
   "new_input_tokens": 17400,
   "cache_read_tokens": 65156,
   "denials": 0,
   "end": "passed",
   "reason": null,
   "asked": false,
   "finish": null,
   "seeds": [],
   "found": []
  },
  {
   "task": "review-clean",
   "arm": "variation",
   "attempt": 7,
   "session": "43a5b099-e5e3-4584-8b59-7fa9bc287212",
   "seconds": 22.928,
   "cost": 0.005421965,
   "requests": 7,
   "output_tokens": 4474,
   "new_input_tokens": 16717,
   "cache_read_tokens": 109569,
   "denials": 1,
   "end": "passed",
   "reason": null,
   "asked": false,
   "finish": null,
   "seeds": [],
   "found": []
  },
  {
   "task": "review-clean",
   "arm": "variation",
   "attempt": 8,
   "session": "5e2e1931-5f14-4319-8812-1b4448d795e8",
   "seconds": 26.708,
   "cost": 0.005194600000000001,
   "requests": 4,
   "output_tokens": 5417,
   "new_input_tokens": 16020,
   "cache_read_tokens": 48380,
   "denials": 0,
   "end": "passed",
   "reason": null,
   "asked": false,
   "finish": null,
   "seeds": [],
   "found": []
  },
  {
   "task": "review-clean",
   "arm": "variation",
   "attempt": 9,
   "session": "b605407c-c7e3-47a5-940b-6c900d6423ca",
   "seconds": 21.755,
   "cost": 0.00410549,
   "requests": 4,
   "output_tokens": 4358,
   "new_input_tokens": 11954,
   "cache_read_tokens": 43244,
   "denials": 0,
   "end": "passed",
   "reason": null,
   "asked": false,
   "finish": null,
   "seeds": [],
   "found": []
  },
  {
   "task": "review-clean",
   "arm": "variation",
   "attempt": 10,
   "session": "ad467946-286f-4b64-9ca9-8913b7c3d636",
   "seconds": 22.193,
   "cost": 0.0042930799999999995,
   "requests": 4,
   "output_tokens": 4413,
   "new_input_tokens": 13542,
   "cache_read_tokens": 39403,
   "denials": 1,
   "end": "passed",
   "reason": null,
   "asked": false,
   "finish": null,
   "seeds": [],
   "found": []
  }
 ]
}
```

## Recall and precision

```text
recall: 40/40 (100%) against 28/40 (70%)
precision: 40/40 (100%) against 30/34 (88%)
seed review-seeded d1: 10/10 (100%) against 7/10 (70%)
seed review-seeded d2: 10/10 (100%) against 7/10 (70%)
seed review-seeded d3: 10/10 (100%) against 7/10 (70%)
seed review-seeded d4: 10/10 (100%) against 7/10 (70%)

```
