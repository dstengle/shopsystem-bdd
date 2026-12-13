"""Throwaway: the checks between an interface file and the domain model, the lines and the product."""
import re, sys, tomllib, pathlib
def model(root):
    ops, attrs, svc = {}, {}, None; obj = None; rel = {}
    for f in pathlib.Path(root, 'spec/modules').glob('*.md'):
        for l in f.read_text().splitlines():
            if m := re.match(r'service (.+)', l): svc, obj = m[1].strip(), None
            elif m := re.match(r'object (.+?)( kind of .*)?$', l): obj, svc = m[1].split('  ')[0].strip(), None; attrs.setdefault(obj, set())
            elif (m := re.match(r'\s+operation (.+?)\((.*?)\)\s*(?:outcomes: (.*))?', l)) and svc:
                ref = re.findall(r'refused: ([^|]+)', m[3] or ''); ops[f'{svc}.{m[1].strip()}'] = [r.strip() for r in ref]
            elif (m := re.match(r'\s+attributes: (.*)', l)) and obj:
                for part in m[1].split(';'):
                    for a in re.sub(r'\(.*?\)', '', part.split(':')[0]).split(','): attrs[obj].add(a.strip())
            elif (m := re.match(r'\s+relations: (.*)', l)) and obj:
                for r in m[1].split(';'):
                    if '→' in r:
                        for k in r.split('→')[1].split('|'): attrs[obj].add(re.sub(r'\(.*?\)', '', k).strip())
    return ops, attrs
def lines(root):
    return [l for f in pathlib.Path(root, 'spec/capabilities').glob('*.md') for l in f.read_text().splitlines() if l.startswith('- [r')]
def check(spec, root, services, products):
    ops, attrs = model(root); out = []; P = spec['places']; T = spec['tasks']
    jobs = tomllib.loads(pathlib.Path(root, '.shop/product/product.toml').read_text())['jobs'] if products else None
    for t, d in T.items():
        if jobs is None or d['job'] not in jobs: out.append(f"task {t}: job {d['job']!r} is not declared by a product")
        for o in d['uses']:
            if o not in ops: out.append(f'task {t}: no operation {o}')
            if not any(o in p['reads'] + p['offers'] for p in P.values()): out.append(f'task {t}: no place gives {o}')
    for j in jobs or ():
        if not any(d['job'] == j for d in T.values()): out.append(f'job {j}: no task')
    mine = {o for o in ops if o.split('.')[0] in services}
    for o in sorted(mine):
        if not any(o in d['uses'] for d in T.values()): out.append(f'operation {o}: no task')
    seen, todo = set(), [spec['interface']['entry']]
    while todo:
        p = todo.pop()
        if p in seen: continue
        seen.add(p); todo += [q for q in P[p]['leads'] if q in P]
        out += [f'place {p}: leads to no place {q}' for q in P[p]['leads'] if q not in P]
    out += [f'place {p}: not reached from the entry' for p in P if p not in seen]
    for p, d in P.items():
        for s in d['shows']:
            o, a = s.split('.', 1)
            if a not in attrs.get(o, ()): out.append(f'place {p}: {s} is nothing the model holds')
        if d['reads'] and 'empty' not in d.get('states', {}): out.append(f'place {p}: says nothing of empty')
        for o in d['offers'] + d['reads']:
            for r in ops.get(o, ()):
                if f'{o}/{r}' not in d.get('states', {}).get('refused', {}): out.append(f'place {p}: the refusal "{r}" of {o} has no showing')
            verb = o.split('.')[1].split()[0]; svc = o.split('.')[0]
            for l in lines(root):
                if l.startswith('- [r') and re.search(r'\] (If|While .* if) the \w+ %ss? ' % verb, l) and f'the {svc} service shall refuse' in l and not ops.get(o):
                    out.append(f'place {p}: {o} is refused by {l[2:7].strip()} but the model declares no refusal')
    return out
if __name__ == '__main__':
    f, root, services, prod = sys.argv[1:]
    spec = tomllib.loads(pathlib.Path(f).read_text())
    for x in check(spec, root, services.split(','), prod == 'product'): print(' -', x)
