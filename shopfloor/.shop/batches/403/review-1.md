---
id: review/missingmass.io/shopsystem/shopsystem-bdd/batch-403/review-1
kind: review
batch: batch-403
pull_request: https://github.com/dstengle/shopsystem-bdd/pull/424
head: 96c3e1a6b9da2482849517c2415d4dcb5593d6a9
range: 69ef8541b6cad5a774d197e078550df701b4c350..96c3e1a6b9da2482849517c2415d4dcb5593d6a9
result: clean
---

# batch-403 review 1

## Verdict

The batch builds i1588's five points: both docker commands and which is for which, the fillable fields with their selectors, the status of the page shown, the `#place` goto, and what was cut. Nothing needs fixing before the merge. No test was removed or weakened, the code map is updated, the size is within the limit, and no judgement decision is broken. There are four observations.

## Findings

### f1 Minor observation: a look after a key can report the page before it when the answer is slow
- item: i1588
- where: plugin/skills/reviewing-an-interface/look.py:45
The risk checked was whether the status after a key is always that of the page the key leads to. `press` calls `page.keyboard.press`, which as I know playwright does not wait for a navigation, and then waits a fixed 150 ms. `take` then calls `wait_for_load_state()`, which returns at once while the old page is still the loaded one. So a form sent with Enter to a server that takes longer than 150 ms to answer prints the old page's address, status and text, and nothing says a navigation was pending. If the new page arrives between the screenshot and the report, the picture and the text are of two different pages.

The status is still the true one of the page it reports, so the item's point holds. The stand-in browser changes page the instant a key is pressed, so no test shows this. I read this in the code and did not run it. A possible fix is to wait for a navigation the key starts, with a timeout, or to say in SKILL.md that a slow page needs another wait.

### f2 Minor observation: a select, a checkbox and a radio are left out of FIELDS without a word
- item: i1588
- where: plugin/skills/reviewing-an-interface/look.py:29
`FIELDS` lists inputs, textareas and contenteditable elements, and `NOT_FILLED` drops checkboxes and radios. That is right for what `type` can fill. But a page whose form has a `<select>` prints no trace of it, while SKILL.md says the look prints "each field a person can fill", so a reader may conclude the form has no such control. The plugin's own pages hold only a search input (`plugin/scripts/spec_page_shell.py`, line 76), so nothing is missed there today. A possible fix is to list these controls as ones `type` does not fill.

### f3 Minor observation: a field labelled by aria-labelledby is said to have no label
- item: i1588
- where: plugin/skills/reviewing-an-interface/look.py:32
`LABEL` reads `aria-label` and the field's `<label>` elements only. A field named by `aria-labelledby`, with no name or placeholder, prints "no name, label or placeholder". On an interface under review that reads as an accessibility defect that is not there. A search of `plugin/scripts/` finds no use of `aria-labelledby`, so the plugin's own pages are not affected.

### f4 Minor observation: the container command does not fit every container
- item: i1588
- where: plugin/skills/reviewing-an-interface/SKILL.md:24
The skill tells the two cases apart by `/.dockerenv` alone. Two kinds of devcontainer have that file and still cannot use `--network container:<the output of hostname>`. One started with `--network host` or with a hostname of its own prints a name that is not its container's id or name. One with its own docker daemon inside (docker-in-docker) asks a daemon that does not know the outer container, and there `--network host` is the right command. In each case `docker run` fails with an error naming no such container, so it is not silent. A possible fix is one sentence saying to use the first command, or the container's real name, when docker says there is no such container.
