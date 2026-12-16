"""Pull the work-structure objects out of the spec's model blocks: their kinds, attributes, lifecycles and relations among each other."""
import re, sys, json, pathlib
root = pathlib.Path(sys.argv[1])
WANT = sys.argv[2].split(",")
objs = {}
for f in sorted((root / "spec/modules").glob("*.md")):
    text = f.read_text()
    for block in re.findall(r"```model\n(.*?)```", text, re.S):
        cur = None
        for line in block.splitlines():
            m = re.match(r"object (.+?)(?: kind of (.+))?$", line)
            if m:
                cur = objs.setdefault(m.group(1), {"kind": m.group(2), "module": f.stem, "attrs": [], "life": [], "rels": []})
                continue
            if cur is None or not line.startswith("  "):
                cur = None if not line.startswith("  ") else cur
                continue
            s = line.strip()
            if s.startswith("attributes:"):
                cur["attrs"].append(s[len("attributes:"):].strip())
            elif s.startswith("lifecycle"):
                cur["life"].append(s)
            elif s.startswith("relations:"):
                for part in s[len("relations:"):].split(";"):
                    m2 = re.match(r"\s*(.+?) → (.+?) \((.+?)\)\s*$", part)
                    if m2:
                        for tgt in m2.group(2).split(" | "):
                            cur["rels"].append((m2.group(1), tgt.strip(), m2.group(3)))
out = {}
for w in WANT:
    o = objs.get(w)
    if not o:
        out[w] = None
        continue
    out[w] = {"kind": o["kind"], "module": o["module"], "attrs": o["attrs"], "life": o["life"],
              "rels": [r for r in o["rels"] if r[1] in WANT]}
json.dump(out, sys.stdout, indent=1, ensure_ascii=False)
