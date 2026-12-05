---
id: review/missingmass.io/shopsystem/shopsystem-bdd/batch-238/review-1
kind: review
batch: batch-238
pull_request: https://github.com/dstengle/shopsystem-bdd/pull/260
head: 22a33cd62d6df2029704e1c3ac8b418f8b239cd8
range: f98b9c3de724a60ee5038f001a59a2a9096aac36..22a33cd62d6df2029704e1c3ac8b418f8b239cd8
result: fix-now
---

# batch-238 review 1

## Verdict

The five items are built: b1141's upgrades#r65 is in the code and its scenario, and the four chores (b1138, b1139, b1142, b1103) change what their notes ask for in the README, Getting started, troubleshooting, the docs index, upgrading and shaping-items. One thing must be fixed. The review check `tools check --base` passed at the base and fails at Head, because ruff rejects b1139's new test. Apart from that I found only observations.

## Findings

### f1 Important fix now: `tools check` fails on ruff FURB167 in b1139's new test
- item: b1139
- where: tests/scripts/test_docs_index_paths.py:9
The run `python3 plugin/scripts/tools check --base f98b9c3de...` gave `Outcome: failed (base: passed)`. The failure is ruff, and the batch caused it:
```
tests/scripts/test_docs_index_paths.py:9:64: FURB167 [*] Use of regular expression alias `re.S`
tests/scripts/test_docs_index_paths.py:9:71: FURB167 [*] Use of regular expression alias `re.M`
tests/scripts/test_docs_index_paths.py:11:71: FURB167 [*] Use of regular expression alias `re.M`
```
This file was added by commit 720c90180 for b1139. The repository's review check holds every change to ruff, and this file breaks that. Fix: on b1139's branch, write `re.DOTALL | re.MULTILINE` in `PATH` and `re.MULTILINE` in `FROM`, then run the check again.

### f2 Minor observation: the change is over the size limit, almost all of it b1139's reordering of upgrading.md
- item: b1139
- where: plugin/docs/upgrading.md:51
`## Size` gives 18 files, +849 -625 against a limit of 1000 changed lines. About 800 of those lines come from b1139 putting `plugin/docs/upgrading.md` in newest-first order. That is a move, not a rewrite. I compared the hunks: each section, including the 0.32 to 0.33 walk-through with its "Before you start" and Step 1 to 4, is removed in one place and added unchanged in another. The rest of the batch is small.

### f3 Minor observation: Getting started §3 has the session propose a purpose "from your words" before the person has said anything about the product
- item: b1103
- where: plugin/docs/getting-started.md:74
In §3 the session says "I'll found the context bounded-context/example.org/notes/notes-cli, for keeping a writer's notes. Shall I?" Up to that point the person has only said "Set up this repository for the plugin."; they describe the writer's notes tool in §4. The `example.org/notes` part of the id has the same problem: shaping-items step 3 (plugin/skills/shaping-items/SKILL.md:27) takes `<domain>` from the person's words, but at this point there are none. Neither the page nor the skill says what the session proposes when it has no words to work from. That is when a newcomer is most likely to hit this. Suggested hardening: when the person has said nothing yet, the skill asks for one sentence of what they want built and then proposes. Alternatively, Getting started puts that sentence in §3.

### f4 Minor observation: b1142 was built without b1140, which it depends on
- item: b1142
- where: -
b1142 says `depends_on: [b1140]`. b1140 is now `needs-input`; its only commit in the range, 4c7d6ed3c, is empty. According to b1142's note, the dependency only kept the two items from editing the same SKILL.md at the same time: b1142 changes the body and b1140 the frontmatter description. So nothing is wrong now. But when b1140 is built later, it should be built on the SKILL.md that b1142 and b1103 leave.

### f5 Minor drop: the `ThenChangesNothing` handler's docstring names a step text it does not take
- item: b1141
- where: tests/scenarios/migration_tools_handlers_thens.py:294
The docstring now says the handler takes `the upgrades service does not change a file`. That step goes through `requested.NEGATED["change"]` to `ThenDoesNot`, not to the `ThenChangesNothing` key, so the docstring misleads. The r18 scenario that used "changes nothing" is gone. The docstring should describe what still reaches this handler.
