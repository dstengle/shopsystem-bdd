# The domain model and its vocabulary

A bounded context's specification has four parts: the **domain model** (`spec/modules/`), the **vocabulary**
(`spec/vocabulary/`), the **requirements** (`spec/capabilities/` and `spec/universal.md`) and the **design-decisions**
(`spec/decisions/`). Beside them sit the **adapter contracts** (`spec/adapters/`, [adapter contracts](adapters.md)).
This page is the reference of the first two. The example context
[`docs/examples/notes-cli/`](../examples/notes-cli/README.md) has one of each, and a driven port beside its
module. An adapter spec (`adapters/<name>/`, [adapter contracts](adapters.md#an-adapter-spec)) has a model and words of
its own in the same forms: the example's file store restates the port it answers and its provider's operations as
modules of its own.

The model says what there is and what can be asked: objects, their attributes and lifecycles, relations, aggregates,
services with their operations, use cases, events and actors. It holds the **structural rules**: what a thing refers
to, how many, of what form, which status may follow which, and which parts are changed and saved as one. A **domain
rule**, one that needs a sentence (what an operation does, when it refuses, what follows), is a requirement line, and
`shop spec check` holds each line to what the model declares. The vocabulary gives each element of the model its
word, so a line can say it.

## `spec/modules/<module>.md`

One file per module of the context, a cohesive part of its domain model, or per driven port it calls
(core, supporting and generic are the product's subdomain types, never a module's):

````markdown
---
id: module/example.org/notes/notes-cli/notes-cli
kind: module
imports: [note-storage]
---

# notes

## Purpose

The notes the person keeps, the tags they are filed under, and the notes service that answers the person's requests.

```model
object note
  attributes: title (text); status: kept | removed
  lifecycle status: kept → removed
  relations: under → tag (many)

object tag

service notes
  operation add(title, tag)  outcomes: done → the note | refused: no title
  operation list()  outcomes: returned → every note
  operation remove(note)  outcomes: done

actor the person kind of agent
```
````

and the example's driven port, the note storage service its notes are stored through, a module of kind `port`:

````markdown
---
id: module/example.org/notes/notes-cli/note-storage
kind: port
imports: [notes-cli]
---

# Note storage

## Purpose

Storing and fetching the notes the notes service keeps.

```model
service note-storage
  operation store(note)  outcomes: done
  operation fetch()  outcomes: returned → every note
```
````

- **Frontmatter:** `id: module/<context path>/<module>` (the module's name, which a capability's `module:` names),
  `kind:` (`module`, or `port` for a driven port) and `imports:` (the modules whose elements and words this one
  reads).
- **`## Purpose`** is a paragraph for people; nothing reads it.
- **One ` ```model ` block** holds the module's elements, in the syntax below. Two spaces indent a member; a line
  indented deeper continues the one before; `#` starts a comment.

### The syntax

```text
block      = { element } ;
element    = object | aggregate | service | use case | event | actor | graph ;
object     = "object" name [ "kind of" name [ "in the" name ] ] NL { "  " ( attrs | lifecycle | relations ) NL } ;
attrs      = "attributes:" attr { (";" | ",") attr } ;
attr       = name [ ":" values | "(" type ")" | "→" name ] ;
type       = "text" | "number" | "time" | "version" ;
values     = value { "|" value } ;                     (ordered: value { "<" value })
lifecycle  = "lifecycle" name ":" trans { ";" trans } ;
trans      = value "→" value ;
relations  = "relations:" rel { ";" rel } ;
rel        = phrase "→" name { "|" name } "(" card [ "," "derived" ] ")" ;
card       = "one" | "many" | "one, optional" | "one or more" ;
aggregate  = "aggregate" name NL { "  holds:" name { ";" name } NL } ;
service    = "service" name NL { "  operation" op [ "by" actor { "," actor } ] [ "outcomes:" outcomes ] NL
                                 [ "    outcomes:" outcomes NL ] } ;
op         = name "(" [ param { "," param } ] ")" ;
param      = name [ ":" values | "(flag)" ] ;
outcomes   = outcome { "|" outcome } ;
outcome    = ( "done" | "returned" | "passed" | "failed" | "notifies" ) [ "→" phrase ]
           | "refused" [ ":" reason { "," reason } ] ;
use case   = "use case" service "." operation ":" ( "adds" | "removes" | "reads" ) name ;
event      = "event" phrase ":" "raised by" service "." operation ;
actor      = "actor" name [ "kind of" name ] ;
graph      = "graph" service "." operation ;
```

- **An object** is a thing of the domain. `kind of` places it under another object or a pack's kind (`object
  session kind of agent`). `in the <form>` after the kind is the **element form** its text conforms to, an object of
  the model (`object job statement kind of text in the job statement form`).
- **An attribute** is text, a number, a time or a version (`title (text)`), one of a list of values (`status: kept
  | removed`; written `a < b < c`, the values are ordered as listed) or a reference to an object (`owner → person`).
- **A lifecycle** names a status attribute and its allowed transitions. Its states are the attribute's values.
- **A relation** is a phrase, its target objects and a cardinality: `one`, `one or more`, `many` (none among them) or
  `one, optional`. `has → K` reads "the K of x" and "its K";
  `holds → K` reads "x holds a K"; a single preposition (`under → tag`) reads "a note under a tag"; any other phrase
  is a state verb's, named in the vocabulary. `derived` after the cardinality (`depends on → job (many, derived)`) marks
  a relation that is worked out from others and kept nowhere: a job depends on every job reached through its needs. A
  line may say it as any other; the structure of an aggregate gives no requirement for it.
- **An aggregate** is a thing changed and saved as one with its parts. It is named after the object that is its root,
  and its `holds:` line names the elements that are its parts; an element is a part of at most one aggregate. It names
  no operation, port or caller.

  ```text
  aggregate product
    holds: product actor; job
  ```

- **A service** answers requests; **an operation** is what an actor may ask of it, with its parameters and the
  kinds of outcome it has. A parameter named as an attribute of the operation's object takes that attribute's
  values; one named as an object (`note`) is that object; `(flag)` is a boolean ("with the reminder", "without the
  reminder"); any other is text. `by` names the actors that may request it (any, when absent).
- **An outcome** is `done` (a change), `returned` (content), `passed` or `failed` (a check), `notifies` (an event
  told, unasked), or `refused` with its reasons, each a short business phrase. Every reason must be stated by a line
  (`v_m4`). A line states a reason when its response refuses the request and names something: naming a parameter
  states the reason whose first noun (the first word past `no`, `not`, an article and the like) is that parameter,
  and naming a thing states each reason that holds its kind's word. So `refused: no title` is stated by "... then
  the notes service shall refuse the request and name the title" (the example below), and a reason such as
  `no such note` by a line that names the note; a reason such as `not requested` names no parameter or kind, so no
  line can state it: word each reason after what a refusing line will name.
- **A use case** carries out one operation of a service. A command loads an aggregate, asks it for one change and saves
  it: its line names the operation and the element it adds or removes (`use case product.drop job: removes job`), and no
  aggregate, as the one that holds the element is the one changed. A query changes nothing: its line names the element it
  gives, whole or a part of it (`use case notes.read: reads note`), which no aggregate need hold. An operation has at
  most one use case.
- **A derived requirement** is what the structure of an aggregate gives for the operation of a use case, or what the
  operation of a query gives by itself, in the requirement grammar. `shop spec derive <aggregate>` prints each of an
  aggregate, `shop spec derive --use-case <service>.<operation>` each of a use case; no file holds one, and none is written as a line. Of
  the part a use case adds or removes, by its basis:

  | basis | the model says | the requirement |
  |---|---|---|
  | `reference` | the part added has a relation to another part of the aggregate | If the person declares a job with a product actor that is not in the product, then ... refuse the request and name the product actor. |
  | `cardinality` | the part added has a relation of `one` or `one or more` to another element | If the person declares a job without a product actor, then ... refuse the request. |
  | `form` | the part added, or an element outside the aggregate it has a relation to, is in a form | If the person declares a job with a job statement that does not conform to the job statement form, then ... refuse the request and name the job statement. |
  | `dependent` | another part has a relation to the part removed | While a job has a product actor, if the person drops the product actor, then ... refuse the request and name the job. |
  | `presence` | the part is removed | If the person drops a job that is not in the product, then ... refuse the request and name the job. |

  A relation of a part to its own kind (`job needs → job`) gives `reference` and `dependent` too. The other one is said by
  the kind of the part that the operation, or for `dependent` any use case of the part, takes as a parameter (`need`, a
  kind of job): "a job with a need that is not in the product", "a need that a job needs". A relation to several objects (`→ subdomain | bounded context`) requires
  none of them alone, and one marked `derived` gives none of the five. The words are the vocabulary's; an
  aggregate whose noun has no `This:` is said "a tag that no note holds".

  A `reference`, `cardinality` or `form` requirement about another element than the part is given only where the
  operation has a parameter of that element, or of a kind of it: declaring a bounded context takes no product actor, so
  nothing is said of one. Where one that is given is not true of the operation (`If the person declares a job without a
  holder`), the relation's cardinality is wrong, and is `one, optional`.

  Of the element a query reads, by its basis, for `operation read(note, tag)  outcomes: returned → the note | refused: note
  that does not exist, tag outside the note`:

  | basis | the model says | the requirement |
  |---|---|---|
  | `whole` | the use case reads the element | When the person reads a note without a tag, the notes service shall return the note. |
  | `part` | the operation has a parameter of another element the element has a relation to | When the person reads a note with a tag that the note carries, the notes service shall return the tag. |
  | `absence` | a reason of the operation is `<thing> that does not exist` or `<part> outside the <thing>` | If the person reads a note that does not exist, then ... refuse the request and name the note. |

  A query's have no scenario: one test can run every one of them, as each is the same request over another thing.

  `shop features generate` writes a scenario of each an aggregate gives into the feature of the capability that specifies the operation's
  service (its `specifies:`, one that names the operation first), after its requirements', tagged with the derived
  requirement's name (`@product/presence/product.drop-job`). The steps are those a requirement of the same words has, so
  the same handlers run them. A refusal reason that only a derived requirement states is stated (`v_m4`), and
  `shop spec annotate` lists each in the adapter contract under its operation.
- **An event** is something that happened, raised by an operation; **an actor** is someone who makes requests.
- **A graph declaration** (`graph batches.start`) puts a graph behind a port: its entry is the operation it names
  and its exits are that operation's outcomes. It holds each requirement whose `graph:` line, under
  its own line, names the operation (`graph: batches.start`), and names no executor. `shop spec compile
  --operation batches.start` compiles its graph; an operation a member line requests is one node of it, whatever is
  behind that operation, another graph among them.

### What `shop spec check` holds the model to

| code | what it catches |
|---|---|
| `v_m1` | a line's word names no element of the model (through the vocabulary of its capability's module) |
| `v_m2` | a request names a parameter its operation does not declare, or a value outside the parameter's values |
| `v_m3` | a requester the operation's `by` does not include |
| `v_m4` | a refusal reason that no line and no derived requirement states |
| `w_m5` | a lifecycle transition no line causes (a warning) |
| `v_m6` | a line sets a status by a transition the lifecycle does not allow |
| `v_m7` | an operation no line requests, and that no query is for |
| `v_m9` | a lifecycle transition an operation of another module performs (a line requesting it sets the status) |
| `v_m8` | the model's own: a relation to an undeclared object, a transition over an undeclared value, two operations of one name in a service, an event raised by no operation, an object in a form the model does not declare |
| `v_aggregate_undeclared` | an aggregate holds an element no model declares (an object, an actor or a service) |
| `v_aggregate_rootless` | an aggregate is named after no object of the model |
| `v_aggregate_shared` | two aggregates hold one element |
| `v_use_case_no_operation` | a use case of an operation no service declares |
| `v_use_case_twice` | two use cases of one operation |
| `v_use_case_adds_unheld`, `v_use_case_removes_unheld` | a use case adds, or removes, an element no aggregate holds |
| `v_restates_derived` | a requirement says what a derived requirement says (one logical form): retire it, as the model says it |
| `v_derived_unparsed` | a derived requirement does not parse, so nothing tests it: the vocabulary has no word for what it says, the operation takes no such parameter, or the relation's cardinality is wrong |

`shop spec rules` prints every rule with its label; [`grammar/rules.md`](../../grammar/rules.md) has each with the
examples it fails and passes.

## `spec/vocabulary/<module>.md` and `shared.md`

One file per module, its frontmatter `id: vocabulary/<context path>/<module>`, `kind: vocabulary` and `module:`, and
`shared.md`, the words every module reads (its actors, usually), with no `module:`. An item carries its entries:
`shop work line <item> --into <capability> --term "<entry>"` for its capability's module, `shop work line <item>
--shared --term "<entry>"` for `shared.md`, and its batch writes them into the files. Each entry names one element of
the model after the arrow:

```markdown
- **note** (noun) → object note. One short text the person keeps, with a title.
- **status** (attribute) → attribute note.status. Whether a note is kept or removed.
- **removed** (adjective) → value note.status removed.
- **add** (verb, action) → operation notes.add. Forms: adds, added. Frame: <actor> adds <note>.
- **the notes service** (proper noun) → service notes. What answers the person's requests about notes.
- **the person** (proper noun) → actor the person. The human at the terminal.
```

- **The part of speech** in brackets: `noun`, `proper noun`, `adjective`, `attribute`, `verb, action` (something
  that happens) or `verb, state` (something that holds, which can stand in a While clause).
- **The element** after `→`: `object <name>`, `attribute <object>.<attribute>`, `value <object>.<attribute>
  <value>`, `relation <object>.<phrase>`, `operation <service>.<operation>`, `service <name>` or `actor <name>`.
- **A value** is an adjective or a noun. An adjective may be said the short way ("a note is `removed`"); a noun only
  the full way ("the status of the item is `idea`").
- **`Frame:`** is thin: the word order and the prepositions, its slots in angle brackets. `<actor>` is any agent;
  `<from>` and `<to>` are a relation's ends; `<note>` is the object or parameter of that name. A verb with no frame
  reads `<actor> <verb> <object>` for an operation and `<from> <verb> <to>` for a relation. An operation's parameters
  need no frame: a line says them after its object, "with a title", "with the title `x`", "without a title", "with
  the reminder" (a flag).
- **`Forms:`**, **`Plural:`**, **`Not:`**, **`This:`** and **`Redefines:`** are read as before; a definition sentence
  stays prose. `Values:`, `Transitions:`, `Kind of:`, `Order:` and `Type:` are the model's now.

A module reads its own layer, the layers of the modules its model file imports, then `shared`. A word may name two
elements in two modules (this repository's "finding" of a check and of an analysis); a line uses the one its module
reads.

| code | what it catches |
|---|---|
| `v_t18` | an entry names no element (no `→`) |
| `v_t19` | an entry names an element the model does not declare |
| `v_t20` | two entries of one layer name one element, and neither is a form of the other |
| `v_t21` | `spec/index.md` imports the retired CLI pack: import `request` and run `shop migrate upgrade` |

## The request pack

Every context with a model imports [`grammar/packs/request.md`](../../grammar/packs/request.md) (`imports:
[request]`): the words of a request and its response that no model declares, *request*, *parameter*, *service*,
*reason*, *response*, *check*, and the acts *refuse*, *name*, *return*, *notify*, *complete*, *fail*, *keep*,
*change*, *conform* and *start*. "The request" is the request the trigger makes; "the check" is a request whose
outcomes are passed or failed. In the example's context:

<!-- docs: context docs/examples/notes-cli -->
```requirement
If the person adds a note without a title, then the notes service shall refuse the request and name the title.
```

A request of `notes.add` with no `title`, refused, the title named. Which command and option that request is, and
how its refusal shows (exit 1, the reason on stderr), is the [CLI adapter's](adapters.md).
