import json,csv,numpy as np,matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt; from collections import Counter
O='gaia-nebula-labels'; N='PlanetaryNebula'; C=json.load(open('pn/cls.json')); W=[w for w in json.load(open('pn/pairs_u.json')) if w['l3'] or w['l4']]
R=list(csv.reader(open(O+'/known_nebulae.csv',encoding='utf8'))); h=R[0][:12]+['oxygen_and_hydrogen_lines_seen']; A=sorted(W,key=lambda w:({'T':0,'L':1,'P':2}[w['st'][-1]],w['name'])); assert len(A)==len(R)-1
rows=[]
for r,w in zip(R[1:],A): assert r[0]==w['name']; c=C.get(w['sid']); rows.append(r[:12]+['no spectrum looked at' if c is None else ('yes' if c[0] and c[1] else 'no')])
csv.writer(open(O+'/known_nebulae.csv','w',newline='',encoding='utf8')).writerows([h]+rows)
S=list(csv.reader(open(O+'/score_020.csv',encoding='utf8'))); fx={'WQ87784882 wiki':'M 2-29' ,'':''}; out=[S[0]]
from known import near
for r in S[1:]:
    k=r[6]
    for a in('HASH T','HASH L','HASH P'): k=k.replace(a,'nebula')
    if k.endswith('Gaia team symbiotic pick'): k='Gaia team: symbiotic star candidate'
    if k.endswith('wiki'): k='planetary nebula in Wikidata ('+k.split()[0][1:]+')'
    if r[0]=='4658602527502134144': k='SMP LMC 76 or 77 (nebula, Large Magellanic Cloud)'
    if r[0]=='5338668572545679232': k='IRAS 11015-5850 (symbiotic star, Mulato et al. 2026)'
    out.append(r[:6]+[k])
csv.writer(open(O+'/score_020.csv','w',newline='',encoding='utf8')).writerows(out); print(Counter(bool(r[6]) for r in out[1:]))
print([r for r in out if 'Wikidata' in r[6] or 'published list' in r[6]])
b=[w for w in W if C.get(w['sid']) and C[w['sid']][0] and C[w['sid']][1]]; bb=[w for w in b if w['l3'] and w['l4']]
print('both lines',len(b),'DR3',Counter(w['l3'] for w in b),'DR4',Counter(w['l4'] for w in b),'| both releases',len(bb),sum(w['l3']==N for w in bb),sum(w['l4']==N for w in bb))
