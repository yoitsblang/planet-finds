"""sensitive test: summed box dip as a function of place on the orbit; the BACK window (from Gaia) against all other windows of the same star.
python wd/deep.py k/n [up]"""
import json,os,sys,math; import numpy as np; from numba import njit
@njit(cache=True)
def boxes(T,F,G,D,st):
    """depth and unit error at each centre; baseline 1,x,x2 over +-W"""
    n=len(G); O=np.zeros((n,3)); j0=0; W=D/2+max(1.1*D,.075)
    for i in range(n):
        g=G[i]; O[i,1]=1e9
        while j0<len(T) and T[j0]<g-W: j0+=1
        j=j0; A=np.zeros((4,4)); b=np.zeros(4); ni=0; l=0; r=0
        while j<len(T) and T[j]<=g+W:
            x=T[j]-g; q=min(max((D/2-abs(x)+st/2)/st,0.),1.); v=(1.,x/W,(x/W)**2,-q)
            for u in range(4):
                b[u]+=v[u]*F[j]
                for z in range(4): A[u,z]+=v[u]*v[z]
            if q>.5: ni+=1
            elif x<0: l+=1
            else: r+=1
            j+=1
        if ni*st<.55*D or l*st<.55*(W-D/2) or r*st<.55*(W-D/2) or l<3 or r<3: continue
        if abs(np.linalg.det(A))<1e-14: continue
        I=np.linalg.inv(A); p=I@b; O[i,0]=p[3]; O[i,1]=math.sqrt(max(I[3,3],0.)); O[i,2]=1
    return O
def load(t):
    Z=np.load(f'wd/lc/{t}.npz'); S=[]
    for k in Z.files:
        a=Z[k]; g=np.isfinite(a[0])&np.isfinite(a[1]); 
        if g.sum()<300: continue
        T=a[0][g]+(2457000 if np.nanmedian(a[0])<1e6 else 0); y=a[1][g]; y=y/np.median(y)-1; o=np.argsort(T); T,y=T[o],y[o]; d=np.diff(y); s=1.4826*np.median(np.abs(d))/2**.5
        up=np.r_[False,(y[1:-1]>y[:-2]+5*s)&(y[1:-1]>y[2:]+5*s),False]; S.append((int(k[1:].split('_')[0]),T[~up],y[~up],max(float(np.median(np.diff(T))),.0023)))
    return S
def tof(nu,e): E=2*math.atan2(math.sqrt(1-e)*math.sin(nu/2),math.sqrt(1+e)*math.cos(nu/2)); return E-e*math.sin(E)
def run(o,t,up=False,oc=False):
    S=load(t); P0,e,om=o['P'],o['e'],math.radians(o['om'] if o['om']==o['om'] else 0)
    if not S: return None
    t0=o['tp']+2457936.875; Tm=float(np.median(np.concatenate([s[1] for s in S]))); c=t0+round((Tm-t0)/P0)*P0; N=abs(Tm-t0)/P0; span=max(s[1][-1] for s in S)-min(s[1][0] for s in S); best=None
    ps=[c+tof(z*math.pi/2-om,e)*P0/2/math.pi for z in(1,-1)]; err=math.hypot(N*o['eP'],.012*P0*max(1,20*o['eK']/o['K']))
    for f in(.62,.95):
        D=max(o['dur'],.8)/24*f; X=[]
        for sec,T,y,st in S:
            if D<1.6*st: continue
            G=np.arange(T[0]+D,T[-1]-D,D/6); q=boxes(T,(-y if up else y),G,D,st); g=q[:,2]>0
            if g.sum()<50: continue
            z=q[g,0]/q[g,1]; m=np.median(z); s=1.4826*np.median(np.abs(z-m)); X.append((G[g],q[g,0],q[g,1]*s))
        if not X: continue
        g=np.concatenate([x[0] for x in X]); d=np.concatenate([x[1] for x in X]); w=1/np.concatenate([x[2] for x in X])**2; nb=max(int(round(P0/(D/5))),20); eP=min(4*o['eP'],.004*P0); dP=min(D/5/max(span/P0,1),max(eP,1e-9)); Gp=np.arange(-eP,eP+dP/2,dP); Gp=Gp if len(Gp)<801 else np.linspace(-eP,eP,801); half=min(3*err+.3*D,.22*P0)
        # keep one passage from owning the sum: clip each value at 4 errors above the typical good depth
        for x in Gp:
            p=P0+x; j=(((g-Tm)/p)%1*nb).astype(int); a=np.bincount(j,w*np.clip(d,-6/np.sqrt(w),6/np.sqrt(w)),nb); b=np.bincount(j,w,nb); 
            # neighbouring centres are not independent: 1/(6*..) so scale by counts later with the star's own scatter
            sn=np.where(b>0,a/np.sqrt(np.maximum(b,1e-9)),0); ph=lambda T0:((T0-Tm)/p)%1*nb; B,Fr=ph(ps[1]),ph(ps[0]); k=np.arange(nb)+.5; dist=lambda q:np.abs((k-q+nb/2)%nb-nb/2)/nb*p; inb=dist(B)<=half; v=sn[inb].max() if inb.any() else -9
            if best is None or v>best[0]: i=int(np.where(inb)[0][sn[inb].argmax()]); best=(float(v),p,f,i,nb,sn,b,D,half,dist(Fr),dist(i+.5),a)
    if best is None: return None
    v,p,f,i,nb,sn,b,D,half,dF,dI,a=best; far=(dI>1.6*D)&(b>0)&(b>.25*np.median(b[b>0])); sF=max(far.sum(),1); sc=1.4826*np.median(np.abs(sn[far]-np.median(sn[far]))) if far.sum()>10 else 1; inF=far&(np.abs(dI-p/2)<max(.04*p,2*D)); oth=far&~inF; dep=a[i]/b[i]
    return dict(sid=o['sid'],tic=t,P=p,PG=P0,s=v,sc=float(sc),z=float((v-np.median(sn[far]))/sc) if far.sum()>10 else 0,zmax=float((sn[oth].max()-np.median(sn[far]))/sc) if oth.any() else 0,zfr=float((sn[inF].max()-np.median(sn[far]))/sc) if inF.any() else 0,dep=float(dep),depF=float((a[inF]/b[inF])[sn[inF].argmax()]) if inF.any() else 0,tc=float(Tm+(i+.5)/nb*p),D=D*24,f=f,half=half,type=o['type'],G=o['G'],m1=o['M1'],m2=o['m2'],e=e,nsec=len(S),off=float(((i+.5)/nb*p+Tm-ps[1]+p/2)%p-p/2),err=err)
if __name__=='__main__':
    k,n=map(int,sys.argv[1].split('/')); up=len(sys.argv)>2 and sys.argv[2]=='up'; tn=len(sys.argv)>2 and sys.argv[2]=='turn'; Q={o['sid']:o for o in json.load(open('wd/sel.json'))}; R=json.load(open('wd/tic.json')); O=[]
    J=[(s,min(x.items(),key=lambda z:z[1][0])[0]) for s,x in R.items()]; J=[j for j in J if os.path.exists(f'wd/lc/{j[1]}.npz') and Q[j[0]]['type']!='SB2'][k::n]
    for s,t in J:
        o=dict(Q[s])
        if tn: o['tp']+=np.random.default_rng(int(s)%2**32).uniform(.12,.38)*o['P']
        try: r=run(o,t,up)
        except Exception as x: print(t,repr(x)[:90]); continue
        if r: O.append(r)
    json.dump(O,open('wd/deep%s_%d.json'%(sys.argv[2] if len(sys.argv)>2 else '',k),'w')); print('done',len(O))
