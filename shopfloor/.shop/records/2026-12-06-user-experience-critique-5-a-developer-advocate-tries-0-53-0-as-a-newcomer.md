---
id: record/missingmass.io/shopsystem/shopsystem-bdd/2026-12-06-user-experience-critique-5-a-developer-advocate-tries-0-53-0-as-a-newcomer
kind: analysis
about: bounded-context/missingmass.io/shopsystem/shopsystem-bdd
date: 2026-12-06
---

# User experience critique 5: a developer advocate tries 0.53.0 as a newcomer

# User-experience critique 5: a developer advocate tries 0.53.0 as a newcomer

Run by a session at the person's direction (directive-23), on release 0.53.0 as installed
(`~/.claude/plugins/cache/shopfloor/shopfloor/0.53.0/`), with main after batch-249 for what has been delivered since. One
agent in the persona, working in a scratch folder outside the repository and changing no file of it.

## Who I am

I'm Jo, a developer advocate. I've onboarded a few hundred engineers onto CLIs, SDKs and editor plugins. I read a tool
the way a tired engineer does on a Friday afternoon. Where do I stall? Where do I have to guess? Which word makes me
open a new tab? Critiques 1 to 4 covered the front door, the platform story, the session-start flood and launch
consistency, so I won't go over those again. This one is about what changed in 0.53.0, plus the two directive pieces
delivered just after it.

## What I tried

- I read the README, the docs index, the tutorial, upgrading's "From 0.52 to 0.53" and the CHANGELOG's 0.53.0 section.
  I looked for the glossary: it isn't there yet (b1111 is in batch-250).
- In an empty folder I walked the tutorial's commands by hand with the installed `scripts/shop`, from
  `migrate init` through step 6 (`work ready b1`). The next step is `work batch start`, and it stops there because the
  folder has no GitHub remote, which the tutorial says it will.
- I tried the 0.53.0 exit codes on purpose: a typo'd subcommand, a missing item, the bare `shop` with no arguments, and
  `shop spec check && echo ok` on a spec with a violation.
- I fed the new MessageDisplay hook (`conversation_hook display`) a short message, once in the scratch folder and once
  against this repository's real backlog, without writing to it.
- I wrote 12 directives in the scratch folder, using a stand-in transcript. Then I ran the SessionStart directives hook
  from 0.53.0 and from main, and read the new `reviewing-directives` skill.

## What worked

- **The commands were fast and every one reported its result the same way.** Every command ended with
  `outcome: done`, `passed` or `refused`, in a second or less. `work ready b1` answered in 0.6 s. Once you notice that
  last line, it's a really nice, regular pattern.
- **Refusals say what to do next.** `work batch start` with no remote says "add one (`git remote add origin <url>`)
  before opening a batch". `work ready b99` names the folder it looked in.
- **The 0.53.0 upgrade step is thoughtful.** Instead of quietly changing behaviour, it finds each line in your CI, a
  Makefile or `delivery.toml` that reads `shop`'s exit and gives you the replacement line. That's how you ship a
  breaking change kindly.
- **The titles hook is careful about what it leaves alone.** Paths (`.shop/backlog/b1.md`), branch names and ids it
  doesn't know stay as written, and the transcript keeps the original text.
- **The directive review on main is well judged.** With more than ten live, the session is told the count and offers
  `shopfloor:reviewing-directives`. The skill shows the whole proposal and acts "only on the person's word". The Red
  Flags table ("I'll remember this for later" → "never Claude Code's memory") is the right tone for an agent.

## Problems, ranked

### 1. High: `shop spec check && echo ok` prints "ok" on a failed check, and the fix is a grep

**Where:** every `shop` command since 0.53.0 (decision 0156). The way to gate on a result is only in
`docs/reference/commands.md:74-92` and upgrading's 0.53 section. The README and Getting started don't mention it.

**What I saw:**

```text
$ shop spec check && echo "ok (shell thinks)"
v_t19  a vocabulary entry names an element the domain model does not declare  (1)
...
1 violations, 9 warnings, 0 unresolved references, 0 file problems
outcome: failed
ok (shell thinks)
```

A typo (`shop spec chekc`) and `shop` with no arguments also exit 0, after argparse's `error:`. Every engineer I've
onboarded has a reflex: exit 0 means it worked. `set -e`, `make`, `&&`, a pre-commit hook and a CI step all lean on it.
I can see why: the session reads the outcome, and a refusal isn't a crash. But the one documented gate,
`shop spec check 2>&1 | grep -qx 'outcome: passed'`, merges stderr into stdout and greps it. A newcomer won't come up
with that on their own, and it's easy to get slightly wrong (`grep -q` without `-x`, or no `2>&1`).

**Fix:** give scripts one plain way to make the exit say whether the command passed. For example, a global flag
`shop --check spec check`, or `SHOP_STRICT=1`: exit 1 on `refused` or `failed`, 2 on `broken`, 0 otherwise. Make it the
CI line that the upgrade step suggests and that the README shows. Keep today's exit-0 for the session and the hooks.

### 2. High: directives show up in the session with no introduction

**Where:** the SessionStart hook on main (`scripts/directive.py:253-259`) tells the session to report the live count
"in your first reply". Past ten live, or past an age, it offers `shopfloor:reviewing-directives`. Yet
`docs/getting-started.md`, `docs/working-with-claude.md`, `docs/concepts.md` and `docs/troubleshooting.md` never use
the word. The README's only mention is a feature bullet that names a command (`shop work directive`). And no skill
tells the session when to write one: grepping `skills/` finds `work directive` only in the review skill's "not for
writing a new directive".

