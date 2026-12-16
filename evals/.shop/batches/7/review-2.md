---
id: review/missingmass.io/shopsystem/evals/batch-7/review-2
kind: review
batch: batch-7
pull_request: https://github.com/dstengle/shopsystem-bdd/pull/471
head: 50d4787f88938e31d6c033c07f1667a5a95d8b73
range: 28552fca386832a4fa069817d22f5da9be69925e..50d4787f88938e31d6c033c07f1667a5a95d8b73
result: clean
---

# batch-7 review 2

## Verdict

The fix for f1 works: a resumed agent now keeps the session it resumes, and the wrapper adds no second `--session-id`. Both new tests check this. One edge no line names is left as an observation.

## Findings

### f5 Minor observation: a forked resume would record the resumed session, not the one the agent runs in
- item: i6
- where: evals/scripts/agent_call.py:73
`given` returns the id after the first `--resume` (or `--resume=`) it finds and does not check for `--fork-session`. Suppose the shop program ever starts an agent with `--resume X --fork-session`. The wrapper would add no `--session-id`, so the agent program would choose a new session id itself. `agents/<id>.json` would then record `X`, a session the agent did not run in.

The same happens with `--resume X --fork-session --session-id Y` when `--resume` comes first: `X` is kept and the agent runs in `Y`.

I verified that the brief's f1 text names `langgraph_nodes.py:132-135`, which passes only `--resume <id>`, so no client sends `--fork-session` today.

Hardening: when `--fork-session` is present, prefer `--session-id` if one is given, and otherwise add one as for an agent given no session.

## Earlier findings
- f1: fixed
