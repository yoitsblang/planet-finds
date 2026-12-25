from base import *
from scipy.optimize import minimize
rng=np.random.default_rng(5)
def daybin(a,gap=.6):
    a=a[np.argsort(a[:,0])]; b=np.r_[0,np.cumsum(np.diff(a[:,0])>gap)]
    return np.array([(a[b==i,0].mean(),np.median(a[b==i,1]),max(np.median(a[b==i,2])/np.sqrt((b==i).sum()),.005)) for i in range(b.max()+1)])
def fitdrw(t,m,e):
    dt=abs(t[:,None]-t[None])
    def nll(p):
        s,tau,j=np.exp(p); K=s*s*np.exp(-dt/tau)+np.diag(e**2+j*j)
        try: L=np.linalg.cholesky(K)
        except: return 1e9
        o=np.linalg.solve(L,np.ones_like(m)); y=np.linalg.solve(L,m); mu=(o@y)/(o@o); r=y-mu*o
        return .5*r@r+np.log(np.diag(L)).sum()+ .5*((p[1]-np.log(30))/2)**2+.5*((p[2]-np.log(.03))/1.5)**2
    best=min((minimize(nll,np.log([m.std(),x,.03]),method='Nelder-Mead',options=dict(maxiter=600)) for x in(5,30,150)),key=lambda r:r.fun)
    return np.exp(best.x)
def match(tw,t,m,win):
    o=np.full(len(tw),np.nan)
    for i,x in enumerate(tw):
        s=abs(t-x)<=win
        if s.any(): j=np.argmin(abs(t-x)); near=abs(t-x)<=abs(t[j]-x)+1; o[i]=m[near&s].mean()
    return o
def slope(x,y):
    ok=np.isfinite(x)
    if ok.sum()<4: return np.nan,np.nan,ok.sum(),np.nan
    x,y=x[ok],y[ok]; n=len(x); dx=x-x.mean(); b=dx@y/(dx@dx); r=y-y.mean()-b*dx
    return b,np.sqrt(r@r/(n-2)/(dx@dx)),n,np.corrcoef(x,y)[0,1]
def drwsim(T,s,tau,j,N):
    o=np.argsort(T); T2=T[o]; x=np.zeros((N,len(T))); x[:,0]=rng.normal(0,s,N)
    for i in range(1,len(T)):
        a=np.exp(-(T2[i]-T2[i-1])/tau); x[:,i]=a*x[:,i-1]+rng.normal(0,s*np.sqrt(max(1-a*a,0)),N)
    r=np.empty_like(x); r[:,o]=x; return r
from collections import OrderedDict
sets=OrderedDict()
for n in ID:
    g=daybin(gaia(n)['g'][:,:3]); sets[n+' G']=g
    if n in('Y1','Y4','Y5'):
        z=daybin(ztf(n,'zr')[:,:3]); sets[n+' zr']=z; sets[n+' zg']=daybin(ztf(n,'zg')[:,:3])
        # join: shift G to zr by nights within 1.5 d
        D=[(a[1]-z[np.argmin(abs(z[:,0]-a[0])),1]) for a in g if np.min(abs(z[:,0]-a[0]))<1.5]
        off=np.median(D) if len(D)>=3 else g[:,1].mean()-z[:,1].mean(); print(n,'G-zr offset',len(D),off,np.std(D))
        gg=g.copy(); gg[:,1]-=off; gg=gg[gg[:,0]<z[0,0]]; sets[n+' G+zr']=np.r_[gg,z]
for k,V in sets.items():
    if len(sys.argv)>1 and k not in sys.argv[1:]: continue
    n=k[:2]; v=visits(good(nw(n))); 
    lo,hi=V[0,0]-15,V[-1,0]+15; w=v[(v[:,0]>lo)&(v[:,0]<hi)]
    VV=V[(V[:,0]>w[0,0]-100)&(V[:,0]<w[-1,0]+100)]
    V1=V[np.sort(rng.permutation(len(V))[:130])]; s,tau,j=fitdrw(V1[:,0],V1[:,1],V1[:,2])
    sdV=V[:,1].std(ddof=1); sdW=w[:,3].std(ddof=1); sdW1=w[:,1].std(ddof=1); q=lambda x:np.percentile(x,90)-np.percentile(x,10)
    print('\n#',k,'nights',len(V),'visits',len(w),'sd V %.3f W2 %.3f W1 %.3f ratio %.2f'%(sdV,sdW,sdW1,sdW/sdV),'10-90 V %.2f W2 %.2f'%(q(V[:,1]),q(w[:,3])),'DRW s %.2f tau %.1f jit %.3f'%(s,tau,j))
    for win in(3,5,10,15):
        x=match(w[:,0],V[:,0],V[:,1],win); b,e,m,r=slope(x,w[:,3]); b1,e1,_,_=slope(x,w[:,1])
        # attenuation simulation, injected slope .5, 1
        out=[]
        for S in(.25,.5,1.):
            T=np.r_[V[:,0],w[:,0]]; X=drwsim(T,s,tau,j,600); Vs=X[:,:len(V)]+rng.normal(0,1,(600,len(V)))*np.sqrt(V[:,2]**2+j*j); Ws=S*X[:,len(V):]+rng.normal(0,.03,(600,len(w)))
            B=np.array([slope(match(w[:,0],V[:,0],a,win),c)[0] for a,c in zip(Vs[:200],Ws[:200])]); sd=Ws.std(1,ddof=1)
            out.append('inj %.2f: %.2f[%.2f,%.2f] P(<=obs) %.3f, P(sdW<=obs) %.4f'%(S,np.nanmedian(B),*np.nanpercentile(B,[2.5,97.5]),np.nanmean(B<=b),(sd<=sdW).mean()))
        print(' win %2d n%2d slope W2 %.3f±%.3f r %.2f | W1 %.3f±%.3f |'%(win,m,b,e,r,b1,e1),' ; '.join(out))
