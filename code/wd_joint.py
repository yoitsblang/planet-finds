"""TIC 290048573 and co: one fit of all passages: clock, length, depth behind, depth in front (phase free near .5). python wd/joint.py tic P T0 Dhours"""
import sys,numpy as np; sys.path.insert(0,'.'); sys.path.insert(0,'wd'); a=sys.argv; sys.argv=['x']; import final2 as F; from scipy.optimize import minimize
t,P,T0,D=a[1],float(a[2]),float(a[3]),float(a[4])/24; L=F.light(t)
def tr(x,D,st):  # box smoothed by the exposure
    return np.clip((D/2-np.abs(x)+st/2)/st,0,1)
W=max(2.6*D,.13); Sg=[]
for k,T,y in L:
    st=max(np.median(np.diff(T)),200/86400); n0,n1=int((T[0]-T0)/P)-1,int((T[-1]-T0)/P)+2
    for ph in(0,.5):
        for n in range(n0,n1):
            c=T0+(n+ph)*P; h=np.abs(T-c)<W
            if h.sum()<14 or (T[h]<c-D*.6).sum()<4 or (T[h]>c+D*.6).sum()<4 or (np.abs(T[h]-c)<D*.45).sum()<1: continue
            x,q=T[h],y[h]; X=(x-c)/W; B=np.stack([X**j for j in range(4)],1); o=np.abs(x-c)>D*.6; p,*_=np.linalg.lstsq(B[o],q[o],rcond=None); r=q-B@p; s=1.4826*np.median(np.abs(r[o]-np.median(r[o]))); g=np.abs(r)<np.where(o,3.5*s,99); x,q,B=x[g],q[g],B[g]; s=max(np.std((q-B@np.linalg.lstsq(B,q,rcond=None)[0])[np.abs(x-c)>D*.6]),1e-5); Q,_=np.linalg.qr(B); Sg.append((ph,k,x,q/s,Q,st,s,n))
print(t,'passages behind',sum(z[0]==0 for z in Sg),'in front',sum(z[0]==.5 for z in Sg))
def parts(p):
    dP,dT,D_,df=p; o={0:[0,0,0],.5:[0,0,0]}
    for ph,k,x,q,Q,st,s,n in Sg:
        c=T0+dT*.01+(n+ph)*(P+dP*1e-5)+(df*.01 if ph else 0); m=-tr(x-c,D_*D,st)/s; m=m-Q@(Q.T@m); y=q-Q@(Q.T@q); z=o[ph]; z[0]+=m@y; z[1]+=m@m; z[2]+=y@y
    return o
def cost(p): 
    if not .3<p[2]<2.2: return 1e9
    o=parts(p); return -max(o[0][0],0)**2/o[0][1]
best=min([minimize(cost,[a_,b,c,0],method='Nelder-Mead',options=dict(maxiter=400,initial_simplex=np.array([[a_,b,c,0],[a_+1,b,c,0],[a_,b+.4,c,0],[a_,b,c*1.2,0],[a_,b,c,0]]))) for a_ in(-1,1) for b in(-.4,.4) for c in(.8,1.1)],key=lambda z:z.fun); p=best.x; o=parts(p); N=sum(len(z[2]) for z in Sg)
print('P %.7f T0 %.5f length %.3f h'%(P+p[0]*1e-5,T0+p[1]*.01,p[2]*D*24)); print('BEHIND %.3f +- %.3f ppt'%(1e3*o[0][0]/o[0][1],1e3*o[0][1]**-.5)); 
# errors of clock by chi2 curve
for i,nm,u in((0,'P',1e-5),(1,'T0',.01),(2,'length h',D*24)):
    c0=cost(p); d=1e-3
    while d<5:
        q=p.copy(); q[i]+=d
        if cost(q)-c0>1: break
        d*=1.25
    print('  error of',nm,'%.7f'%(d*u))
r=[(lambda o:(1e3*o[.5][0]/o[.5][1],1e3*o[.5][1]**-.5))(parts([p[0],p[1],p[2],z])) for z in np.arange(-3,3.01,.25)]; print('IN FRONT at half a period: %.3f +- %.3f ppt'%r[12]); print('  scan of the front phase (hours, ppt/err):',[('%.1f'%(z*.24),'%.1f'%(a/b)) for z,(a,b) in zip(np.arange(-3,3.01,.25),r)])
ct=[(lambda o:(o[.5][0]/o[.5][1]**.5))(parts([p[0],p[1],p[2],z])) for z in np.r_[np.arange(-9,-3,.5),np.arange(3,9,.5)]]; print('  noise level of the scan away from it (sd in errors): %.2f'%np.std(ct))
