"""strict period finder for once-seen planets. Every crossing is fitted with the same shape on a straight local baseline; both sides must be there."""
import sys,json,os,math,time,collections,warnings; warnings.filterwarnings('ignore'); import numpy as np; from numba import njit
@njit(cache=True)
def tr(x,T14,ig):
    h=T14/2; a=abs(x); w=ig*T14
    return 0. if a>=h else (1. if a<=h-w else (h-a)/w)
@njit(cache=True)
def scan(T,F,G,T14,ig,W,st):
    """at each time in G: depth, error for unit scatter, share of the crossing covered, share of left and right side covered, scatter of the rest"""
    n=len(G); O=np.zeros((n,7)); j0=0
    for i in range(n):
        g=G[i]
        while j0<len(T) and T[j0]<g-W: j0+=1
        j=j0; A=np.zeros((3,3)); b=np.zeros(3); ni=0; l=0; r=0; yy=0.; m=0
        while j<len(T) and T[j]<=g+W:
            x=T[j]-g; q=tr(x,T14,ig); v=(1.,x/W,-q)
            for u in range(3):
                b[u]+=v[u]*F[j]
                for z in range(3): A[u,z]+=v[u]*v[z]
            yy+=F[j]*F[j]; m+=1
            if q>0: ni+=1
            elif x<0: l+=1
            else: r+=1
            j+=1
        O[i,2]=ni*st/T14; O[i,3]=l*st/(W-T14/2); O[i,4]=r*st/(W-T14/2)
        if ni*st<.35*T14 or m<8 or (l+r)<4: O[i,1]=1e9; continue
        d=np.linalg.det(A)
        if abs(d)<1e-12: O[i,1]=1e9; continue
        I=np.linalg.inv(A); p=I@b; O[i,0]=p[2]; O[i,1]=math.sqrt(max(I[2,2],0.)); O[i,5]=max(yy-p@b,0.)/max(m-3,1); O[i,6]=p[1]
    return O
@njit(cache=True)
def quick(P,eP,t0,e0,tim,A,B,I0,St,GD,HF,DP,ER,EV,d0):
    """crossings missing and seen for one period, stops at the second miss"""
    lo=A[0]; hi=B[-1]; miss=0; seen=0
    for n in range(int(math.floor((lo-t0)/P)),int(math.ceil((hi-t0)/P))+1):
        t=t0+n*P; tol=max(tim,3*math.sqrt(e0*e0+(n*eP)**2))
        if tol>.35*P: return 99,0
        for s in range(len(A)):
            if t<A[s] or t>B[s]: continue
            a=max(I0[s],I0[s]+int(math.ceil((t-tol-A[s])/St))); b=min(I0[s+1]-1,I0[s]+int(math.floor((t+tol-A[s])/St))); m=b-a+1
            if m<1: break
            g=0;h=0
            for i in range(a,b+1): g+=GD[i]; h+=HF[i]
            if g<.6*m and h<.6*m: break
            bs=-99.;bi=a
            for i in range(a,b+1):
                if (GD[i] if g>=.6*m else HF[i]) and DP[i]/ER[i]>bs: bs=DP[i]/ER[i]; bi=i
            hit=False
            for u in range(len(EV)):
                if abs(EV[u]-t)<=tol+.004: hit=True
            if hit and g>=.6*m: seen+=1
            elif DP[bi]+3*ER[bi]<.6*d0:
                miss+=1
                if miss>1: return miss,seen
            break
    return miss,seen
def load(tic,path='duo/lc/%s.npz',flip=None):
    Z=np.load(path%tic); S=[]
    for k in Z.files:
        a=Z[k]; ok=np.isfinite(a[0])&np.isfinite(a[1])
        if ok.sum()<200: continue
        t=a[0][ok]+(2457000 if np.nanmedian(a[0])<1e6 else 0); y=a[1][ok]; md=np.median(y)
        if md<=0: continue
        y=y/md-1; o=np.argsort(t); t,y=t[o],y[o]
        if flip is not None: h=np.abs(t-flip)>1.5; y=np.where(h,-y,y)
        d=np.diff(y); s=1.4826*np.median(np.abs(d))/math.sqrt(2); st=float(np.median(np.diff(t))); up=np.r_[False,(y[1:-1]>y[:-2]+6*s)&(y[1:-1]>y[2:]+6*s),False]; dn=np.r_[False,(y[1:-1]<y[:-2]-8*s)&(y[1:-1]<y[2:]-8*s),False]; k2=~(up|dn)&(np.abs(y)<.7); S.append(dict(sec=int(k[1:].split('_')[0]),r=int(k.split('_')[1]),T=t[k2],F=y[k2],st=max(st,.0069),s=s))
    S.sort(key=lambda q:q['T'][0]); return S
