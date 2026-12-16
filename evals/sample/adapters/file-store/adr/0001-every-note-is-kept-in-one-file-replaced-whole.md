# 0001. Every note is kept in one file, replaced whole

Status: accepted. Scope: this adapter only.

## Context

The note storage port asks for two operations, storing a note and fetching every note. The file store answers them
with the machine's file system, a third-party provider whose contract the adapter spec holds at
`provider/example.org/notes/file-system/2017/contract.toml`, written from the file store's side: the two operations it
uses, writing a file whole and reading a file, and the outcomes it relies on. The file system implements POSIX.1-2017
(IEEE Std 1003.1-2017), so the contract cites the standard and its System Interfaces clauses (`open()`, `read()`,
`write()`, `rename()`) instead of restating them.

## Decision

Every note is kept in one file, `notes.json`, in the folder the program is given. Storing a note reads the file,
puts the note at its number and writes the file whole: a new file, `notes.json.new`, written and renamed over
`notes.json` with `rename()`, which POSIX.1-2017 makes atomic, so a reader sees the old notes or the new ones, never
part of each. Fetching the notes reads the file; a read the file system refuses because no file is held at the path
(`open()` failing with `ENOENT`) is no note. The contract is described and not run against the file system: the
standard is the kept contract, and no file system has surprised the file store yet.

## Alternatives

- One file per note: listing a directory as well as reading and writing, and a half-written note still possible.
- `notes.json` written in place: a reader, or a store that stops half-way, could find part of a file.
