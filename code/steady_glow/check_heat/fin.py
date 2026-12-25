import sys; sys.argv=['x','none']
exec(open('claimA.py').read().split("for k,V in sets.items()")[0])
# upper limits on true slope; W2 = S*V + own noise, own noise sd chosen so total sd matches observed
for k,(s,tau,j) in {'Y0 G':(.64,15,.03),'Y3 G':(.42,17,.03),'Y4 G+zr':(.51,2.8,.03),'Y1 G+zr':(.23,87,.13)}.items():
    V=sets[k]; vv=visits(good(nw(k[:2]))); w=vv[(vv[:,0]>V[0,0]-15)&(vv[:,0]<V[-1,0]+15)]; al=visits(good(nw(k[:2]),False),how='mean'); al=al[(al[:,0]>V[0,0]-15)&(al[:,0]<V[-1,0]+15)]
    b0,e0,n0,_=slope(match(w[:,0],V[:,0],V[:,1],15),w[:,3]); ba=slope(match(al[:,0],V[:,0],V[:,1],15),al[:,3]); sdW=w[:,3].std(ddof=1)
    print(k,'W2 range %.2f sd %.3f; slope %.3f±%.3f n%d; all frames, means: %.3f±%.3f'%(np.ptp(w[:,3]),sdW,b0,e0,n0,ba[0],ba[1]),flush=True)
    T=np.r_[V[:,0],w[:,0]]; N=300; X=drwsim(T,s,tau,j,N); X*= (V[:,1].std()/X[:,:len(V)].std(1))[:,None]; VV=X[:,:len(V)]+rng.normal(0,j,(N,len(V))); M=np.array([match(w[:,0],V[:,0],a,15) for a in VV])
    for S in(0,.1,.15,.2,.25,.3,.4,.5,1):
        sv=X[:,len(V):].std(1,ddof=1); ex=np.sqrt(np.maximum(sdW**2-(S*sv)**2,.03**2)); W=S*X[:,len(V):]+rng.normal(size=(N,len(w)))*ex[:,None]
        B=np.array([slope(a,c)[0] for a,c in zip(M,W)]); print('   S %.2f median slope %.2f, P(slope<=obs) %.3f P(S*sdV alone<=sdW) %.3f'%(S,np.median(B),(B<=b0).mean(),(S*sv<=sdW).mean()))
# Y5
print('\nY5 2010 check'); L=list(csv.DictReader(open(R+'nw/Y5_2010.csv'))); A=np.array([[fl(r[x]) for x in('mjd','w1mpro_ep','w2mpro_ep')] for r in L]); A=A[np.isfinite(A).all(1)]
v=visits(good(nw('Y5'))); v=v[v[:,5]>=5]
def des(t,P): return np.c_[np.ones_like(t),np.cos(2*np.pi*t/P),np.sin(2*np.pi*t/P)]
for lo,hi in((55200,55350),(55400,55550)):
    s=(A[:,0]>lo)&(A[:,0]<hi); t=A[s,0].mean(); print('2010 mjd %.1f n%d W1 %.3f W2 %.3f sd %.3f'%(t,s.sum(),np.median(A[s,1]),np.median(A[s,2]),A[s,2].std()),'phase %.2f'%(((t-59606.5)/230.2+.5)%1-.5),{P:round(float((des(np.array([t]),P)@np.linalg.lstsq(des(v[:,0],P),v[:,3],rcond=None)[0])[0]),2) for P in(229.5,230.2,230.9,884.3,101.6)})
tt=np.r_[v[:,0],55286.4,55469.]; yy=np.r_[v[:,3],np.median(A[A[:,0]<55350,2]),np.median(A[A[:,0]>55400,2])]
f=np.linspace(1/3000,1/60,60000); 
def r2(P): D=des(tt,P); r=yy-D@np.linalg.lstsq(D,yy,rcond=None)[0]; return 1-r.var()/yy.var()
RR=np.array([r2(1/x) for x in f]); pk=[i for i in range(1,len(f)-1) if RR[i]>RR[i-1] and RR[i]>RR[i+1]]; pk=sorted(pk,key=lambda i:-RR[i])[:6]; print('with 2010, W2 alone:',[(round(1/f[i],1),round(RR[i],3),'dlnL %.1f'%(len(tt)/2*np.log((1-RR[i])/(1-RR[pk[0]])))) for i in pk],'at 230.2 %.3f'%r2(230.2))
# simulate: true 230.2 sine + .169 noise -> how often NEOWISE alone prefers 230 ; and true 884 / 101.6
for P0 in(230.2,884.3,101.6):
    t=v[:,0]; D0=des(t,P0); c=np.linalg.lstsq(D0,v[:,3],rcond=None)[0]; sd=(v[:,3]-D0@c).std(ddof=3); cnt=0; NN=20000
    Y=(D0@c)[None]+rng.normal(0,sd,(NN,len(t)))
    def best(rng_): 
        o=np.full(NN,-9.)
        for P in rng_: Q,_=np.linalg.qr(des(t,P)); Yc=Y-Y.mean(1,keepdims=True); o=np.maximum(o,1-((Y**2).sum(1)-((Y@Q)**2).sum(1))/(Yc**2).sum(1))
        return o
    a,b,d=best(np.linspace(226,234,17)),best(np.linspace(830,945,24)),best(np.linspace(100.8,102.4,17)); obs=.770-max(.716,.714); m=a-np.maximum(b,d); print('truth',P0,'230 wins',(m>0).mean(),'wins by >= observed margin',(m>=obs).mean())
