---
name: handing-off
description: Use when the person says they will restart the session ("I'm restarting", "I'll restart Claude Code", "let me reload the plugin"), asks for a handoff ("hand off", "write a handoff", "summarize for the next session"), or when this session is near its context limit. It writes the session's summary with work handoff, which keeps it with what is in flight for the next session, and tells the person they can restart. Also use when a session starts from a handoff the SessionStart hook shows: take it up with work handoff --taken once you have acted on it. Never Claude Code's memory.
---

# Handing Off

## Overview

A session's conversation ends with it: what it was doing, what the person settled with it in words, its next step. A handoff keeps that for the next session, in the repository, never in Claude Code's memory. `shop work handoff "<summary>"` writes `.shop/handoffs/<n>.md`, named `handoff-<n>`, `open`, with the summary and what is in flight, which the command gathers itself (the batches neither merged nor abandoned, the items waiting on the person, each started epic with its numbers of items not delivered and withdrawn, the number of live directives, and the plugin this session runs beside the one Claude Code has installed), in one commit that marks each earlier open handoff `superseded`. The SessionStart hook shows the newest open handoff to every session that starts, until one takes it up with `shop work handoff --taken handoff-<n>`.

Scripts (`<scripts>`): `<this skill's base directory>/../../scripts/`, run with `python3`, in the context's folder.

## When to hand off

- The person says they will restart: "I'm restarting", "I'll restart Claude Code", "let me reload the plugin", "I'm closing this session".
- The person asks for one: "hand off", "write a handoff", "summarize for the next session".
- This session is near its context limit: hand off before the conversation is compacted or cut, and tell the person.

Not a handoff: a standing direction ("from now on ..."), which is a directive (`shopfloor:writing-a-directive`); a piece of work to be built, which is an idea in the backlog (`work idea`), in the same turn, never only in a summary.

## What the summary holds

Only what the shop cannot gather, since `work handoff` gathers what is in flight itself. In a few plain sentences:

1. **What was being done**: the work in hand, by its ids (a batch, an item, a request, a release), and how far it got.
2. **What was decided in conversation**: what the person and the session settled in words and no file holds yet. A decision that lasts is a design-decision or an item line, written before the handoff; the summary names it.
3. **The next step**: the one the next session takes first.
4. **Open questions to the person**: what the session asked and is still waiting on, word for word where it matters.

Leave out what the shop already keeps: the batches, items, epics and directives in flight, the file contents, the commits.

## Process

1. **Write first what lasts.** An intention not yet in the backlog goes in now (`work idea`, `work request`); a standing direction is a directive (`work directive`). Never keep either only in the summary.
2. **Hand off.** `python3 <scripts>/shop work handoff "<summary>"`. It prints `handoff-<n> kept in .shop/handoffs/<n>.md`.
3. **Tell the person in one line**, with its id: `Handed off as handoff-<n>: you can restart now; the next session starts from it.`

## Starting from a handoff

When a session starts, the SessionStart hook shows the newest open handoff under the line "A session handed off to the next: start from handoff-<n> below ...".

1. **Read it** and tell the person, in your first reply, that you are starting from `handoff-<n>` and what its next step is.
2. **Act on it**: take its next step, or put its open questions to the person.
3. **Take it up** once you have acted on it: `python3 <scripts>/shop work handoff --taken handoff-<n>`. It prints `handoff-<n> taken`, and the hook no longer shows it. A handoff not open (taken, or superseded by a newer one) is refused, naming it: start from the newest open one the hook shows.

## Red Flags

| Thought | Reality |
|---|---|
| "I'll remember where we were" | The next session remembers nothing: write the handoff with `work handoff` |
| "I'll save it to memory" | Never Claude Code's memory: the handoff is kept in the repository |
| "I'll list the open batches and items in the summary" | `work handoff` gathers what is in flight itself; the summary holds what it cannot |
| "The idea is in the summary, that's enough" | An intention goes into the backlog with `work idea` in the same turn |
| "I read the handoff, done" | Take it up with `work handoff --taken handoff-<n>` once you have acted on it, or every session is shown it again |
| "I'll take it up first thing" | Take it up once you have acted on it, not before |
