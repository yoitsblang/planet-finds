import csv,os,numpy as np,urllib.request,urllib.parse; from concurrent.futures import ThreadPoolExecutor as TP; csv.field_size_limit(10**9)
S=dict(Y0='5350071233982711936',Y1='2925976745632534144',Y3='5852075425374215168',Y4='3394744250999062528',Y5='4479015857365129856'); os.makedirs('pn/ast',exist_ok=True)
def g(s):
    p=f'pn/ast/{s}.csv'
    if os.path.exists(p): return
    d=urllib.parse.urlencode(dict(RETRIEVAL_TYPE='EPOCH_ASTROMETRY',ID='Gaia DR4 '+s,RELEASE='Gaia DR4',FORMAT='csv',DATA_STRUCTURE='DATAMODEL_GAIA')).encode()
    try: b=urllib.request.urlopen(urllib.request.Request('https://gea.esac.esa.int/data-server/data',data=d,headers={'User-Agent':'research script'}),timeout=90).read(); open(p,'wb').write(b)
    except Exception as e: print(s,repr(e)[:80])
with TP(2) as p: list(p.map(g,S.values()))
arr=lambda s:np.array([float(x) if x.strip() not in('','null','NaN','nan') else np.nan for x in s.strip('"[]() ').split(',')])
A5={r['source_id']:r for r in csv.DictReader(open('pn/y9_v.csv'))}
def solve(s):
    Gm={r['transit_id']:float(r['g_flux']) for r in csv.DictReader(open(f'pn/ep/{s}.csv')) if r['g_flux'] not in('','null')}; R=[]
    for r in csv.DictReader(open(f'pn/ast/{s}.csv')):
        if r['transit_id'] not in Gm: continue
        t,th,y,e=arr(r['obs_time_tcb']),np.radians(arr(r['scan_pos_angle'])),arr(r['centroid_pos_al']),arr(r['centroid_pos_error_al']); n=min(map(len,(t,th,y,e))); pf=float(r['parallax_factor_al'] or 'nan'); k=np.isfinite(y[:n])&np.isfinite(e[:n])&np.isfinite(th[:n])
        if k.sum()<3 or not np.isfinite(pf): continue
        w=1/e[:n][k]**2; R.append((np.mean(t[:n][k]),np.median(th[:n][k]),np.average(y[:n][k],weights=w),max(w.sum()**-.5,.03),pf,Gm[r['transit_id']]))
    A=np.array(R); A=A[np.isfinite(A).all(1)]; yr=(A[:,0]-np.median(A[:,0]))/(1e9*86400*365.25); s_,c_,y,e,pf,F=np.sin(A[:,1]),np.cos(A[:,1]),A[:,2],A[:,3],A[:,4],A[:,5]; q=np.median(F)/F-1
    def fit(M):
        j=.5
        for _ in range(30):
            W=1/np.sqrt(e**2+j**2); p=np.linalg.lstsq(M*W[:,None],y*W,rcond=None)[0]; r=y-M@p; W2=np.where(np.abs(r*W)<5,W,0); p=np.linalg.lstsq(M*W2[:,None],y*W2,rcond=None)[0]; r=y-M@p; chi=np.sum((r*W2)**2)/((W2>0).sum()-M.shape[1]); j*=chi**.5
        cv=np.sqrt(np.diag(np.linalg.inv((M*W2[:,None]).T@(M*W2[:,None])))); return p,cv,j
    M=np.c_[s_,c_,s_*yr,c_*yr,pf]; return fit(M),fit(np.c_[M,s_*q,c_*q]),len(A),np.median(F),F.min()
def pec(ra,de,pr,pd,plx,rv=None):
    a,d=np.radians(ra),np.radians(de); T=np.array([[-0.0548755604,-0.8734370902,-0.4838350155],[0.4941094279,-0.4448296300,0.7469822445],[-0.8676661490,-0.1980763734,0.4559837762]]); r=np.array([np.cos(d)*np.cos(a),np.cos(d)*np.sin(a),np.sin(d)]); ea=np.array([-np.sin(a),np.cos(a),0]); ed=np.array([-np.sin(d)*np.cos(a),-np.sin(d)*np.sin(a),np.cos(d)]); D=1/plx
    x=T@r*D; R0,V0=8.178,229.; pos=np.array([-R0+x[0],x[1],0]); R=np.hypot(pos[0],pos[1]); vc=V0-1.7*(R-R0); rot=vc*np.array([pos[1]/R,-pos[0]/R,0]); sun=np.array([11.1,12.24+V0,7.25]); ex=rot-sun   # what a star turning with the disc shows us
    va,vd=4.74047*D*pr-(T@ea)@ex,4.74047*D*pd-(T@ed)@ex; return va,vd,(rv-(T@r)@ex if rv is not None else None),x[2]*1000
for k,s in S.items():
    if not os.path.exists(f'pn/ast/{s}.csv'): continue
    (p,c,j),(P,Cc,J),n,mF,mn=solve(s); r=A5[s]; print(f"{k} {s} visits {n}\n   plain: plx {p[4]:.2f}±{c[4]:.2f} pm {p[2]:.2f} {p[3]:.2f} scatter {j:.2f} mas | with a steady second light: plx {P[4]:.2f}±{Cc[4]:.2f} pm {P[2]:.2f} {P[3]:.2f} scatter {J:.2f}, term {P[5]:.2f}±{Cc[5]:.2f} {P[6]:.2f}±{Cc[6]:.2f} -> at least {np.hypot(P[5],P[6])*mF/mn:.1f} mas away | Gaia plx {r['parallax'][:5]}±{r['parallax_error'][:4]} pm {r['pmra'][:6]} {r['pmdec'][:6]}")
    ra,de=float(r['ra']) if 'ra' in r else None,None
