import re,glob,math,collections,sys
def load(f):
    S={}
    for sec in re.split(r'(?m)^(?=## \d)',open(f).read())[1:]:
        nr=int(re.match(r'## (\d+)',sec)[1])
        body=' '.join(l for l in sec.split('\n')[1:] if l.strip() and not re.match(r'\s*(\*\*\[|\*\*[^*]+\*\* |>|\||```|\*\*Das |#)',l))
        S[nr]=(body,[int(x) for x in re.findall(r'→\s*(\d+)',sec)])
    return S
def grams(t):
    w=re.findall(r'\w+',t.lower()); return {tuple(w[i:i+2]) for i in range(len(w)-1)}
res={}
for f in sorted(glob.glob('band*/manuskript*/akt*.md')):
    S=load(f); df=collections.Counter()
    for b,_ in S.values(): df.update(set(re.findall(r'\w{4,}',b.lower())))
    N=len(S)
    vec={}
    for n,(b,_) in S.items():
        c=collections.Counter(re.findall(r'\w{4,}',b.lower()))
        v={w:k*math.log(N/df[w]) for w,k in c.items()}
        l=math.sqrt(sum(x*x for x in v.values())) or 1
        vec[n]={w:x/l for w,x in v.items()}
    def reach(a):
        seen=set(); st=list(S[a][1])
        while st:
            x=st.pop()
            if x in S and x not in seen: seen.add(x); st+=S[x][1]
        return seen
    out=[]
    for a in S:
        for b in reach(a):
            if b==a: continue
            cos=sum(x*vec[b].get(w,0) for w,x in vec[a].items())
            ga,gb=grams(S[a][0]),grams(S[b][0])
            bg=len(ga&gb)/max(1,min(len(ga),len(gb)))
            if cos>.38 or bg>.18: out.append((round(bg,2),round(cos,2),a,b))
    if out: res[f]=sorted(out,reverse=True)
for f,o in res.items():
    print(f,len(o),len({x[3] for x in o}),' '.join(f'{a}>{b}:{bg}/{c}' for bg,c,a,b in o[:14]))

L=['# Arbeitsliste: wiederholte Abschnitte','',
'Maschinell ermittelt (02.01.2027). Ein Eintrag „B ← A“ heißt: Abschnitt B erzählt viel davon, was man in A schon gelesen hat. Geändert wird nur B.',
'„stark“ = deutlich dieselbe Szene, „prüfen“ = nur ähnlich, erst lesen. Überschriften, Auswahlen, Marken, Sprungziele und Namen bleiben.','']
T=collections.Counter()
for f,o in res.items():
    d=collections.defaultdict(list); strong=set()
    for bg,c,a,b in o:
        d[b].append(a)
        if bg>=.30 or c>=.48: strong.add(b)
    T['stark']+=len(strong); T['pruefen']+=len(d)-len(strong)
    print('STARK',f,len(strong),len(d)-len(strong))
    L+=[f'## {f} ({len(strong)} stark, {len(d)-len(strong)} prüfen)','']
    for title,ks in (('stark',sorted(strong)),('prüfen',sorted(set(d)-strong))):
        if ks: L+=[f'- [ ] {title}: '+'; '.join(f'{b} ← {", ".join(map(str,sorted(d[b])))}' for b in ks)]
    L+=['']
if '--liste' in sys.argv: open('../scifi-arbeit/arbeit/ARBEITSLISTE-WIEDERHOLUNGEN.md','w',encoding='utf-8').write('\n'.join(L))
print(T)