def shape(S,t0,D):
    """length and slope of the listed crossing"""
    b=None
    for q in S:
        if not q['T'][0]<=t0<=q['T'][-1]: continue
        for f in(.45,.6,.75,.9,1.05,1.25,1.5,1.8):
            for ig in(.08,.2,.35,.5):
                T14=D*f; W=T14/2+min(max(.8*T14,.12),.45); G=np.arange(t0-.25,t0+.251,.01); O=scan(q['T'],q['F'],G,T14,ig,W,q['st']); g=(O[:,2]>.6)&((O[:,3]>.4)|(O[:,4]>.4))&(O[:,0]>0)
                if not g.any(): continue
                sn=np.where(g,O[:,0]/np.maximum(O[:,1],1e-9),-1); i=int(np.argmax(sn)); W2=1.3*D+.3; h=np.abs(q['T']-G[i])<W2; x=q['T'][h]-G[i]; tm=np.array([tr(z,T14,ig) for z in x]); A=np.stack([np.ones_like(x),x,x*x,-tm],1); p,*_=np.linalg.lstsq(A,q['F'][h],rcond=None); c=((q['F'][h]-A@p)**2).sum()/max(h.sum()-6,1)
                if p[3]>0 and (b is None or c<b[0]): b=(c,T14,ig,float(G[i]),float(p[3]),q['sec'])
    return b
