---
id: review/missingmass.io/shopsystem/shopsystem-bdd/batch-387/review-1
kind: review
batch: batch-387
pull_request: https://github.com/dstengle/shopsystem-bdd/pull/408
head: 7a41542dc74baf4683231e800913b7c9f98fc298
range: 12b125f684ed6668d1e3f567d69792630a669c8e..7a41542dc74baf4683231e800913b7c9f98fc298
result: clean
---

# batch-387 review 1

## Verdict

The batch builds all four of i1552's requirement lines (toolchain r38 to r41), and nothing needs fixing before the merge. The install accepts macOS arm64 and refuses every other platform, naming it. The SessionStart hook gives the install command on Apple silicon and the platform note elsewhere. The tests that took macOS arm64 for the unsupported platform now use an Intel Mac, and none was weakened. The change is within the size limit, and the new Python files have their code-map rows. The brief's runs hold no pytest run, so the scenarios and script tests were checked here by reading only. The real package and `pkgutil` are stood in for, as the item says; a run on a Mac is left to i1551.

## Findings

### f1 Minor observation: an x86_64 Python under Rosetta on Apple silicon is refused as an Intel Mac
- item: i1552
- where: shopfloor/plugin/scripts/tools_grammar.py:113
The risk is a Mac with Apple silicon whose `python3` is an x86_64 build, such as one from an Intel Homebrew or conda carried over. There `platform.machine()` answers `x86_64`, the processor the interpreter runs as, not the one the machine has. I read `check_platform` and `note` in `tools_session.py`: both rely on that value alone. The install is then refused with "not supported on Darwin x86_64 ... macOS on Apple silicon only", and the hook sends the person to a devcontainer, though an arm64 Python would mend it. Refusing is reasonable, because the `pgf` and `clingo` wheels follow the interpreter's architecture, and no line names this case. A later change could have the refusal and the note say that an arm64 Python is needed.

### f2 Minor drop: a docstring line runs far past its neighbours
- item: i1552
- where: shopfloor/tests/scripts/test_readme_story.py:2
The reworded docstring was not wrapped again after "Linux x86_64 or macOS on Apple silicon" went in, so its second line is about 150 characters long. Ruff passes, so this is polish only.
