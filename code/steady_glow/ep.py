import urllib.request,urllib.parse,time,zipfile,io,csv,sys,os,numpy as np
from concurrent.futures import ThreadPoolExecutor as TP
os.makedirs('pn/ep',exist_ok=True)
def get(s):
    f=f'pn/ep/{s}.csv'
    if os.path.exists(f): return
    d=urllib.parse.urlencode(dict(RETRIEVAL_TYPE='EPOCH_PHOTOMETRY',ID='Gaia DR4 '+s,RELEASE='Gaia DR4',FORMAT='csv',DATA_STRUCTURE='DATAMODEL_GAIA')).encode()
    for k in range(3):
        try: b=urllib.request.urlopen(urllib.request.Request('https://gea.esac.esa.int/data-server/data',data=d,headers={'User-Agent':'research script'}),timeout=200).read(); open(f,'wb').write(b); return
        except Exception as e: print(s,repr(e)[:80],flush=True); time.sleep(5)
def lc(s,b='g'):
    o=[]
    for r in csv.DictReader(open(f'pn/ep/{s}.csv')):
        try: o.append((float(r[b+'_obs_time']),float(r[b+'_flux']),float(r[b+'_flux_error'])))
        except: pass
    return np.array(o)
def period(t,m,lo=30,hi=900,n=20000):
    f=np.linspace(1/hi,1/lo,n); y=m-m.mean(); best=[]
    for x in f:
        A=np.c_[np.ones_like(t),np.cos(2*np.pi*x*t),np.sin(2*np.pi*x*t),np.cos(4*np.pi*x*t),np.sin(4*np.pi*x*t)]; c,_,_,_=np.linalg.lstsq(A,m,rcond=None); best.append(((m-A@c)**2).sum())
    j=np.argmin(best); return 1/f[j],1-best[j]/(y**2).sum()
if __name__=='__main__':
    C=[r for r in csv.DictReader(open(sys.argv[1]))]
    with TP(2) as p: list(p.map(lambda r:get(r['source']),C))
    for r in C:
        try:
            g=lc(r['source']); m=-2.5*np.log10(g[:,1]); s=1.0857*g[:,2]/g[:,1]; q=np.percentile(m-np.median(m),[5,50,95]).round(3); print(r['name'],r['source'],len(g),'points over',round(np.ptp(g[:,0])),'days, 5-95 range %.3f'%(q[2]-q[0]),'median error %.4f'%np.median(s),end=' ')
            print('period %.1f d explains %.2f'%tuple(period(g[:,0],m)) if len(g)>12 else '',flush=True)
        except Exception as e: print(r['name'],repr(e)[:100])
