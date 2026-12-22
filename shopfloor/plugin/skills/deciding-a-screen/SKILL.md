---
name: deciding-a-screen
description: Use when a screen's look or flow is about to be settled, or the person asks how a screen should look or work: a new screen of a channel, a screen whose arrangement an item changes, or a look nobody has yet been asked to decide. It settles first what holds in any channel (the things, their names, the flow of the task), then puts the person two or three options for the channel's look or flow, each with its reason and shown as a run of the screen, and keeps the person's pick as a design-decision the screen's item cites. First case worked through: the terminal mail client of messaging. Not for judging a screen already built (reviewing-an-interface), nor for a program's text output.
---

# Deciding a Screen

## Overview

A look nobody was asked to decide disappoints, however sound its requirement lines and tests are. A screen's look and flow are the person's choice: the session's part is to put them **sound options with reasons**, show each as it runs, and keep the pick so that every later session builds to it. Nothing about a screen's look is settled by the session alone, and nothing the person picked is kept only in a session's memory.

This skill takes one screen of one channel at a time. Its first case is the terminal mail client of messaging; the web and other channels follow the same steps with their own way of showing a run (step 4).

Scripts (`<scripts>`): `<this skill's base directory>/../../scripts/`, run with `python3`, in the context's folder.

## Process

1. **Name the screen and its channel.** One screen of one channel: "the inbox of the terminal mail client", not "the mail client's look". Name the item that builds or changes it; when there is none yet, write it first with `python3 <scripts>/shop work idea "<the screen and what it is for>"`.

2. **Settle what holds in any channel, before any look.** Write down, in the context's own terms:
   - **the things** the screen shows (a message, a thread, a mailbox, an address) and what of each it shows;
   - **their names**, as the vocabulary has them (`shop spec` and the capability's lines): a screen calls a thing what the spec calls it;
   - **the flow of the task**: what the person comes to the screen to do, step by step, and where each step leads (open a message, reply, go back to the list).

   These hold whatever the channel looks like, so they are agreed first, in a few lines put to the person. What a screen holds and where it leads is a requirement line (shopfloor:shaping-items); a thing or a name the spec lacks goes to the backlog in the same turn with `shop work idea`.

3. **Make two or three options for the channel's look or flow.** Each differs in one way that matters to the person (a list beside the message or above it; one key per action or a command line; threads folded or flat), not in detail. Each carries **its reason**: what it is good for, for whom, and what it costs. Not one option alone, and not more than three: one is no choice, and more is no help.

4. **Show each option as a run of the screen**, never a description of it alone. Run each option on real data, the same data for all, and capture what is drawn:
   - **the terminal mail client** (messaging, a Textual app): run it headless with Textual's test harness and take a screenshot of each step of the flow, as in

     ```python
     async with app.run_test(size=(100, 30)) as pilot:
         await pilot.press("j", "enter")
         app.save_screenshot(filename="<option>-<step>.svg", path="<a scratch folder>")
     ```

     or, where the person reads in the terminal, a text capture of the same screen (`app.export_screenshot()` gives the SVG text; a plain-text capture of the screen's lines serves as well). Take the same steps of the flow in each option, at the same size, so they compare side by side;
   - **the web**: one runnable page that holds two ways of the flow, switched on the page itself, on the shop's real data, so the person tries both in their browser rather than looks at pictures. Keep it as a design record: `python3 <scripts>/shop work record "<the flow>: a runnable sketch in two ways" --design --summary "<the row>" --body <file>`, whose body gives the flow whatever the channel, each way with its reason, and what on the page is real and what stands in; put the page and its source in the record's folder beside `design.md`, commit them, and send the page to the person;
   - **another channel**: its own way of showing a run. Where no run can be made, say so to the person; never present a look not run as one that was.

   Read each capture yourself before showing it: what is cut off, empty or repeated is fixed in the option or said beside it.

5. **Put the options to the person.** For each: its name, its reason in a line or two, and its captures, the steps of the flow in order, or, for the web, the runnable page. Say which you would pick and why, and ask them to choose (or to change one). This is the person's decision (design-decision/a-session-merges-releases-and-decides-while-the-person-is-away): wait for it, and do not build the look meanwhile.

6. **Keep the pick as a design-decision.** Write it with `work decision`, never by hand:

   ```
   python3 <scripts>/shop work decision "<the screen>: <the option picked>" --tier judgement --summary "<one sentence: how the screen looks and flows>" --decision "<the option, as the person picked it, what holds in any channel and what the channel's look is>" --context "<the screen, its channel and the task it serves>" --alternatives "<each option not picked, with its reason>" --source <the quote of the person's pick>
   ```

   Keep the person's words of the pick as a quote first, where the context keeps quotes, and name it with `--source`. The decision reaches the agents that build and review the screen only through the item it is linked to (step 7).

7. **Link it to the screen's item, and cite it there.** Both, before the item is readied:

   ```
   python3 <scripts>/shop work link decision --item <item> --decision <its slug>
   python3 <scripts>/shop work annotate <item> "Look: <the screen> as design-decision/<its slug> decided: <the option in a line>"
   ```

   The batch brief and the review brief give the whole text of the decisions an item is linked to, and no list of the others: without the link, the screen can be built against the person's pick and the review miss it. The item's Look note is what the look before the merge (shopfloor:reviewing-an-interface, step 1) holds the built screen against.

## Red Flags

| Thought | Reality |
|---|---|
| "The look is obvious, I'll just build it" | A look nobody was asked to decide is the disappointment this skill exists for; put the options |
| "I'll describe the options in words" | Show each as a run of the screen: a screenshot, a text capture or, for the web, a runnable page |
| "Five options give the person more choice" | Two or three, each with its reason; more is no help |
| "Let's start with the colours and layout" | First the things, their names and the flow; they hold in any channel |
| "The person picked; I'll remember it" | The pick is a design-decision written with `work decision`, linked to the screen's item and cited by it |
| "I'll decide while they are away and tell them later" | A screen's look is the person's decision: wait for it |
