---
name: reviewing-directives
description: Use when the person asks to review, tidy or go through their directives, the short-term directions they gave earlier sessions. Also when the session's start tells them the live directives have passed the threshold for a review. It lists each live directive, groups the ones that say the same or that a later one supersedes, and proposes for each to promote it to a backlog item, a design-decision or CLAUDE.md, keep it live, or drop it with a reason, acting only on the person's word. Not for writing a new directive (writing-a-directive).
---

# Reviewing Directives

## Overview

A directive is a short-term direction the person gave a session, written with `shop work directive` and shown to every session while it is live. Directives pile up: one is done, one is superseded by a later one, one was meant for a past session only, and one turns out to be a lasting rule or a piece of work that belongs in the backlog. Reviewing takes each live directive to one end: promoted (to a backlog item, a design-decision or CLAUDE.md, with `work promote`), kept live, or dropped with its reason (`work drop`). Nothing is promoted or dropped before the person says so; nothing is kept in Claude Code's memory.

Scripts (`<scripts>`): `<this skill's base directory>/../../scripts/`, run with `python3`.

## Process

1. **List the live directives.** `python3 <scripts>/shop work directives` prints every live directive: its id, its date, its age and the person's words. (`--all` adds the promoted and dropped ones, with their status, when you need to see what an earlier review did.)
2. **Group them.** Put together the directives that say the same thing, and the ones a later directive supersedes (the later one's words take the earlier one's place). A group is proposed as one.
3. **Propose an end for each** directive or group, with a one-line reason drawn from its words, one of:
   - **promote it to a backlog item**, when it asks for work to be done: a new item written with the directive's words (`work idea`), or an item already in the backlog that covers it, the directive then promoted to it (`work promote --to`);
   - **promote it to a lasting rule**, when it says how the repository is always to be worked: a design-decision (written with `work decision`) or a rule of CLAUDE.md, the directive then promoted to it (`work promote --to`);
   - **keep it live**, when it still directs the sessions to come and is no lasting rule yet;
   - **drop it**, when it is done, superseded by a later directive, or a one-off of a past session (`work drop --why`).
4. **Show the whole proposal** to the person, every directive with its proposed end and reason, and act only on the person's word: each directive as they say, never before they say it; a directive they change is acted on as they changed it, and one they pass over is kept live.
5. **Act on what they said**, directive by directive:
   - promoted to a new item: `python3 <scripts>/shop work idea "<title>" --note "<the directive's words>"`, then `python3 <scripts>/shop work promote <directive> --to <b>`;
   - promoted to an item already in the backlog, a design-decision or CLAUDE.md: the decision or the CLAUDE.md rule written first, then `python3 <scripts>/shop work promote <directive> --to <b, the decision's id or CLAUDE.md>`;
   - dropped: `python3 <scripts>/shop work drop <directive> --why "<the reason>"`;
   - kept: nothing.
6. **Report** what was promoted and to what, what was kept, what was dropped and why, and how many directives are live now (`python3 <scripts>/shop work directives`).

## Red Flags

| Thought | Reality |
|---|---|
| "This one is obviously done, I'll drop it now" | Show the whole proposal first; act only on the person's word |
| "I'll remember this direction for later" | A direction is a directive or an item, never Claude Code's memory |
| "I'll promote it to an item I'll write later" | Write the item with `work idea` first, then promote to it |
| "These two say much the same, I'll drop one quietly" | Propose them as a group; each drop carries its reason |
| "The person is reviewing, I'll write a new directive too" | A new directive is the skill `shopfloor:writing-a-directive` (`work directive`), not this review |
