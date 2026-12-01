"""`model forms` (capability design-model-check r55): every file form a bounded context keeps, with its path pattern
and the command that writes it, so that a session writes a file by its command and never copies one to learn its
form. `FRONTMATTER` is the one place that states, of each form with frontmatter, the kinds its `kind:` may say, the
type of its id under each and the fields it requires besides (b928): a command that writes such a file takes its kind
from here (`kind_of`). A form no command writes yet names the item of the plugin's backlog that will give it one, or says it is
written by hand; `model forms --check` refuses a form written by hand (design-model-check r324)."""
import json
import sys
from typing import NamedTuple

import spec_modules

SCRIPTS = ("work", "spec", "measure", "features", "migrate", "tools")


class Form(NamedTuple):
    name: str
    path: str
    writer: str

    @property
    def command(self):
        """The command line that writes the form (`work idea` as ["work", "idea"]), or None when none does yet."""
        words = self.writer.split()
        return words if words and words[0] in SCRIPTS else None

    @property
    def kind(self):
        """What writes the form: `command`, `item` (the plugin item that will give it one) or `hand`."""
        return "command" if self.command else "item" if self.writer.startswith("plugin item ") else "hand"


class Frontmatter(NamedTuple):
    kinds: dict         # {each kind its `kind:` may say: the type of its id then, the part before the first `/`}
    required: tuple     # the fields it holds besides `id:` and `kind:`


def _one(kind, *required):
    """The frontmatter of a form of one kind, its id's type that kind."""
    return Frontmatter({kind: kind}, tuple(required))


# an analysis and a design are history (C21): their ids are record/<path>/<name>
RECORD = Frontmatter({"analysis": "record", "design": "record", "measurement": "measurement",
                      "review-finding": "review-finding", "decision-argument": "decision-argument",
                      "observation": "observation", "initiative-archive": "initiative-archive"}, ("about",))
CAPABILITY = _one("capability", "title", "language")

# the kind of an adapter spec's index file, stated here so that an upgrade step reads it and loads no contract registry
ADAPTER = "adapter"

# the frontmatter of each form that has any, by the form's name in FORMS
FRONTMATTER = {
    "item": _one("item", "status", "provenance"),
    "batch plan": _one("batch", "status", "base", "forked_from", "branch"),
    "review record": _one("review", "batch", "pull_request", "head", "range", "result"),
    "defect": _one("defect", "batch", "item", "date"),
    "request": _one("request", "asker", "status", "turn"),
    "quote": _one("quote", "session", "message", "date"),
    "directive": _one("directive", "status", "date", "quote"),
    "record": RECORD,
    "batch measurement": Frontmatter({"measurement": "measurement"}, RECORD.required),
    "design record folder": Frontmatter({"design": "record"}, RECORD.required),
    "plan record folder": Frontmatter({"design": "record"}, RECORD.required),
    "design-decision": _one("design-decision", "summary", "status", "tier"),
    "capability": CAPABILITY,
    "universal conditions file": CAPABILITY,
    "domain model module": Frontmatter({"module": "module", "port": "module"}, ("imports",)),
    "vocabulary term": _one("vocabulary"),
    # a bounded context's own; an adapter spec's index says `adapter` and has no entry here: model_adapter checks it
    # under the adapter spec's own root
    "index file": _one("bounded-context", "title", "language"),
}


def kind_of(form):
    """The kind a command writes in a file of the form named `form`: the first the form names."""
    return next(iter(FRONTMATTER[form].kinds))


