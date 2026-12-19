"""A line form given to `work line` in a requirement line's place (drafting r151-r154, i1744): the specification service's
compose (spec_compose_cli, as `spec compose` runs it) asked for its requirement over a temporary copy of the
specification with the item laid on it (spec_preview's `laid`), so that the item's own model lines and terms count as
the readiness bar counts them; `work line` then writes that requirement as one given as a sentence, and nothing of the
form is kept. A form compose refuses is refused as it refuses it, before anything is written."""
import argparse


def is_form(text):
    """Whether `text` is a line form, a JSON object, which no requirement line opens as."""
    return text is not None and text.lstrip().startswith("{")


def requirement(root, name, form):
    """The requirement the line form `form` composes with the item `name` laid into the specification."""
    import spec_compose_cli
    import spec_preview
    with spec_preview.laid(root, name) as copy:
        return spec_compose_cli.cmd(argparse.Namespace(root=copy, form=form, json=True)).content["requirement"]


def fill(args):
    """`work line`'s text, when it is the line form of a requirement line it adds or rewords, made that requirement."""
    if is_form(args.text) and not (args.into is args.retires is args.reword is None):
        args.text = requirement(args.root, args.name, args.text)
