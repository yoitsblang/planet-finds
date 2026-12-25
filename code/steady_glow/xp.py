# get(ids)->dict id:(cb,eb,cr,er) mean color-spectrum coefficients, stored in pn/xp/*.npz ; sample() -> flux on wavelength grids
import numpy as np,csv,io,os,sys,time,json,zipfile,urllib.request,urllib.parse; from concurrent.futures import ThreadPoolExecutor as TP; from scipy.interpolate import BSpline
csv.field_size_limit(10**9); Z=np.load('gx/fluxCal_DIOPS-1620_BS_opt_800K_NoErrorCorrection.npz',allow_pickle=False)
D=np.genfromtxt('gx/TabulatedDispersionFunction-DR4-v461zv198u.csv',delimiter=',',skip_header=2,names=None)
def basis(b,u):
    p=f'basisDefinition/spline/{b}Config/'; k=Z[p+'knots']; o=int(Z[p+'order']); n=int(Z[p+'transformedSetDimension']); T=Z[p+'transformationMatrix'].reshape(n,n)
    return T@BSpline(k,np.eye(len(k)-o),o-1,extrapolate=True)(u).T
def pwl(b,wl):
    c=1 if b=='bp' else 2; m=np.isfinite(D[:,c]); return np.interp(wl,D[m,0],D[m,c])
WB=np.arange(336,672,2.); WR=np.arange(630,1040,3.); BB,BR=basis('bp',pwl('bp',WB)),basis('rp',pwl('rp',WR)); NB,NR=len(BB),len(BR)
def arr(s): return np.array([float(x) if x not in('','null') else np.nan for x in s.strip('"[]() ').replace(';',',').split(',')])
def fetch(ids):
    d=urllib.parse.urlencode(dict(RETRIEVAL_TYPE='MEAN_SPECTRUM_XP',ID=','.join('Gaia DR4 '+str(i) for i in ids),RELEASE='Gaia DR4',FORMAT='csv',DATA_STRUCTURE='DATAMODEL_GAIA')).encode()
    for k in range(4):
        try: b=urllib.request.urlopen(urllib.request.Request('https://gea.esac.esa.int/data-server/data',data=d,headers={'User-Agent':'research script'}),timeout=600).read(); break
        except Exception as e: print(repr(e)[:90],flush=True); time.sleep(8)
    else: return {}
    T=[b.decode()] if b[:2]!=b'PK' else [zipfile.ZipFile(io.BytesIO(b)).read(n).decode() for n in zipfile.ZipFile(io.BytesIO(b)).namelist()]
    o={}
    for t in T:
        for r in csv.DictReader(io.StringIO(t)):
            try: v=[arr(r[k]) for k in('bp_coefficients','bp_coefficient_errors','rp_coefficients','rp_coefficient_errors')]; o[r['source_id']]=[v[0],v[1]*0+v[1],v[2],v[3]] if len(v[0])==NB and len(v[2])==NR else None
            except Exception as e: o[r['source_id']]=None
    return {k:v for k,v in o.items() if v}
def get(ids,name,n=250,w=2):
    f=f'pn/xp/{name}.npz'; have={}
    if os.path.exists(f): q=np.load(f); have={str(i):[a,b,c,d] for i,a,b,c,d in zip(q['i'],q['a'],q['b'],q['c'],q['d'])}
    todo=[str(i) for i in ids if str(i) not in have]; C=[todo[i:i+n] for i in range(0,len(todo),n)]; t=time.time()
    def save():
        k=list(have); np.savez(f,i=np.array(k),a=np.array([have[x][0] for x in k],'f8'),b=np.array([have[x][1] for x in k],'f4'),c=np.array([have[x][2] for x in k],'f8'),d=np.array([have[x][3] for x in k],'f4'))
    with TP(w) as p:
        for j,r in enumerate(p.map(fetch,C)):
            have.update(r)
            if j%4==3: save(); print(name,len(have),round(time.time()-t),'s',flush=True)
    if C: save()
    return have
def flux(v): return v[0]@BB,v[2]@BR
if __name__=='__main__':
    H=list(csv.DictReader(open('pn/ha5.csv'))); r=get([h['source_id'] for h in H],'ha5'); print('END',len(r),'of',len(H))
