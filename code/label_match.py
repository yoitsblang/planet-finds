import csv,json,io,zipfile,numpy as np,pickle; from collections import Counter
rd=lambda f:list(csv.DictReader(open('pn/'+f+'.csv')))
E={r['source_id']:r for r in csv.DictReader(io.TextIOWrapper(zipfile.ZipFile('dr4fix/fix.zip').open('gaia-dr4-known-issue-APMissingESPELS/ESPELS_ERRATUM.csv')))}
print('repair table',len(E),Counter(r['classlabel_espels'] for r in E.values()))
L={r['source_id']:r for r in rd('lab')}; print('in both tables',len(set(L)&set(E)))
kn=[r for r in rd('known') if r['qid'][0]=='H' and r['source_id'] and float(r['sep'])<1]; print('HASH with a Gaia star within 1 arcsec',len(kn),'different nebulae',len({r['qid'] for r in kn}),list(kn[0].items())[:8])
from scipy.spatial import cKDTree
A=rd('d3a')+rd('d3b')
def xyz(ra,de): ra,de=np.radians(ra),np.radians(de); return np.c_[np.cos(de)*np.cos(ra),np.cos(de)*np.sin(ra),np.sin(de)]
K=json.load(open('pn/K.json')); T3=cKDTree(xyz(np.array([float(r['ra']) for r in A]),np.array([float(r['dec']) for r in A])))
o=[]
for r in kn:
    k=K[r['qid']]; d,i=T3.query(xyz(np.array([k[1]]),np.array([k[2]])))
    a=A[i[0]] if d[0]<2*np.sin(np.radians(1/3600)/2) else None; s=r['source_id']; b=L.get(s) or (E[s] if s in E and E[s]['classlabel_espels'] else None)
    o.append(dict(qid=r['qid'],name=k[0],st=k[3],sid=s,sep=float(r['sep']),G=r['phot_g_mean_mag'],l3=a['classlabel_espels'] if a else '',p3=a['classprob_espels_pne'] if a else '',l4=b['classlabel_espels'] if b else '',p4=b['classprob_espels_pne'] if b else '',src='repair' if b is not None and s not in L else ('main' if b else '')))
json.dump(o,open('pn/pairs.json','w'))
N='PlanetaryNebula'
for nm,q in(('all',o),('HASH true',[x for x in o if x['st']=='HASH T'])):
    a=[x for x in q if x['l3']]; b=[x for x in q if x['l4']]; m=[x for x in q if x['l4'] and x['src']=='main']; c=[x for x in q if x['l3'] and x['l4']]
    print('\n',nm,'DR3 labelled',len(a),'right',sum(x['l3']==N for x in a),'| DR4 main',len(m),'right',sum(x['l4']==N for x in m),'| with repair',len(b),Counter(x['l4'] for x in b))
    print('  both',len(c),'DR3 right',sum(x['l3']==N for x in c),'DR4 right',sum(x['l4']==N for x in c),'lost',sum(x['l3']==N!=x['l4'] for x in c),'gained',sum(x['l4']==N!=x['l3'] for x in c))
    f=[x for x in q if x['l3']==N]; print('  fate of the ones DR3 had right',len(f),Counter(x['l4'] or 'no label' for x in f)); g=[x for x in q if x['l4']==N]; print('  DR4 right ones in DR3',Counter(x['l3'] or 'no label' for x in g))
