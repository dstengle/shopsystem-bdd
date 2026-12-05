---
name: reporting-an-issue
description: Use when the person, a user of the shopfloor plugin, says they hit a bug in it or want something of it, or asks to report a bug or request a feature of shopfloor. It files the report as an issue on the plugin's published repository, dstengle/shopfloor, after the person agrees to its draft. Not for a bug in what this repository's own batch built (shop measure defect), nor for behaviour wanted of an upstream bounded context (raising-a-request).
---

# Reporting an Issue

## Overview

A user of the plugin, in their own repository, found a bug in shopfloor or wants something of it. The report is an issue on the plugin's published repository, `dstengle/shopfloor`, filed with `gh`; it stays an issue there, and a session of the plugin's own shop takes it into its backlog, not this skill. Every fact the report carries is read by what exists: the plugin's version from its manifest and from the repository's `.shop/plugin-version`, the lines `shop tools probe` prints, and the command the person ran with its output. Nothing private of their repository leaves it unless they agree to it, and nothing is posted before they say yes to the draft.

Scripts (`<scripts>`): `<this skill's base directory>/../../scripts/`, run with `python3`. The plugin's root is `<this skill's base directory>/../../`.

## Process

1. **Bug or feature request.** From what the person said, decide which it is: something the plugin does that it should not, or fails to do (a bug), or something they want it to do (a feature request). When it is not clear, ask.
2. **Gather the facts.** What they did, what happened, and what they expected (for a feature request: what they want and what it is for). Ask for what they have not said, one question at a time. Then read, without asking:
   - the plugin's version, `version` in `.claude-plugin/plugin.json` under the plugin's root, and the repository's release in `.shop/plugin-version` (say when the file is missing or the two differ);
   - the lines `python3 <scripts>/shop tools probe` prints;
   - for a bug, the command they ran and its output, as it was printed.
3. **Leave out what is private.** Anything private of their repository stays out of the report unless they agree to it: paths, product, context and capability names, spec lines, code, issue text, names of people, tokens and keys. Put a placeholder in its place (`<path>`, `<capability>`, `<line>`), keeping what shows the fault: the command's shape, the refusal's text, the version. Ask before keeping any of it.
4. **Show the draft.** Show the whole draft, its title and its body, as it would be posted, with its label (`bug` or `enhancement`), and ask whether to post it. Change it as they say and show it again.
5. **Post it, only on their yes.** Post it only on their yes, never before: `gh issue create --repo dstengle/shopfloor --title "<title>" --body-file <file> --label <bug|enhancement>`, the body written to a scratch file. Give them the issue's link `gh` prints. When `gh` is missing or not authenticated (`gh auth status` fails), or the label is refused, post nothing: give them the draft and https://github.com/dstengle/shopfloor/issues/new to post it themselves.

## The Report

```
Title: <one line: what goes wrong, or what is wanted>

## What I did
<the steps, or what is wanted and what it is for>

## What happened
<the command and its output, as printed>

## What I expected
<one or two sentences>

## Versions
plugin.json: <version>; .shop/plugin-version: <version | missing>

## tools probe
<the lines shop tools probe printed>
```

A feature request leaves out What happened when nothing went wrong.

## Common Mistakes

| Mistake | Fix |
|---|---|
| Posting as soon as the facts are in | Show the draft and wait for their yes |
| A path or spec line of their repository in the body | A placeholder, unless they agree to keep it |
| "Plugin version: latest" | The two versions as the files give them |
| A shop command run to file the report in this repository's backlog | The report is an issue on `dstengle/shopfloor`; this skill writes nothing in their repository |
| Five questions at once | One question at a time |
