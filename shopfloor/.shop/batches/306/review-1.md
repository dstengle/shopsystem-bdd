---
id: review/missingmass.io/shopsystem/shopsystem-bdd/batch-306/review-1
kind: review
batch: batch-306
pull_request: https://github.com/dstengle/shopsystem-bdd/pull/328
head: 1b8140747491e9b7b1561c0eb3e7f51c21ae53d6
range: 4fd04340defce394874d6709f1e6fdaf6b89737a..1b8140747491e9b7b1561c0eb3e7f51c21ae53d6
result: clean
---

# batch-306 review 1

## Verdict

The batch builds i1302. The adapter spec is at `adapters/file-store/`, with its index, model, words, realisation lines, generated feature, `adr/` and the file system's contract citing POSIX.1-2017. The product file lists the file system as a third-party provider. The README, the tutorial's step 13, its steps file and its test (`"adapters"` is among the compared folders) all show it. Every path the commits touch is among the chore's files. Every run in `## Runs` passed, and passed at the base too. The change is 886 lines against a limit of 1000. No test was removed or weakened, and no `.feature` file was written by hand. I found nothing to fix now, and two observations.

## Findings

### f1 Minor observation: the realisation lines do not say what storing a note does when the read is refused
- item: i1302
- where: plugin/docs/examples/notes-cli/adapters/file-store/spec/capabilities/file-store.md:24
r1 says storing a note reads a file and then writes it. r5 says a refused read means the note storage service returns no note, which is about fetching. No line says that storing still writes the file when the read is refused, as it is when the first note is stored and there is no `notes.json` yet. `store.py` does this: `fetch` returns `[]`, then the file is written. So the code is right, but the lines leave that path out, and the trace of `note-storage.store` shows `files#r3` with nothing that handles it for storing. Hardening: a later line could say that when the read is refused while storing a note, the note storage service writes a file holding only that note.

### f2 Minor observation: the ADR says a store that stops half-way cannot leave part of a file, but nothing is flushed to disk before the rename
- item: i1302
- where: plugin/docs/examples/notes-cli/store.py:20
`store` writes `notes.json.new` with `write_text` and calls `os.replace` with no `fsync`. Because the rename is atomic, a concurrent reader always sees either the old file or the new one. But after a system crash the renamed file may be empty or partly written on some file systems. ADR 0001 lists "a store that stops half-way, could find part of a file" as the flaw of the alternative it rejects. That is only true for the process stopping, not the machine. This is fine for an example; the ADR could say "a reader" only, or the store could `fsync` before the rename.
