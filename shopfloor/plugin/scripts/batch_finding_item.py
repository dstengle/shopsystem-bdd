"""A review finding's `- item:` value (review-guarantees r18, i1428): the item's id, alone or with the item's title
after it in quotes as `work` labels an item (`b3 "Fix the parser"`, backlog_items' `label`), read as the id; any other
value is a slip from the findings form (r19), told to batch_findings_form's slip taker."""
import re

import backlog_items

LABELLED = re.compile(r'^(\S+)(?: "(?:[^"\\]|\\.)*")?$')


def item_of(value, slip):
    """The item id an `- item:` line's value `value` cites (None for `-`), the title after it left out."""
    if value is None:
        return None
    found = LABELLED.match(value)
    if not found or not backlog_items.is_item(found.group(1)):
        slip('the line %r is not `- item: <id>`, `- item: <id> "<title>"` or `- item: -`' % ("- item: %s" % value))
        return None
    return found.group(1)
