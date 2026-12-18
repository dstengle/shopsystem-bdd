---
id: review/missingmass.io/shopsystem/shopsystem-bdd/batch-486/review-1
kind: review
batch: batch-486
pull_request: https://github.com/dstengle/shopsystem-bdd/pull/531
head: 181f3a800b4f1c6d6b66be29d0eed1bcf8acfff4
range: db60f1e5cc248cbcff2b00c1a72225e87e10ecbf..181f3a800b4f1c6d6b66be29d0eed1bcf8acfff4
result: clean
---

# batch-486 review 1

## Verdict

The batch builds pages#r90 for i1731. An item's page now shows each line under its `## Notes` as its own block, in the order written, and `--json` gives each one under `notes`. The rest of the page renders as before. Before calling it, the batch adds the model lines, the vocabulary lines, the code-map rows and the changelog entry. The scenario was generated, and its test checks both the JSON entries and the HTML blocks, comparing them in order with ordinary code.

The change is well under the size limit, and every run in `## Runs` passed at `Head:` and at the base. `spec_page_html.py` stays at exactly 300 lines because `below` was folded into a walrus expression, which does not change behaviour. The new module falls under `scripts/spec_*.py` in `.shop/modules.toml`. The import between `spec_page_notes` and `spec_page_html` is circular, but `spec_page_notes` only reads `spec_page_html`'s attributes when it is called, so it loads safely either way round. I found nothing to fix now, only one hardening observation.

## Findings

### f1 Minor observation: a note line right after a list, quote or table line in Notes is merged into that entry
- item: i1731
- where: shopfloor/plugin/scripts/spec_page_notes.py:34
In `entries`, a block that starts with a list, quote or table keeps taking the lines after it while they are not blank. It also takes a line where `starts(...)` is `None`, which is any plain line. So in this Notes section, with no blank line between the two lines:

```
> The person said: it squeaks.
Rating: medium value; small.
```

the `Rating:` line is absorbed into the quote's entry. The JSON `notes` then has one entry for two lines. The HTML shows a `<blockquote>` and a `<p>` inside a single `<div class="note">`. r90 asks for one note entry per shaping note.

This is hardening. `work shape`, `work annotate` and `work refine` write each note as one plain line, so today's commands never produce this input. A fix would be to continue a list, quote or table block only over lines of its own kind, or over indented lines, and not over plain lines.
