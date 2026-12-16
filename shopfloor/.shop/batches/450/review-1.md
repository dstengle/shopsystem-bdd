---
id: review/missingmass.io/shopsystem/shopsystem-bdd/batch-450/review-1
kind: review
batch: batch-450
pull_request: https://github.com/dstengle/shopsystem-bdd/pull/482
head: f2f255619bdb9ed6a099e955250e71e93b526cb1
range: 82f6a9b58496461121cb09b4302b03657cc59129..f2f255619bdb9ed6a099e955250e71e93b526cb1
result: clean
---

# batch-450 review 1

## Verdict

The batch does what i1672 asks. It adds the checking-every-screen skill, which covers the registry under `tests/channel/`, the Textual pilot walk, the browser check and walking every screen. It adds a row for the skill in the docs index and a mention in reviewing-an-interface. Every run passes, as it did at the base. The change is 4 files and +56 lines, under the size limit. It goes against no judgement decision or `CLAUDE.md` rule: it adds no Python file, edits no feature file and dispatches no agent. There are two minor observations about how the skill names its commands, and nothing to fix now.

## Findings

### f1 Minor observation: the skill says to keep a quote but does not name the command that writes one
- item: i1672
- where: plugin/skills/checking-every-screen/SKILL.md:48
Step 1 says "keep the remark as a quote first, word for word", but it does not name the command that does it. The other skills that keep the person's words name it. breaking-down-an-epic gives:

```
python3 <scripts>/shop work quote "<their words, exactly as they wrote them>"
```

`CLAUDE.md` says every file form is written by its command, never by hand. A session reading this step alone could write the quote by hand, or skip it, so the rule's citation would have nothing to point at. Hardening: name `python3 <scripts>/shop work quote "<their words>"` in step 1.

### f2 Minor observation: the skill defines `<scripts>` and never uses it, and calls `shop work idea` without the prefix
- item: i1672
- where: plugin/skills/checking-every-screen/SKILL.md:50
Line 44 defines `<scripts>`, but no step uses it. Step 2 calls `shop work idea` without the prefix. Its sibling skills, deciding-a-screen and reviewing-an-interface, write `python3 <scripts>/shop work idea ...`. In a consuming repository `shop` may not be on the PATH, so the call as written can fail. Hardening: write `python3 <scripts>/shop work idea "<the screen and the remark>"` in step 2.
