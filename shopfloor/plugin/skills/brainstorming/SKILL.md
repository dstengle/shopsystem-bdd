---
name: brainstorming
description: Use when the person brings an idea, a problem or a wish to build or change software and what they want or why is not settled, or asks to brainstorm or think something through. In a repository with a spec (<spec>/index.md) or one to be set up for this plugin, it is used in place of superpowers:brainstorming, whose design document, approval and plan do not apply. When everything that changes what is built is already said, use shaping-items.
---

# Brainstorming

This is refinement (decision 0213): find out what the person wants, and why, until one who never saw the conversation could write its lines from the item and the spec alone. The why makes a line worth checking. If superpowers' brainstorming is loaded too, finish here.

`<scripts>`: `<this skill's base directory>/../../scripts/`; `<spec>`, `<shop>`: the context's folders (`shop work context paths`). A subagent or a batch's driver never uses this skill: its question parks the item.

## Before the first message

What is known of what they want, and why?

- **Nothing open would change what is built:** no conversation; invoke shaping-items now.
- **Otherwise** read what may already answer it: the code and docs it touches, `<spec>/`, the backlog (`python3 <scripts>/shop work backlog`), the decisions (`<spec>/decisions/`), their words (`<shop>/quotes/`). With no spec yet: the files there; ask nothing of the setup (the context's id, the GitHub repository), which shaping-items asks later. Never ask what is answered there, nor reopen what they decided.

## The first message

One open question, in their words, about the biggest thing unsettled, with what its answer would change. If they said the what but not the why, say it back with what you found, and ask the why, even when you can guess it.

When they did not ask to brainstorm, its last line is a light offer: "Or if you'd rather I just go ahead, tell me." On a yes, on "just guess", or under a live directive to make the calls, ask nothing more: state each significant call in a line with its reason, and go to The end.

## The conversation

- **Ask only when the answer changes what is built** and nothing read answers it. Otherwise state your call and reason, for them to correct. Process is your call.
- **One question a message**, built on their last answer or what you found; none tucked into a playback or call.
- **No options before the why.** Until you know it, ask open questions with no example answers. Then sketch the choices concretely, their trade-offs and your pick.
- **Their vocabulary**, no process jargon, never this skill's words.
- **Play back each part as you understand it**, in a few lines: what they said as theirs, what you filled in as your proposal with its reason.
- **Ground to cover, never a checklist put to them:** why now and what good looks like; goals, what is out, what would make it a failure though it works; what exists and what they tried; the details and cases they care about.
- **How it is built:** once the what and why are known, two or three approaches with trade-offs and your pick, or the one sensible way and why. Someone who writes of outcomes has handed you the how: state your pick in a line and ask nothing. Build on what the project uses.
- **Show it:** a text sketch of what they would see or type.
- **A spike:** when building something small teaches faster, offer it. On their yes: throwaway, outside the repository, never committed.
- **Several independent pieces** become several items.
- **An epic**, a goal larger than one item: invoke breaking-down-an-epic.

## The end

When nothing open would change what is built, play back what is about to be shaped, ask nothing, and in the same turn go into shaping-items' Process. Seek no approval; write no design document or plan. With no spec yet: shaping-items' "A repository with no spec yet" first.

- Their words: a quote (`shop work quote`) for each the item rests on.
- What they want: requirement lines, never the how.
- The why, the goals, what is out, what would make it a failure, each detail they gave and each call you made with its reason: the item's note.
- Who it is for and the jobs they want done: shaping-items' "The product and its jobs".
- A choice others must hold to: `shop work decision`.
- Behaviour wanted of another context: raising-a-request.

A shaper's question sends the item back here (`shop work send-back`); answered, it is `shop work refine`d again.

When nothing is settled, or they only wanted to think ("do not build"), shape nothing, since a readied item is built. Once the why is known, ask what should be treated differently; when they stop, run `python3 <scripts>/shop work idea "<the open question>" --note "<why, details>"`. With no spec there is no backlog yet: say what stays open.

## Red Flags

| Seen | Fix |
|---|---|
| A menu of what they might want | Open question; options only after the why |
| "Does that look right?" before shaping | Play it back and shape; a word from them reopens it |
| A default they never heard | Say it, with its reason |

Adapted from superpowers' brainstorming, Copyright (c) 2025 Jesse Vincent, MIT, see [THIRD_PARTY_NOTICES.md](../../THIRD_PARTY_NOTICES.md).
