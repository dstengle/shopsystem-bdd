"""What cites a design-decision (product r148, i1698; decision 0219), found when it is superseded so that what was
built on it is reworked. Each is found by its citations, never listed apart:

- a requirement cites the design-decision that names it under `enforced_by`, the decision it enforces and stands on;
- a design-decision cites another that its `source` names (by its id, its path or its number);
- an item cites one that its `source` or its `decisions` names, or that its notes or its lines name, by its whole id (never a longer id
  that starts with it) or as `decision <nnnn>`
  (`decisions <nnnn>, <nnnn>`, `decisions <nnnn>-<nnnn>`);
- a use case cites one that its `cites` in the product file names (product_store's `use_cases`).

`cited(root, path)` gives them, each kind in the order of its files, for the decision at `path`."""
import re

import backlog_items
import product_store
from model_parse import as_list, decision_files
from plumbing import shop_files

REQUIREMENT = re.compile(r"[a-z0-9][a-z0-9-]*#r\d+")      # a requirement-tier enforcer; a check's is a test
NUMBERS = re.compile(r"\bdecisions? ((?:\d{4}(?:-\d{4})?)(?:(?:, | and |, and )\d{4}(?:-\d{4})?)*)")


def refs(root, path, data):
    """Every text that names the decision at `path`: its id, its path, its file's name and stem, its number."""
    found = {data.get("id"), path.relative_to(root).as_posix(), path.name, path.stem}
    number = re.match(r"(\d{4})-", path.name)
    return {r for r in found | ({number.group(1)} if number else set()) if r}


def numbers(text):
    """The decision numbers the text names as `decision <nnnn>`, in a list or a range of them."""
    out = set()
    for listed in NUMBERS.finditer(text):
        for part in re.split(r", and |, | and ", listed.group(1)):
            first, _, last = part.partition("-")
            out |= {"%04d" % n for n in range(int(first), int(last or first) + 1)}
    return out


def _item_cites(item, named, number):
    linked = {"design-decision/%s" % ident.rsplit("/", 1)[-1] for ident in named if ident.startswith("design-decision/")}
    if named & set(item.source) or linked & set(item.decisions):     # the second by `work link decision` (i1858)
        return True
    text = "\n".join(item.sections.values())
    return any(re.search(re.escape(ident) + r"(?![A-Za-z0-9-])", text)
               for ident in named if ident.startswith("design-decision/")) or \
        bool(number and number in numbers(text))


def cited(root, path):
    """{"requirements", "items", "use cases", "design-decisions"} citing the decision at `path`: requirement ids,
    item names, (use case id, its entry) pairs and design-decision ids."""
    data, _ = shop_files.frontmatter(shop_files.read(path, root))
    named = refs(root, path, data)
    number = next((r for r in named if re.fullmatch(r"\d{4}", r)), None)
    decisions = []
    for other in decision_files(root):
        if other == path:
            continue
        theirs, _ = shop_files.frontmatter(shop_files.read(other, root))
        if named & set(as_list(theirs.get("source"))) and theirs.get("id"):
            decisions.append(theirs["id"])
    items = [item.name for item in backlog_items.items(root) if _item_cites(item, named, number)]
    uses = [(ident, entry) for ident, entry in product_store.read(root).get("use_cases", {}).items()
            if named & set(entry.get("cites", []))]
    requirements = [r for r in as_list(data.get("enforced_by")) if REQUIREMENT.fullmatch(r)]
    return {"requirements": requirements, "items": items, "use cases": uses,
            "design-decisions": decisions}
