---
id: review/missingmass.io/shopsystem/shopsystem-bdd/batch-188/review-1
kind: review
batch: batch-188
pull_request: https://github.com/dstengle/shopsystem-bdd/pull/209
head: 52417ca8b6b810bcc06fe78f3cbcf8f405428d45
range: 30a421c6b27d981567f931673f9cee53153a22ff..52417ca8b6b810bcc06fe78f3cbcf8f405428d45
result: clean
---

# batch-188 review 1

## Verdict

The batch builds both lines. upgrades#r49 is met: the new 0.46.0 step "modules" rewrites model files, vocabulary files, capabilities, the Composition and `.shop/modules.toml`, and leaves a file already in its form alone. applying#r65 is met: an applied model line now gets a model file and a vocabulary file written in the module form. All checks exit 0. Every new module has a row in the module map, and the change is within the size limit. No test was removed or weakened: the edited assertions follow the new header and kinds, and `capability_form` moved to `module_forms` with a stricter check. No finding holds the merge. Four observations follow.

## Findings

### f1 Minor observation: the upgrade leaves a capability in no module, and the shared layer, outside their forms
- item: b920
- where: scripts/upgrades/migrate_upgrade_modules.py:76
The line says the upgrade "shall change every capability that does not conform to the capability form", and the vocabulary form says a vocabulary file "names its `module:`". `capability()` returns the text unchanged when `spec_read.module_of` is None. `plan()` skips `spec/vocabulary/shared.md`. So after the upgrade, a capability with no `area:` and no model file of its name, such as one `retire_area` emptied, still has no `module:` and so does not conform. Reproduction: `tests/scripts/test_migrate_upgrade_modules.py` asserts `"spec/capabilities/loose.md" not in texts`, and `loose.md` has no `module:`. There is a reason for this, since no module can be invented for such a capability. But the line and the form terms do not say so. A later item should either exempt a capability in no module and the shared layer in the form terms, or reword the line.

### f2 Minor observation: every reader still accepts `area:` and `modules =`, a compatibility path
- item: b920
- where: scripts/plumbing/frontmatter.py:48
`module_of` falls back to `data.get("area")`. The same fallback is in `spec_coupling_imports.groups` (`table.get("files", table.get("modules", []))`), `spec_composition._given` (`"area"` header), `backlog_capability._converted` and `backlog_retire_area.FIELD`. Decision 0097 says that while alpha a change is made with no compatibility shim. The fallback is needed for now: this repository's own `spec/model/*.md` still say `area:` (for example `spec/model/upgrades.md:3`), and `.claude-plugin/plugin.json` is at `0.45.0`, so the 0.46.0 step cannot run yet. Once the repository is upgraded, a file still saying `area:` will be read as if it conformed. The fix is to record a `work idea` that takes the fallback out of every reader except the upgrade step after this repository's upgrade to 0.46.0.

### f3 Minor observation: the g49 scenario never gives a file already in its form
- item: b920
- where: tests/scenarios/upgrades_handlers_modules.py:15
`FILES` maps every model file (m1, m2, m3) to the one `spec/model/cart.md`, and likewise for the vocabulary files and the capabilities. As a result, "keeps the model file m3 / m3 conforms to the model form" only checks the file the upgrade just rewrote. It never checks a model file given in the form and left byte for byte. That is the "keep ... that conforms" half of r49. Only the unit test `test_a_spec_in_its_form_is_kept` checks it. Hardening would add a conforming file to the given block and have the keep Thens read that file unchanged.

### f4 Minor observation: a Composition row can keep the kind `core` after 0.46
- item: b920
- where: scripts/spec_composition.py:70
The index form says each row's kind is "that of its model file". When a capability names `module: x` and there is no `spec/model/x.md`, the kind falls back to the kind the section gave, for example `core` from an old row or heading, and only then to `module`. `tests/scripts/test_backlog_capability.py` shows this (`| shelf | core | notes, shelf |`, `| upgrades | generic | upgrades |`). After 0.46, `core`, `supporting` and `generic` are not model-file kinds any more. A later item could decide which kind such a row takes.
