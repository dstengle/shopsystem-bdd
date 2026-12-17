---
id: review/missingmass.io/shopsystem/messaging/batch-20/review-1
kind: review
batch: batch-20
pull_request: https://github.com/dstengle/shopsystem-bdd/pull/510
head: 1f34d5796db94332945debb462f3a30a590ca5d4
range: 85eb7dbafbd571dd5a684b220e5544f41fe6cfc0..1f34d5796db94332945debb462f3a30a590ca5d4
result: clean
---

# batch-20 review 1

## Verdict

The batch builds i18 as its chore asks. The shop agent's adapter now runs `claude -p --permission-mode dontAsk --allowedTools Read Glob Grep Skill Workflow Bash(python3:*) Bash(git:*)`. The tools are kept in one place, `TOOLS`, and there is no Edit or Write. `MESSAGING_AGENT` still replaces the whole command line, and `agent.py`'s plain agent is unchanged. The port's tests check all three, and none was removed or weakened. Both files stay well under 300 lines (108 and 77), and the change is 37 lines against a limit of 1000. The three runs pass, as they did at the base. The judgement decision on the messaging backbone is not touched. The `--permission-mode` and `--allowedTools` options are written the same way as in shopfloor's `context_ports.py:54-56`, which I checked. One polish finding.

## Findings

### f1 Minor drop: the module docstring's rewrapped line runs past the file's width
- item: i18
- where: scripts/shop_agent.py:9
The edited docstring line `prompt; `MESSAGING_AGENT` replaces its whole command line) runs in the repository, is given the handoff and the message as text on its stdin, the message last, and its stdout is its` is about 180 characters. The rest of the module wraps at about 120. It changes nothing a test or a line observes. Fix, if anyone touches the file again: rewrap the paragraph.
