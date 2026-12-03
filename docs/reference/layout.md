# The layout file and the shop file

Where a bounded context keeps its files, and where a shop keeps its bounded contexts. Two small TOML files say it: a
context's layout file `context.toml`, and a shop's shop file `shop.toml`. Neither is needed: a repository with neither
is one bounded context in the default layout, as every release before 0.49 had it.

Every command of the plugin gets a context's paths from its layout, never from a path written in its code
(design-decision 0169). The commands below print what the plugin reads; their full entries are in
[the commands reference](commands.md).

## The context folder

A bounded context lives in its context folder: the folder that holds its layout file `context.toml` or its index file
`spec/index.md`. A command finds it from where it starts (the current directory, or `--root`): the nearest folder at
or above it that holds either file. The search stops at the top level of the git repository, the folder that holds
`.git`: it never climbs out of the repository into a folder above it. When no folder up to the top level holds either
file, the folder the command starts in is used.

Every command's `--root` defaults to the context folder found from the current directory, so a command run in any
subfolder of a context (`tests/scenarios/`, `spec/capabilities/`) works on that context.

## The layout file, `context.toml`

The layout file sits in the context folder and names the context's folders. It is TOML in UTF-8, with five optional
entries:

| entry | what it names | default |
|---|---|---|
| `spec` | the spec folder: `index.md`, `capabilities/`, `modules/`, `vocabulary/`, `decisions/`, `adapters/` | `"spec"` |
| `features` | the folder of the feature files `shop features generate` writes | `"features"` |
| `tests` | the tests folder, its `scenarios/` holding the scenario tests | `"tests"` |
| `code` | a list of the code folders | `["scripts"]` |
| `shop` | the shop folder: the backlog, batches, records, quotes, directives, requests and settings | `".shop"` |

Each folder is relative to the context folder; `code` is a list of one folder or more. An entry the file leaves out
takes its default, and a context folder with no layout file takes the default layout whole. A context whose spec is
kept in `requirements/` and whose code is in `src/` and `lib/`:

```toml
spec = "requirements"
code = ["src", "lib"]
```

A layout file out of that form is refused by every command that reads it, naming the file and what is wrong: it is
not UTF-8, it is not TOML, it has an entry the form does not know, a folder is not a relative folder (an absolute
path, an empty text, a number), or `code` is not a non-empty list of relative folders.

`shop work context keep --project` writes a layout file of the default layout, each entry written out, in the project
folder it founds.

### `shop work context paths`

Prints the folders of the bounded context of a context folder, one a line, each a path in the context folder: the
folders its layout file names, and the default layout's for each entry it leaves out. A context with two code folders
has two `code:` lines. `--context-folder` names the context folder; without it, the one found from `--root`, as above.

```console
$ shop work context paths
spec: /home/me/notes/spec
features: /home/me/notes/features
tests: /home/me/notes/tests
code: /home/me/notes/scripts
shop: /home/me/notes/.shop
```

### The skills' placeholders

The skills and agents name a context's folders by placeholders, never by fixed paths: `<spec>/`, `<features>/`,
`<tests>/` and `<shop>/` are the folders `shop work context paths` prints as `spec`, `features`, `tests` and `shop`.
So `<spec>/index.md` is the index file and `<shop>/backlog/` the backlog, wherever the layout file puts them.
`<scripts>/` is not the context's code: it is the plugin's own scripts folder, `<the skill's base
directory>/../../scripts/`, from which a skill runs `python3 <scripts>/shop ...`.

## The shop file, `shop.toml`

A shop is the repository its bounded contexts are kept in, and its shop folder is the repository's top level. A shop
that keeps more than one bounded context, each a project folder of its own (design-decision 0165), lists them in the
shop file `shop.toml` at the shop folder. It is TOML in UTF-8, with two optional entries:

- `contexts`: a table of each bounded context's context folder, relative to the shop folder, by the context's name;
- `record`: the name of one of those bounded contexts, the one whose shop folder keeps what the person says at the
  shop folder (design-decision 0167).

```toml
record = "shopfloor"

[contexts]
shopfloor = "shopfloor"
messaging = "messaging"
```

A shop file out of that form is refused by every command that reads it, naming the file: it is not UTF-8, it is not
TOML, it has an entry the form does not know, `contexts` is not a table of relative folders, or `record` is not a name.

A shop folder whose shop file lists a context folder holds no bounded context of its own: a command that needs a
context, run at the shop folder, is refused, naming the shop file, and tells you to locate one of its context folders.
Run it inside a context folder, or give it that folder's `--root`.

### The `record` key

`shop work quote` and `shop work directive` run at the shop folder keep the person's words in the shop folder of the
bounded context the shop file names as its `record`. Run inside a context folder, they keep them in that context's own.
With no `record`, they keep them at the folder they run in. A `record` that names no bounded context the shop file
lists is refused, naming the shop file.

### `shop work locate contexts`

Prints the context folder of each bounded context of the shop, one a line: every folder the shop file lists, in its
order; while it lists none, or there is no shop file, the shop folder itself, its one context folder. The shop folder
is the one `--shop-folder` names, else the top level of the git repository of `--root`.

```console
$ shop work locate contexts
/home/me/shop/shopfloor
/home/me/shop/messaging
```

### `shop work context keep --project`

`shop work context keep <id> --project <folder>` keeps a bounded context in the shop and founds it in a project folder
of its own, relative to the shop folder, in one commit. The shop file lists the folder under the context's name, the
last part of its id (it is written when there is none, keeping its `record`), and the project folder gets each of these
it does not hold already: `spec/index.md` naming the id, a layout file `context.toml` of the default layout,
`.shop/contexts.toml` keeping its own id, and `pytest.ini`. A project folder outside the shop folder is refused, naming
it, before anything is written.

```console
$ shop work context keep bounded-context/missingmass.io/shopsystem/messaging --project messaging
kept bounded-context/missingmass.io/shopsystem/messaging in messaging
```

## The layout rule of `shop tools check`

The plugin's own code keeps the rule the layout file needs: a file path of a context is got from the layout module,
`scripts/plumbing/layout.py`, and a file of the plugin from its home module, `scripts/plumbing/plugin_home.py`
(design-decision 0169). `shop tools check`, run with `--base` or with no paths, holds it over a change before ruff,
vulture and import-linter, under `== layout ==`: each layout path a line of the change adds to a Python file under
`scripts`, `hooks` or `tests` fails the check, printed as `<path>:<line>: layout path <text>`. A layout path is:

- a layout folder's name (`spec`, `features`, `tests`, `.shop`, `scripts`, `capabilities`, `modules`, `decisions` and
  the like) used as a path segment, joined with `/`, `os.path.join`, `Path(...)`, `joinpath` or `open`;
- a path text that opens with one, as `"spec/index.md"`;
- `__file__`, `Path.cwd()`, `os.getcwd()` or git's `--show-toplevel`, which only an entry point (a script with no
  `.py`) may use.

Only the lines the change adds are read, and the two path modules are left out. A test that needs a context's path
asks the layout for it (`layout.located(root).index`, `layout.default(root).capabilities`), and a new kind of path is
added to the layout module.

```console
$ shop tools check --base main
== layout ==
clean
```
