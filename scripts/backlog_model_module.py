"""The module an item's model lines go to (b387): a capability's `module:` in its file, or, for a capability new to the
context that a block of the item makes (`work line --capability`, b317), its block's `module:`, else its own name; and the model
file of a module that `spec/model/` does not hold yet, made by the lay (`made`, with the new capability's purpose as the
module's, of kind `port` when the block makes it a driven port, b701); the service the model declares in a module (`service`, b850)."""
from pathlib import Path

from backlog_items import Refused
from plumbing import shop_files
from upgrades.module_field import module_of


def _module(block):
    """A new capability's module: its block's `module:` when it has one, else its own name."""
    from backlog_section import NEW_FIELDS
    return dict(zip(NEW_FIELDS, block.new)).get("module") or block.capability


def new_block(blocks, capability):
    """The item's block that makes the capability `capability`, or None."""
    return next((b for b in blocks if getattr(b, "new", None) and b.capability == capability), None)


def module_block(blocks, module):
    """The item's block that makes a capability of the module `module`, or None."""
    return next((b for b in blocks if getattr(b, "new", None) and _module(b) == module), None)


def capability_module(root, capability, blocks=()):
    """The module of `capability`: its own name when a block of the item makes it, else its file's `module:` (refused
    when the file has none, or there is no such codified capability)."""
    if new_block(blocks, capability) is not None:
        return _module(new_block(blocks, capability))
    from backlog_section import capability_file
    data, _ = shop_files.frontmatter(capability_file(root, capability).read_text())
    if not module_of(data):
        raise Refused("work line: the capability %s names no module: its model lines have nowhere to go" % capability)
    return module_of(data)


def model_path(root, module):
    return Path(root) / "spec" / "model" / ("%s.md" % module)


def skeleton(root, module, purpose, kind="module"):
    """The model file of a new module in the model form (decision 0153): its frontmatter (its id `module/<context>/<x>`,
    its kind, no `module:`), title, purpose and an empty ```model block."""
    title = module.replace("-", " ").capitalize()
    return ("---\nid: module/%s/%s\nkind: %s\nimports: []\n---\n\n# %s\n\n## Purpose\n\n%s\n\n```model\n```\n"
            % (shop_files.context_path(root), module, kind, title, purpose))


def _field(blocks, module, name, default=""):
    from backlog_section import NEW_FIELDS
    block = module_block(blocks, module)
    return dict(zip(NEW_FIELDS, block.new)).get(name) or default if block is not None else default


def purpose_of(blocks, module):
    return _field(blocks, module, "purpose")


def kind_of(blocks, module):
    """The kind of the module a block of the item makes: `port` of a driven port (b701), else module."""
    return _field(blocks, module, "kind", "module")


def _skeleton(root, module, blocks):
    return skeleton(root, module, purpose_of(blocks, module), kind_of(blocks, module))


def made(root, module, blocks):
    """The model file of `module` made when there is none and a block of the item makes the capability of that name;
    True when it was made."""
    path = model_path(root, module)
    if path.is_file() or module_block(blocks, module) is None:
        return False
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(_skeleton(root, module, blocks))
    return True


def service(root, name, capability):
    """The service the model at `root` declares in the module `name`, the one named `capability` of several, else the
    first; with none `capability`."""
    import domain_model
    if root is None or not domain_model.exists(root):
        return capability
    try:
        services = domain_model.load(root).services
    except Refused:     # a model that does not read is spec check's to name, not the lay's
        return capability
    held = [s for s, found in services.items() if found.module == name]
    return capability if capability in held or not held else held[0]
