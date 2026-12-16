---
id: review/missingmass.io/shopsystem/shopsystem-bdd/batch-448/review-1
kind: review
batch: batch-448
pull_request: https://github.com/dstengle/shopsystem-bdd/pull/480
head: 552e69b6b602458f6ee47e7abd8b4f847a28b740
range: 1f1dab3529d658eafd97440b33e6385d3dbecdb8..552e69b6b602458f6ee47e7abd8b4f847a28b740
result: clean
---

# batch-448 review 1

## Verdict

The batch builds i1671's chore, which has no requirement lines. The new skill `plugin/skills/deciding-a-screen/SKILL.md` and its row in `plugin/docs/index.md` cover everything the item's notes ask for. The skill first settles what holds in any channel: the things the screen shows, their names and the flow of the task. It then has the session make two or three options, each with its reason and shown as a run of the screen (Textual's headless screenshot or a text capture for the mail client). The person's pick is kept with `work decision` and cited from the screen's item. The chore's check matches every string it greps for. Every run passed at `Head:` as at the base. The change is 66 lines, well under the 1000-line limit. The batch adds no Python file and removes or weakens no test.

The skill's commands are real:
- `work decision` takes `--context`, `--alternatives`, `--source` and `--tier judgement` (`plugin/scripts/decision_write.py:77-92`).
- `work annotate` exists (`plugin/scripts/backlog_note.py:56`).
- The "Look" note it writes is the one `reviewing-an-interface` step 1 holds a page against (`plugin/skills/reviewing-an-interface/SKILL.md:57,71`).

The skill dispatches no agent, so decision 0176 does not apply. Step 5's wait for the person fits decision 0195, which lets a session stop for a decision that is really the person's. The changelog entry went in by the usual `changelog.d` fragment, which was later folded into `CHANGELOG.md`. One observation follows.

## Findings

### f1 Minor observation: step 7 cannot cite the pick from an item already being built
- item: -
- where: plugin/skills/deciding-a-screen/SKILL.md:56
Step 7 has the session cite the pick with `shop work annotate <item> "Look: ..."`. The skill also covers "a screen whose arrangement an item changes", and that item may already be in a batch. `work annotate` takes only an item that is idea, shaped, ready or needs-input (`plugin/scripts/backlog_note.py:56`, its help text), so it would refuse an item that is already building. In that case step 7 gives the session no way to cite the decision from the item. Reproduction: decide the look of a screen whose item is in an open batch, then run step 7's command; `annotate` refuses it. One fix: have the skill say that the decision is made before the item is readied, or what the session should do when the item is already building.