# source position
g=[r for r in csv.DictReader(open('Y5_gaia.csv'))]; g=min(g,key=lambda r:(float(r['ra'])-279.6317)**2+(float(r['dec'])-8.3097)**2); u=10**(.4*(v[:,3]-np.median(v[:,3])))
for nm,col,x0,sc in(('E',6,float(g['ra']),np.cos(np.radians(8.31))),('N',7,float(g['dec']),1)):
    z=(v[:,col]-x0)*3600*sc; D=np.c_[np.ones_like(u),u]; c=np.linalg.lstsq(D,z,rcond=None)[0]; r=z-D@c; e=np.sqrt(np.diag(r@r/(len(z)-2)*np.linalg.inv(D.T@D))); print(nm,'varying source minus Gaia Y5 %.3f±%.3f arcsec; pull by constant light %.3f±%.3f'%(c[0],e[0],c[1],e[1]))
# neighbour + star dilution, colour temperature
zp1,zp2=309.54,171.787
def T(c):
    x=np.linspace(400,6000,56001); rr=(4.6028/3.3526)**3*np.expm1(14388/4.6028/x)/np.expm1(14388/3.3526/x); return x[np.argmin(abs(rr-zp1/zp2*10**(-.4*c)))]
for fr in(0,.25,1):
    f1=10**(-.4*v[:,1])-fr*10**(-.4*12.885); f2=10**(-.4*v[:,3])-fr*10**(-.4*12.873); m1,m2=-2.5*np.log10(f1),-2.5*np.log10(f2); c=m1-m2; p,cv=np.polyfit(m2,c,1,cov=True); print('neighbour share',fr,'swing W2 %.2f'%np.ptp(m2),'colour %.3f sd %.3f slope %.3f±%.3f'%(c.mean(),c.std(),p[0],np.sqrt(cv[0,0])),'T %.0f'%T(c.mean()),'T bright %.0f faint %.0f'%(T(np.polyval(p,m2.min())),T(np.polyval(p,m2.max()))))
bb=lambda l,T:l**-3/np.expm1(14388/l/T)
for Tf in(1300,1500):
    x=np.linspace(Tf,20000,200000); ratio=bb(4.6028,x)/bb(4.6028,Tf); Tb=x[np.argmin(abs(ratio-3.56))]; col=lambda T:-2.5*np.log10(bb(3.3526,T)/bb(4.6028,T)*zp2/zp1); print('pure temperature change x3.56 at 4.6um from',Tf,'to %.0f K, colour change %.2f mag'%(Tb,col(Tf)-col(Tb)))
# luminosity and Mira
d=2300*3.0857e16; Tq=T(.459); nuF=6.5133e13*zp2*10**(-.4*np.median(v[:,3]))*1e-26; h=6.626e-34;kB=1.381e-23;cc=2.998e8;nu=6.5133e13
B=2*h*nu**3/cc**2/np.expm1(h*nu/kB/Tq); Lbb=4*np.pi*d*d*5.67e-8*Tq**4/(np.pi*B)*nuF/nu/3.828e26; print('T %.0f dust L (2.3 kpc, bb) %.1f Lsun at median'%(Tq,Lbb),'radius AU of 230.2 d orbit for 1,2,3 Msun',[(M*(230.2/365.25)**2)**(1/3) for M in(1,2,3)],'grain radius at that T for L=5,20,50',[round((278/Tq)**2*2*np.sqrt(L),2) for L in(5,20,50)])
print('M_K at 2.33 kpc',12.25-5*np.log10(232.6),' Mira P230',-3.51*(np.log10(230.2)-2.38)-7.25)
for k in 'Y5 zr','Y5 zg':
    a=sets[k]; a=a[abs(a[:,1]-np.median(a[:,1]))<1.2]; D=des(a[:,0],230.2); c=np.linalg.lstsq(D,a[:,1],rcond=None)[0]; print(k,'sine amp %.3f'%np.hypot(c[1],c[2]),'sd',a[:,1].std(),'2-98 range',np.ptp(np.percentile(a[:,1],[2,98])))
