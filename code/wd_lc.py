"""download all TESS (QLP) sectors of the matched stars -> wd/lc/TIC.npz ; order: most promising first"""
import json,os,sys,time,urllib.request; import numpy as np; sys.path.insert(0,'.'); from concurrent.futures import ThreadPoolExecutor as TP
sys.argv=['x','first','0']; import importlib.util
src=open('duodl.py',encoding='utf8').read().split('t0=time.time()')[0]; exec(src)
S={o['sid']:o for o in json.load(open('wd/sel.json'))}; R=json.load(open('wd/tic.json')); os.makedirs('wd/lc',exist_ok=True); J=[]
for sid,x in R.items():
    o=S[sid]; t,(r,sec)=min(x.items(),key=lambda z:z[1][0]); J.append((o['aR']/ (3 if o['m2']>.8*o['M1'] else 1)/(2 if o['P']>5 else 1),sid,t,sec[:12] if len(sec)<=12 else sec[::max(1,len(sec)//12)][:12]))
J.sort(); print(len(J),'stars',sum(len(j[3]) for j in J),'files',flush=True); t0=time.time(); n=0
def go(j):
    _,sid,t,sec=j; f=f'wd/lc/{t}.npz'
    if os.path.exists(f): return 0
    D={}
    for s in sec:
        z=f'{int(t):016d}'; u=f'https://archive.stsci.edu/hlsps/qlp/s{s:04d}/{z[:4]}/{z[4:8]}/{z[8:12]}/{z[12:]}/hlsp_qlp_tess_ffi_s{s:04d}-{z}_tess_v01_llc.fits'
        for k in range(2):
            try: D[f's{s}_QLP']=sq(urllib.request.urlopen(urllib.request.Request(u,headers={'User-Agent':'research script'}),timeout=40).read(),True); break
            except urllib.error.HTTPError: break
            except Exception: time.sleep(2)
    if D: np.savez_compressed(f,**D)
    return len(D)
with TP(4) as ex:
    for i,k in enumerate(ex.map(go,J)):
        n+=k
        if i%100==0: print(i,n,'%.0f s'%(time.time()-t0),flush=True)
print('END',n)
