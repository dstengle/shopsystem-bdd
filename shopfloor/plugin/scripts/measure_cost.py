"""The price of a request (capability telemetry; workflow simplification plan 7, D5): a dated table of each model's
input, output and cache-read price in dollars per million tokens, `.shop/delivery.toml`'s `[prices."<model>"]` over
it, cache writes priced by their time to live, and a model with a second rate for a long prompt priced by it. A
transcript carries tokens and the model, never dollars: a request of a model with no price (an Opus 4 before 4.6,
or a Sonnet 4 or Haiku 4 other than 4.6 and 4.5, which the table does not state) costs None and is named, never
guessed (0018). Standard library only."""
import re

import batch_git
from plumbing.shop_files import Refused as WorkRefused
from plumbing.transcripts import Refused, number

AS_OF = "2026-10-06"
PRICES = {
    "claude-opus-5-6": (4.0, 20.0, 0.20),     # added 2026-12-21, as Claude Code's own cost of its sessions gives it
    "claude-opus-5-5": (4.0, 20.0, 0.20), "claude-opus-5": (5.0, 25.0, 0.50),
    "claude-opus-4-8": (5.0, 25.0, 0.50), "claude-opus-4-7": (5.0, 25.0, 0.50), "claude-opus-4-6": (5.0, 25.0, 0.50),
    "claude-sonnet-5-5": (2.0, 10.0, 0.20), "claude-sonnet-5": (2.0, 10.0, 0.20), "claude-sonnet-4-6": (3.0, 15.0, 0.30),
    "claude-haiku-5-5": (0.10, 0.50, 0.01), "claude-haiku-4-5": (1.0, 5.0, 0.10),
    "claude-fable-5-1": (10.0, 50.0, 0.25), "claude-fable-5": (10.0, 50.0, 1.00),
}
# {model key: (prompt tokens, price)}: a request whose prompt (new input, cache writes and reads) is over that many
# tokens is priced so, when the table's price of the key is its own (an override of the key sets both).
LONG = {"claude-haiku-5-5": (100_000, (0.50, 2.50, 0.05))}
DATED = re.compile(r"-\d{8}\Z")      # the date after a model's name in its dated id
WRITE_5M = 1.25
WRITE_1H = 2.0
FIELDS = ("input", "output", "cache_read")
TOKENS = ("input_tokens", "cache_write_5m_tokens", "cache_write_1h_tokens", "cache_read_tokens", "output_tokens")

# The token kinds a measurement sums, and a time span in words.
KINDS = ("output_tokens", "new_input_tokens", "cache_read_tokens")


def duration(seconds):
    """'1 hour 45 minutes', '12 minutes', '30 seconds'."""
    hours, rest = divmod(round(seconds), 3600)
    minutes, secs = divmod(rest, 60)
    parts = []
    if hours:
        parts.append("%d hour%s" % (hours, "" if hours == 1 else "s"))
    if minutes:
        parts.append("%d minute%s" % (minutes, "" if minutes == 1 else "s"))
    if secs or not parts:
        parts.append("%d second%s" % (secs, "" if secs == 1 else "s"))
    return " ".join(parts)


def prices(root):
    """PRICES with `.shop/delivery.toml`'s `[prices."<model>"]` over it: by the delivery settings form, each a table of
    `input`, `output` and `cache_read`, finite numbers of 0 or more, all three and nothing else. Other keys, and a value
    that is no number or is under 0, are refused here, naming the key; `work settings set` refuses one not finite."""
    try:
        given = batch_git.delivery(root).get("prices", {})
    except WorkRefused as why:
        raise Refused(str(why)) from None
    if not isinstance(given, dict):
        raise Refused(".shop/delivery.toml: prices is not a table of models")
    table = dict(PRICES)
    for model, entry in given.items():
        where = ".shop/delivery.toml: prices.%s" % model
        if not isinstance(entry, dict) or set(entry) != set(FIELDS):
            raise Refused("%s is not a table of exactly %s" % (where, ", ".join(FIELDS)))
        for key in FIELDS:
            if not number(entry[key]) or entry[key] < 0:
                raise Refused("%s.%s %r is not a number of 0 or more" % (where, key, entry[key]))
        table[model] = tuple(float(entry[k]) for k in FIELDS)
    return table


def price_of(model, table, prompt=0):
    """The price of `model` for a prompt of `prompt` tokens: that of the key it is, else of the key it is a dated id of
    (the key and `-<yyyymmdd>`), its LONG rate over that key's prompt, or None: a further version of a key
    (claude-opus-5-9 of claude-opus-5) is another model, never priced as it (measurement r38, i1833)."""
    key = model if model in table else DATED.sub("", model or "")
    if key not in table:
        return None
    tier = LONG.get(key)
    if tier and prompt > tier[0] and table[key] == PRICES.get(key):
        return tier[1]
    return table[key]


def cost(request, table):
    """The request's cost in dollars, unrounded: 0 for a request with no tokens, whatever its model; None for one of a
    model with no price."""
    if not any(getattr(request, k) for k in TOKENS):
        return 0.0
    prompt = (request.input_tokens + request.cache_write_5m_tokens + request.cache_write_1h_tokens
              + request.cache_read_tokens)
    price = price_of(request.model, table, prompt)
    if price is None:
        return None
    given, out, read = price
    return (request.input_tokens * given + request.cache_write_5m_tokens * given * WRITE_5M
            + request.cache_write_1h_tokens * given * WRITE_1H + request.cache_read_tokens * read
            + request.output_tokens * out) / 1_000_000
