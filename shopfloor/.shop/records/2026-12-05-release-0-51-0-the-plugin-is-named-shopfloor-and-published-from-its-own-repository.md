---
id: record/missingmass.io/shopsystem/shopsystem-bdd/2026-12-05-release-0-51-0-the-plugin-is-named-shopfloor-and-published-from-its-own-repository
kind: analysis
about: bounded-context/missingmass.io/shopsystem/shopsystem-bdd
date: 2026-12-05
---

# Release 0.51.0: the plugin is named shopfloor and published from its own repository

## Done (2026-12-05)

- The person (quote-162 to quote-167): the repository confused new users; shopfloor is the plugin's name and the repository's; internals pushed down, docs pulled up; the pitch centres on the controlled language and what its grammar and logic check refuse, the basic flow from a product through jobs to requirements, ports and adapters, the three kinds of decisions and the trace from conversation to code. Decision 0171: at each release the plugin folder is published as dstengle/shopfloor, its root the plugin; this repository stays the shop that develops it.
- Batch 225 (b1017 rename and publishable folder, b1072 README pitch): $3.59, 13 min (measured with --sessions, before b1077). Batch 226 (b1075 conftest finds shopfloor, b1076 review checks run, b1077 root transcripts, b1073 code map): $4.29, 21 min. Batch 227 (b1078 the note's lifecycle in the README, b1079 code map): $1.64, 7 min.
- Release 0.51.0: https://github.com/dstengle/shopsystem-bdd/releases/tag/v0.51.0 and https://github.com/dstengle/shopfloor/releases/tag/v0.51.0. Suite before release: 4386 passed, 1 skipped. The root marketplace and README were changed by hand (b1074 stays idea until b1070).

## User-experience trial

In a fresh Claude Code config: `claude plugin marketplace add dstengle/shopfloor` and `claude plugin install shopfloor@shopfloor` succeeded; the cache `plugins/cache/shopfloor/shopfloor/0.51.0` holds only the plugin (README, CHANGELOG, LICENSE, notices, agents, docs, grammar, hooks, scripts, skills). In a fresh repository the installed copy's `shop migrate init` founded a context; pytest with no CLAUDE_PLUGIN_ROOT or PYTHONPATH found the plugin from the cache (exit 5, no tests yet), and with no cache refused naming the fix; `shop work idea` filed b1.

## Filed, not done

b1080 (batch reviewed finds the reviewer's transcript at the shop root), b1081 (one stray transcript in the context folder hides the root's), b1082 (advance gaps: done of a replied task while another waits, review re-run after a flaky failure), b1083 (flaky test_batch_brief fixture), b1071 (shopfloor's own conftest form warning). The batch-227 driver also saw advance run done on a task whose subagent had not replied, and miss the reviewer's transcript under the session's tasks folder.

## Next

The person should move to the new install: remove the shopsystem-bdd marketplace and plugin, add dstengle/shopfloor, install shopfloor@shopfloor. Then b1080-b1083, b1027, b1028.