def solve(S,T0,D,Pmin=1.5,mask=(),tim=.03):
    b=shape(S,T0,D)
    if b is None: return dict(why='listed crossing not covered')
    _,T14,ig,t0,d0,s0=b; W=T14/2+min(max(.8*T14,.12),.45); E=[]
    for q in S:
        G=np.arange(q['T'][0],q['T'][-1]+.004,.008); O=scan(q['T'],q['F'],G,T14,ig,W,q['st']); q['G']=G; ok=(O[:,1]<1e8)&(O[:,2]>.6)
        if ok.sum()<100: q['O']=None; continue
        z=O[ok,0]/O[ok,1]; q['sg']=max(1.4826*np.median(np.abs(z-np.median(z))),q['s']); q['O']=O; q['dep']=O[:,0]; q['err']=np.where(O[:,1]<1e8,O[:,1]*q['sg'],1e9); q['good']=(O[:,2]>.75)&(O[:,3]>.45)&(O[:,4]>.45); q['half']=(O[:,2]>.75)&((O[:,3]>.5)|(O[:,4]>.5))
        sn=np.where(q['good'],q['dep']/q['err'],0).copy()
        for _ in range(12):
            i=int(np.argmax(sn))
            if sn[i]<5: break
            k=np.abs(G-G[i])<.6*T14+.03; u=k&(q['dep']/q['err']>sn[i]-1) ; et=max(.004,(G[u].max()-G[u].min())/2); E.append(dict(t=float(G[i]),et=float(et),S=float(sn[i]),d=float(q['dep'][i]),e=float(q['err'][i]),sec=q['sec'],r=q['r'])); sn[np.abs(G-G[i])<1.1*T14+.05]=0
    S=[q for q in S if q.get('O') is not None]; h=[e for e in E if abs(e['t']-t0)<.3*T14+.05]
    if not h or h[0]['S']<6: return dict(why='listed crossing not clear',T14=T14*24)
    m0=h[0]; t0=m0['t']; d0=m0['d']; res=dict(T14=T14*24,ig=ig,t0=t0,d0=d0*100,S0=m0['S'],nsec=len(S),ev=[[round(e['t'],3),round(e['S'],1),round(e['d']*100,4),e['sec']] for e in sorted(E,key=lambda e:-e['S'])[:16]])
    sim=lambda e:abs(e['d']-d0)<max(.25*d0,3*math.hypot(e['e'],m0['e']))
    M=[e for e in E if abs(e['t']-t0)>1 and sim(e) and e['S']>=6 and not any(P and abs((e['t']-T+P/2)%P-P/2)<dd for T,P,dd in mask)]; res['nsim']=len(M)
    if not M: return dict(res,why='no second crossing')
    lo,hi=S[0]['T'][0],S[-1]['T'][-1]
    def judge(P,eP):
        seen=[];miss=[];cov=0
        for n in range(math.floor((lo-t0)/P),math.ceil((hi-t0)/P)+1):
            t=t0+n*P; tol=max(tim,3*math.hypot(m0['et'],abs(n)*eP)); 
            if tol>.35*P: return None
            for q in S:
                if not q['T'][0]<=t<=q['T'][-1]: continue
                k=np.abs(q['G']-t)<=tol; kk=k&q['good']; c=k&q['half']
                if kk.sum()<.6*k.sum() and c.sum()<.6*k.sum(): break
                cov+=1; w=kk if kk.sum()>=.6*k.sum() else c; sn=np.where(w,q['dep']/q['err'],-99); i=int(np.argmax(sn)); d,e=q['dep'][i],q['err'][i]; full=kk.sum()>=.6*k.sum()
                near=[z for z in E if abs(z['t']-t)<=tol+.004]
                if near and near[0]['S']>=5 and sim(near[0]) and full: seen.append((n,round(near[0]['t'],3),round(near[0]['S'],1),round(near[0]['d']*100,4),near[0]['sec'],near[0]['et']))
                elif d+3*e<.6*d0: miss.append((n,round(t,3),round(d*100,4),round(e*100,4),q['sec']))
                break
        return seen,miss,cov
    C={}; GA=np.concatenate([q['G'] for q in S]); I0=np.r_[0,np.cumsum([len(q['G']) for q in S])].astype(np.int64); A0=np.array([q['G'][0] for q in S]); B0=np.array([q['G'][-1] for q in S]); GD=np.concatenate([q['good'] for q in S]).astype(np.int64); HF=np.concatenate([q['half'] for q in S]).astype(np.int64); DP=np.concatenate([q['dep'] for q in S]); ER=np.concatenate([q['err'] for q in S]); EV=np.array([z['t'] for z in E if z['S']>=5 and sim(z)])
    for e in M:
        dl=e['t']-t0; et=math.hypot(e['et'],m0['et'])
        for n in range(1,int(abs(dl)/Pmin)+1):
            P=abs(dl)/n; key=round(P,3 if P<20 else 2)
            nm,sn_=quick(P,et/n,t0,m0['et'],tim,A0,B0,I0,.008,GD,HF,DP,ER,EV,d0)
            if nm>1 or (nm==1 and sn_<3): continue
            if any(abs(P-z[0])<max(z[1],et/n,2e-4*P) for z in C.values() if abs(z[0]-P)<.1): continue
            j=judge(P,et/n)
            if j is None: continue
            C[key]=(P,et/n)+j
    ok=[z for z in C.values() if not z[3] and len(z[2])>=2]; ok.sort(key=lambda z:(-len(z[2]),-z[0]))
    # one crossing hidden by a blemish: noted, never "sure"
    near=[z for z in C.values() if len(z[3])==1 and len(z[2])>=4]; res['almost']=[[round(z[0],4),len(z[2]),z[3]] for z in sorted(near,key=lambda z:-len(z[2]))[:3]]
    if not ok: return dict(res,why='two crossings that no period fits')
    z=ok[0]; ns=len(z[2]); top=[y for y in ok if len(y[2])==ns]
    # finer clock from all crossings
    def fit(z):
        n=np.array([0.]+[s[0] for s in z[2] if s[0]]); t=np.array([t0]+[s[1] for s in z[2] if s[0]]); w=1/np.array([m0['et']]+[max(s[5],.004) for s in z[2] if s[0]])**2; A=np.stack([np.ones_like(n),n],1); I=np.linalg.inv(A.T@(A*w[:,None])); p=I@(A.T@(w*(t-t0))); r=(t-t0)-A@p; return float(t0+p[0]),float(p[1]),float(math.sqrt(I[1,1]))*max(1,math.sqrt((r*r*w).sum()/max(len(n)-2,1)) if len(n)>2 else 1),float(np.abs(r).max()*24)
    f=[fit(y) for y in top[:12]]; res.update(P=f[0][1],eP=f[0][2],T0=f[0][0],off=f[0][3],seen=z[2],cov=z[4],allowed=[round(y[1],5) for y in f],nallowed=len(top),left=len([e for e in M if not any(abs(e['t']-s[1])<.1 for s in z[2])]))
    res['why']=('solved' if ns>=3 else 'solved by exclusion') if len(top)==1 else 'few periods left' if len(top)<=4 else 'many periods left'
    return res
