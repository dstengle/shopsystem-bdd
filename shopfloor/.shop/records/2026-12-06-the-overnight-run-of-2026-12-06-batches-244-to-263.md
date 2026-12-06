---
id: record/missingmass.io/shopsystem/shopsystem-bdd/2026-12-06-the-overnight-run-of-2026-12-06-batches-244-to-263
kind: analysis
about: bounded-context/missingmass.io/shopsystem/shopsystem-bdd
date: 2026-12-06
---

# The overnight run of 2026-12-06: batches 244 to 263

# The overnight run of 2026-12-06: batches 244 to 263

At the person's word (quote-187, directive-24: "go ahead, shape them and run batches overnight"; quote-188, directive-25: "Add the item and use workflows from here"), one session shaped items in waves and ran batches back to back until morning, merging and releasing on its own (directive-1).

## What was done

- **20 batches merged** (batch-244 to batch-263), **58 items delivered**, **$94.76** in all, **6.9 hours** of batch wall time; $1.63 an item.
- **4 releases**: 0.53.0 (every command exits 0 but on a crash, b3), 0.54.0 (directive count and review at session start, the reviewing- and writing-a-directive skills, the operational review, titles beside ids), 0.55.0 (retired capabilities, taken-in items ranked first, request and requirement titles), 0.56.0 (titles never added inside code, a refused push that says why, a copyable CI job, a fuller glossary, decisions resting on universal conditions only).
- **10 waves of shaping**, after the first one as workflows (plugin's shape-items script in the session's workflow folder; b1160 delivered the plugin's own `plugin/workflows/shape.js` and `item-shaper` agent during the night).
- **2 user-experience critiques** (directive-23): critique 5 (a developer advocate, 0.53.0) and critique 6 (a tech lead, 0.55.0), each kept as a record with up to five ideas; most of their high findings were shaped and delivered the same night (b1167, b1168, b1169, b1170, b398, b1176, b1177, b1178, b1179).
- Decisions 0178, 0179, 0180 (before b3) and 0181 (b204) written; CLAUDE.md's tools-size line reworded after b3 (directive-17).

| batch | items | cost | wall |
|---|---|---|---|
| 244 | b1156, b883, b881, b72, b936 | $7.87 | 26m |
| 245 | b870, b880 | $4.54 | 19m |
| 246 | b3, b1162 | $5.37 | 21m |
| 247 | b1107, b1108, b737 (b1160 parked) | $4.42 | 27m |
| 248 | b1164, b1157 | $3.72 | 19m |
| 249 | b1161, b1160 | $1.26 | 7m |
| 250 | b248, b283, b293, b1111, b1165 | $4.48 | 16m |
| 251 | b1167, b1168, b1169, b1170 | $3.57 | 17m |
| 252 | b110, b168, b1163, b1143 | $5.18 | 22m |
| 253 | b398 | $4.89 | 17m |
| 254 | b29, b204, b93, b167 | $6.49 | 32m |
| 255 | b17 | $2.33 | 15m |
| 256 | b1171, b187, b230, b233 | $6.43 | 23m |
| 257 | b101 | $4.66 | 25m |
| 258 | b196, b206, b319, b99 | $7.55 | 27m |
| 259 | b111, b171, b1174 | $4.30 | 17m |
| 260 | b18, b38, b176 | $5.30 | 22m |
| 261 | b1176, b1177, b1178, b1179 | $4.75 | 21m |
| 262 | b172, b186, b192 | $6.45 | 30m |
| 263 | b207 | $1.19 | 9m |

## What the night showed

- **The layout-path refusal cost a done round in most batches.** b1162 put the rule into the batch-implementer definition early in the night, but a session keeps the agent definitions it loaded at its start (0.52.4 here), so the refusals went on to the end. A session restart picks the rule up.
- **An item whose scenarios pass on the lay is returned at opening.** Four times: b1161 (a test world's own item shared a trigger and was left out for v15n, not for the limit; b1164 fixed the world first), b17 (two negative lines held before anything was built; removed), b737 (waited on b880), and b172 (a line named a rule code the catalogue does not hold yet; reworded). Ideas filed for the last kind and for a stale model restatement (b207 after b172).
- **A chore's file list must be right before its batch**: b1160 named `docs/` where the pages are `plugin/docs/`; `work chore` refuses an in-batch item, so it was parked and rebuilt next batch. b1165 delivered the way to correct an in-batch chore's files.
- **A test that reads the backlog's state broke on main after a merge** (test_model_forms after b398); fixed by hand before 0.54.0, and b1171 made the test see a batch's items as delivered on its branch.
- Shaping agents left items shaped when the work was already done on main, and those items were withdrawn: b163, b177, b228, b231. b25 waits for a Python 3.12 floor; b1172 (a test error seen once) could not be reproduced.

## Left for the person

- **b1166** (a plain exit flag for scripts and CI): it reopens decision 0156, every command exits 0 but on a crash, which the person made (quote-135).
- **b1175** (two clones get the same item id; working as a team on a protected main): a design question about how a team shares the backlog.
- The display hook (b870, b1169, b1176) and the directive count (b1107) need a Claude Code restart to show.
