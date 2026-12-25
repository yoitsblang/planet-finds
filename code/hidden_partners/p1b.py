# NASA's transiting planets that are not on the TESS lists (mostly Kepler and K2)
import json,sys,os,time,csv; sys.path[:0]=['F:/Clusters','F:/Clusters/partner']; os.chdir('F:/Clusters'); import ajob,numpy as np; from hpx import ang2pix
from concurrent.futures import ThreadPoolExecutor as TP
T=json.load(open('F:/Clocks2/front/ticgaia.json')); R=list(csv.DictReader(open('partner/ps.csv',encoding='utf8'))); f=lambda x: float(x) if x else 0.
ids=sorted({r['gaia_dr3_id'].split()[-1] for r in R if r['tran_flag']=='1' and r['gaia_dr3_id'] and r['tic_id'].replace('TIC ','') not in T},key=int); print(len(ids),'hosts',flush=True); C=[ids[i:i+1500] for i in range(0,len(ids),1500)]
for k,c in enumerate(C):
    if not os.path.exists(f'pn/pn3_{k}.csv'): ajob.run(f'pn3_{k}',f"select source_id,ra,dec,pmra,pmdec,parallax,phot_g_mean_mag as g from gaiadr3.gaia_source where source_id in ({','.join(c)})",wait=80)
H=[r for k in range(len(C)) for r in csv.DictReader(open(f'pn/pn3_{k}.csv'))]; P=set(); w=1.5
for r in H:
    ra,de=f(r['ra']),f(r['dec']); de+=f(r['pmdec'])*w/3.6e6; ra+=f(r['pmra'])*w/3.6e6/np.cos(np.radians(de)); a=np.linspace(0,2*np.pi,24,endpoint=False); Q=np.r_[0,np.repeat([5.5,14,25.5],24)]/3600.; A=np.r_[0,a,a,a]; P|=set(ang2pix(ra+Q*np.sin(A)/np.cos(np.radians(de)),de+Q*np.cos(A)).tolist())
P=np.array(sorted(P)); S=np.split(P,np.nonzero(np.diff(P)!=1)[0]+1); S=[(int(s[0]),int(s[-1])+1) for s in S]; N=250; C=[S[i:i+N] for i in range(0,len(S),N)]; M=34359738368; print(len(H),'hosts',len(S),'ranges',len(C),'queries',flush=True)
def go(k):
    fn=f'pn/pt_n{k}.csv'
    if os.path.exists(fn): return
    q="select source_id,ra,dec,parallax,parallax_error,pmra,pmra_error,pmdec,pmdec_error,phot_g_mean_mag as g,bp_rp,ruwe,ipd_frac_multi_peak as mp from gaiadr4.gaia_source where parallax_over_error>5 and ("+' or '.join(f'(source_id>={a*M} and source_id<{b*M})' for a,b in C[k])+')'
    for t in range(3):
        try: ajob.run(f'pt_n{k}',q,wait=120)
        except Exception as e: print(k,repr(e)[:100],flush=True); time.sleep(8); continue
        if os.path.exists(fn): return
        time.sleep(3)
with TP(2) as ex: list(ex.map(go,range(len(C))))
print('END',flush=True)