**Why it matters:** a newcomer who says "from now on, keep replies short" may or may not get a directive, depending on
the session's mood. Then one morning they read "12 directives are live", and they never knew they had any. It's the
same "why is my tool telling me about a thing I never made?" moment I see with stale feature flags.

**Fix:** add a short section to Working with the session: what a directive is, which words make one ("from now on…",
"for this week…"), how to see them ("What are my directives?") and how to tidy them ("Review my directives"). Give the
session a rule it follows to write a directive when the person sets a standing direction, and to say so in one line.
When b1111's glossary lands, add **directive** to it.

### 3. High: changes users would notice are delivered after 0.53.0, but the CHANGELOG's "Unreleased" is empty

**Where:** `plugin/CHANGELOG.md` has a `## Unreleased` heading with nothing under it. Batch-247 (b1107 the directive
count and review offer, b1108 the reviewing-directives skill) merged at 05:30, half an hour after the 0.53.0 tag at
05:00. So did batch-248 and batch-249 (b1160, shaping as a workflow). None of them is in the installed 0.53.0.

**Why it matters:** even this critique's own brief assumed the directive review was part of 0.53.0. A user of 0.53.0
who reads the docs index on GitHub sees `shopfloor:reviewing-directives` in the skills table (`docs/index.md:127` on
main) but doesn't have it installed. Nothing tells them it's coming.

**Fix:** a batch that delivers something a user would notice writes its line under `## Unreleased` in the same pull
request. The release then renames that heading. The docs index could also mark a skill that isn't released yet
("next release").

### 4. Medium: titles beside ids repeat on every mention, and a batch id expands to every item's full title

**Where:** `scripts/conversation_display.py` (b870).

**What I saw:** `b1 is ready. I will build b1 next; b1 has five lines.` came back with
`"A command-line notes tool"` three times. Against this repository's backlog, the 40-character line
`batch-250 is running; t3 is b293.` came back as **899 characters**: all five items' full titles, plus b293's title a
second time. Titles here often run past 150 characters.

**Why it matters:** the feature is meant to save the reader a lookup. When it triples the length of a status update,
people learn to skim past it, and then they miss the update.

**Fix:** put the title on the first mention of an id in each message only. Cut a title at about 60 characters with an
ellipsis. Show a batch as `batch-250 (5 items: b248, b283, …)`, not as every title.

### 5. Medium: a fresh product's first `spec check` shows nine warnings in words a newcomer can't parse, and a violation partway through the tutorial

**Where:** tutorial step 3 (`shop spec check` right after `work context keep`), and steps 5 to 8.

**What I saw:** right after declaring the product, I got 9 warnings with no way to tell they're expected:
`w_unplayed_actor a product actor of a job held here that no actor of this bounded context plays`,
`w_unreached_sub a subdomain of a job held here whose trace reaches no bounded context that addresses it`,
`w_unserved_job a job nothing serves`. Steps 6 and 9 clear them. After step 5 writes `spec/vocabulary/shared.md`,
`spec check` reports a violation (v_t19, "names actor the person, which the model does not declare") until the item
is merged in step 8. That's because the model line is still in the item while the shared word is already in `spec/`.
A newcomer who asks the session "is my spec OK?" partway through hears "no, 1 violation".

**Fix:** when a warning is what you'd expect at this stage of a new context, say so and say what clears it, e.g.
"expected until a line serves the job (a later item)". Also let the shared-words file travel with the item, which
b398 proposes, so `spec/` is never inconsistent between steps.

### 6. Low: the tutorial's one hand-written file, and a confusing refusal if it's missed

**Where:** `docs/tutorial.md:271-291`: "No command writes that layer yet, so the session writes its file." When my
first pass skipped it, `work ready` refused every line with
`the verb add takes as its subject agent or a kind of it … nearest words: version, versions, reason, reasons`. Those
words have nothing to do with the real cause, a missing word for "the person". **Already covered:** b398 (a command for
`shared.md`) and b1143 (the refusal names the missing actor entry). I'm listing it to raise their priority, since it's
on the newcomer's path.

### 7. Low: the glossary isn't there yet

**Already covered:** b1111 is in batch-250. "Bounded context", "subdomain", "lifecycle" and "narrator" all appear
before step 5, so it can't come soon enough. Add "directive" and "outcome" to its word list (see 2 and 1).

### 8. Nits

- `conversation_hook` exits 2 on bad usage (`scripts/conversation_hook`, `main`). It isn't `shop`, but it reads as an
  exception to "exits 0 but on a crash".
- On main, the directive count is told to the person with even one live directive ("1 directive is live: tell the
  person this number in your first reply"). That's fine, but consider saying it only when it changed since the last
  session, so it doesn't become noise.
- In a session with no UserPromptSubmit record, `work directive` refuses with "no session is known: the
  UserPromptSubmit hook keeps it (work quote --hook), or give --session <id>". The session will cope, but a person
  reading over its shoulder sees plumbing.

## One change before the next announcement

Give scripts and CI one plainly documented way to have `shop`'s exit say whether the check passed (problem 1). The
0.53.0 change is right for the session, but for the engineer who wires it into CI it quietly breaks the most basic
assumption a shell makes. A green build that should be red is the kind of thing a team mentions in a retro and never
quite forgives.
