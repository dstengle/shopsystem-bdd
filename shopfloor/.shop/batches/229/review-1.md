---
id: review/missingmass.io/shopsystem/shopsystem-bdd/batch-229/review-1
kind: review
batch: batch-229
pull_request: https://github.com/dstengle/shopsystem-bdd/pull/252
head: a9389e80323f7b6d31e6b40f2328edbe027603eb
range: 7e5276af54e5e21fe21a2ef2dcb95106891d25f7..a9389e80323f7b6d31e6b40f2328edbe027603eb
result: fix-now
---

# batch-229 review 1

## Verdict

All six requirement lines of b1085 are built. One finding to fix: code that no line asks for. Two observations.

- **r23, r24 and r25:** `shop tools probe --hook` now runs at SessionStart. It speaks only where an index file is found. It names each grammar tool that is missing or off its pin, with the install command and `without asking the person`. It changes nothing and exits 0.
- **r27:** every refusal of a missing grammar tool now names the install command by the plugin's own scripts path. That covers spec_gf, model_spec, model_report and request_lines.
- **r28:** GF's Debian package is unpacked in Python, without dpkg-deb.
- **r29:** pip's externally-managed refusal names the venv command and the install command.

The code map has the new files. Size, check, features generate, bindings and decisions all passed, at Head and at the base.

## Findings

### f1 Important fix now: `$SHOPSYSTEM_GF_DEB` installs GF from any local package, with no sha256 check, and no line asks for it
- item: b1085
- where: plugin/scripts/tools_grammar.py:577
`install()` now passes `package=os.environ.get("SHOPSYSTEM_GF_DEB")` to `install_gf`. When it is set, the download is skipped. The sha256 check against `GF_SHA256` is skipped too, so the file is "taken as it is". A different line is then printed: `gf 3.12 installed from <path>`.

No line of toolchain asks for this input, the skipped check or the new output. The capability has no Implementation section that would give it. The text appears only in the `tools` contract and the code map.

It is also the only path the r28 scenario tests. `installs_gf` (tests/scenarios/analysis_tools_handlers_grammar.py:1016) asserts `"gf 3.12 installed" in out`, and only the `$SHOPSYSTEM_GF_DEB` branch prints that. The real path prints `gf 3.12 downloaded`. So r28's scenario checks a seam and not the install a user gets. In the user's repository, the seam is also a way to install an unchecked binary.

Fix: remove the env var from product code and give the scenario the package another way. One way is to reach the download URL through a test stand-in, as the unit test already does with `url=deb.as_uri()` and its sha256. If the seam must stay, check the package against the pinned sha256 too, and have the r28 Then assert on the output the real path gives.

### f2 Minor observation: the zstd path of tools_deb, which is the one GF 3.12's real package takes, is tested nowhere
- item: b1085
- where: plugin/scripts/tools_deb.py:453
None of the three branches of `unzstd` has a test: `compression.zstd`, the `zstd` program, or installing the zstandard 0.25.0 wheel and then decompressing. The scenario's `gf_package` writes `data.tar.xz` (tests/scenarios/analysis_tools_world.py:1080). The unit test's `self.deb()` uses `dpkg-deb --build` (tests/scripts/test_tools_grammar.py:65), which still needs dpkg-deb on the test machine and does not choose zstd for certain.

r28 holds for real only through `unzstd`, since GF 3.12's package is `data.tar.zst`, as the module docstring says. To reproduce: build an ar package whose data member is `data.tar.zst` and call `tools_deb.unpack` with `which=lambda n: None` on a Python below 3.14. That branch has never run.

### f3 Minor observation: after an externally-managed refusal, the hook keeps telling the session to install, and following its advice never quiets it
- item: b1085
- where: plugin/scripts/tools_session.py:665
`note()` probes `tools_grammar.probed()`, which reads the wheels of `sys.executable`. That is the `python3` the hook command in hooks/hooks.json runs. The r29 refusal says to make `.venv` and run the install command again with `.venv/bin/python`.

Once the session does that, pgf is in `.venv`, but the hook still probes the system `python3` and still says `pgf missing`. It says it at every session start, and each time the advice leads to the same refusal. The same goes for `python3 <scripts>/shop spec parse` run with the system interpreter.

Risk verified: `probed(python=None)` uses `sys.executable` (tools_grammar.py:121-123), and the hook passes no interpreter. No line names this case. The fix belongs to whoever takes the venv case on: probe and parse with the project's interpreter (`tools_env.project_python`), or have the hook name the venv interpreter it found.
