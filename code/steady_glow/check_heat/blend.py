from base import *
# centroid vs 1/flux: pos = pv + C*(pc-pv)/F
for n in ID:
    d=good(nw(n)); v=visits(d,how='med')
    if n=='Y5': v=v[1:]
    r0,d0=v[:,6].mean(),v[:,7].mean()
    x=(v[:,6]-r0)*3600*np.cos(np.radians(d0)); y=(v[:,7]-d0)*3600
    # parity: scan direction
    par=np.arange(len(v))%2
    for b,c in (('W1',1),('W2',3)):
        F=10**(-.4*(v[:,c]-np.median(v[:,c]))); u=1/F
        for nm,z in(('E',x),('N',y)):
            A=np.c_[np.ones_like(u),u-1,par-.5]; co,_,_,_=np.linalg.lstsq(A,z,rcond=None); rs=z-A@co; s2=rs@rs/(len(z)-3); er=np.sqrt(np.diag(s2*np.linalg.inv(A.T@A)))
            print(n,b,nm,'corr with mag %.2f'%np.corrcoef(v[:,c],z)[0,1],'slope vs 1/F %.3f±%.3f'%(co[1],er[1]),'parity %.3f±%.3f'%(co[2],er[2]),'pos at 1/F=0: %.3f'%(co[0]-co[1]), 'abs', d0+ (co[0]-co[1])/3600 if nm=='N' else r0+(co[0]-co[1])/3600/np.cos(np.radians(d0)),'rms %.3f'%np.sqrt(s2))
