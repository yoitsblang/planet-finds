import sys; sys.argv=['x','none']
exec(open('claimA.py').read().split("for k,V in sets.items()")[0])
def bestlag(tw,w,V,lags,win,sm):
    out=[]
    for L in lags:
        x=np.full(len(tw),np.nan)
        for i,t in enumerate(tw):
            s=abs(V[:,0]-(t-L))<=max(win,sm)
            if s.sum()>=(1 if sm==0 else 3): x[i]=V[s,1].mean() if sm else V[np.argmin(abs(V[:,0]-(t-L))),1]
        b,e,n,r=slope(x,w); out.append((L,b,e,n,r))
    return np.array(out)
lags=np.arange(-200,201,10)
for k in 'Y0 G','Y3 G','Y4 zr','Y4 G+zr','Y1 G+zr':
    V=sets[k]; v=visits(good(nw(k[:2]))); w=v[(v[:,0]>V[0,0]-15)&(v[:,0]<V[-1,0]+15)]
    for sm in(0,30,75):
        a=bestlag(w[:,0],w[:,3],V,lags,10,sm); ok=a[:,3]>=max(6,.6*len(w)); a=a[ok]
        if not len(a): continue
        j=np.nanargmax(a[:,4]); c=0
        N=150
        for _ in range(N):
            p=bestlag(w[:,0],rng.permutation(w[:,3]),V,lags,10,sm)[ok]; c+=np.nanmax(p[:,4])>=a[j,4]
        l0=a[np.argmin(abs(a[:,0]))]
        print(k,'smooth',sm,'best positive lag (heat after) %.0f slope %.2f±%.2f n%d r %.2f, chance %.2f'%(*a[j],c/N),'| max slope over lags %.2f'%np.nanmax(a[:,1]),'| at lag %.0f slope %.2f±%.2f n%d r %.2f'%tuple(l0),flush=True)
# colour slopes: is visible change reddening?
for n in 'Y4','Y5','Y1':
    g=daybin(ztf(n,'zg')[:,:3]); r=daybin(ztf(n,'zr')[:,:3]); P=[(a[1],r[np.argmin(abs(r[:,0]-a[0])),1]) for a in g if np.min(abs(r[:,0]-a[0]))<.6]; P=np.array(P); c=np.cov(P.T); w_,U=np.linalg.eigh(c); u=U[:,1]; print(n,'zg vs zr n',len(P),'orthogonal slope dg/dr %.2f'%(u[0]/u[1]),'r %.2f'%np.corrcoef(P.T)[0,1])
for n in ID:
    q=gaia(n); b,r=q['bp'],q['rp']; print(n,'bp rp',len(b),len(r))
    if len(b)>10:
        P=np.array([(a[1],r[np.argmin(abs(r[:,0]-a[0])),1]) for a in b if np.min(abs(r[:,0]-a[0]))<.02]); s=(abs(P-np.median(P,0))<4*P.std(0)).all(1); P=P[s]; w_,U=np.linalg.eigh(np.cov(P.T)); u=U[:,1]; print('   dBP/dRP %.2f r %.2f'%(u[0]/u[1],np.corrcoef(P.T)[0,1]))
