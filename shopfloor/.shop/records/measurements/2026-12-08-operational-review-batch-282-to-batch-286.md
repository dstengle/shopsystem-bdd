---
id: measurement/missingmass.io/shopsystem/shopsystem-bdd/2026-12-08-operational-review-batch-282-to-batch-286
kind: measurement
about: bounded-context/missingmass.io/shopsystem/shopsystem-bdd
date: 2026-12-08
---

# Operational review of batch-282 to batch-286

```
trends
figure                                        | batch-282 | batch-283 | batch-284 | batch-285 | batch-286 | moved
----------------------------------------------+-----------+-----------+-----------+-----------+-----------+-------
cost of planning                              | 0.54      | 0.10      | 0.12      | 0.13      | 0.74      | +37%
cost of implementing                          | 0.33      | 1.82      | 3.43      | 2.15      | 1.99      | +501%
cost of review                                | 0.35      | 0.50      | 0.49      | 0.46      | 0.52      | +50%
cost of fixing                                | 0         | 0         | 0         | 0         | 0         | -
wall time                                     | 324       | 847       | 1181      | 891       | 1166      | +260%
session time                                  | 352       | 813       | 1131      | 510       | 769       | +118%
agent time of planning                        | 247       | 225       | 315       | 15        | 301       | +22%
agent time of implementing                    | 64        | 533       | 755       | 441       | 411       | +542%
agent time of review                          | 41        | 55        | 61        | 54        | 57        | +39%
agent time of fixing                          | 0         | 0         | 0         | 0         | 0         | -
agent time of main session                    | 72        | 9         | 12        | 5         | 4         | -94%
agent time of workflow-subagent               | 175       | 216       | 303       | 10        | 297       | +70%
agent time of shopfloor:batch-implementer     | 64        | 533       | 755       | 441       | 411       | +542%
agent time of shopfloor:pr-reviewer           | 41        | 55        | 61        | 54        | 57        | +39%
duration of a done run                        | 3.80      | 43.60     | 61.30     | 169.30    | 166.90    | +4292%
duration of a review run                      | 99.70     | 88.10     | 89.30     | 88.70     | 97.10     | -3%
opening time                                  | 18        | 39        | 37        | 39        | 38        | +111%
duration of pick and readiness checks         | 0         | 4         | 4         | 4         | 4         | -
duration of worktree and commit               | 2         | 2         | 2         | 2         | 2         | +0%
duration of apply                             | 0         | 15        | 16        | 15        | 16        | -
duration of features and corpus written again | 0         | 3         | 3         | 5         | 3         | -
duration of catalogues and Composition        | 3         | 3         | 3         | 4         | 3         | +0%
duration of item check                        | 6         | 6         | 6         | 6         | 6         | +0%
duration of applied scenarios run             | 0         | 4         | 3         | 2         | 3         | -
done runs                                     | 4         | 44        | 123       | 169       | 167       | +4075%
review runs                                   | 100       | 88        | 89        | 89        | 194       | +94%
critical findings per item                    | 0.00      | 0.00      | 0.00      | 0.00      | 0.00      | -
important findings per item                   | 1.00      | 0.00      | 0.00      | 0.00      | 0.00      | -100%
minor findings per item                       | 1.00      | 2.00      | 3.00      | 3.00      | 2.00      | +100%
fix rounds                                    | 0         | 0         | 0         | 0         | 0         | -
parked items                                  | 0         | 0         | 0         | 0         | 0         | -
refused done runs                             | 0         | 0         | 1         | 0         | 0         | -
defects after merge                           | 0         | 0         | 0         | 0         | 0         | -
changed lines                                 | 9         | 476       | 1195      | 549       | 536       | +5856%
digressions                                   | 1         | 0         | 0         | 0         | 0         | -100%
duration of line parse                        | -         | 0         | 0         | 0         | 0         | -

outliers
figure                                | batch     | value | median
--------------------------------------+-----------+-------+-------
agent time of main session            | batch-282 | 72    | 9
duration of pick and readiness checks | batch-282 | 0     | 4
duration of apply                     | batch-282 | 0     | 15
review runs                           | batch-286 | 194   | 89
important findings per item           | batch-282 | 1.00  | 0.00
refused done runs                     | batch-284 | 1     | 0
digressions                           | batch-282 | 1     | 0
```

