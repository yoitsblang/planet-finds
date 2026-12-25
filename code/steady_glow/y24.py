import csv,numpy as np,ep,matplotlib,datetime as dt; matplotlib.use('Agg'); import matplotlib.pyplot as plt; src=open('y18.py').read(); exec(src[:src.index('f,ax=')].split("g,r=bn")[0]); g,r=bn(D['zg']),bn(D['zr'])
def X(P,o,nh=3): t,y=o[:,0],o[:,1]; A=np.c_[np.ones_like(t),*[fn(2*np.pi*(h+1)*t/P) for h in range(nh) for fn in(np.sin,np.cos)]]; c=np.linalg.lstsq(A,y,rcond=None)[0]; return ((y-A@c)**2).sum(),c
Ps=np.arange(218,243,.1); rng=np.random.default_rng(5); B=np.floor(r[:,0]/60); u=np.unique(B); BP=[];BT=[]
for i in range(int(__import__('os').environ.get('NB','150'))):
    pick=rng.choice(u,len(u)) if i else u; o=np.vstack([r[B==a] for a in pick]); p=Ps[np.argmin([X(P,o)[0] for P in Ps])]; c=X(p,o)[1]; ph=np.arange(0,1,.005); m=c[0]+sum(c[1+2*h]*np.sin(2*np.pi*(h+1)*ph)+c[2+2*h]*np.cos(2*np.pi*(h+1)*ph) for h in range(3)); T=ph[np.argmin(m)]*p; n0=round((1500-T)/p); BP.append(p); BT.append(T+n0*p)
BP,BT=np.array(BP),np.array(BT); P=BP[0]; T=BT[0]; print('period %.1f ± %.1f, brightest at JD %.0f ± %.0f'%(P,BP.std(),2458000+T,BT[np.abs(BT-T)<100].std()))
for k in range(4,13):
    d=T+k*P; s=(BT.std()**2*0+ (k*BP.std())**2)**.5; day=dt.date(2017,9,3)+dt.timedelta(days=float(d)); print(k,day,'± %.0f d'%s)
# color of the hump
ph=lambda t:((t-T)/P+.5)%1-.5
G=dict(zip(np.floor(g[:,0]+.2),g[:,1])); c=np.array([(t,m,G[np.floor(t+.2)]-m) for t,m in r if np.floor(t+.2) in G]); q=np.abs(ph(c[:,0])); print('g-r in the hump %.3f, outside %.3f; r %.2f / %.2f; nights %d'%(np.median(c[q<.08,2]),np.median(c[q>.25,2]),np.median(c[q<.08,1]),np.median(c[q>.25,1]),len(c))); f_=c[:,1]>np.percentile(c[:,1],95); print('g-r when faintest 5%%: %.3f'%np.median(c[f_,2]))
S='#fcfcfb'; ink='#0b0b0b'; soft='#52514e'; plt.rcParams.update({'font.family':'Segoe UI','font.size':12.5,'axes.edgecolor':'#c3c2b7','axes.labelcolor':soft,'xtick.color':soft,'ytick.color':soft})
o=np.array(ep.lc('4479015857365129856')); t=o[:,0]+2455197.5-2458000; m=25.6237-2.5*np.log10(o[:,1]); k=t<r[:,0].min()
f,ax=plt.subplots(figsize=(12.5,6.6),facecolor=S); ax.set_facecolor(S); ax.grid(color='#e6e5e1',lw=.8); ax.set_axisbelow(True); [ax.spines[z].set_visible(False) for z in('top','right')]
off=np.median(m[k][np.abs(ph(t[k]))>.2])-np.median(r[np.abs(ph(r[:,0]))>.2,1])
for s in(-1,0,1): ax.plot(ph(r[:,0])*P+s*P,r[:,1],'o',ms=4.2,color='#b9b7b1',mec=S,mew=.3,label='ZTF telescope, 2018 to 2025' if s==0 else None); ax.plot(ph(t[k])*P+s*P,m[k]-off,'o',ms=9.5,color='#0d8f7c',mec=S,mew=1.3,label='Gaia satellite, 2014 to 2018 (not used to set the clock)' if s==0 else None)
ax.set_xlim(-170,170); ax.set_ylim(16.75,14.45); ax.set_xlabel('Days before and after the predicted brightest moment'); ax.set_ylabel('Brightness (magnitude, up = brighter)'); ax.legend(loc=(.445,.05),frameon=False,fontsize=12.5,labelcolor=ink)
f.subplots_adjust(left=.075,right=.975,top=.82,bottom=.11); f.text(.075,.93,'J1838+0818 brightens about every 230 days',fontsize=22,fontweight='bold',color=ink); f.text(.075,.875,'All its nights folded onto one 230-day cycle. The scattered low points are the sudden fadings.',fontsize=13.5,color=soft); f.savefig('clock_230_days.png',dpi=110,facecolor=S)
