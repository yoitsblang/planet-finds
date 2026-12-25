import csv,numpy as np,ep; src=open('y18.py').read(); exec(src[:src.index('f,ax=')].split("g,r=bn")[0]); g,r=bn(D['zg']),bn(D['zr']); from numpy.linalg import lstsq
def fit(o,P,nh=3): t,y=o[:,0],o[:,1]; A=np.c_[np.ones_like(t),*[fn(2*np.pi*(h+1)*t/P) for h in range(nh) for fn in(np.sin,np.cos)]]; c=lstsq(A,y,rcond=None)[0]; return ((y-A@c)**2).sum(),c
Ps=np.arange(215,248,.05); X=np.array([fit(r,p)[0]/len(r)/np.var(r[:,1])+fit(g,p)[0]/len(g)/np.var(g[:,1]) for p in Ps]); P=Ps[np.argmin(X)]; print('best period %.2f'%P)
# where is the hump on this clock: running median of ZTF
ph=(r[:,0]/P)%1; b=np.array([np.median(r[np.abs((ph-c+.5)%1-.5)<.05,1]) for c in np.arange(0,1,.05)]); print(' '.join('%.2f:%.2f'%z for z in zip(np.arange(0,1,.05),b))); pk=np.arange(0,1,.05)[np.argmin(b)]; print('hump at phase %.2f'%pk)
o=np.array(ep.lc('4479015857365129856')); t=o[:,0]+2455197.5-2458000; m=25.6237-2.5*np.log10(o[:,1]); k=t<r[:,0].min(); n=np.floor(t[k]/2); T=np.array([t[k][n==i].mean() for i in np.unique(n)]); M=np.array([np.median(m[k][n==i]) for i in np.unique(n)]); q=(T/P-pk+.5)%1-.5
S=lambda M:np.median(M[np.abs(q)>.1])-np.median(M[np.abs(q)<=.1]); s=S(M); rng=np.random.default_rng(1); sh=np.array([S(rng.permutation(M)) for _ in range(20000)]); print('Gaia epochs before ZTF',len(M),'in hump',(np.abs(q)<=.1).sum(),'brighter by %.2f mag, chance %.4f'%(s,(sh>=s).mean()))
for i in np.argsort(q): print('%.2f %.2f'%(q[i],M[i]),end=' | ')
# is it a clock at all: compare with shuffled seasons of ZTF residual power (keep 30-day blocks)
print(); Pq=np.exp(np.linspace(np.log(60),np.log(500),900)); pw=lambda o:max(1-fit(o,p,1)[0]/((o[:,1]-o[:,1].mean())**2).sum() for p in Pq); real=pw(r); B=np.floor(r[:,0]/30); u=np.unique(B); H=[]
for _ in range(60): 
    pm=dict(zip(u,rng.permutation(u))); y=r.copy(); 
    for a in u: src_=np.sort(np.where(B==pm[a])[0]); dst=np.where(B==a)[0]; y[dst,1]=r[np.resize(src_,len(dst)),1]
    H.append(pw(y))
print('power %.2f, highest of 60 block shuffles %.2f, median %.2f'%(real,max(H),np.median(H)))
