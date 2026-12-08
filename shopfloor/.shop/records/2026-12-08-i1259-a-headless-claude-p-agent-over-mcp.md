---
id: record/missingmass.io/shopsystem/shopsystem-bdd/2026-12-08-i1259-a-headless-claude-p-agent-over-mcp
kind: analysis
about: bounded-context/missingmass.io/shopsystem/shopsystem-bdd
date: 2026-12-08
---

# i1259: a headless claude -p agent over MCP

# i1259 spike: headless `claude -p` as one process, one agent, one request, over MCP

Claude Code 2.1.339. Run by a research agent on 2026-12-08 in a scratch folder (a hand-written stdio MCP server
`server.py`, the same tools over Streamable HTTP `http_server.py`, a launcher `run.py`, one folder per run r01-r16 with
its mcp.json, stdout, stderr, meta.json, the server's log and reply). Nothing in the repository was touched. 16 launches,
14 billed, $0.056 in all, haiku except one deliberate sonnet run.

## Summary

- **It works end to end.** The run connects, calls `get_work`, does the work, calls `reply` and exits by itself, in
  3-5 s for about $0.001-0.005 on haiku (r01, r04, r13, r15, r16). Two runs at once against one HTTP service did not
  interfere (r15/r16).
- **A plugin agent definition can be applied in full** with `--plugin-dir <dir> --agent <plugin>:<name>`: its body
  becomes the rules, its `tools:` list is a hard filter, and its `model:` applies when no `--model` is given (r03); an
  explicit `--model` overrides it (r02). `batch-implementer.md` as it stands cannot do MCP work: its `tools:` list
  removes the MCP tools even when `--allowedTools` names them (r02); the definition must list `mcp__work__get_work` and
  `mcp__work__reply`. `--append-system-prompt <body>` with `--tools` also works (r04).
- **Exit code 0 and `subtype: success` do not mean the work was done.** Runs with the server failed (r10), the MCP
  tools filtered out (r02) or `reply` denied (r12) all exit 0 with `success`. The only reliable outcome is the `reply`
  arriving at the service.
- **Ready signal.** Inside the server: `initialize`, `notifications/initialized`, `tools/list`, about 1 s after launch.
  Outside it: the stream-json `system/init` event, whose `mcp_servers[].status` is `connected` or `failed`; `failed` is
  the early warning, because the run carries on without the server.
- **Kill with SIGTERM, not SIGKILL.** On SIGTERM claude kills its tool children, stops the MCP server and exits 143;
  the transcript still gets its `cost-state` row (r05, r08). On SIGKILL (-9) the Bash tool's child is orphaned and keeps
  running, even when the whole process group is killed, since each Bash command runs in its own session (r06, r07).
  Neither signal produces a `result` event.
- **The `result` event is not the end of the process.** With a background task still running, claude printed `result`
  and then waited until killed (r05). The service sends SIGTERM itself once the reply has arrived.
- **Isolation.** Without flags the run loads the user's plugins, their SessionStart hooks and the context they inject;
  one hook blocked `sleep` in r05 and changed what the agent did. `--setting-sources ""` drops all that, and
  `--plugin-dir` still works under it (r13, r15). `--safe-mode` also drops `--plugin-dir` agents (r14). `--bare` needs
  `ANTHROPIC_API_KEY`; this machine signs in with OAuth.
- **Recommended launch line for the first adapter** (cwd the request's own folder, stdin `/dev/null`):

  ```
  claude -p "<bootstrap: call get_work, do it, call reply>" \
    --mcp-config <req>/mcp.json --strict-mcp-config --setting-sources "" \
    --plugin-dir <plugin> --agent <plugin>:<agent> \
    --permission-mode dontAsk --allowedTools mcp__work__get_work,mcp__work__reply[,...] \
    --max-turns <N> --max-budget-usd <B> --output-format stream-json --verbose \
    [--session-id <uuid>] [--model <override>]
  ```

  The agent's `tools:` lists the two MCP tools. `mcp.json` points at an HTTP server the service runs,
  `{"type":"http","url":"http://127.0.0.1:<port>/mcp/<request-id>"}`, or a stdio shim that keeps no state (a crashed
  stdio server is restarted silently as a new process, r11). The service watches for the `init` event and kills on
  `status: failed`, takes the `reply` as the outcome, sends SIGTERM on reply, on `result` or on timeout, waits about
  10 s, then SIGKILLs and sweeps up orphans. `--session-id` was not tested.

## 1. The MCP server

Newline-delimited JSON-RPC for initialize, tools/list, tools/call and ping, by hand. What the client sent in r01:

```
+0.00s server/discover   (protocol 2026-07-28 probe; "method not found" makes the client fall back)
+0.00s initialize        protocolVersion 2025-11-25, clientInfo claude-code 2.1.339
+0.01s notifications/initialized, tools/list
+2.59s tools/call get_work   _meta {"claudecode/toolUseId": "toolu_...", "progressToken": 2}
+3.41s tools/call reply      {"status":"done","text":"ok"}
at exit: the server gets SIGINT
```

The `toolUseId` in `_meta` ties a server-side call to its entry in the transcript.

## 2. Headless launch

- `--max-turns` is accepted although `--help` does not list it. `--tools ""` works alongside MCP. `--agents` takes a
  JSON string or, with `-p`, a file. `--permission-prompts host|none` and `--permission-mode dontAsk` both exist.
- r01: exit 0 in 4.98 s, 4 turns, $0.0046, `reply.json` held `{"status":"done","text":"ok"}`.
- With the default tool set the MCP tools are deferred, so the model spends one turn on `ToolSearch`; with a small tool
  set (`--tools`, or an agent's `tools:`) they load at once and the run takes 3 turns.
- The `init` event lists `model`, `permissionMode`, `tools`, `mcp_servers`, `agents`, `plugins`, `session_id`, `cwd`.

## 3. The agent definition

| Run | How | Body | Tools | Model | Outcome |
|---|---|---|---|---|---|
| r02 | `--agents` file + `--agent impl --model haiku`; tools as in the file, model sonnet | applied | Read, Bash, Edit, Write; MCP tools gone | haiku (`--model` wins) | "can't call get_work", exit 0 `success` |
| r03 | `--plugin-dir` + `--agent probe:impl`, no `--model`; the file's tools + the 2 MCP tools | applied | those 6 | sonnet (the definition's) | replied, $0.037 |
| r04 | `--append-system-prompt <body> --tools Read,Bash` | applied | Bash, Read + 2 MCP | haiku | replied, $0.0025 |
| r14 | `--safe-mode` + `--plugin-dir` | - | - | - | exit 1 in 0.11 s, `--agent 'probe:impl' not found` |
| r15/r16 | `--setting-sources ""` + `--plugin-dir` | applied | 6 | haiku | replied |

- `Glob` and `Grep` of a `tools:` list are silently dropped; this build has no such built-in tools.
- The installed `shopfloor:batch-implementer` can be named with `--agent`; as it is, it would run on opus without the
  MCP tools.
- The `init` event shows `agent: null` even when the agent was applied.

## 4. Management side, without MCP

- Exit codes: 0 the turn completed, whatever the outcome; 1 `error_max_turns` or a startup error (on stderr); 143
  SIGTERM; -9 SIGKILL.
- Result JSON: `subtype`, `is_error`, `terminal_reason`, `stop_reason`, `num_turns`, `total_cost_usd`, `usage`,
  `modelUsage` (`costUSD` per model), `duration_ms`, `duration_api_ms`, `ttft_ms`, `session_id`, `permission_denials`,
  `errors`, `result`.
- Transcript: `~/.claude/projects/<cwd with "/" replaced by "-">/<session_id>.jsonl`, with each message's model and
  usage and a `cost-state` row with `totalCostUSD`; written after SIGTERM (r08), not after SIGKILL (r06). Each request's
  own cwd gives it its own transcript folder.
- Health: stream-json prints an event for each message, tool result and task start or end; there is no heartbeat
  (about 13 s of silence during a long tool call in r06, r08). Health comes from the process being alive, the last
  output line or the transcript's modification time, and MCP traffic, with the timeout wider than the longest tool call.
- SIGTERM (r05, r08): the tool child is killed, the server gets SIGINT, claude exits 143, no orphans.
- SIGKILL (r06): the server sees end of input and exits, but the Bash child keeps running under PID 1; killing the
  whole group (r07) does not reach it either. Containing the tree needs a cgroup (`systemd-run --scope`) or a walk of
  `/proc` before the kill.
- `--max-turns 1` (r09): exit 1, `subtype: error_max_turns`, `terminal_reason: max_turns`.
- `result` before exit (r05): `result` at 8.7 s, the process ended only on SIGTERM at 15 s.

## 5. Failure cases

- Server missing (r10): the `init` event shows `status: "failed"` and no tools; the model runs anyway, writing a fake
  call to `get_work` as text; exit 0 `success`, nothing on stderr.
- Server crashing mid-run (r11): claude restarted it silently (two PIDs, a new `initialize`); `reply` went to the new
  process; the run ended `success`. State kept in the server's process would be lost.
- Permission prompt (r12, `reply` not allowed): no hang; the call is denied at once, with a `system/permission_denied`
  event and `permission_denials` in the result; exit 0 `success`. `--permission-mode dontAsk` with explicit
  `--allowedTools` works (r13, r15, r16). `--permission-prompts none` was not run.
- User hooks changed behaviour (r05); `--setting-sources ""` removes them.

## 6. Concurrency

r15 and r16 overlapped against one HTTP service, each with its own cwd and URL (`/mcp/req-a`, `/mcp/req-b`); each got
its own work and wrote its own reply, with separate session ids and transcripts. Over HTTP the client also opens a `GET`
(SSE), which accepted a 405, and sent no `DELETE` at exit.

## Open risks

- Success cannot be seen from the process: no `reply` received is a failure, whatever the exit code.
- SIGKILL leaves orphaned tool processes; a hard kill needs cgroup containment.
- The process can linger after `result`; the service ends it.
- No heartbeat during long tool calls.
- A crashed stdio server is restarted silently with its state lost.
- The client's MCP protocol is moving (a `server/discover` probe for 2026-07-28): a hand-written server must keep up, or
  use the `mcp` package.
- An agent's `tools:` must name the MCP tools, and its `model:` applies silently unless `--model` is passed.
- With `--setting-sources ""`, managed `cc-plugin-*` plugins still load; untested whether CLAUDE.md is read from a
  repository cwd.
- Runs share the machine's OAuth session and one rate-limit pool.
- Not exercised: `--session-id`, `--max-budget-usd` reaching its limit, `--permission-prompts none`, runs longer than a
  minute, more than two runs at once.
