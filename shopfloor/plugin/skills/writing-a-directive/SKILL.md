---
name: writing-a-directive
description: Use when the person sets a standing direction in their own words, one meant to hold beyond this turn, such as "from now on ...", "for this week ...", "until I say otherwise ..." or "I'm going offline, keep ...". It writes the direction as a directive with work directive, in the person's verbatim words, and says so in one line, so every session sees it while it is live and nothing is kept in Claude Code's memory. Not for a one-off request for this turn (just do it), nor for a piece of work to be built (a backlog item, work idea), nor for reviewing the directives already live (reviewing-directives).
---

# Writing a Directive

## Overview

A directive is a short-term direction the person gives a session, meant to hold beyond the turn it was said in: how to work, what to do while they are away, what to leave alone for now. It is kept in the repository, never in Claude Code's memory: `shop work directive` keeps the person's words as a quote under `.shop/quotes/` and a `live` directive citing it under `.shop/directives/`, in one commit. Every session that starts afterwards is shown the live directives' words and follows them, and passes them on in every brief it gives an agent, until a directive review promotes or drops them.

Scripts (`<scripts>`): `<this skill's base directory>/../../scripts/`, run with `python3`.

## When the person's words make a directive

A directive is a direction that outlasts the turn. Words that mark one:

- "from now on ...", "always ...", "never ..." (said of how to work, not of one piece of work);
- "for this week ...", "for today ...", "while I'm away ...";
- "until I say otherwise ...";
- "I'm going offline, keep ...", "keep working unless ...", "you can merge when you need to".

Not a directive:

- **a one-off request for this turn** ("fix that typo", "run the tests"): do it; nothing is written;
- **a piece of work to be built or changed** ("the report should also print the date"): an item in the backlog, `shop work idea` (or the skill `shopfloor:shaping-items`), never a directive;
- **a lasting rule of the repository** the person states as settled: still a directive first, in their words; the directive review proposes promoting it to a design-decision or `CLAUDE.md`.

When it is unclear whether the person means the direction to last, ask once: "Shall I keep that as a directive, for the sessions to come?"

## Process

1. **Write it in their words.** `python3 <scripts>/shop work directive "<the person's words, verbatim>"`, run in the context's folder. Keep their words as they typed them: no summary, no rewording, no added detail. When their words are already kept as a quote, `python3 <scripts>/shop work directive --quote <quote>`.
2. **Say so in one line**, with the id it printed: `Kept as directive-<n>: "<their words>". Every session will follow it until it is reviewed.`
3. **Follow it now**, in this session, as every later session will.

## Seeing and tidying them

- "What are my directives?": `python3 <scripts>/shop work directives` prints the live ones, each with its id, date, age and words.
- "Review my directives": the skill `shopfloor:reviewing-directives`, which proposes for each to promote, keep or drop it, and acts only on the person's word.

## Red Flags

| Thought | Reality |
|---|---|
| "I'll remember that for later" | A standing direction is a directive, never Claude Code's memory |
| "I'll tidy their words into a clearer rule" | The directive keeps their words verbatim; a rule is written later, by the review |
| "This is work to do, I'll keep it as a directive" | Work is a backlog item (`work idea`); a directive says how to work |
| "It's a one-off, but I'll keep it anyway" | A request for this turn is done, not kept |
| "I'll write it and not mention it" | Say in one line that it is kept, with its id |
