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
  operation check(page, channel, address, kind: filled | empty | refused)  outcomes: passed | failed → each fault | refused: channel that does not exist, page that does not exist, address that is not reachable, no browser

object channel
  relations: has → page (many)
  relations: has → channel name (one)

object channel name kind of text

object page
  relations: has → place (many)
  relations: has → drawing (one, optional)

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

object browser
  relations: has → browser package (one)

object browser package
```
