import numpy as np,csv; src=open('nw2.py').read(); exec(src[:src.index('fig,ax=')]); V=vis('Y5'); T0=2459607-2400000.5; t=V[:,0]
R=np.array([(f(r['mjd']),f(r['w1mpro_ep']),f(r['w2mpro_ep']),f(r['w2sigmpro_ep'])) for r in csv.DictReader(open('pn/nw/Y5_2010.csv')) if f(r['qi_fact'])>0 and r['cc_flags'][:2]=='00']); R=R[np.isfinite(R[:,:3]).all(1)]; R=R[np.argsort(R[:,0])]; G=np.split(R,np.where(np.diff(R[:,0])>20)[0]+1)
import datetime as dt; D=lambda m:(dt.date(1858,11,17)+dt.timedelta(days=float(m))).isoformat()
rng=np.random.default_rng(2)
for c,j,b in((3,2,'W2'),(1,1,'W1')):
    A=lambda x,P:np.c_[np.ones_like(x),np.sin(2*np.pi*(x-T0)/P),np.cos(2*np.pi*(x-T0)/P)]
    co=np.linalg.lstsq(A(t,230.2),V[:,c],rcond=None)[0]; res=V[:,c]-A(t,230.2)@co; print(b,'wave: mean %.2f, half swing %.2f, leftover scatter %.2f'%(co[0],np.hypot(*co[1:]),res.std()))
    for g in G:
        x=np.array([g[:,0].mean()]); p=(A(x,230.2)@co)[0]; pr=[(A(x,P)@np.linalg.lstsq(A(t,P),V[:,c],rcond=None)[0])[0] for P in 230.2+rng.normal(0,.7,300)]; print('  ',D(x[0]),'n',len(g),b,'seen %.2f'%np.median(g[:,j]),'predicted %.2f (%.2f to %.2f)'%(p,*np.percentile(pr,(5,95))),'difference %.2f'%(np.median(g[:,j])-p),'phase %.2f'%(((x[0]-T0)/230.2+.5)%1-.5))
# best period with 2010 added
tt=np.r_[t,[g[:,0].mean() for g in G]]; yy=np.r_[V[:,3],[np.median(g[:,2]) for g in G]]; Ps=np.arange(215,245,.05); S=np.array([((yy-A(tt,P)@np.linalg.lstsq(A(tt,P),yy,rcond=None)[0])**2).sum() for P in Ps]); b=Ps[np.argmin(S)]; s2=S.min()/(len(tt)-4); k=Ps[S<S.min()+s2]; print('heat period with 2010: %.1f (%.1f to %.1f)'%(b,k.min(),k.max()))
ph=((t-T0)/230.2+.5)%1-.5; print('color W1-W2 by phase:',' '.join('%.2f:%.2f'%(ph[i],V[i,1]-V[i,3]) for i in np.argsort(ph)))