```json
{
  "since": "batch-282",
  "batches": [
    "batch-282",
    "batch-283",
    "batch-284",
    "batch-285",
    "batch-286"
  ],
  "date": "2026-12-08",
  "trends": [
    {
      "kind": "cost",
      "figure": "cost of planning",
      "values": {
        "batch-282": 0.538785,
        "batch-283": 0.096346,
        "batch-284": 0.124717,
        "batch-285": 0.127677,
        "batch-286": 0.739725
      },
      "first": 0.538785,
      "last": 0.739725,
      "moved": 0.373
    },
    {
      "kind": "cost",
      "figure": "cost of implementing",
      "values": {
        "batch-282": 0.33192,
        "batch-283": 1.818752,
        "batch-284": 3.431731,
        "batch-285": 2.154412,
        "batch-286": 1.994463
      },
      "first": 0.33192,
      "last": 1.994463,
      "moved": 5.009
    },
    {
      "kind": "cost",
      "figure": "cost of review",
      "values": {
        "batch-282": 0.346809,
        "batch-283": 0.503066,
        "batch-284": 0.487625,
        "batch-285": 0.4645,
        "batch-286": 0.518946
      },
      "first": 0.346809,
      "last": 0.518946,
      "moved": 0.496
    },
    {
      "kind": "cost",
      "figure": "cost of fixing",
      "values": {
        "batch-282": 0,
        "batch-283": 0,
        "batch-284": 0,
        "batch-285": 0,
        "batch-286": 0
      },
      "first": 0,
      "last": 0,
      "moved": null
    },
    {
      "kind": "wall time",
      "figure": "wall time",
      "values": {
        "batch-282": 324,
        "batch-283": 847,
        "batch-284": 1181,
        "batch-285": 891,
        "batch-286": 1166
      },
      "first": 324,
      "last": 1166,
      "moved": 2.599
    },
    {
      "kind": "session time",
      "figure": "session time",
      "values": {
        "batch-282": 352,
        "batch-283": 813,
        "batch-284": 1131,
        "batch-285": 510,
        "batch-286": 769
      },
      "first": 352,
      "last": 769,
      "moved": 1.185
    },
    {
      "kind": "agent time",
      "figure": "agent time of planning",
      "values": {
        "batch-282": 247,
        "batch-283": 225,
        "batch-284": 315,
        "batch-285": 15,
        "batch-286": 301
      },
      "first": 247,
      "last": 301,
      "moved": 0.219
    },
    {
      "kind": "agent time",
      "figure": "agent time of implementing",
      "values": {
        "batch-282": 64,
        "batch-283": 533,
        "batch-284": 755,
        "batch-285": 441,
        "batch-286": 411
      },
      "first": 64,
      "last": 411,
      "moved": 5.422
    },
    {
      "kind": "agent time",
      "figure": "agent time of review",
      "values": {
        "batch-282": 41,
        "batch-283": 55,
        "batch-284": 61,
        "batch-285": 54,
        "batch-286": 57
      },
      "first": 41,
      "last": 57,
      "moved": 0.39
    },
    {
      "kind": "agent time",
      "figure": "agent time of fixing",
      "values": {
        "batch-282": 0,
        "batch-283": 0,
        "batch-284": 0,
        "batch-285": 0,
        "batch-286": 0
      },
      "first": 0,
      "last": 0,
      "moved": null
    },
    {
      "kind": "agent time",
      "figure": "agent time of main session",
      "values": {
        "batch-282": 72,
        "batch-283": 9,
        "batch-284": 12,
        "batch-285": 5,
        "batch-286": 4
      },
      "first": 72,
      "last": 4,
      "moved": -0.944
    },
    {
      "kind": "agent time",
      "figure": "agent time of workflow-subagent",
      "values": {
        "batch-282": 175,
        "batch-283": 216,
        "batch-284": 303,
        "batch-285": 10,
        "batch-286": 297
      },
      "first": 175,
      "last": 297,
      "moved": 0.697
    },
    {
      "kind": "agent time",
      "figure": "agent time of shopfloor:batch-implementer",
      "values": {
        "batch-282": 64,
        "batch-283": 533,
        "batch-284": 755,
        "batch-285": 441,
        "batch-286": 411
      },
      "first": 64,
      "last": 411,
      "moved": 5.422
    },
    {
      "kind": "agent time",
      "figure": "agent time of shopfloor:pr-reviewer",
      "values": {
        "batch-282": 41,
        "batch-283": 55,
        "batch-284": 61,
        "batch-285": 54,
        "batch-286": 57
      },
      "first": 41,
      "last": 57,
      "moved": 0.39
    },
    {
      "kind": "test run",
      "figure": "duration of a done run",
      "values": {
        "batch-282": 3.8,
        "batch-283": 43.6,
        "batch-284": 61.3,
        "batch-285": 169.3,
        "batch-286": 166.9
      },
      "first": 3.8,
      "last": 166.9,
      "moved": 42.921
    },
    {
      "kind": "test run",
      "figure": "duration of a review run",
      "values": {
        "batch-282": 99.7,
        "batch-283": 88.1,
        "batch-284": 89.3,
        "batch-285": 88.7,
        "batch-286": 97.1
      },
      "first": 99.7,
      "last": 97.1,
      "moved": -0.026
    },
    {
      "kind": "opening time",
      "figure": "opening time",
      "values": {
        "batch-282": 18,
        "batch-283": 39,
        "batch-284": 37,
        "batch-285": 39,
        "batch-286": 38
      },
      "first": 18,
      "last": 38,
      "moved": 1.111
    },
    {
      "kind": "opening phase",
      "figure": "duration of pick and readiness checks",
      "values": {
        "batch-282": 0,
        "batch-283": 4,
        "batch-284": 4,
        "batch-285": 4,
        "batch-286": 4
      },
      "first": 0,
      "last": 4,
      "moved": null
    },
    {
      "kind": "opening phase",
      "figure": "duration of worktree and commit",
      "values": {
        "batch-282": 2,
        "batch-283": 2,
        "batch-284": 2,
        "batch-285": 2,
        "batch-286": 2
      },
      "first": 2,
      "last": 2,
      "moved": 0.0
    },
    {
      "kind": "opening phase",
      "figure": "duration of apply",
      "values": {
        "batch-282": 0,
        "batch-283": 15,
        "batch-284": 16,
        "batch-285": 15,
        "batch-286": 16
      },
      "first": 0,
      "last": 16,
      "moved": null
    },
    {
      "kind": "opening phase",
      "figure": "duration of features and corpus written again",
      "values": {
        "batch-282": 0,
        "batch-283": 3,
        "batch-284": 3,
        "batch-285": 5,
        "batch-286": 3
      },
      "first": 0,
      "last": 3,
      "moved": null
    },
    {
      "kind": "opening phase",
      "figure": "duration of catalogues and Composition",
      "values": {
        "batch-282": 3,
        "batch-283": 3,
        "batch-284": 3,
        "batch-285": 4,
        "batch-286": 3
      },
      "first": 3,
      "last": 3,
      "moved": 0.0
    },
    {
      "kind": "opening phase",
      "figure": "duration of item check",
      "values": {
        "batch-282": 6,
        "batch-283": 6,
        "batch-284": 6,
        "batch-285": 6,
        "batch-286": 6
      },
      "first": 6,
      "last": 6,
      "moved": 0.0
    },
    {
      "kind": "opening phase",
      "figure": "duration of applied scenarios run",
      "values": {
        "batch-282": 0,
        "batch-283": 4,
        "batch-284": 3,
        "batch-285": 2,
        "batch-286": 3
      },
      "first": 0,
      "last": 3,
      "moved": null
    },
    {
      "kind": "tool run",
      "figure": "done runs",
      "values": {
        "batch-282": 4,
        "batch-283": 44,
        "batch-284": 123,
        "batch-285": 169,
        "batch-286": 167
      },
      "first": 4,
      "last": 167,
      "moved": 40.75
    },
    {
      "kind": "tool run",
      "figure": "review runs",
      "values": {
        "batch-282": 100,
        "batch-283": 88,
        "batch-284": 89,
        "batch-285": 89,
        "batch-286": 194
      },
      "first": 100,
      "last": 194,
      "moved": 0.94
    },
    {
      "kind": "signal",
      "figure": "critical findings per item",
      "values": {
        "batch-282": 0.0,
        "batch-283": 0.0,
        "batch-284": 0.0,
        "batch-285": 0.0,
        "batch-286": 0.0
      },
      "first": 0.0,
      "last": 0.0,
      "moved": null
    },
    {
      "kind": "signal",
      "figure": "important findings per item",
      "values": {
        "batch-282": 1.0,
        "batch-283": 0.0,
        "batch-284": 0.0,
        "batch-285": 0.0,
        "batch-286": 0.0
      },
      "first": 1.0,
      "last": 0.0,
      "moved": -1.0
    },
    {
      "kind": "signal",
      "figure": "minor findings per item",
      "values": {
        "batch-282": 1.0,
        "batch-283": 2.0,
        "batch-284": 3.0,
        "batch-285": 3.0,
        "batch-286": 2.0
      },
      "first": 1.0,
      "last": 2.0,
      "moved": 1.0
    },
    {
      "kind": "signal",
      "figure": "fix rounds",
      "values": {
        "batch-282": 0,
        "batch-283": 0,
        "batch-284": 0,
        "batch-285": 0,
        "batch-286": 0
      },
      "first": 0,
      "last": 0,
      "moved": null
    },
    {
      "kind": "signal",
      "figure": "parked items",
      "values": {
        "batch-282": 0,
        "batch-283": 0,
        "batch-284": 0,
        "batch-285": 0,
        "batch-286": 0
      },
      "first": 0,
      "last": 0,
      "moved": null
    },
    {
      "kind": "signal",
      "figure": "refused done runs",
      "values": {
        "batch-282": 0,
        "batch-283": 0,
        "batch-284": 1,
        "batch-285": 0,
        "batch-286": 0
      },
      "first": 0,
      "last": 0,
      "moved": null
    },
    {
      "kind": "signal",
      "figure": "defects after merge",
      "values": {
        "batch-282": 0,
        "batch-283": 0,
        "batch-284": 0,
        "batch-285": 0,
        "batch-286": 0
      },
      "first": 0,
      "last": 0,
      "moved": null
    },
    {
      "kind": "signal",
      "figure": "changed lines",
      "values": {
        "batch-282": 9,
        "batch-283": 476,
        "batch-284": 1195,
        "batch-285": 549,
        "batch-286": 536
      },
      "first": 9,
      "last": 536,
      "moved": 58.556
    },
    {
      "kind": "signal",
      "figure": "digressions",
      "values": {
        "batch-282": 1,
        "batch-283": 0,
        "batch-284": 0,
        "batch-285": 0,
        "batch-286": 0
      },
      "first": 1,
      "last": 0,
      "moved": -1.0
    },
    {
      "kind": "opening phase",
      "figure": "duration of line parse",
      "values": {
        "batch-283": 0,
        "batch-284": 0,
        "batch-285": 0,
        "batch-286": 0
      },
      "first": 0,
      "last": 0,
      "moved": null
    }
  ],
  "outliers": [
    {
      "figure": "agent time of main session",
      "batch": "batch-282",
      "value": 72,
      "median": 9
    },
    {
      "figure": "duration of pick and readiness checks",
      "batch": "batch-282",
      "value": 0,
      "median": 4
    },
    {
      "figure": "duration of apply",
      "batch": "batch-282",
      "value": 0,
      "median": 15
    },
    {
      "figure": "review runs",
      "batch": "batch-286",
      "value": 194,
      "median": 89
    },
    {
      "figure": "important findings per item",
      "batch": "batch-282",
      "value": 1.0,
      "median": 0.0
    },
    {
      "figure": "refused done runs",
      "batch": "batch-284",
      "value": 1,
      "median": 0
    },
    {
      "figure": "digressions",
      "batch": "batch-282",
      "value": 1,
      "median": 0
    }
  ]
}
```
