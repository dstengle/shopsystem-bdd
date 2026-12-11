---
id: review/missingmass.io/shopsystem/shopsystem-bdd/batch-351/review-1
kind: review
batch: batch-351
pull_request: https://github.com/dstengle/shopsystem-bdd/pull/372
head: e551561e9225a22cb62acfc0c4db76b58d763b82
range: d36de41a938962af9bc168c49a4d6d34be6075ff..e551561e9225a22cb62acfc0c4db76b58d763b82
result: clean
---

# batch-351 review 1

## Verdict

The batch builds both items. b183 removes `State.bound`, which nothing called. The only other use of `ORIGINS` is in spec_lf_clause.py and it stays. The code-map row now points to spec_lf_read's R2, and `definite` is the `Ref` field it names. b246 refuses an "and" list of codes that names one code twice and names the code in the refusal. The scenario, the model, the vocabulary, the corpus, cli.toml and the constructs entry all agree with parsing#r54. Every run passed at Head and at the base. The change is 13 files, +58 -12, under the size limit. One minor observation: the refusal covers more than the line asks for.

## Findings

### f1 Minor observation: the twice-named refusal covers a code list of any kind, anywhere in the line, not only the options of a trigger
- item: b246
- where: plugin/scripts/spec_lf_option.py:41
parsing#r54 scopes the refusal to "the trigger of the requirement repeats an option". `spec_lf_np.np` sends every `<K>_NamedAnd` to `spec_lf_option.np`, for every code kind (spec_lf_np.py:107-108). So the new check refuses any "the `a` and `a` <nouns>" list in a While, a trigger or a response, whatever its kind. The message is written for any kind too: `"the %s %s is named twice in one list" % (kind, ...)`.

What I verified: `nps.code` returns `st.constant(kind, text, ...)`, so a repeated code gives the same referent and the `m.ref in [...]` test finds it. Reproduction: parse a line whose response says "`work` shall print the `a` and `a` statuses" (any code kind). It is now refused, and before this change it parsed.

A list that names one code twice is nonsense whatever its kind, and the item's note likens it to a value listed twice, which is already refused. So this records the gap rather than holding the merge. If the scope should match the line, add `kind == OPTION` to the check, or write a line for the general case.
