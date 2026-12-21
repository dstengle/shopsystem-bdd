"""The adapter of the port domain_models that asks the shop program: it runs `shop spec facts` on the folder shop.toml
gives the bounded context, and reads the facts it prints. Nothing of the program is imported.

The program is the one a context of the shop keeps (`plugin/scripts/shop`), else the one of $CLAUDE_PLUGIN_ROOT."""
import json
import os
import re
import subprocess
import sys
import tomllib
from pathlib import Path

from domain_models import DomainModel, Unreadable

FACT = re.compile(r"(\w+)\((.*)\)\.")
ATTRIBUTE = re.compile(r"attribute (.+) \((.+)\)")
TIMEOUT = 300


class ShopModels:
    def __init__(self, root):
        self.root = Path(root).resolve()

    def read(self, context):
        shop, folders = self._shop()
        if context not in folders:
            raise Unreadable("%s lists no such context" % (shop / "shop.toml"))
        return model(self._facts(self._program(shop, folders), shop / folders[context]))

    def _shop(self):
        """The folder of the shop the context folder is in, and {context name: its folder}."""
        for folder in (self.root, *self.root.parents):
            path = folder / "shop.toml"
            if path.is_file():
                try:
                    return folder, tomllib.loads(path.read_text(encoding="utf-8")).get("contexts", {})
                except ValueError as error:
                    raise Unreadable("%s: %s" % (path, error)) from error
        raise Unreadable("no shop.toml at or above %s" % self.root)

    @staticmethod
    def _program(shop, folders):
        places = [shop / folder / "plugin" for folder in folders.values()]
        if os.environ.get("CLAUDE_PLUGIN_ROOT"):
            places.append(Path(os.environ["CLAUDE_PLUGIN_ROOT"]))
        for place in places:
            program = place / "scripts" / "shop"
            if program.is_file():
                return program
        raise Unreadable("no shop program in the shop, nor in $CLAUDE_PLUGIN_ROOT")

    @staticmethod
    def _facts(program, folder):
        try:
            done = subprocess.run([sys.executable, str(program), "spec", "--root", str(folder), "facts"],
                                  stdin=subprocess.DEVNULL, capture_output=True, text=True, timeout=TIMEOUT)
        except subprocess.TimeoutExpired as error:
            raise Unreadable("the shop program did not end in %d seconds" % TIMEOUT) from error
        if done.returncode:
            raise Unreadable((done.stderr or done.stdout).strip())
        return done.stdout


def facts(text):
    """(predicate, arguments) of each fact printed."""
    for line in text.splitlines():
        found = FACT.fullmatch(line)
        if found:
            yield found.group(1), json.loads("[%s]" % found.group(2))


def model(text):
    """The DomainModel the facts of a context give; Unreadable when they name no bounded context: the shop program
    refuses neither a folder that holds none nor a model block that does not parse, it prints no facts of it."""
    objects, attributes, operations, refusable, here = set(), set(), set(), set(), ""
    for predicate, args in facts(text):
        if predicate == "here":
            here = args[0]
        elif predicate == "obj_module":
            objects.add(args[0])
        elif predicate == "operation":
            operations.add(args[0])
        elif predicate == "op_reason":
            refusable.add(args[0])
        elif predicate == "linearises" and (found := ATTRIBUTE.fullmatch(args[1])):
            attributes.update("%s.%s" % (kind, found.group(1)) for kind in found.group(2).split(", "))
    if not here:
        raise Unreadable("the shop program reads no bounded context in its folder (`shop spec check` there says why)")
    if not objects and not operations:
        raise Unreadable("it declares no object and no operation")
    return DomainModel(*map(frozenset, (objects, attributes, operations, refusable)))
