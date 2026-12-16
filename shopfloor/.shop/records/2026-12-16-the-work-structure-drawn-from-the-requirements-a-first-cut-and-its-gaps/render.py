"""Render the work structure as markdown with mermaid, from the model's objects (extract.py's JSON) and the vocabulary's definitions."""
import json, re, sys, pathlib
root, model = pathlib.Path(sys.argv[1]), json.load(open(sys.argv[2]))
defs = {}
for f in sorted((root / "spec/vocabulary").glob("*.md")):
    for m in re.finditer(r"^- \*\*(.+?)\*\* \(noun\) → object (.+?)\. (.+)$", f.read_text(), re.M):
        defs.setdefault(m.group(2), (m.group(3), f.stem))
def nid(name): return re.sub(r"[^a-z]", "_", name)
out = ["```mermaid", "flowchart LR"]
seen = set()
for name, o in model.items():
    if not o: continue
    out.append(f'  {nid(name)}["{name}"]')
for name, o in model.items():
    if not o: continue
    for verb, tgt, card in o["rels"]:
        if tgt == name or "derived" in card: continue
        key = (name, verb, tgt)
        if key in seen: continue
        seen.add(key)
        out.append(f'  {nid(name)} -- "{verb}" --> {nid(tgt)}')
out.append("```")
print("\n".join(out))
print()
for name, o in model.items():
    if not o or not o["life"]: continue
    print(f"### {name} lifecycle\n\n```mermaid\nstateDiagram-v2")
    for l in o["life"]:
        for step in l.split(":", 1)[1].split(";"):
            a, _, b = step.strip().partition(" → ")
            print(f"  {a.replace('-', '_')} --> {b.replace('-', '_')}")
    print("```\n")
print("| term | meaning (the vocabulary's) | module |\n|---|---|---|")
for name, o in model.items():
    d = defs.get(name)
    print(f"| {name} | {d[0] if d else '**no definition**'} | {o['module'] if o else '**not in the model**'} |")
