---
id: review/missingmass.io/shopsystem/shopsystem-bdd/batch-280/review-1
kind: review
batch: batch-280
pull_request: https://github.com/dstengle/shopsystem-bdd/pull/302
head: 0b6475bd92fb22dca8c5bcf04f598c35836eb2b5
range: 0c54276433cd5ff9aad19c4e56febb61b492f1dc..0b6475bd92fb22dca8c5bcf04f598c35836eb2b5
result: clean
---

# batch-280 review 1

## Verdict

The batch builds both items. i1229's lines r46-r48, r56-r57 and r193-r194 are each built and covered by a generated scenario. i1221's chore touches only its four files, and the skill's command outputs and hook line match `handoff.py` and `handoff_cli.py`. Every run passed at `Head:`. One observation, nothing to fix now.

## Findings

### f1 Minor observation: a replied reason is checked against the replied operation's refusals only, not against every operation outcome
- item: i1229
- where: plugin/scripts/spec_lf_reply.py:715
The `_refusal` function refuses the line when the reason is not one of the replied operation's own refusal reasons (`yields(st.vocab, op, "With")`). parsing#r48 says to refuse when "no operation outcome has" the replied reason, which covers every operation. The code is stricter than the line. A line that names a reason another operation declares, but the replied one does not, is refused by the code. r48 does not call for that refusal, and r46 says such a line completes. No line or scenario exercises this case today.

Reproduction: in the reply-reason world of `design_model_check_worlds_response.py`, give a second operation the reason `title taken` and parse `UNREASONED`. It is refused, naming the replied reason.

The construct entry (`constructs.md`, "a reason a refusal outcome of the operation has") and language.md both describe the stricter behaviour. The fix is to either restate r48 per operation, through a new id and `retired:`, or leave the code as it is and record the gap.
