---
id: review/missingmass.io/shopsystem/shopsystem-bdd/batch-252/review-1
kind: review
batch: batch-252
pull_request: https://github.com/dstengle/shopsystem-bdd/pull/274
head: 08070ecedfe813af42af906d03cfc6148db8feaa
range: 305e8b2129beabb84a5e1dea5c59c650176b60ab..08070ecedfe813af42af906d03cfc6148db8feaa
result: fix-now
---

# batch-252 review 1

## Verdict

The batch builds the requirement lines of all four items. One finding needs a fix: `migrate upgrade` now prints a line before its first step that no requirement line asks for. The other findings are observations.

## Findings

### f1 Important fix now: `migrate upgrade` prints a notice that no line asks for
- item: b110
- where: plugin/scripts/upgrades/migrate_upgrade.py:238
b110's one line, upgrades#r66, is about what a starting session is told: the release, every upgrade step, `only on the person's yes`, `commits` and `pushes`. `migrate_upgrade_notice.offer` builds that. The batch also makes `shop migrate upgrade` print a new line on stdout before its first step, from `migrate_upgrade_notice.notice` at plugin/scripts/upgrades/migrate_upgrade.py:238. The line names the branch and the remote, or says the upgrade pushes nothing (detached HEAD, or no such remote). That is a new output. No line of the batch asks for it, and upgrades.md has no Implementation section that gives it. Nothing checks it: the r66 scenario only reads the session's text, so the three wordings of the notice can change or break without any test failing. The item's title wants this output, but its lines do not say it. Fix: add a requirement line for the notice to b110 (what `migrate upgrade` names before its first step, and the no-remote and detached cases) and its scenario, or take the notice out.

### f2 Minor observation: the offer says the upgrade pushes even when it will not
- item: b110
- where: plugin/scripts/upgrades/migrate_upgrade_notice.py:11
`offer` always says the upgrade "pushes that commit". `shop_files.pushed` (plugin/scripts/plumbing/shop_files.py:174-185) pushes nothing on a detached HEAD, or when the branch's remote is not one the repository has. `notice` handles those cases; the session's offer does not. Reproduction: in a repository with no `origin`, put `.shop/plugin-version` behind the plugin and start a session. It is told the upgrade pushes, and `migrate upgrade` then pushes nothing. r66 only asks for the word `pushes`, so this is hardening.

### f3 Minor observation: in items#r108, "the term" binds to the module's term, not the item's
- item: b168
- where: spec/capabilities/items.md:345
The corpus reading of r108 (grammar/corpus/spec/items.md, `name(e3, subject: x7, object: x5)`) names x5, the "different term" the module holds. The scenario follows it with `names the term t2`. What the bar should name is the item's term t1. The line reads correctly only because two problems are "alike" only when their (code, term, message) tuples are equal, so both terms have the same spelling. The fixture shows this: `SAYS` gives both t1 and t2 as `shelf`. So the test cannot tell which term was named. Consider rewording the line in a later item so that it names the item's term.

### f4 Minor observation: `untermed` treats any stop at a determiner + non-vocabulary word + verb as an unknown subject
- item: b1143
- where: plugin/scripts/spec_refusal4.py:108
Risk checked: a known noun in the plural, or a verb's third-person form, wrongly called "no term's". It does not happen: `vocab.words` holds each noun in both numbers, the verbs' third-person forms and the lexicon's words (plugin/scripts/spec_rgl_vocab.py:168-169). What is left: a word grammar 4 knows from somewhere other than the lexicon's lettered terms, nouns and verbs would now get the vocabulary-entry refusal in place of the frame refusal. A capitalised determiner at the start of a line ("The visitor shall …") is not caught, because `DETS` is lowercase. No client line is known to hit either case.

[no `## Earlier findings`: this is the first review]
