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

Next: [concepts](concepts.md), or back to [the docs' home](index.md).
