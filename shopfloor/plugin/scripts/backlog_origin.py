"""An item's origin (items r210-r231, i1878): the one thing it came from, under `origin:` in its header. It is a quote
(`quote-<n>`), a report (its issue's URL), a review finding (`batch-<n>/f<m>`), a batch (`batch-<n>`), an observation
(`observation/<context path>/<date>-<slug>`), a context request (`q<n>`), a job or a slice of the product (`job/<id>`,
`slice/<id>`) or another item (`i<n>`); never a record (design-decision/records-are-kept-never-cited). It is given by
`shop work idea --origin`, by `shop work link origin` while the item is open, or by the operation that writes the item
from something: a split, a report taken in, an accepted context request, a follow-up. The chain back from it is worked
out when the item is shown (`chain`) and never kept."""
import re

import backlog_note
from backlog_header import (
    BATCH,
    FINDING,
    ISSUE,
    ITEM,
    OBSERVATION,
    PRODUCT,
    QUOTE,
    REQUEST,
)
from backlog_items import Refused, commit, find, label
from plumbing import layout, shop_files

FORMS = ("quote-<n>, a report's issue URL, batch-<n>/f<m>, batch-<n>, observation/<id>, q<n>, job/<id>, slice/<id> or "
         "i<n>")


def _quote(root, text):
    import conversation_quote
    return conversation_quote.find(root, text).name


def _report(root, text):
    import backlog_reports
    backlog_reports.comments(root, text, "work")
    return text


def _review_finding(root, name):
    """The review finding `batch-<n>/f<m>`, as its batch's review keeps it, or None."""
    import batch_findings
    batch, fid = name.split("/")
    return next((f for review in batch_findings.reviews(root, batch) for f in review.findings if f.fid == fid), None)


def _finding(root, text):
    if _review_finding(root, text) is None:
        raise Refused("there is no review finding %s" % text)
    return text


def _batch(root, text):
    import batch_plan
    return batch_plan.find(root, text).name


def _observation(root, text):
    """The observation's whole id; `observation/<date>-<slug>` is taken for it too."""
    path = layout.of(root).records / "observations.md"
    kept = re.findall(r"(?m)^## (observation/\S+)$", shop_files.read(path, root)) if path.is_file() else []
    found = next((i for i in kept if text in (i, "observation/" + i.rsplit("/", 1)[-1])), None)
    if found is None:
        raise Refused("there is no observation %s" % text)
    return found


def _request(root, text):
    import request_moves
    return request_moves.path_of(root, text).stem


def _of_product(root, text):
    import product_store
    kind, ident = text.split("/", 1)
    held = product_store.read(root).get(kind + "s", {})
    if ident not in held and text not in held:
        raise Refused("there is no %s %s in the product" % (kind, text))
    return text


def _item(root, text):
    return find(root, text).name


FOUND = ((QUOTE, _quote), (ISSUE, _report), (FINDING, _finding), (BATCH, _batch), (OBSERVATION, _observation),
         (REQUEST, _request), (PRODUCT, _of_product), (ITEM, _item))


def reference(root, text):
    """The id an item's header names the origin `text` by; one that does not exist refused, naming it."""
    text = text.strip()
    for form, found in FOUND:
        if re.fullmatch(form, text):
            return found(root, text)
    raise Refused("there is no origin %r: an origin is %s" % (text, FORMS))


def link(root, name, text):
    """The open item with the origin `text`, in place of any it had (r221, r222); an item that does not exist (r225)
    or is not open (r223) refused, naming it, and an origin that does not exist refused, naming it (r224)."""
    item = find(root, name)
    backlog_note.refuse_closed(item, "work link origin")
    ident = reference(root, text)
    shop_files.refuse_task_branch(root)
    if item.origin != ident:
        item.origin = ident
        commit(root, item, "work link origin: %s to %s" % (label(item), ident))
    return item


def _before(root, ident, origin_of):
    """What the origin `ident` leads back to next: an item's own origin, the item a review finding cites, or None. One
    that is gone or does not read ends the chain, so that the item is still shown."""
    if re.fullmatch(ITEM, ident):
        return origin_of(ident)
    if re.fullmatch(FINDING, ident):
        try:
            return getattr(_review_finding(root, ident), "item", None)
        except Refused:
            return None
    return None


def chain(root, item, every):
    """The item's origin, then each thing it leads back to, in order, `every` the items of the backlog (r229-r231)."""
    kept = {i.name: i.origin for i in every} | {item.name: item.origin}
    return led_back(root, item.name, kept.get)


def led_back(root, name, origin_of):
    """The origin of the item `name`, then each thing it leads back to, in order, `origin_of(name)` the origin an item
    has or None; a chain that comes round to what it holds, or to the item, ends there, an origin that is the item
    itself still shown."""
    out, at = [], origin_of(name)
    while at and at not in out and (not out or at != name):
        out.append(at)
        at = _before(root, at, origin_of)
    return out


def shown(found, every):
    """The lines `work show` prints of a chain: the origin, `-` when there is none, and the chain when the origin
    leads back to more; an item by its label."""
    by_name = {i.name: i for i in every}
    said = [label(by_name[i]) if i in by_name else i for i in found]
    return ["  origin: %s" % (said[0] if said else "-")] + (["  chain: %s" % " <- ".join(said)] if len(said) > 1 else [])


def add_parser(what):
    """`work link origin`, on `work link`'s subcommands."""
    q = what.add_parser("origin", help="give an open item its origin, the one thing it came from, in place of any it had")
    q.add_argument("--item", required=True, help="the item, i<n>")
    q.add_argument("--origin", required=True, help="what it came from: %s" % FORMS)


def cmd_link(args):
    item = link(args.root, args.item, args.origin)
    print("%s has the origin %s" % (label(item), item.origin))
    return 0
