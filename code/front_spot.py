"""TOI-5307 dips with the star's spots taken out: straight line + curve through 5 h around each passage"""
import numpy as np
Z=np.load('duo/lc/369477998.npz'); P=5.298012322564944; T0=2459490.9703454217; R=0.62; res={}
for nm,ph in(('behind',0),('front',.5)):
    v=[]
    for k in Z.files:
        a=Z[k]; t=a[0]+(2457000 if np.nanmedian(a[0])<1e6 else 0); o=np.isfinite(t)&np.isfinite(a[1]); t,y=t[o],a[1][o]; y=y/np.median(y)
        for n in range(int((t[0]-T0)/P)-1,int((t[-1]-T0)/P)+2):
            c=T0+(n+ph)*P; x=(t-c)*24; h=np.abs(x)<7; 
            if h.sum()<40 or (np.abs(x)<.7).sum()<3 or (x[h]<-2).sum()<8 or (x[h]>2).sum()<8: continue
            x,q=x[h],y[h]; tr=np.clip((.85-np.abs(x))/.12,0,1); u=(np.abs(x)<.68)|(np.abs(x)>1.05); A=np.stack([np.ones_like(x),x,x**2,x**3,-tr],1); 
            for _ in range(3): p,*_=np.linalg.lstsq(A[u],q[u],rcond=None); r=q-A@p; s=1.48*np.median(np.abs(r[u])); u&=np.abs(r)<4*s
            C=np.linalg.inv(A[u].T@A[u])*s*s; v.append((k,n,p[4]*1e3,np.sqrt(C[4,4])*1e3))
    w=np.array([[a[2],a[3]] for a in v]); W=1/w[:,1]**2; m=(w[:,0]*W).sum()/W.sum(); print(nm,'%.2f +- %.2f ppt'%(m,W.sum()**-.5),'chi2/n %.1f/%d'%((((w[:,0]-m)/w[:,1])**2).sum(),len(w)),[(a[0],'%.1f+-%.1f'%a[2:]) for a in v])
