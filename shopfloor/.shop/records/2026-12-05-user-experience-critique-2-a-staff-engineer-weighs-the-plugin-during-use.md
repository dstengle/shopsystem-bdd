---
id: record/missingmass.io/shopsystem/shopsystem-bdd/2026-12-05-user-experience-critique-2-a-staff-engineer-weighs-the-plugin-during-use
kind: analysis
about: bounded-context/missingmass.io/shopsystem/shopsystem-bdd
date: 2026-12-05
---

# User-experience critique 2: a staff engineer weighs the plugin during use

# User-experience critique 2: a staff engineer weighs the plugin during use

Run by the session at the person's direction (directive-23), on main after batch-231 (b1085, b258, b394, b507, b521, b1109 delivered), while batch-232 (b1114, b1091, b1086, b1089) was building. One read-only agent in the persona, looking at what a user meets during use: hook output, refusals, recovery, time and cost.

Hi, Marcus here. I spent an afternoon with shopfloor, looking at what a user actually sees while using it rather than at the docs.

## 1. Would I recommend it today?

Not to the whole team yet. I'd give it to the two or three people on Linux boxes who want spec-first work. The workflow underneath is unusually disciplined: one question at a time, fresh agents per batch, measured costs. But what reaches the session at start-up has two problems that get worse with use, and anyone on a Mac hits a dead end on day one.

## 2. What respects the user

- **Refusals say what to do.** For example, batch start: `no shared store: this repository has no remote origin … add one (git remote add origin <url>) before opening a batch`. The pip refusal for an "externally managed" Python names the exact virtualenv command (`tools_grammar.py:162`). Both refuse before anything is written.
- **It doesn't make me wait.** Building a batch says "nothing waits on the person until the pull request is published". Brainstorming asks "one open question, in their words".
- **The probe stays quiet when things are fine.** `shop tools probe --hook` printed nothing here, and a broken hook exits 0 without a word, so it never blocks a session start.
- **It measures itself.** Every batch gets a cost and wall-time record. Very few tools are this honest about cost.

## 3. Friction during use, ranked

1. **The names table floods every session start.** `conversation_hook names` printed **1,355 lines / 185 KB** here, withdrawn and delivered items included. Either the context fills up or Claude Code truncates it. *Fix:* list only open items (idea, shaped, ready, in-batch), capped at about 50, with "`shop work names` for the rest".
2. **Mac users are stuck, and the hook keeps asking.** `tools_grammar.py:110` refuses anything that isn't Linux x86_64. But `tools_session.py:51` still tells the session to run the install "without asking the person" at every start. On a Mac that's a refusal every session. *Fix:* have the hook check the platform and say once, plainly, "parsing needs Linux x86_64 or a hand-built GF". Ship a devcontainer.
3. **Downloads happen without asking.** "Without asking the person" means GF plus wheels get pulled into the project's interpreter. On Ubuntu's system Python that lands straight in the externally-managed refusal. *Fix:* make the venv first, then install. Tell the person in one line before the download starts.
4. **Old directives never age out.** `work directives` shows 19 live ones, the oldest 19 days, including "Unset GH_TOKEN…". All of them go into every brief an agent gets. *Fix:* past 7 days, the hook asks once to promote or drop each.
5. **Some refusals are too terse to relay well.** `work batch start: no item is ready` (`batch_start.py:126`) gives no next step. Compare the remote refusal. *Fix:* add "shape one: tell the session what you want built".
6. **Readiness reasons speak in rule ids**, like `<group>: v_m4 <label>: with …` (`readiness_bar.py:120`). The session has to translate. *Fix:* put the rule's plain sentence first and the id after it.
7. **Troubleshooting doesn't cover the new batch-start refusals** (no remote, no gh login). *Fix:* one entry each. The conversational rewrite (b1100) is the right moment.
8. **The person never approves the lines before the build.** `shaping-items` lists asking for approval before `work ready` as a mistake to avoid. That's fast, but when someone sees the lines for the first time in a PR, they feel run over. *Fix:* make that a choice on the first item.

## 4. Time and cost

These come from batches 226–231 on this mature repo:

| | Typical | Outlier (batch 229) |
|---|---|---|
| Wall time | 7–22 min | 1 h 56 min |
| Cost | $1.64–$5.38 | $17.70, for one item |
| Opening (pick to applied) | about 1.5–2 min | |
| Tests | 2–5.5 min | |

For a newcomer's first batch, I'd budget **20–30 minutes and $3–6**. I'd also tell them a 2-hour, $18 batch can happen.

The biggest lever is the driver. "Planning" (the driver being woken up again and again) costs about as much as implementing, often more: $1.26 vs $0.91 in batch 231, $2.64 vs $1.36 in 228. In 229 it was 12 driver sessions for $9.28. Fewer wake-ups would cut cost far more than anything in the tooling: wait on all tasks at once, or let `advance` carry more steps. Faster tests would be the next lever.

## 5. One change before launch

**Make the SessionStart output small, accurate and specific to the platform.** That means only open items in the names table, a one-time message on unsupported platforms instead of a repeated install order, and old directives aged out. Start-up is the first thing every session sees, and right now it's what makes the session feel slow and confused by the second week.

The README and getting-started rewrites (b1086, b1089, b1100) are aimed at the right thing. I'll re-read them when they land.
