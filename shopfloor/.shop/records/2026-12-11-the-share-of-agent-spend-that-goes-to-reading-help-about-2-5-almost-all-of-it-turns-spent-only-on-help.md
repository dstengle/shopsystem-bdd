---
id: record/missingmass.io/shopsystem/shopsystem-bdd/2026-12-11-the-share-of-agent-spend-that-goes-to-reading-help-about-2-5-almost-all-of-it-turns-spent-only-on-help
kind: analysis
about: bounded-context/missingmass.io/shopsystem/shopsystem-bdd
date: 2026-12-11
---

# The share of agent spend that goes to reading help: about 2.5%, almost all of it turns spent only on help

# The share of agent spend that goes to reading help: about 2.5%, almost all of it turns spent only on help

The person asked, 2026-12-11: "Can you go through and figure out what percentage of our spend is on help?"

## Method

The script `helpcost.py` (kept beside this record) read every Claude Code transcript under this repository's project
folders: main sessions, the subagents of sessions and workflows, and the `claude -p` agents of i1265's and i1451's
program runs. That is 3,602 transcripts and $4,534.51 of spend at `measure_cost`'s prices. For every Bash call whose
arguments hold `--help` it prices two things:

- **carry**: the help text, at 3.6 characters a token, written to the cache once at the 5-minute rate and read again
  by every later request of the same transcript;
- **help-only turn**: the whole cost of the request that made the call, when every tool call of that request asked
  for help. That turn would not have happened if the agent had known the form it needed.

`grep -h` was first counted as a help read and was then left out; only `--help` counts. The text a help read leads an
agent to look for afterwards is not counted: skills, the spec, other files read to learn a form.

## Result

| who | transcripts | spend | help calls | carry | help-only turns | share (carry / with turns) |
|---|---|---|---|---|---|---|
| `claude -p` program agents | 37 | $36.23 | 13 | $0.42 | $0.17 | 1.17% / 1.63% |
| main sessions | 31 | $490.23 | 247 | $4.89 | $19.21 | 1.00% / 4.92% |
| subagents | 3,534 | $4,008.05 | 2,050 | $14.82 | $74.59 | 0.37% / 2.23% |
| **all** | 3,602 | $4,534.51 | 2,310 | $20.14 | $93.97 | **0.44% / 2.52%** |

The help that cost most:

| help of | calls | mean chars | carry | help-only turns |
|---|---|---|---|---|
| our tools before the `shop` program (`scripts/work idea`, `scripts/work line`, `scripts/model parse`, `scripts/work rate`, `scripts/work shape`, ...) | 895 | 2,065 | $7.11 | $40.68 |
| `shop work line` | 315 | 4,665 | $3.92 | $11.09 |
| `claude` | 152 | 2,013 | $1.23 | $7.59 |
| `shop work` | 79 | 4,435 | $1.44 | $2.69 |
| `shop work chore` | 66 | 1,898 | $0.28 | $2.36 |
| `shop work decision` | 22 | 4,514 | $0.50 | $2.10 |
| `shop work quote` | 10 | 1,339 | $0.08 | $2.37 |
| `shop work idea` | 52 | 958 | $0.09 | $1.61 |
| `shop spec parse`, `shop spec` | 88 | 2,100 | $0.51 | $2.41 |
| `shop features test` | 12 | 8,393 | $0.45 | $0.18 |

## Reading

1. **Help costs about $114, 2.5% of spend.** The text itself is small, $20 or 0.44%. The rest, $94, is turns an
   agent spent doing nothing but reading help, each one rereading the agent's whole context.
2. **Shaping is where help is read.** `work line`, `work idea`, `work rate`, `work shape`, `work chore`, `work
   decision`, `spec parse` and their earlier `scripts/` forms are all shaping and recording steps, about 70% of help
   calls. Builders read little help. `features test` is the largest single text, but it was read only 12 times.
3. **Main sessions read help at twice the rate of subagents** (4.9% against 2.2%): the session itself checks forms
   before running them.
4. **This is a floor of the cost of agents learning their tools.** The shaper of i1462 spent 40k characters on the
   shaping skill and the grammar section, and about 20 requests grepping the spec to see how forms are written, before
   its one help read. That learning is not counted here and is likely several times larger. i1465 measures and
   removes it.

Related items: i1462, i1463, i1464, i1465.
