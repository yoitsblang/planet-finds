import json,sys,os,time,csv,glob; sys.path[:0]=['F:/Clusters','F:/Clusters/partner']; os.chdir('F:/Clusters'); import ajob,numpy as np; from hpx import ang2pix
from concurrent.futures import ThreadPoolExecutor as TP
H=[r for k in range(8) for r in csv.DictReader(open(f'pn/ph_{k}.csv'))]; f=lambda x: float(x) if x else 0.
P=set(); w=2.0
for r in H:
    ra,de=f(r['ra']),f(r['dec']); de+=f(r['pmdec'])*w/3.6e6; ra+=f(r['pmra'])*w/3.6e6/np.cos(np.radians(de)); r['ra0'],r['de0']=ra,de
    a=np.linspace(0,2*np.pi,24,endpoint=False); R=np.r_[0,np.repeat([5.5,14,25.5],24)]/3600.; A=np.r_[0,a,a,a]; P|=set(ang2pix(ra+R*np.sin(A)/np.cos(np.radians(de)),de+R*np.cos(A)).tolist())
P=np.array(sorted(P)); S=np.split(P,np.nonzero(np.diff(P)!=1)[0]+1); S=[(int(s[0]),int(s[-1])+1) for s in S]; print(len(H),'hosts',len(P),'pixels',len(S),'ranges',flush=True); N=250; C=[S[i:i+N] for i in range(0,len(S),N)]; M=34359738368
def go(k):
    fn=f'pn/pt_{k}.csv'
    if os.path.exists(fn): return
    q="select source_id,ra,dec,parallax,parallax_error,pmra,pmra_error,pmdec,pmdec_error,phot_g_mean_mag as g,bp_rp,ruwe,ipd_frac_multi_peak as mp from gaiadr4.gaia_source where parallax_over_error>5 and ("+' or '.join(f'(source_id>={a*M} and source_id<{b*M})' for a,b in C[k])+')'
    for t in range(3):
        try: ajob.run(f'pt_{k}',q,wait=120)
        except Exception as e: print(k,repr(e)[:100],flush=True); time.sleep(8); continue
        if os.path.exists(fn): return
        time.sleep(3)
A=sys.argv[1:]; K=[int(x) for x in A] if A else range(len(C)); print(len(C),'queries',flush=True)
with TP(2) as ex: list(ex.map(go,K))
print('END',sum(os.path.exists(f'pn/pt_{k}.csv') for k in range(len(C))),flush=True)
