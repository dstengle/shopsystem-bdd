---
id: item/example.org/notes/notes-cli/i3
kind: item
status: ready
provenance: own
value:
urgency:
size:
depends_on: []
---

# A tag is renamed on every note under it

## Notes

`notes rename OLD NEW` puts a mistyped tag right in one go. Where NEW is in use already, it joins the two tags into one.
Nothing else of a note changes. A refusal prints to standard error, names the tag and exits 1, storing nothing.

## Requirements

### notes

#### [g11] Renaming a tag stores every note under it
- [r11] When the person renames a tag, the notes service shall store every note that the tag holds.

#### [g12] A tag no note is under is not renamed
- [r12] If the person renames a tag that holds no note, then the notes service shall refuse the request and name the tag.

### notes-cli model

```model
object tag
  attributes: name (text)
  relations: holds → note (many)

service notes
  operation rename(tag, name)  outcomes: done | refused
```

- **name** (attribute) → attribute tag.name. The word a tag is written as.
- **rename** (verb, action) → operation notes.rename. Forms: renames, renamed. Frame: <actor> renames <tag>.

### cli adapter

```toml
[operations."notes.rename"]
command = "notes rename"
[operations."notes.rename".parameters]
tag = { positional = 1, example = "home" }
name = { positional = 2, example = "house" }
```
