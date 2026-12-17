"""An item's imports and retirements laid over a spec (b672, batches r132-r134), after its moves and before its model
lines are laid (backlog_model's `lay`).

The imports are backlog_import's. A model line's retirement takes the element (its header and members) out of the
fence of `spec/modules/<module>.md`, with each entry of any layer that means it (backlog_module_move's `means`) and
the element out of every aggregate holding it (backlog_retire_holds, r79); a term's
retirement takes its entry out of its layer, and is met when a model line retirement of the item took the entry
out with its element (b688); a module's retirement takes the module out (backlog_retire_module's `lay`, b898); a
capability's keeps it with status: retired (backlog_retire_capability's `lay`, b101)."""

import backlog_import
import backlog_model
import backlog_module_move
import backlog_module_move_lay as laid
import backlog_retire_capability
import backlog_retire_holds
import backlog_retire_module
import backlog_retire_operation
import spec_modules
from backlog_items import Refused
from plumbing import layout


def _wanted(retirement):
    """Whether an entry (word, ref) is one the retirement takes out."""
    if retirement.kind == "model line":
        return lambda w, r: bool(r) and backlog_module_move.means(retirement.what, r)
    word, _, ref = retirement.what.partition(" → ")
    return lambda w, r: (w, r) == (word, ref)


def _elemental(retirement, blocks):
    """Whether a model line retirement of the item takes the term's entry out with its element (b688), so that the
    term's retirement has nothing left to take out and is met."""
    ref = retirement.what.partition(" → ")[2]
    return any(r.kind == "model line" and backlog_module_move.means(r.what, ref)
               for r in getattr(blocks, "retirements", ()))


def _layers(into):
    return [p.stem for p in sorted(layout.located(into).vocabulary.glob("*.md"))]


def lay(into, blocks, files):
    """The item's imports and retirements laid over `into/spec`, each path changed added to `files`."""
    backlog_import.lay(into, blocks, files)
    for retirement in getattr(blocks, "retirements", ()):
        if retirement.kind == "module":
            backlog_retire_module.lay(into, retirement.what, files)
            continue
        if retirement.kind == "capability":
            backlog_retire_capability.lay(into, retirement, files)
            continue
        if retirement.kind == "model line" and backlog_retire_operation.named(retirement.what):
            if not backlog_retire_operation.lay(into, retirement, files):
                raise Refused("the module %s holds no model line %s to retire" % (retirement.module, retirement.what))
            layers = _layers(into)
        elif retirement.kind == "model line":
            path, lines, start, end = laid._body(into, retirement.module)
            body = lines[start:end]
            at = backlog_model._at(body, retirement.what)
            if at is None:
                raise Refused("the module %s holds no model line %s to retire" % (retirement.module, retirement.what))
            path.write_text("\n".join(lines[:start] + laid._cut(body, at, backlog_model._end(body, at)) +
                                      lines[end:]))
            files.append(spec_modules.rel(into, retirement.module))
            backlog_retire_holds.lay(into, retirement.what, files)     # no aggregate left holding it (r79)
            layers = _layers(into)
        else:
            layers = [retirement.module]
        taken = [layer for layer in layers if laid._out_of_layer(into, layer, _wanted(retirement))]
        if retirement.kind == "term" and not taken and not _elemental(retirement, blocks):
            raise Refused("the layer %s holds no term %s to retire" % (retirement.module, retirement.what))
        files += [laid._rel(into, layer) for layer in taken]
