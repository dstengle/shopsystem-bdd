import re,glob,json,os,math,random,collections,subprocess
T=os.environ['CLAUDE_JOB_DIR']+'/tmp/'
M={};O={};S={}
sec=lambda t,h:(re.search(r'^## '+h+r'\n+(.*?)(?=\n## |\n```|\Z)',t,re.S|re.M) or [0,''])[1].strip()
for f in sorted(glob.glob('spec/modules/*.md')):
    t=open(f).read();m=os.path.basename(f)[:-3];M[m]=dict(name=m,title=re.search(r'^# (.*)',t,re.M)[1],purpose=sec(t,'Purpose'),objects=[],services=[],others=[])
    for b in re.findall(r'```model\n(.*?)```',t,re.S):
        cur=None
        for l in b.split('\n'):
            q=re.match(r'object (.+?)(?: kind of (.+))?$',l)
            if q:
                n=q[1].strip();cur=O.setdefault(n,dict(name=n,module=m,kind='object',of=q[2] or '',attrs=[],moves=[],rels=[],reqs=[]))
                if n not in M[m]['objects']: M[m]['objects'].append(n)
                continue
            q=re.match(r'service (.+)$',l)
            if q:
                n=q[1].strip();cur=S.setdefault(n,dict(name=n,module=m,kind='service',ops=[]))
                if n not in M[m]['services']: M[m]['services'].append(n)
                continue
            q=re.match(r'(aggregate|graph|use case|actor) (.+)$',l)
            if q: M[m]['others'].append([q[1],q[2]]);cur=None;continue
            if not l.startswith(' ') or cur is None: continue
            l=l.strip()
            if cur['kind']=='object':
                if l.startswith('attributes:'):
                    for a in l[11:].split(';'):
                        k,_,v=a.strip().partition(':');cur['attrs'].append([k.strip(),[x.strip() for x in re.split(r'[|<]',v) if x.strip()]])
                elif l.startswith('lifecycle'):
                    for a in l.split(':',1)[1].split(';'):
                        x=[y.strip() for y in a.split('→')]
                        if len(x)==2: cur['moves'].append(x)
                elif l.startswith('relations:'):
                    for a in l[10:].split(';'):
                        q=re.match(r'\s*(.+?) → (.+?)(?: \(([^)]*)\))?\s*$',a)
                        if q:
                            for x in q[2].split('|'): cur['rels'].append([q[1],x.strip(),q[3] or ''])
            else:
                q=re.match(r'operation (.+?)\((.*?)\)(?: by (.+?))?\s*(?:outcomes: (.*))?$',l)
                if q:
                    o=q[4] or '';ref=(re.search(r'refused: (.*)',o) or [0,''])[1];give=(re.search(r'(?:done|returned) → ([^|]*)',o) or [0,''])[1].strip()
                    cur['ops'].append(dict(name=q[1],takes=[x.strip() for x in q[2].split(',') if x.strip()],gives=give,refuses=[x.strip() for x in ref.split(',') if x.strip()],reqs=[],derived=[]))
                elif l.startswith('outcomes:') and cur['ops']:
                    o=l;cur['ops'][-1]['refuses']=[x.strip() for x in (re.search(r'refused: (.*)',o) or [0,''])[1].split(',') if x.strip()]
W={}
for f in glob.glob('spec/vocabulary/*.md')+glob.glob('spec/modules/*.md'):
    for q in re.finditer(r'^- \*\*(.+?)\*\* \((.+?)\) → (\w+) (.+?)\. ?(.*)$',open(f).read(),re.M):
        W.setdefault((q[3],q[4]),[q[1],q[2],re.sub(r' ?(Plural|Forms|Frame|Redefines|This|Values)[^:]*:.*','',q[5]).strip()])
for n,o in O.items(): o['word']=(W.get(('object',n)) or ['','',''])[2]
for n,s in S.items():
    s['word']=(W.get(('service',n)) or W.get(('actor',n)) or ['','',''])[2]
    for p in s['ops']: p['word']=(W.get(('operation',n+'.'+p['name'])) or ['','',''])[2]
