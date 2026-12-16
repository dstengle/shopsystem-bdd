---
id: review/missingmass.io/shopsystem/evals/batch-7/review-1
kind: review
batch: batch-7
pull_request: https://github.com/dstengle/shopsystem-bdd/pull/471
head: 28552fca386832a4fa069817d22f5da9be69925e
range: 5adaa8f1d031302c6734851c8eeeac270b2f135e..28552fca386832a4fa069817d22f5da9be69925e
result: fix-now
---

# batch-7 review 1

## Verdict

The batch builds evaluations#r24, and builds evaluations#r23 for every agent the shop program starts except a resumed one. There is one finding to fix: for a resumed agent, the wrapper adds a session of its own and records the wrong session.

## Findings

### f1 Important fix now: a resumed agent is given a second session, so the attempt keeps the wrong one
- item: i6
- where: evals/scripts/agent_call.py:67
`called` and `session_of` look only for `--session-id`. The risk was a resumed agent, so I read how the shop program starts one: `shopfloor/plugin/scripts/langgraph_nodes.py:132-135` passes `--resume <id>` and no `--session-id`. For that call, `session_of` chooses a new `uuid4`, and `called` appends `--session-id <that uuid>` next to `--resume <id>`:

```
given = "--session-id" in kept
return [*kept, *([] if given else ["--session-id", session]), ...
```

This causes two problems:
- The agent program is started with both `--resume` and `--session-id`. Claude Code refuses that pair unless `--fork-session` is also given. So every resumed node in an evaluated attempt fails, which never happens outside an evaluation.
- Even if the agent did run, `agents/<uuid>.json` would record a session the agent never ran in. evaluations#r23 says the agent process keeps the attempt's session, and here it keeps a made-up one.

Fix: treat `--resume <id>` (and `--resume=<id>`) as the session given. Record that id, and add no `--session-id` next to it. Add a case to `tests/scripts/test_agent_call.py` that starts the wrapper with `--resume s-1` and asserts that the agent's arguments hold no `--session-id` and that the kept session is `s-1`.

### f2 Minor observation: `--session-id=<id>` is not recognised as a given session
- item: -
- where: evals/scripts/agent_call.py:72
`session_of` and `called` match only the separate-word form `--session-id <id>`. If the agent program is called as `--session-id=abc`, a second `--session-id <uuid>` is added and a made-up session is recorded. The shop program does not use the `=` form today (`langgraph_nodes.py:135`).

### f3 Minor observation: an agent can outlive a wrapper that is killed outright
- item: -
- where: evals/scripts/agent_call.py:130
The agent is started with `start_new_session=True`, so it is no longer in the shop program's process group. It is stopped only if the wrapper receives SIGTERM or SIGINT. I checked the two paths that end it today:
- `shop_program.ended` sends SIGTERM to the group, waits 30 s, then sends SIGKILL.
- `langgraph_nodes` calls `terminate()` on timeout.

Both send SIGTERM first, and the 5 s grace fits inside the 30 s, so both reach `_told`. A wrapper that receives SIGKILL first (an OOM kill, or someone killing it by hand) leaves the agent running with no limit.

### f4 Minor observation: `spec decisions --check` fails, at the base too
- item: -
- where: -
The `## Runs` check `shop spec decisions --check` is `failed (base: failed)`: `spec/decisions/index.md is not what shop spec decisions writes`. The batch did not cause this, but whether the decisions index is current was not checked.
