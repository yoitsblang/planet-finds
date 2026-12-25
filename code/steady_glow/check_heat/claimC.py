from base import *
import matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt
rng=np.random.default_rng(3)
def daybin(a,gap=.6):
    a=a[np.argsort(a[:,0])]; b=np.r_[0,np.cumsum(np.diff(a[:,0])>gap)]
    return np.array([(a[b==i,0].mean(),np.median(a[b==i,1]),(b==i).sum()) for i in range(b.max()+1)])
z={f:daybin(ztf('Y5',f)[:,:3]) for f in('zr','zg')}; G=daybin(gaia('Y5')['g'][:,:3])
v=visits(good(nw('Y5'))); v=v[v[:,5]>=5]
print('colour W1-W2 mean %.3f sd %.3f range'%((v[:,1]-v[:,3]).mean(),(v[:,1]-v[:,3]).std()),(v[:,1]-v[:,3]).min(),(v[:,1]-v[:,3]).max(),'colour vs W2 slope',np.polyfit(v[:,3],v[:,1]-v[:,3],1),'r',np.corrcoef(v[:,3],v[:,1]-v[:,3])[0,1])
def des(t,P,nh): return np.array([np.ones_like(t)]+[g(2*np.pi*h*t/P) for h in range(1,nh+1) for g in(np.cos,np.sin)]).T
def r2(t,y,P,nh=1):
    A=des(t,P,nh); c=np.linalg.lstsq(A,y,rcond=None)[0]; r=y-A@c; return 1-r.var()/y.var(),c
f=np.linspace(1/1500,1/40,6000)
for k,a in list(z.items())+[('G',G)]:
    m=a[:,1]; cl=abs(m-np.median(m))<1.2; t,m=a[cl,0],m[cl]
    for nh in 1,2:
        R=np.array([r2(t,m,1/x,nh)[0] for x in f]); pk=[i for i in range(1,len(f)-1) if R[i]>R[i-1] and R[i]>R[i+1]]; pk=sorted(pk,key=lambda i:-R[i])[:5]; print(k,'n',len(t),'nh',nh,[(round(1/f[i],1),round(R[i],3)) for i in pk],'R2 at 884: %.3f'%r2(t,m,884,nh)[0])
T0=59606.5
def brightphase(c,P,nh):   # time of brightest (min mag) relative to T0, in phase
    x=np.linspace(0,1,2001)[:-1]; A=des(T0+x*P,P,nh); y=A[:,1:]@c[1:]; return x[np.argmin(y)]
def wrap(x): return (x+.5)%1-.5
def lag(tr,yr,tw,yw,P,nhr):
    # fundamental and peak
    c=r2(tr,yr,P,nhr)[1]; d=r2(tw,yw,P,1)[1]; pf=lambda c:np.arctan2(-c[2],-c[1])/(2*np.pi)
    return wrap(pf(d)-pf(c)), wrap(brightphase(d,P,1)-brightphase(c,P,nhr)), wrap(brightphase(d,P,1)), wrap(brightphase(c,P,nhr))
ov=(v[:,0]>58190)&(v[:,0]<60480)
for k in 'zr','zg':
    a=z[k]; cl=(abs(a[:,1]-np.median(a[:,1]))<1.2); aa=a[cl]
    for lab,(t0,t1) in dict(overlap=(58190,60480),all=(0,1e9)).items():
        q=(aa[:,0]>t0)&(aa[:,0]<t1); w=v[(v[:,0]>t0)&(v[:,0]<t1)]
        for col,cn in((3,'W2'),(1,'W1')):
          for nh in 1,2:
            L=lag(aa[q,0],aa[q,1],w[:,0],w[:,col],230.2,nh)
            B=[]
            blk=np.floor((aa[q,0]-58190)/115).astype(int); ub=np.unique(blk)
            for _ in range(1500):
                P=230.2+rng.normal(0,.8)
                s=np.concatenate([np.where(blk==b)[0] for b in rng.choice(ub,len(ub))]); i=rng.integers(0,len(w),len(w))
                if len(np.unique(i))<5: continue
                B.append(lag(aa[q,0][s],aa[q,1][s],w[i,0],w[i,col],P,nh)[:2])
            B=np.array(B); md=lambda j:wrap(B[:,j]-L[j])*230.2
            print(k,lab,cn,'nW',len(w),'nh',nh,'W minus visible: fundamental %.1f d [%.0f,%.0f 95%%], sd %.1f, P(lag>=0) %.4f ; peak-to-peak %.1f d sd %.1f P %.4f'%(L[0]*230.2,*(L[0]*230.2+np.percentile(md(0),[2.5,97.5])),md(0).std(),(L[0]*230.2+md(0)>=0).mean(),L[1]*230.2,md(1).std(),(L[1]*230.2+md(1)>=0).mean()),'| phase W %.3f vis %.3f'%(L[2],L[3]))
fig,ax=plt.subplots(3,1,figsize=(13,15))
for k,c,o in(('zr','r',0),('zg','g',1)):
    a=z[k]; ax[0].plot(a[:,0],a[:,1]-np.median(a[:,1])+o,c+'.',ms=3); ph=wrap((a[:,0]-T0)/230.2)
    for s in(-1,0,1): ax[1].plot(ph+s,a[:,1]-np.median(a[:,1])+o,c+'.',ms=3)
ax[0].plot(G[:,0],G[:,1]-15.1,'k.'); ax[0].plot(v[:,0],v[:,3]-11.5,'bo-')
for q in range(-13,7): ax[0].axvline(T0+q*230.2,color='r',lw=.4)
ph=wrap((v[:,0]-T0)/230.2)
for s in(-1,0,1): ax[1].scatter(ph+s,v[:,3]-11.5,c=v[:,0],cmap='viridis',s=40)
ax[1].set_xlim(-1,1)
ax[2].plot(ph,v[:,3],'bo'); [ax[2].text(p,m,'%d'%t) for p,m,t in zip(ph,v[:,3],v[:,0])]
for a in ax: a.invert_yaxis(); a.grid()
plt.tight_layout(); plt.savefig('y5.png',dpi=65)
