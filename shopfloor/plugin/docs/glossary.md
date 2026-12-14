# Glossary

The plugin's own words, each in plain words, for when you meet one for the first time. [Concepts](concepts.md) says
more about each, with the files it lives in.

- **Bounded context**: a part of your product with its own code and its own spec, often one repository. Each job your
  product does is given to the context that does it. See [the product](concepts.md#the-product).
- **Controlled language**: strict plain English. A requirement line uses only the words and sentence shapes the
  grammar knows, so a tool can parse it to one meaning and check it against the other lines. See
  [writing requirements](writing-requirements.md).
- **Shop**: the repositories of one product, kept together, with the contexts it lists in its `shop.toml`. See
  [the layout file and the shop file](reference/layout.md).
- **Item**: a card of the backlog, one thing you want built, with the requirement lines it adds or changes. See
  [the work](concepts.md#the-work).
- **Batch**: a set of ready items built together on one branch and closed by one pull request. See
  [the work](concepts.md#the-work).
- **Ready**: said of an item that has passed the readiness check (its lines parse and clash with no other line) and
  waits in the queue to be built in a batch. `shop work ready` readies it.
- **Upstream**: another context of your product that this one depends on. You ask it for behaviour with a request
  instead of building it yourself. See [between contexts](concepts.md#between-contexts).
- **GF**: Grammatical Framework, the grammar engine that parses requirement lines, with its resource grammar library
  (RGL). `shop tools install` sets it up for you. See [getting started](getting-started.md).

The words below come in the order [the tutorial](tutorial.md) first uses them, before its first batch.

- **Outcome**: what a job leaves its actor with once it is done, the last part of a job statement ("so they can
  ..."); an operation's outcome is the kind of answer it gives (`done`, `returned`, `refused`, `passed`, `failed`).
- **Actor**: someone or something your product serves or that acts in it, such as "the writer" or "the person". See
  [product, job and trace](concepts.md#product-job-and-trace).
- **Capability**: one part of the behaviour of a context, kept as one file of requirement lines in
  `spec/capabilities/`. See [capability](concepts.md#capability).
- **Model**: the domain model, the shape of a context: its objects, their attributes and lifecycles, its aggregates,
  its services and operations, its use cases, its actors. See [domain model](concepts.md#domain-model).
- **Service**: what answers an actor's requests in one module of the model, with the operations it offers. See
  [service and operation](concepts.md#service-and-operation).
- **Spec**: a context's specification, its `spec/` folder: the model, the vocabulary, the capabilities and the
  decisions; also the `shop spec` commands that read and write it. See [the spec](concepts.md#the-spec).
- **Vocabulary**: the words a context's lines may use, each naming one element of its model, kept in
  `spec/vocabulary/`. See [vocabulary and packs](concepts.md#vocabulary-and-packs).
- **Job**: something an actor of your product wants done, written as one statement: `When <situation>, <actor> wants
  <motivation>, so they can <outcome>.` See [product, job and trace](concepts.md#product-job-and-trace).
- **Core**: the kind of subdomain that is what your product is for, the part worth building yourself; the other
  kinds are supporting and generic.
- **Subdomain**: a part of your product's domain that serves some of its jobs, of type core, supporting or generic;
  a bounded context addresses one or more of them.
- **Pack**: a ready-made set of words the plugin ships (`base`, `request`, `spec`, `time`) that a context imports so
  its lines can use them. See [vocabulary and packs](concepts.md#vocabulary-and-packs).
- **Quote**: your words, kept exactly as you wrote them, so an item can cite what you actually said. See
  [quote](concepts.md#quote).
- **Module**: one cohesive part of a context's model, with its own file in `spec/modules/` and its own vocabulary.
- **Narrator**: the actor a capability's scenarios are told for, written on the capability as `narrator: the person`.
- **Operation**: one thing an actor may ask of a service, with its parameters and the outcomes it can have. See
  [service and operation](concepts.md#service-and-operation).
- **Lifecycle**: the states an object of the model goes through, such as a note's status going from kept to removed.
- **Frame**: the sentence shape a verb of the vocabulary is used in, such as `<actor> adds <note>`, so the grammar
  knows what goes where.
- **Scenario**: an example written in Gherkin (Given, When, Then) that tests one requirement line; `shop features
  generate` writes them from the lines.

These are met after the first batch.

- **Directive**: a short-term direction you give the session in your own words ("from now on ..."), shown to every
  session while it is live until you promote it to a backlog item or drop it.
- **Design-decision**: one design choice, with why it was made and how it is held to, kept in `spec/decisions/`. See
  [decision](concepts.md#decision).
- **Record**: a dated report kept for good, such as an analysis, a design or a plan, in `.shop/records/`; never
  edited and never cited. See [record](concepts.md#record).
- **Retired**: gone for good, said of a requirement's id or a whole capability. A requirement's id is retired when
  its line changes: the changed line gets a new id and the old id goes to the capability's `retired:`. A capability
  is retired as a whole by a design-decision, its file kept with `status: retired`.

Next: [concepts](concepts.md), or back to [the docs' home](index.md).
