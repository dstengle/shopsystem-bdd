---
id: bounded-context/example.org/notes/notes-cli
kind: bounded-context
title: notes
language: codified-2
imports: [request]
---

# notes

## Purpose

A command-line tool that keeps short notes: the person adds a note, lists them and removes one. It is not an editor
and not a sync service.

## Composition

| module | kind | capabilities |
|---|---|---|
| notes-cli | module | notes |
| note-storage | port | note-storage |