FORMS = [
    Form("item", ".shop/backlog/b<n>.md", "work idea"),
    Form("item's requirement line", ".shop/backlog/b<n>.md ## Requirements", "work line"),
    Form("item's chore", ".shop/backlog/b<n>.md ## Chore", "work chore"),
    Form("item's term bullet", ".shop/backlog/b<n>.md ## Requirements", "work line --term"),
    Form("requirement line in spec", "spec/capabilities/<name>.md ## Behaviour", "work batch start"),
    Form("batch plan", ".shop/batches/<n>/plan.md", "work batch start"),
    Form("review record", ".shop/batches/<n>/review-<k>.md", "work batch reviewed"),
    Form("defect", ".shop/batches/<n>/defect-<k>.md", "measure defect"),
    Form("batch measurement", ".shop/records/measurements/<date>-<batch>.md", "measure batch"),
    Form("request", ".shop/requests/q<n>.md", "work request"),
    Form("quote", ".shop/quotes/<n>.md", "work quote"),
    Form("directive", ".shop/directives/<n>.md", "work directive"),
    Form("design-decision", "spec/decisions/<nnnn>-<slug>.md", "work decision"),
    Form("decisions index", "spec/decisions/index.md", "spec decisions"),
    Form("rule catalogue", "grammar/rules.md", "spec rules --write"),
    Form("construct catalogue", "grammar/constructs.md", "spec constructs --write"),
    Form("catalogue entries", "grammar/catalogue-entries.toml", "spec catalogue entry"),
    Form("spec corpus block", "grammar/corpus/spec/<capability>.md", "work batch start"),
    Form("term pack", "spec/packs/<name>.md", "work line --pack"),
    Form("record", ".shop/records/<date>-<slug>.md", "work record"),
    Form("records index row", ".shop/records/README.md", "work record"),
    Form("feature", "features/<capability>.feature", "features generate"),
    Form("index file", "spec/index.md", "migrate init"),
    Form("universal conditions file", "spec/universal.md", "migrate init"),
    Form("records index", ".shop/records/README.md", "migrate init"),
    Form("plugin version", ".shop/plugin-version", "migrate upgrade"),
    Form("restated ids", "spec/restated.json", "migrate upgrade"),
    Form("capability", "spec/capabilities/<name>.md", "work line --capability"),
    Form("item's model lines", ".shop/backlog/b<n>.md ## Requirements ### <module> model",
         "work line --model"),
    Form("domain model module", spec_modules.FOLDER + "/<module>.md", "plugin item b398 (no command yet)"),
    Form("vocabulary term", "spec/vocabulary/<module>.md", "plugin item b398 (no command yet)"),
    Form("adapter contract", "spec/adapters/<port>.toml", "work line --expose"),
    Form("adapter contract's requirements", "spec/adapters/<port>.toml, each operation's requirements", "spec annotate"),
    Form("capability moves", "spec/moves.json", "migrate upgrade"),
    Form("universal condition", "spec/universal.md", "work line --universal"),
    Form("upstream entry", "spec/index.md ## Upstreams", "work line --upstream"),
    Form("given block", "spec/capabilities/<name>.md, a group's fenced given", "work line --given"),
    Form("observation", ".shop/records/observations.md ## <id>", "work observe"),
    Form("delivery settings", ".shop/delivery.toml", "work settings set"),
    Form("kept bounded contexts", ".shop/contexts.toml", "work context keep"),
    Form("product file", ".shop/product/product.toml", "spec product"),
    Form("design record folder", ".shop/records/<date>-<topic>/design.md", "work record --design"),
    Form("plan record folder", ".shop/records/<date>-<topic>/plan-<k>.md", "work record --plan"),
    Form("published contract", ".shop/contracts/<version>/contract.toml", "spec publish"),
    Form("obtained contract", "adapters/<name>/provider/<upstream's id path>/<version>/contract.toml", "spec obtain"),
    Form("adapter spec", "adapters/<name>/spec/index.md", "plugin item b976 (no command yet)"),
    Form("adapter decision", "adapters/<name>/adr/<nnnn>-<slug>.md", "plugin item b976 (no command yet)"),
    Form("capability of an adapter spec", "adapters/<name>/spec/capabilities/<name>.md",
         "plugin item b976 (no command yet)"),
    Form("driven port", spec_modules.FOLDER + "/<port>.md", "work line --port"),
]


def cmd_forms(args):
    """Each form on its line, `<name>  <path>  <writer>` in columns, a form with frontmatter with `kind: <a> | <b>`,
    the kinds its `kind:` may say, after them; with --json one object {"forms": [...],
    "frontmatter": [...]}, the second each form with frontmatter by its name, its kinds each with the type of its id,
    and the fields it requires besides id: and kind:; with --check each form written by hand named on stderr and exit
    1, else exit 0 and nothing printed."""
    if getattr(args, "check", False):
        hand = [form for form in FORMS if form.kind == "hand"]
        for form in hand:
            print("spec forms: %s (%s) is written by hand: give it a command, or name the plugin item that will"
                  % (form.name, form.path), file=sys.stderr)
        return 1 if hand else 0
    if args.json:
        print(json.dumps({"forms": [dict(form._asdict(), kind=form.kind) for form in FORMS],
                          "frontmatter": [dict(head._asdict(), form=name) for name, head in FRONTMATTER.items()]}))
        return 0
    name = max(len(f.name) for f in FORMS)
    path = max(len(f.path) for f in FORMS)
    writer = max(len(f.writer) for f in FORMS)
    for form in FORMS:
        kinds = "kind: " + " | ".join(FRONTMATTER[form.name].kinds) if form.name in FRONTMATTER else ""
        print(("%-*s  %-*s  %-*s  %s" % (name, form.name, path, form.path, writer, form.writer, kinds)).rstrip())
    return 0
