# which pairs could no older Gaia list hold? DR3 and DR2 rows around each host with a partner
import json,sys,os,time,csv; sys.path[:0]=['F:/Clusters','F:/Clusters/partner']; os.chdir('F:/Clusters'); import ajob,numpy as np; from hpx import ang2pix
from concurrent.futures import ThreadPoolExecutor as TP
O=json.load(open('partner/pairs.json')); M=34359738368; hosts={o['host']:(o['ra'],o['dec']) for o in O}; P=set(); a=np.linspace(0,2*np.pi,24,endpoint=False)
for ra,de in hosts.values():
    R=np.r_[0,np.full(24,6.5)]/3600; A=np.r_[0,a]; P|=set(ang2pix(ra+R*np.sin(A)/np.cos(np.radians(de)),de+R*np.cos(A)).tolist())
P=np.array(sorted(P)); S=np.split(P,np.nonzero(np.diff(P)!=1)[0]+1); S=[(int(s[0]),int(s[-1])+1) for s in S]; C=[S[i:i+250] for i in range(0,len(S),250)]; print(len(hosts),'hosts',len(S),'ranges',len(C),'queries per release',flush=True)
def go(z):
    rel,k=z; n=f'pd{rel}_{k}'
    if os.path.exists(f'pn/{n}.csv'): return
    q=f"select source_id,ra,dec,parallax,parallax_error,pmra,pmdec,phot_g_mean_mag as g,astrometric_params_solved as sol from gaiadr{rel}.gaia_source where "+' or '.join(f'(source_id>={x*M} and source_id<{y*M})' for x,y in C[k])
    for t in range(3):
        try: ajob.run(n,q,wait=120)
        except Exception as e: print(n,repr(e)[:100],flush=True); time.sleep(6); continue
        if os.path.exists(f'pn/{n}.csv'): return
with TP(2) as ex: list(ex.map(go,[(r,k) for r in(3,2) for k in range(len(C))]))
f=lambda x: float(x) if x else np.nan
for rel,ep in((3,2016.),(2,2015.5)):
    R=[r for k in range(len(C)) for r in csv.DictReader(open(f'pn/pd{rel}_{k}.csv'))]; Z=np.array([[f(r['ra']),f(r['dec']),f(r['g']),f(r['parallax'])] for r in R]); o=np.argsort(Z[:,1]); Z=Z[o]; I=[int(R[i]['source_id']) for i in o]; de=Z[:,1]
    D={}
    for p in __import__('glob').glob('pn/pt_*.csv'):
        for r in csv.DictReader(open(p)): D[int(r['source_id'])]=(f(r['ra']),f(r['dec']),f(r['pmra']),f(r['pmdec']),f(r['g']))
    for x in O:
        for who in('host','part'):
            ra,d,pa,pd,g=D[x[who]]; w=2017.5-ep; d1=d-pd*w/3.6e6; ra1=ra-pa*w/3.6e6/np.cos(np.radians(d)); i,j=np.searchsorted(de,[d1-.0002,d1+.0002]); q=np.arange(i,j); s=np.hypot((Z[q,0]-ra1)*np.cos(np.radians(d)),Z[q,1]-d1)*3600 if len(q) else np.array([])
            m=[(round(float(t),3),I[k],round(float(Z[k,2]),2),bool(np.isfinite(Z[k,3]))) for t,k in zip(s,q) if t<min(.25,.5*x['sep']+.05) and abs(Z[k,2]-g)<1.5]; x[f'{who}_dr{rel}']=min(m) if m else None
json.dump(O,open('partner/pairs3.json','w'))
def cls(x):
    if x['part_dr3'] is None or x['host_dr3'] is None: return 'NEWEST (one star not in DR3)'
    return 'old (both had a distance in DR3)' if x['part_dr3'][3] and x['host_dr3'][3] else 'NEW (no distance in DR3)'
import collections; print(collections.Counter(cls(x) for x in O)); 
