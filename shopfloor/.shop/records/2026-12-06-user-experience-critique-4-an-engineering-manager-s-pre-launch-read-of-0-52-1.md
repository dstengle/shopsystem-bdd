---
id: record/missingmass.io/shopsystem/shopsystem-bdd/2026-12-06-user-experience-critique-4-an-engineering-manager-s-pre-launch-read-of-0-52-1
kind: analysis
about: bounded-context/missingmass.io/shopsystem/shopsystem-bdd
date: 2026-12-06
---

# User-experience critique 4: an engineering manager's pre-launch read of 0.52.1

# User-experience critique 4: an engineering manager's pre-launch read of 0.52.1

Run by the session at the person's direction (directive-23) on release 0.52.1. One read-only agent in the persona, checking the published plugin end to end for consistency before an announcement.

# Ana's pre-launch read: shopfloor 0.52.1

## 1. Ready to announce?

**Almost. Give it one small fix pass first.** The front door is good now: the README, Getting started, the docs index and the session-start text all say the same thing. That's Linux x86_64 or a devcontainer, the same two install lines, then `/tutorial` or "Set up this repository for the plugin." But the tutorial still tells the first-run story the old way, and the changelog claims something the skills don't do. A careful reader would catch both on day one.

## 2. What I found, worst first

1. **More than one command to type** (`docs/tutorial.md:36-37` vs `README.md:205` and `docs/getting-started.md:47-48`). The README and Getting started say `gh auth login` is "the one command you type yourself." The tutorial also asks you to run `git config --global user.name/email` by hand. *Fix:* the session asks for the git identity and sets it, as shaping-items already says (b1142). Otherwise, name both commands on all three pages.
2. **A changelog claim that isn't true** (`CHANGELOG.md:53-54`). It says each skill description "opens with the docs index's one-line summary." Every SKILL.md description opens "Use when…", and none matches its row in `docs/index.md:120-127`. *Fix:* reword the entry, or make the descriptions match it.
3. **The tutorial skips "setup proposes, you confirm"** (`docs/tutorial.md:50-52`, step 0 of `docs/tutorial-steps.json`). The person reads out the whole `bounded-context/example.org/notes/notes-cli` id. Getting started (`:74-79`) has the session propose it from the folder name. *Fix:* shorten the tutorial's opening line and show the proposal and the "Yes."
4. **Four lines here, five in the example** (`docs/getting-started.md:142,191`). It says "four lines" and links to `docs/examples/notes-cli/` as "the result." That folder has r1 to r5, and the tutorial adds r5. *Fix:* add r5 to step 5, or say Getting started covers the first four.
5. **Tool setup still reads as manual** (`docs/troubleshooting.md:388`). "Say 'Set up the grammar tools.'" goes against 0.52.0's "the session installs and mends them itself." *Fix:* say it heals at the next session start, with asking as the fallback.
6. **The old name is still visible** (`docs/troubleshooting.md:388,419-420` and `:238,417`). It shows up in the paths `~/.local/share/shopsystem-bdd/` and `~/.cache/shopsystem-bdd/`, and in `$SHOPSYSTEM_WORK_GH`. They're accurate, because the code still uses them (`scripts/tools_grammar.py:53`, `scripts/readiness_before.py:23`). *Fix:* add a one-line FAQ note ("named for the plugin's earlier name"), or rename them in a later release with a migration.
7. **"This repository" points at a different repo** (`docs/index.md:24-25`). The page says "this repository's own `spec/capabilities/items.md`", but the link goes to `dstengle/shopsystem-bdd`. Read from `dstengle/shopfloor`, that's another repo. It's public, so the links work. *Fix:* "the plugin's own spec, kept in dstengle/shopsystem-bdd."
8. **Old name in a skill body** (`skills/analyzing-a-batch/SKILL.md:10,60`). It still says "the shopsystem-bdd session." *Fix:* "the plugin's maintainers."
   - Smaller nit: `docs/upgrading.md:53` says `/reload-plugins`, while Getting started says "restart the session." Pick one.

Everything else held up. The relative links I spot-checked all exist, along with the anchors `#product-job-and-trace`, `#your-product-and-its-jobs` and `#how-the-commands-are-run`. `plugin.json` is at 0.52.1, and the v0.52.1 release is live on `dstengle/shopfloor`. The install string `shopfloor@shopfloor` matches on every page, and no first-run page asks the reader to run a `shop` command.

## 3. Team-channel post

> **shopfloor 0.52.1 is out.** It's a Claude Code plugin that turns what you ask for into plain-English requirement lines with exactly one meaning each. Lines that contradict each other are caught before anyone builds them. Each line becomes a Gherkin test the code has to pass.
> Try it in an empty folder on Linux, or in a devcontainer on Mac or Windows: `/plugin marketplace add dstengle/shopfloor`, `/plugin install shopfloor@shopfloor`, restart, then type `/tutorial`.
> You talk and Claude does the typing. It goes from an idea to one reviewed PR, with every line of code traceable to the words that asked for it. Repo: github.com/dstengle/shopfloor
