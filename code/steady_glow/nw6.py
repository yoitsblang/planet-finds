import numpy as np; src=open('nw2.py').read(); exec(src[:src.index('fig,ax=')]); V=vis('Y5'); t,y,e=V[:,0],V[:,3],np.maximum(V[:,4],.02); T0=2459607-2400000.5; rng=np.random.default_rng(11)
A=np.c_[np.ones_like(t),np.sin(2*np.pi*(t-T0)/230.2),np.cos(2*np.pi*(t-T0)/230.2)]; Q,_=np.linalg.qr(A)
def R2(Y): Yc=Y-Y.mean(0); return ((Q.T@Yc)**2).sum(0)/(Yc**2).sum(0)
D=np.abs(t[:,None]-t); obs=R2(y[:,None])[0]; print('observed %.3f, visits %d, spacing %s'%(obs,len(t),np.round(np.diff(t)).astype(int)))
def ll(tau,s): 
    C=s*s*np.exp(-D/tau)+np.diag(e**2); L=np.linalg.cholesky(C); o=np.ones(len(t)); Ci=np.linalg.inv(C); m=(o@Ci@y)/(o@Ci@o); r=y-m; return -.5*r@Ci@r-np.log(np.diag(L)).sum()
g=[(ll(a,s),a,s) for a in np.geomspace(5,8000,60) for s in np.geomspace(.1,1.5,40)]; b=max(g); print('best drift: tau %.0f d, size %.2f'%b[1:]); print('taus within 2 of best: %.0f to %.0f'%(min(x[1] for x in g if x[0]>b[0]-2),max(x[1] for x in g if x[0]>b[0]-2)))
for tau in(b[1],50,100,200,300,500,1000,3000):
    s=max((ll(tau,s),s) for s in np.geomspace(.1,3,60))[1]; C=s*s*np.exp(-D/tau)+np.diag(e**2); Y=np.linalg.cholesky(C)@rng.standard_normal((len(t),40000)); print('tau %5.0f size %.2f: share reaching it %.5f'%(tau,s,(R2(Y)>=obs).mean()))
# leave-out checks
for lab,k in(('without brightest',np.arange(len(t))!=np.argmin(y)),('first half',t<np.median(t)),('second half',t>=np.median(t))):
    a=A[k]; c=np.linalg.lstsq(a,y[k],rcond=None)[0]; r=1-((y[k]-a@c)**2).sum()/((y[k]-y[k].mean())**2).sum(); print(lab,'R2 %.2f half swing %.2f peak phase %.2f'%(r,np.hypot(*c[1:]),((np.arctan2(-c[1],-c[2])/(2*np.pi))+.5)%1-.5))
