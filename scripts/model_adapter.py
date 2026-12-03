"""An adapter spec in `spec check` (b540, checking r84-r87; decisions 0123, 0124, 0117): a spec whose spec/index.md
says `kind: adapter`, kept nested in its bounded context's spec at `adapters/<name>/`, so that its parent is the spec
two folders up. Its id conforms to the adapter spec id form, the parent's id followed by `/adapter/<name>` (`path`:
the id's path after `bounded-context/`, else a file problem naming the id), its `<name>` the folder that keeps it
(b595, checking r92, else a file problem naming the id); each id under its `realises:` is a live requirement
`<capability>#r<n>` of the parent's spec (`unrealised`); each provider under its `providers:`
(`<bounded context id>[@<version>]`) has its contract held, as the contract registry's adapter keeps one `spec obtain`
registers for the adapter spec (contract_registry's `held`, b735), any version when none is named, a version that does not conform
to the version form (contract_publish's `VERSION`) a file problem naming it, never matched as a pattern (b595,
checking r93) (`uncontracted`), and each contract so held conforms to the contract form (contract_form's `problems`),
else a file problem naming its file (b621, checking r182) (`unformed`); adapter_provider's problems of its
providers' words and assumed descriptions (b550); adapter_uses' problems of the provider operations each port operation it realises uses (b637). Its `adr/`, the adapter decisions, is accepted as it is; nothing here reads it further."""
import re
from pathlib import Path

import adapter_provider
import adapter_uses
import contract_form
import contract_publish
import contract_registry
import model_forms
import spec_read
from model_parse import as_list, frontmatter
from plumbing import layout

KIND = model_forms.ADAPTER
NAME = r"[a-z0-9]+(?:-[a-z0-9]+)*"
CONTEXT_PATH = rf"{NAME}(?:\.{NAME})*/{NAME}/{NAME}"     # <owner>/<product>/<context name>; the owner may be a domain
REQ = re.compile(r"^(?P<cap>[a-z0-9]+(?:-[a-z0-9]+)*)#(?P<r>r[1-9]\d*)$")
PROVIDER = re.compile(rf"^(?P<id>bounded-context/{CONTEXT_PATH})(?:@(?P<version>\S+))?$")


def parent(root):
    """The folder of the bounded context whose spec holds the adapter spec at `root`, two folders up from `root` as it
    resolves: a relative root (`.`, `..`, a symlink) reads as the whole path (b619)."""
    return Path(root).resolve().parent.parent


def parent_id(root):
    """The id of the bounded context whose spec holds `root` at `adapters/<name>/`, or None."""
    index = layout.located(parent(root)).index
    if Path(root).resolve().parent.name != "adapters" or not index.is_file():
        return None
    found = frontmatter(index.read_text())[0].get("id")
    return str(found) if found else None


def path(root, data, ident, problems):
    """The context path of the id `ident` of spec/index.md's frontmatter `data`, or None with its problem added: a
    bounded context's `bounded-context/<owner>/<product>/<context name>`, an adapter spec's its parent's id followed
    by `/adapter/<name>` (its parent's form when no parent spec holds it); an adapter spec's own problems added."""
    ident = str(ident)
    if str(data.get("kind", "")).strip() != KIND:
        m = re.fullmatch(rf"bounded-context/({CONTEXT_PATH})", ident)
        if not m:
            problems.append(f"spec/index.md: id {ident!r} is not bounded-context/<owner>/<product>/<context name>")
        return m and m.group(1)
    root = Path(root).resolve()
    within = parent_id(root)
    head = re.escape(within) if within else rf"bounded-context/{CONTEXT_PATH}"
    if not re.fullmatch(rf"{head}/adapter/{NAME}", ident):
        problems.append(f"spec/index.md: id {ident!r} does not conform to the adapter spec id form "
                        f"{within or 'bounded-context/<owner>/<product>/<context name>'}/adapter/<name>")
        return None
    if not ident.endswith("/adapter/" + root.name):
        problems.append(f"spec/index.md: id {ident!r} does not match the adapter spec: it names no folder "
                        f"adapters/{ident.rpartition('/')[2]}/, the adapter spec is kept at adapters/{root.name}/")
        return None
    providers = as_list(data.get("providers"))
    problems.extend(unrealised(root, as_list(data.get("realises"))) + uncontracted(root, providers)
                    + unformed(root, providers) + adapter_provider.problems(root) + adapter_uses.problems(root))
    return ident.partition("/")[2]


def unrealised(root, ids):
    """A problem for each id under `realises:` that names no live requirement of the parent's spec."""
    spec = layout.located(parent(root)).capabilities
    out = []
    for ident in ids:
        m = REQ.match(str(ident).strip())
        if not m:
            out.append(f"spec/index.md: realises {ident!r}, which is not <capability>#r<n>")
            continue
        file = spec / f"{m.group('cap')}.md"
        live = {q.id for g in spec_read.capability(file).groups for q in g.requirements} if file.is_file() else set()
        if m.group("r") not in live:
            out.append(f"spec/index.md: realises the requirement id {ident}, which no requirement has")
    return out


def uncontracted(root, providers):
    """A problem for each provider under `providers:` whose contract the adapter spec does not hold."""
    out = []
    for given in providers:
        m = PROVIDER.match(str(given).strip())
        if not m:
            out.append(f"spec/index.md: the provider {given!r} is not <bounded context id>[@<version>]")
            continue
        if m.group("version") and not contract_publish.VERSION.fullmatch(m.group("version")):
            out.append(f"spec/index.md: the provider {m.group('id')} has the version {m.group('version')!r}, which "
                       "does not conform to the version form")
            continue
        if not contract_registry.held(root, m.group("id"), m.group("version")):
            at = f" at {m.group('version')}" if m.group("version") else ""
            out.append(f"spec/index.md: the provider {m.group('id')} has no contract the adapter spec holds{at}")
    return out


def unformed(root, providers):
    """A problem, naming the contract's file, for each contract held for a provider under `providers:` (at the
    version it names, or any) and each thing that keeps it from conforming to the contract form."""
    out = {}        # by file: two entries of one provider may hold the same contract
    for given in providers:
        m = PROVIDER.match(str(given).strip())
        version = m and m.group("version")
        if not m or version and not contract_publish.VERSION.fullmatch(version):
            continue
        for path in contract_registry.held(root, m.group("id"), version):
            where = path.relative_to(root).as_posix()
            out[where] = [f"{where}: {problem}" for problem in contract_form.problems(path.read_bytes())]
    return [problem for found in out.values() for problem in found]
