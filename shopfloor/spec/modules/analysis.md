---
id: module/missingmass.io/shopsystem/shopsystem-bdd/analysis
kind: module
imports: [specification, tracking, upgrades, execution]
---

# Codebase analysis

## Purpose

The codebase read: the toolchain, test coverage, references, lint, file size, and the Gherkin of feature files.

```model
object Python interpreter kind of file
  attributes: environment: virtualenv | system
  attributes: management: unmanaged | externally-managed

object analysis tool
  attributes: presence: installed | missing | uninstallable
  relations: has → version | pip installation | heading | finding (many)

object coverage map kind of file
  attributes: revision (text)
  relations: has → kept change (many); holds → test (many)
  relations: has → revision file (one)

object Python file kind of file
  relations: has → function (many); holds → test (many); defines → identifier (many); exceeds → size limit (many)
  relations: differs from → base branch (one)
  relations: imports → Python file (many)
  relations: adds → layout path (many)
  relations: holds → layout path (many)
  relations: has → uncommitted change (many)
  relations: has → line count (one)
  relations: adds → finding (many)
  relations: holds → passage (many)

object function kind of identifier

object identifier

object reference
  relations: to → identifier (many)

object finding kind of text

object heading kind of text

object log line kind of text

object size limit

object dependency file kind of file
  relations: holds → context package (many)

object feature file kind of file
  relations: has → docstring | tag | scenario outline | rule block | scenario (many)

object test module kind of file
  relations: has → binding (many)
  relations: holds → group id | requirement id (many)
  relations: binds → feature (many)

object subdirectory kind of file
  relations: holds → feature file (many)

object docstring kind of text
  relations: holds → tag | scenario line (many)

object tag kind of text

object requirement tag kind of text

object scenario line kind of text

object scenario outline kind of text
  relations: has → examples row (many)

object examples row kind of text

object rule block kind of text

object scenario title kind of text

object replacement kind of scenario

object binding kind of text
  relations: binds → scenario (many)

object scenarios call kind of binding

object search text kind of text

object handler

object ruff kind of analysis tool

object vulture kind of analysis tool

object coverage kind of analysis tool

object jedi kind of analysis tool

object gf-rgl kind of analysis tool

object toolchain
  relations: has → installation (one)
  relations: has → virtualenv creation (one)
  relations: has → platform (one)
  relations: has → platform note (one)

service toolchain
  operation probe(toolchain, Python interpreter, log (flag))  outcomes: returned → the toolchain | failed → each missing analysis tool or graph library
  operation install(toolchain)  outcomes: done | failed → the graph library | refused: analysis tool missing outside a virtualenv, analysis tool uninstallable

service code analysis
  operation map(repository)  outcomes: done → the coverage map
  operation trace(identifier, file view (flag))  outcomes: returned | refused: identifier undefined, coverage map missing, analysis tool missing, revision file missing
  operation screen(Python file)  outcomes: returned | refused: revision file missing
  operation locate(identifier)  outcomes: returned | refused: identifier undefined, analysis tool missing
  operation lint(file, repository, base revision)  outcomes: returned → the findings | failed → each finding | refused: analysis tool missing, no Python file differing from the base branch, file with a base revision
  operation size(repository, size limit)  outcomes: passed | failed → each Python file over the size limit
  operation search(code map, lookup)  outcomes: returned → the code map rows | refused: code map missing

service feature reading
  operation search(repository, tag, scenario title, search text)  outcomes: returned
  operation count(feature file)  outcomes: returned | refused: feature file with a rule block
  operation scan(repository)  outcomes: returned
  operation vet(repository, unbound listing (flag))  outcomes: passed | failed → each unbound scenario or binding

object base branch
  relations: holds → kept change (many)

object layout path kind of text

object path module kind of Python file

object grammar tool kind of analysis tool

object gf kind of grammar tool

object pgf kind of grammar tool

object dpkg-deb kind of file

object without asking the person kind of text

object platform
  attributes: support: supported | unsupported
  attributes: machine: linux-x86_64 | macos-arm64 | other-machine

object platform note kind of text

object revision file kind of file

object base revision kind of text

object line count kind of text

object pip installation kind of text

object installation kind of text

object virtualenv creation kind of text

object context package kind of analysis tool

object code map kind of file
  relations: holds → code map row (many)

object code map row kind of text
  attributes: row number (number)
  relations: describes → Python file (one)

object lookup text kind of text
  relations: identifies → Python file (many)

object no row kind of text

object lookup
  relations: holds → lookup text (many)
```
