# one row per nebula; what is a good way to find nebulae with DR4
import json,csv,numpy as np; from collections import Counter,defaultdict; from scipy.stats import binomtest
o=json.load(open('pn/pairs.json')); N='PlanetaryNebula'; D=defaultdict(list)
for x in o: D[x['qid']].append(x)
U=[]
for q,v in D.items(): v.sort(key=lambda x:(not x['l4'],x['sep'])); U.append(v[0])
seen=set(); W=[]
for x in sorted(U,key=lambda x:x['sep']):
    if x['sid'] in seen: continue
    seen.add(x['sid']); W.append(x)
print(len(o),'->',len(U),'->',len(W))
def rep(nm,q):
    a=[x for x in q if x['l3']]; b=[x for x in q if x['l4']]; c=[x for x in q if x['l3'] and x['l4']]; lo=sum(x['l3']==N!=x['l4'] for x in c); ga=sum(x['l4']==N!=x['l3'] for x in c)
    print('\n'+nm,'DR3',sum(x['l3']==N for x in a),'of',len(a),Counter(x['l3'] for x in a)); print('  DR4',sum(x['l4']==N for x in b),'of',len(b),Counter(x['l4'] for x in b),'main table only',sum(x['l4']==N for x in b if x['src']=='main'),'of',sum(x['src']=='main' for x in b))
    print('  both',len(c),'DR3',sum(x['l3']==N for x in c),'DR4',sum(x['l4']==N for x in c),'lost',lo,'gained',ga,'p',binomtest(ga,lo+ga,.5).pvalue if lo+ga else '')
    print('  fate of DR3 right',Counter(x['l4'] or 'no label' for x in q if x['l3']==N))
rep('all',W); rep('true',[x for x in W if x['st']=='HASH T']); rep('likely+possible',[x for x in W if x['st']!='HASH T'])
b=[x for x in W if x['l4'] and x['l4']!=N]; print('scores of the mislabelled',np.percentile([float(x['p4'] or 0) for x in b],[10,50,90]))
P=list(csv.DictReader(open('pn/d4pne.csv'))); print('DR4 with score>=.1',len(P),Counter(r['classlabel_espels'] or 'none' for r in P)); ks={x['sid']:x for x in W}
for t in(.1,.15,.2,.25,.3,.4,.5):
    S=[r for r in P if float(r['classprob_espels_pne'])>=t and r['classlabel_espels']!=N]; print('score >=',t,'other label:',len(S),'known nebulae',sum(r['source_id'] in ks for r in S))
json.dump(W,open('pn/pairs_u.json','w'))
