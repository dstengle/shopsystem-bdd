---
id: module/missingmass.io/shopsystem/interfaces/channels
kind: module
imports: [surfaces]
---

# Channels

## Purpose

What a channel says fills each place of its pages, checked on a page as a browser draws it against what the surface in each place says it shows and offers.

```model
service channels
  operation check(page, channel, address, kind: filled | empty | refused)  outcomes: passed | failed → each fault | refused: channel that does not exist, page that does not exist, address that is not reachable, address that is not loaded, no browser
  operation check rules(channel)  outcomes: passed | failed → each fault | refused: channel that does not exist, registry that does not exist, address that is not reachable, address that is not loaded, no accessibility checker, channel with no page
  operation check flows(channel)  outcomes: passed | failed → each fault | refused: channel that does not exist, channel with no flow

object channel
  relations: has → page (many)
  relations: has → channel name (one)
  relations: has → registry (one, optional)
  relations: has → flow (many)

object channel name kind of text

object page
  relations: has → place (many)
  relations: has → drawing (one, optional)
  relations: has → finding (many)
  relations: has → address (one)
  relations: has → frame (many)

object place
  relations: has → surface (one)
  relations: has → role (many)
  relations: has → drawing (one, optional)

object element
  relations: in → surface state (many)

object role
  relations: concerns → element (one)
  relations: has → accessible name (one)

object accessible name kind of text

object drawing
  relations: holds → element (many)

object address kind of text
  attributes: reachability: reachable | not reachable
  attributes: loading: loaded | not loaded

object browser
  relations: has → browser package (one)

object browser package

object registry
  relations: holds → standing rule (many)
  relations: holds → waiver (many)
  relations: has → rule pack (many)

object standing rule
  relations: from → remark | rule pack (one)

object remark kind of text

object rule pack
  relations: holds → standing rule (many)

object waiver
  relations: has → standing rule (one)
  relations: has → page (one)
  relations: has → reason (one, optional)
  relations: waives → finding (many)

object finding
  attributes: certainty: definite | uncertain
  relations: has → standing rule (one)
  relations: in → frame (one, optional)

object accessibility checker
  relations: runs → standing rule (many)
  relations: runs in → frame (many)

object flow
  relations: has → task (one)
  relations: has → page (many)
  relations: has → step (many)
  relations: begins at → page (one)
  relations: ends at → page (many)
  relations: reaches → page (many)
  relations: finishes from → page (many)

object task
  relations: has → task name (one)

object task name kind of text

object step
  relations: leaves → page (one)
  relations: enters → page (one)
  relations: has → operation (one)
  relations: has → guard (one, optional)

object guard kind of text

object frame
  relations: in → frame (one, optional)
  relations: has → path (one)

object path kind of text
```
