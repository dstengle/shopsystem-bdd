"""A review finding's `- item:` value (review-guarantees r18, i1428): the item's id, alone or with the item's title
after it in quotes as `work` labels an item (`b3 "Fix the parser"`, backlog_items' `label`), read as the id; any other
value is refused, within batch_findings' `_form`, as a reply outside the findings form (r17)."""
import re

import backlog_items
from plumbing.shop_files import Refused

LABELLED = re.compile(r'^(\S+)(?: "(?:[^"\\]|\\.)*")?$')


def item_of(value, rel):
    """The item id an `- item:` line's value `value` cites (None for `-`), the title after it left out."""
    if value is None:
        return None
    found = LABELLED.match(value)
    if not found or not backlog_items.is_item(found.group(1)):
        raise Refused('%s: the line %r is not `- item: <id>`, `- item: <id> "<title>"` or `- item: -`' % (
            rel, "- item: %s" % value))
    return found.group(1)
