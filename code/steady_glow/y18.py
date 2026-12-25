import csv,numpy as np,matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt
R=[r for r in csv.DictReader(open('pn/ztf/Y5.csv'))]; D={}
for r in R: D.setdefault(r['filtercode'],[]).append((float(r['hjd'])-2458000,float(r['mag']),float(r['magerr'])))
def bn(o):
    o=np.array(sorted(o)); n=np.floor(o[:,0]+.2); return np.array([(o[n==i,0].mean(),np.median(o[n==i,1])) for i in np.unique(n)])
g,r=bn(D['zg']),bn(D['zr']); f,ax=plt.subplots(3,1,figsize=(18,14)); ax[0].plot(g[:,0],g[:,1]-.6,'g.',ms=5); ax[0].plot(r[:,0],r[:,1],'r.',ms=5); ax[0].invert_yaxis(); ax[0].grid(); ax[0].set_xticks(np.arange(200,3000,100))
import ep; o=np.array(ep.lc('4479015857365129856')); t=o[:,0]+2455197.5-2458000; ax[0].plot(t,25.6237-2.5*np.log10(o[:,1])-.05,'k+'); ax[0].set_xlim(-1100,3000)
P=np.exp(np.linspace(np.log(20),np.log(1200),12000))
def ls(o,P,nh=2):
    t,y=o[:,0],o[:,1]-o[:,1].mean(); out=[]
    for p in P: A=np.c_[np.ones_like(t),*[fn(2*np.pi*(h+1)*t/p) for h in range(nh) for fn in(np.sin,np.cos)]]; c=np.linalg.lstsq(A,y,rcond=None)[0]; out.append(1-((y-A@c)**2).sum()/(y**2).sum())
    return np.array(out)
Z=ls(r,P,1); G=ls(g,P,1); ax[1].plot(P,Z,'r'); ax[1].plot(P,G,'g'); ax[1].set_xscale('log'); ax[1].grid(which='both')
for n,z in(('r',Z),('g',G)): 
    i=[j for j in range(1,len(z)-1) if z[j]>z[j-1] and z[j]>z[j+1]]; i=sorted(i,key=lambda j:-z[j])[:8]; print(n,[(round(P[j],1),round(z[j],2)) for j in i])
p=P[np.argmax(Z)]; ax[2].plot((r[:,0]/p)%1,r[:,1],'r.'); ax[2].plot((r[:,0]/p)%1+1,r[:,1],'r.'); ax[2].invert_yaxis(); ax[2].set_title(p); plt.tight_layout(); plt.savefig('pn/y5_ztf.png',dpi=55)
