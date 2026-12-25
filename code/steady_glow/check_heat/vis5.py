from base import *
import matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt
fig,ax=plt.subplots(5,1,figsize=(16,22))
for a,n in zip(ax,ID):
    g=gaia(n)['g']; a.plot(g[:,0],g[:,1]-np.median(g[:,1]),'k.',ms=5,label='G')
    if n in('Y1','Y4','Y5'):
        for f,c in(('zr','r'),('zg','g')):
            z=ztf(n,f); a.plot(z[:,0],z[:,1]-np.median(z[:,1])+(1.5 if f=='zg' else 0),c+'.',ms=2,label=f)
    v=visits(good(nw(n))); a.plot(v[:,0],v[:,3]-np.median(v[:,3])-1.5,'bo-',label='W2'); a.plot(v[:,0],v[:,1]-np.median(v[:,1])-1.5,'c.-')
    a.invert_yaxis(); a.set_title(n); a.legend(loc=2); a.set_xlim(56600,61000); a.grid()
plt.tight_layout(); plt.savefig('all.png',dpi=65)
