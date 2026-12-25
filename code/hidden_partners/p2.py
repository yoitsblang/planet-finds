# pair test, rules in RULES.md
import csv,glob,json,os,sys,numpy as np,collections; os.chdir('F:/Clusters')
f=lambda x: float(x) if x not in('',None) else np.nan
SN=float(sys.argv[1]) if len(sys.argv)>1 else 5
H=[r for k in range(8) for r in csv.DictReader(open(f'pn/ph_{k}.csv'))]; T=json.load(open('F:/Clocks2/front/ticgaia.json')); tic=collections.defaultdict(list); [r.update(w=2.) for r in H]; H+=[dict(r,w=1.5) for p in sorted(glob.glob('pn/pn3_*.csv')) for r in csv.DictReader(open(p))]; [tic[v[0]].append(t) for t,v in T.items() if v[0]]
K='ra dec parallax parallax_error pmra pmra_error pmdec pmdec_error g bp_rp ruwe mp'.split(); D={}
for p in glob.glob('pn/pt_*.csv'):
    for r in csv.DictReader(open(p)): D[int(r['source_id'])]=[f(r[k]) for k in K]
ids=np.array(sorted(D)); X=np.array([D[i] for i in ids]); print(len(ids),'stars',len(H),'hosts'); o=np.argsort(X[:,1]); ids,X=ids[o],X[o]; de=X[:,1]
def pair(h,b,th):
    A,B=X[h],X[b]; eA,eB=[max(1,z[10]) if z[10]>1.4 else 1 for z in(A,B)]; s=np.hypot(A[3]*eA,B[3]*eB)
    if abs(A[2]-B[2])>3*s or min(A[2]/A[3],B[2]/B[3])<SN: return None
    dm=np.hypot(A[4]-B[4],A[6]-B[6]); em=np.sqrt(((A[4]-B[4])**2*((A[5]*eA)**2+(B[5]*eB)**2)+(A[6]-B[6])**2*((A[7]*eA)**2+(B[7]*eB)**2)))/max(dm,1e-9); px=max(A[2],B[2]); lim=.44*px**1.5*th**-.5
    return (dm,em,lim) if dm<lim+2*em else None
out=[]; ctl=nob=0; hid={}
for r in H:
    w=r['w']; d0=f(r['dec']); a0=f(r['ra']); d0+=np.nan_to_num(f(r['pmdec']))*w/3.6e6; a0+=np.nan_to_num(f(r['pmra']))*w/3.6e6/np.cos(np.radians(d0)); i,j=np.searchsorted(de,[d0-26/3600,d0+26/3600]); q=np.arange(i,j)
    if not len(q): nob+=1; continue
    dx=(X[q,0]-a0)*np.cos(np.radians(d0))*3600; dy=(X[q,1]-d0)*3600; s=np.hypot(dx,dy); c=q[(s<1.5)&(np.abs(X[q,8]-f(r['g']))<1.0)]
    if not len(c): nob+=1; continue
    h=c[np.argmin(np.abs(X[c,8]-f(r['g']))+.0*c)]; hid[r['source_id']]=int(ids[h]); q=q[q!=h]; dx=(X[q,0]-X[h,0])*np.cos(np.radians(d0))*3600; dy=(X[q,1]-X[h,1])*3600; s=np.hypot(dx,dy)
    for b,t,x,y in zip(q,s,dx,dy):
        if t<5:
            z=pair(h,b,t)
            if z: out.append(dict(tic=tic[r['source_id']],d2=r['source_id'],host=int(ids[h]),part=int(ids[b]),sep=round(float(t),4),pa=round(float(np.degrees(np.arctan2(x,y))%360),2),g=[float(X[h,8]),float(X[b,8])],col=[float(X[h,9]),float(X[b,9])],plx=[float(v) for v in(X[h,2],X[h,3],X[b,2],X[b,3])],ruwe=[float(X[h,10]),float(X[b,10])],mp=[float(X[h,11]),float(X[b,11])],dmu=[float(v) for v in z],ra=float(X[h,0]),dec=float(X[h,1])))
        elif 20<t<25: ctl+=pair(h,b,3.) is not None
json.dump(out,open('partner/pairs.json','w')); json.dump(hid,open('partner/hosts.json','w'))
print('hosts not found',nob,'| pairs under 5 arcsec',len(out),'| control at 20-25:',ctl,'= expected chance pairs',round(ctl*25/225,2)); s=np.array([x['sep'] for x in out])
if len(s): print('separation bins',np.histogram(s,[0,.3,.5,.75,1,1.5,2,3,4,5]))
