from base import *
rng=np.random.default_rng(1)
def fit(t,y,P,nh=1,w=None,extra=None):
    A=[np.ones_like(t)]
    for h in range(1,nh+1): A+=[np.cos(2*np.pi*h*t/P),np.sin(2*np.pi*h*t/P)]
    if extra is not None: A+=extra
    A=np.array(A).T; W=np.ones_like(t) if w is None else w
    c,_,_,_=np.linalg.lstsq(A*W[:,None],y*W,rcond=None); r=(y-A@c)*W; mu=(W*W*y).sum()/(W*W).sum()
    return 1-(r@r)/(((y-mu)*W)@((y-mu)*W)),c,y-A@c
raw=nw('Y5'); cuts={'strict':good(raw),'all':good(raw,False),'nocc_qual10':{k:x[(raw['qual_frame']>=5)&np.isfinite(raw['w2mpro'])&np.isfinite(raw['w1sigmpro'])] for k,x in raw.items()}}
for nm,d in cuts.items():
    for how in 'med','mean':
        v=visits(d,how=how); u=v[v[:,5]>=5]; t=u[:,0]; 
        print(nm,how,'visits',len(v),len(u),'W2 R2(230.2) %.3f W1 %.3f'%(fit(t,u[:,3],230.2)[0],fit(t,u[:,1],230.2)[0]),'all visits %.3f'%fit(v[:,0],v[:,3],230.2)[0],'amp W2 %.3f W1 %.3f'%(np.hypot(*fit(t,u[:,3],230.2)[1][1:]),np.hypot(*fit(t,u[:,1],230.2)[1][1:])))
v=visits(cuts['strict']); v=v[v[:,5]>=5]; t=v[:,0]; y=v[:,3]
print('visit spacings',np.diff(t).round(0),'range W2',np.ptp(y))
f=np.linspace(1/3000,1/60,40000); R=np.array([fit(t,y,1/x)[0] for x in f])
pk=[i for i in range(1,len(f)-1) if R[i]>R[i-1] and R[i]>R[i+1]]; pk=sorted(pk,key=lambda i:-R[i])[:14]
print('W2 alone peaks 60-3000 d:',[(round(1/f[i],1),round(R[i],3)) for i in pk])
s=(1/f>=100)&(1/f<=1000)
print('best in 200-260 d', max((R[i],1/f[i]) for i in range(len(f)) if 200<1/f[i]<260),' best 700-1100',max((R[i],1/f[i]) for i in range(len(f)) if 700<1/f[i]<1100))
r0=fit(t,y,230.2)[0]
# parity/position controls
par=(np.arange(len(t))%2).astype(float)
print('with parity term R2',fit(t,y,230.2,extra=[par])[0],'parity only R2',np.corrcoef(par,y)[0,1]**2,'corr nb',np.corrcoef(v[:,10],y)[0,1] if v[:,10].std()>0 else 'nb const','w2rchi2 r %.2f'%np.corrcoef(v[:,9],y)[0,1],'w1rchi2 r %.2f'%np.corrcoef(v[:,8],y)[0,1],'dec r %.2f'%np.corrcoef(v[:,7],y)[0,1])
for p in 0,1:
    q=par==p; print('parity',p,'n',q.sum(),'R2 %.3f'%fit(t[q],y[q],230.2)[0],'phase %.3f amp %.2f'%((lambda c:(np.arctan2(-c[2],-c[1])/(2*np.pi)%1,np.hypot(c[1],c[2])))(fit(t[q],y[q],230.2)[1])))
# chance: shuffles
N=100000; A=np.c_[np.ones_like(t),np.cos(2*np.pi*t/230.2),np.sin(2*np.pi*t/230.2)]; Q,_=np.linalg.qr(A); 
def r2(Y): Yc=Y-Y.mean(1,keepdims=True); pr=Y@Q; return 1-((Y**2).sum(1)-(pr**2).sum(1))/(Yc**2).sum(1)
sh=np.concatenate([r2(np.array([rng.permutation(y) for _ in range(5000)])) for _ in range(N//5000)]); print('shuffle p fixed',(sh>=r0).mean(),'of',N)
for tau in 30,100,200,300,500,1000,2000:
    X=np.zeros((N,len(t))); X[:,0]=rng.normal(size=N)
    for i in range(1,len(t)): a=np.exp(-(t[i]-t[i-1])/tau); X[:,i]=a*X[:,i-1]+np.sqrt(1-a*a)*rng.normal(size=N)
    print('DRW tau',tau,'p',(r2(X)>=r0).mean())
# best DRW tau for W2, and random quasi-periodic at random period
dt=abs(t[:,None]-t[None])
for tau in 1,50,100,200,300,500,1000,3000:
    b=-1e9
    for S in np.linspace(.1,1.5,40):
        K=S*S*np.exp(-dt/tau)+.02**2*np.eye(len(t)); L=np.linalg.cholesky(K); o=np.linalg.solve(L,np.ones_like(y)); z=np.linalg.solve(L,y); mu=(o@z)/(o@o); r=z-mu*o; b=max(b,-.5*r@r-np.log(np.diag(L)).sum())
    print('DRW fit tau',tau,'lnL %.2f'%b)
rs=fit(t,y,230.2)[2]; print('sine resid sd %.3f lnL %.2f'%(rs.std(),-len(t)*np.log(rs.std())-len(t)/2),'resid',rs.round(2))
# exclude ZTF period scan: period range ±
for P in 226,228,229,230.2,231,232,234: print(P,'%.3f'%fit(t,y,P)[0],end=' | ')
print()
# leave out
print('leave-one-out R2 min %.3f'%min(fit(np.delete(t,i),np.delete(y,i),230.2)[0] for i in range(len(t))))
print('halves',[ '%.3f'%fit(t[q],y[q],230.2)[0] for q in (t<58600,t>=58600)])
