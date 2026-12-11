"""What share of agent spend goes to reading help. Reads every Claude Code transcript (.jsonl) under the given
project folders, main sessions and subagents alike, and for each Bash call that asks for help (--help, -h) prices:
- carry: the help text written to the cache once and read again by every later request of that transcript;
- turn: the whole cost of the request that issued the call, when every tool call of that request was a help call
  (a turn spent only on help).
Prints totals by role kind (main session, subagent, claude -p program agent) and by help target.
Usage: python3 helpcost.py <project folder> [...]"""
import json
import os
import re
import sys
from collections import defaultdict

PRICES = {"claude-opus-5-5": (4.0, 20.0, 0.20), "claude-opus-5": (5.0, 25.0, 0.50), "claude-opus-4-8": (5.0, 25.0, 0.50),
          "claude-opus-4-7": (5.0, 25.0, 0.50), "claude-opus-4-6": (5.0, 25.0, 0.50),
          "claude-sonnet-5-5": (2.0, 10.0, 0.20), "claude-sonnet-5": (2.0, 10.0, 0.20),
          "claude-sonnet-4-6": (3.0, 15.0, 0.30), "claude-haiku-5-5": (0.10, 0.50, 0.01),
          "claude-haiku-4-5": (1.0, 5.0, 0.10)}
HELP = re.compile(r"(?:^|[\s;&|])--help(?:$|[\s;&|)\"'])")
TARGET = re.compile(r"(shop(?:\.py)?\s+(?:--root\s+\S+\s+)?\w+(?:\s+(?:--root\s+\S+\s+)?[a-z][\w-]*)?(?:\s+[a-z][\w-]*)?|claude|pytest|gh\s+\w+(?:\s+\w+)?|git\s+\w+)")
CHARS_PER_TOKEN = 3.6


def price(model):
    for k, v in PRICES.items():
        if model and model.startswith(k):
            return v
    return PRICES["claude-opus-5-5"]


def cost(usage, model):
    i, o, r = price(model)
    cc = usage.get("cache_creation") or {}
    w5, w1 = cc.get("ephemeral_5m_input_tokens"), cc.get("ephemeral_1h_input_tokens")
    if w5 is None and w1 is None:
        w5, w1 = usage.get("cache_creation_input_tokens", 0), 0
    return (usage.get("input_tokens", 0) * i + (w5 or 0) * i * 1.25 + (w1 or 0) * i * 2.0
            + usage.get("cache_read_input_tokens", 0) * r + usage.get("output_tokens", 0) * o) / 1e6


def text_of(content):
    if isinstance(content, str):
        return content
    if isinstance(content, list):
        return "".join(c.get("text", "") if isinstance(c, dict) else str(c) for c in content)
    return ""


def target(cmd):
    m = TARGET.search(cmd.split("--help")[0].split(" -h")[0][-200:])
    t = m.group(1) if m else "other"
    t = re.sub(r"--root\s+\S+\s+", "", t)
    return re.sub(r"\s+", " ", t.replace("shop.py", "shop")).strip()


def kind(path):
    if "/subagents/" in path:
        return "subagent"
    if "--shop-scratch-" in path or "scratchpad" in path:
        return "claude -p program agent"
    return "main session"


def one(path, totals, targets):
    requests, order, helpcalls, results = {}, [], {}, {}
    with open(path, errors="replace") as f:
        for n, line in enumerate(f):
            try:
                rec = json.loads(line)
            except ValueError:
                continue
            msg = rec.get("message") or {}
            if rec.get("type") == "assistant" and msg.get("usage"):
                mid = msg.get("id") or ("line%d" % n)
                if mid not in requests:
                    order.append(mid)
                    requests[mid] = {"pos": n, "usage": msg["usage"], "model": msg.get("model"), "tools": []}
                requests[mid]["usage"] = msg["usage"]
                for c in msg.get("content") or []:
                    if isinstance(c, dict) and c.get("type") == "tool_use":
                        cmd = (c.get("input") or {}).get("command", "") if c.get("name") == "Bash" else ""
                        is_help = bool(cmd and HELP.search(cmd))
                        requests[mid]["tools"].append(is_help)
                        if is_help:
                            helpcalls[c.get("id")] = (mid, cmd)
            if rec.get("type") == "user":
                for c in msg.get("content") or [] if isinstance(msg.get("content"), list) else []:
                    if isinstance(c, dict) and c.get("type") == "tool_result" and c.get("tool_use_id") in helpcalls:
                        results[c["tool_use_id"]] = (n, len(text_of(c.get("content"))))
    k = kind(path)
    total = sum(cost(requests[m]["usage"], requests[m]["model"]) for m in order)
    totals[k]["total"] += total
    totals[k]["transcripts"] += 1
    turned = set()
    for tid, (mid, cmd) in helpcalls.items():
        if tid not in results:
            continue
        pos, chars = results[tid]
        later = [m for m in order if requests[m]["pos"] > pos]
        toks = chars / CHARS_PER_TOKEN
        if later:
            first = requests[later[0]]
            i, _, r = price(first["model"])
            carry = toks * i * 1.25 / 1e6 + toks * r / 1e6 * (len(later) - 1)
        else:
            carry = 0.0
        turn = 0.0
        req = requests[mid]
        if mid not in turned and req["tools"] and all(req["tools"]):
            turned.add(mid)
            turn = cost(req["usage"], req["model"])
        totals[k]["carry"] += carry
        totals[k]["turn"] += turn
        totals[k]["calls"] += 1
        t = targets[target(cmd)]
        t["calls"] += 1
        t["carry"] += carry
        t["turn"] += turn
        t["chars"] += chars


def main(folders):
    totals = defaultdict(lambda: defaultdict(float))
    targets = defaultdict(lambda: defaultdict(float))
    for folder in folders:
        for root, _, files in os.walk(folder):
            for name in files:
                if name.endswith(".jsonl") and name != "journal.jsonl":
                    one(os.path.join(root, name), totals, targets)
    grand = defaultdict(float)
    print("| who | transcripts | spend | help calls | carry | help-only turns | help share (carry / with turns) |")
    print("|---|---|---|---|---|---|---|")
    for k, v in sorted(totals.items()):
        for f in ("total", "carry", "turn", "calls", "transcripts"):
            grand[f] += v[f]
        print("| %s | %d | $%.2f | %d | $%.2f | $%.2f | %.2f%% / %.2f%% |" % (
            k, v["transcripts"], v["total"], v["calls"], v["carry"], v["turn"],
            100 * v["carry"] / v["total"] if v["total"] else 0, 100 * (v["carry"] + v["turn"]) / v["total"] if v["total"] else 0))
    g = grand
    print("| **all** | %d | $%.2f | %d | $%.2f | $%.2f | %.2f%% / %.2f%% |" % (
        g["transcripts"], g["total"], g["calls"], g["carry"], g["turn"], 100 * g["carry"] / g["total"],
        100 * (g["carry"] + g["turn"]) / g["total"]))
    print()
    print("| help of | calls | mean chars | carry | help-only turns |")
    print("|---|---|---|---|---|")
    for t, v in sorted(targets.items(), key=lambda kv: -(kv[1]["carry"] + kv[1]["turn"]))[:20]:
        print("| %s | %d | %d | $%.2f | $%.2f |" % (t, v["calls"], v["chars"] / v["calls"], v["carry"], v["turn"]))


if __name__ == "__main__":
    main(sys.argv[1:])