R={}
for f in glob.glob('spec/capabilities/*.md'):
    c=os.path.basename(f)[:-3]
    for q in re.finditer(r'^### \[(r\d+)\] (.*)\n(.+)',open(f).read(),re.M): R[c+'#'+q[1]]=[q[2],q[3]]
hold=collections.defaultdict(list)
for q in re.finditer(r'^op_holds\("spec/adapters/cli.toml", "(.+?)", "capability/[^"]*/([^/"]+#r\d+)"\)',open(T+'facts.txt').read(),re.M): hold[q[1]].append(q[2])
for n,s in S.items():
    for p in s['ops']: p['reqs']=[r for r in hold.get(n+'.'+p['name'],[]) if r in R]
names=sorted(O,key=len,reverse=True);rx=re.compile(r'\b('+'|'.join(re.escape(n) for n in names if len(n)>2)+r')(?:e?s)?\b')
for r,(ti,tx) in R.items():
    for n in dict.fromkeys(rx.findall(tx)): O[n]['reqs'].append(r)
for o in O.values(): o['used']=[]
for o in O.values():
    for ph,t,c in o['rels']:
        if t in O and [o['name'],ph] not in O[t]['used']: O[t]['used'].append([o['name'],ph])
random.seed(4)
for m in M.values():
    ob=m['objects'];S1=set(ob)
    deg={n:sum(1 for _,t,_ in O[n]['rels'] if t in S1)+sum(1 for a,_ in O[n]['used'] if a in S1)+len(O[n]['reqs'])/12+(6 if O[n]['moves'] else 0) for n in ob}
    m['objects']=sorted(ob,key=lambda n:-deg[n]);top=m['objects'][:15];E=[]
    for a in top:
        for ph,t,_ in O[a]['rels']:
            if t in top and t!=a and not any({a,t}=={x,y} for x,y,_ in E): E.append([a,t,ph])
            elif t in top and t!=a: 
                e=next(e for e in E if {a,t}=={e[0],e[1]}); 
                if e[0]==a and ph not in e[2] and e[2].count(',')<2: e[2]+=', '+ph
    if len(top)>1:
        P={n:[500+330*math.cos(6.283*i/len(top)),320+230*math.sin(6.283*i/len(top))] for i,n in enumerate(top)}
        for step in range(900):
            F={n:[0,0] for n in top}
            for i,a in enumerate(top):
                for b in top[i+1:]:
                    dx,dy=P[a][0]-P[b][0],(P[a][1]-P[b][1])*2.1;d=max(8,math.hypot(dx,dy));k=52000/d**2
                    F[a][0]+=dx/d*k;F[a][1]+=dy/d*k/1.6;F[b][0]-=dx/d*k;F[b][1]-=dy/d*k/1.6
            for a,b,_ in E:
                dx,dy=P[b][0]-P[a][0],P[b][1]-P[a][1];d=max(1,math.hypot(dx,dy));k=(d-190)*.022
                F[a][0]+=dx/d*k;F[a][1]+=dy/d*k;F[b][0]-=dx/d*k;F[b][1]-=dy/d*k
            c=max(.6,10*(1-step/900))
            for n in top:
                for j,(mid,lo,hi) in enumerate(((500,85,915),(320,30,610))):
                    P[n][j]=min(hi,max(lo,P[n][j]+max(-c,min(c,F[n][j]+(mid-P[n][j])*.004))))
        for _ in range(200):
            for i,a in enumerate(top):
                for b in top[i+1:]:
                    dx,dy=P[a][0]-P[b][0],P[a][1]-P[b][1]
                    if abs(dx)<168 and abs(dy)<46:
                        s=2 if dy>=0 else -2;P[a][1]=min(610,max(30,P[a][1]+s));P[b][1]=min(610,max(30,P[b][1]-s))
        m['map']=dict(nodes=[[n,round(P[n][0]),round(P[n][1])] for n in top],edges=E)
json.dump(dict(modules=M,objects=O,services=S,reqs=R),open(T+'sketch/src/model.json','w'),ensure_ascii=False)
print({k:(len(m['objects']),len(m['services'])) for k,m in M.items()},len(R),sum(1 for o in O.values() if o['word']),'objects with a word',sum(1 for o in O.values() if o['reqs']),'with rules');print(M['tracking']['objects'][:15]);print(os.path.getsize(T+'sketch/src/model.json'))
