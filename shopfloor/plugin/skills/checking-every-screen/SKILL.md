---
name: checking-every-screen
description: Use when the person says something feels wrong about a screen of a channel (a highlight that does not match what is shown, a key that does nothing, a label cut off), whether at the look before a merge or while using it. It writes the remark once as a rule of the channel, keeps it in the channel's registry of rules with the person's words as a quote, and adds a check that walks every screen of the channel and asserts the rule on each, so the remark does not come back on another screen. First case worked through: the terminal mail client of messaging. Not for deciding a look not yet settled (deciding-a-screen), nor for the persona rounds (reviewing-an-interface).
---

# Checking Every Screen

## Overview

A remark about one screen, fixed on that screen alone, comes back on the next: the mail client's highlight not matching the conversation shown (messaging i7) was fixed by tests of that screen only. What the person says feels wrong is said **once**: it becomes a **rule of the channel**, and a check that walks **every screen** of the channel and asserts the rule on each. The check runs with the context's tests, so no screen, built now or later, breaks the rule unseen.

The rule and its check are kept in the product's context, the one the channel belongs to, never in shopfloor's: this skill is the practice, the product's context holds the rules.

Scripts (`<scripts>`): `<this skill's base directory>/../../scripts/`, run with `python3`, in the context's folder.

## Process

1. **Keep the person's words.** Where the context keeps quotes, keep the remark as a quote first, word for word. The rule cites it; nothing of it is kept only in a session's memory.

2. **Write the remark as a rule of the channel.** One sentence, in the context's own terms (the vocabulary's names for the things shown), saying what holds on every screen, not on the screen remarked on: "the highlighted conversation is the one shown", not "the inbox highlights the wrong row". A remark that holds on one screen only is no rule of the channel: it goes to that screen's item, with `shop work idea` where there is none.

3. **Add it to the channel's registry.** The registry is kept with the channel in the product's context, under `tests/channel/` of that context (a folder per channel where it has several): one entry a rule, each with its sentence, the quote it cites and the check that holds it. Read the registry first: a rule already there that says the same is cited, not written again.

4. **Write the check that walks every screen.** The check reaches each screen of the channel the way a person does, and asserts the rule on each one; a list of screens written by hand misses the next screen built, so walk them from the channel itself where it can name them.
   - **The terminal channel** (a Textual app, as the mail client): a headless walk with Textual's pilot. Run the app with `run_test`, press through to each screen, and on each assert the rule:

     ```python
     async with app.run_test(size=(100, 30)) as pilot:
         for keys in screens_of(app):
             await pilot.press(*keys)
             assert highlighted(app) == shown(app)
     ```

   - **The web channel**: a browser check of each page, with the browser of `shopfloor:reviewing-an-interface` (`look.py`) or the context's own browser tests, going to each page and asserting the rule on what is drawn.

   Put the check under `tests/channel/` beside its registry, so it runs with the context's tests.

5. **See it fail first.** Run the check on the screens as they are, before the fix: it fails on the screen remarked on, and on any other screen that breaks the rule. A check that passes before the fix holds nothing; tighten it.

6. **Fix the screens, then keep the check.** Fix each screen it names until the check passes. It stays with the context's tests: every later change to any screen of the channel runs it.

7. **Where the rule is a requirement, shape it too.** When the rule is something the product must do, not only how it looks, it is also shaped in that context as a universal condition or a requirement line (`shopfloor:shaping-items`); the registry's entry names it. The check does not wait for it: the remark is held from the day it is said.

## Red Flags

| Thought | Reality |
|---|---|
| "I'll fix the screen they named" | Then the remark comes back on the next screen; write the rule and check every screen |
| "A test of that screen is enough" | A test of one screen holds one screen; the check walks every screen of the channel |
| "I'll list the screens in the check" | A list by hand misses the next screen built; walk them from the channel |
| "The check passes, good" | Before the fix it must fail; one that passes holds nothing |
| "I'll put the rule in shopfloor's spec" | Shopfloor has no channel; the rule and its check live in the product's context |
| "I'll remember what they said" | Their words are a quote, the rule an entry of the registry under `tests/channel/` |
