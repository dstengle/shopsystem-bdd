---
id: review/missingmass.io/shopsystem/shopsystem-bdd/batch-438/review-1
kind: review
batch: batch-438
pull_request: https://github.com/dstengle/shopsystem-bdd/pull/462
head: 08563cf1d58e156ba10804c85a6d7bb95a9d585e
range: 011b21570c9ad320f24f41ba75d4c3453a844790..08563cf1d58e156ba10804c85a6d7bb95a9d585e
result: clean
---

# batch-438 review 1

## Verdict

The batch builds both items. items#r166 and applying#r75 are built: `work ready` now takes an item whose only piece is an upstream entry, and the apply that was already there writes it under `## Upstreams`, which the new scenario checks. toolchain#r47, batches#r489 and batches#r490 are built through `context_packages`. Every run passed at `Head:`, no test is removed or weakened, and the change is within the size limit. I found two observations and nothing to fix now.

## Findings

### f1 Minor observation: a requirement with an environment marker that excludes it is named missing at every batch start
- item: i1656
- where: shopfloor/plugin/scripts/context_packages.py:40
`held` keeps a requirement's environment marker, and `name` drops it, as the test `test_the_package_a_requirement_names` shows for `x; python_version>'3'`. `missing` then probes the bare name. This leaves two problems for a requirement whose marker excludes the current interpreter, such as `foo; sys_platform == 'win32'` on Linux:
- `pip install` installs nothing, so the package is never installed.
- `lacking` names it as missing at every `work batch start`, telling the person to run an install that cannot fix it.

What I read: `missing` uses `found.get(name(r))`, and nothing in the module evaluates a marker. No line of the batch names markers, so this is hardening. A fix is to drop a requirement whose marker does not hold for the probed interpreter, for example by evaluating it there with `packaging.markers`.

### f2 Minor observation: a URL requirement in requirements.txt is probed under the wrong name
- item: i1656
- where: shopfloor/plugin/scripts/context_packages.py:23
A line such as `git+https://github.com/o/p.git` passes the `NAME.match` filter, and `name` returns `git`. That has two effects:
- `metadata.version("git")` is probed, which is not the package the line installs.
- After `shop tools install` installs the URL, `lacking` still names `git` as missing at every batch start.

What I read: `NAME` only matches the leading alphanumeric run, and `held` skips only lines that start with `#` or `-`. No line of the batch names URL requirements. A fix is to skip a line holding `://` that has no `name @` form, or to take the name from `#egg=`.
