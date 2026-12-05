---
id: review/missingmass.io/shopsystem/shopsystem-bdd/batch-233/review-1
kind: review
batch: batch-233
pull_request: https://github.com/dstengle/shopsystem-bdd/pull/255
head: 054a3682dfc4ee6a9382d6bcc9a04f60cb9292e3
range: 1930e5201c18020814d37e87582d0fd33910f9e0..054a3682dfc4ee6a9382d6bcc9a04f60cb9292e3
result: fix-now
---

# batch-233 review 1

## Verdict

The batch builds the text of both items, and what the new README section and troubleshooting entries say matches the scripts. Two things in b1125 must be fixed first: its new test breaks the `tools check` run, which passed at the base, and the test has no row in the code map.

## Findings

### f1 Important fix now: the new troubleshooting test breaks `tools check` (ruff)
- item: b1125
- where: tests/scripts/test_troubleshooting_batch_start.py:16
`python3 plugin/scripts/tools check --base 1930e5201` passed at the base. It fails at `Head:`, and only this batch's new file causes it:
```text
tests/scripts/test_troubleshooting_batch_start.py:16:9: ISC004 Unparenthesized implicit string concatenation in collection
tests/scripts/test_troubleshooting_batch_start.py:51:57: FURB167 [*] Use of regular expression alias `re.S`
```
Line 16 is the `ENTRIES` value for the "issue host denying access" entry. It builds one string from two adjacent literals inside a tuple, so ruff reads it as a possible missing comma. Line 51 uses `re.S` in `re.findall(r"```text\n(.*?)```", body, re.S)`. The fix: wrap the two literals in their own parentheses (or join them into one string), and write `re.DOTALL` in place of `re.S`. Both are in b1125's chore files.

### f2 Important fix now: the new test file has no row in the code map
- item: b1125
- where: docs/reference/code-map.md:517
CLAUDE.md says: "A new concern gets a new Python file and a row there". The code map has no row for the new `tests/scripts/test_troubleshooting_batch_start.py`; a search of `docs/reference/code-map.md` for "troubleshooting" finds nothing. b1110 added its row for `test_readme_keeps.py`, and b1125 did not. The fix: add a row on b1125's branch saying what the test checks: the "Opening a batch is refused" section of `plugin/docs/troubleshooting.md`, its three entries (no remote, gh missing or not logged in, laid scenarios that could not run), each quoting the words of `batch_publishing.py` / `batch_laid.py` and saying what to ask the session. b1125's chore files do not list `docs/reference/code-map.md`, so its file list has to grow to include it, as b1110's does.

### f3 Minor observation: b1110 was built on a first screen its parked dependency has not written yet
- item: b1110
- where: plugin/README.md:158
b1110 has `depends_on: [b1100]`, and its notes say the section comes "after b1100's first screen". b1100 was parked (`needs-input`). Its commit in this range, 87a75fb2f, is empty, so the README's first screen is still the current one. `test_readme_keeps.py` places the section by the headings `## A requirement and its scenario` and `## Install`, so b1100's first-screen rewrite may need to move this section or the test. That would mean changing `HEADINGS` in `test_readme_pitch.py` again.

### f4 Minor observation: "send nothing anywhere else" leaves out the downloads `tools` makes
- item: b1110
- where: plugin/README.md:31
The section says "The plugin's commands send nothing anywhere else". I checked whether anything in `plugin/scripts/` opens a network connection other than through git and gh. The only one is `tools_grammar.download` (`urllib.request.urlopen` of GF_URL), plus the `pip install` in `install_wheel`. Both download and send no project content, so the sentence holds for what is sent. A reader asking what touches the network may still want those named.
