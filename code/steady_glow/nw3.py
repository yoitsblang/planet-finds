import numpy as np,matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt; src=open('nw2.py').read(); exec(src[:src.index('fig,ax=')]); V=vis('Y5'); t,y=V[:,0],V[:,3]; T0=2459607-2400000.5
def r2(t,y,P,nh=1): A=np.c_[np.ones_like(t),*[g(2*np.pi*(h+1)*(t-T0)/P) for h in range(nh) for g in(np.sin,np.cos)]]; c=np.linalg.lstsq(A,y,rcond=None)[0]; return 1-((y-A@c)**2).sum()/((y-y.mean())**2).sum(),c
rng=np.random.default_rng(4)
for nh in(1,2):
    a,c=r2(t,y,230.2,nh); H=np.array([r2(t,rng.permutation(y),230.2,nh)[0] for _ in range(20000)]); Ps=1/np.linspace(1/1000,1/100,6000); S=np.array([r2(t,y,p,nh)[0] for p in Ps]); print(f'{nh} wave(s): explains {a:.2f} of W2; chance {np.mean(H>=a):.4f}; share of trial periods as good {np.mean(S>=a):.3f}; best periods',[(round(p,1),round(s,2)) for p,s in sorted(zip(Ps,S),key=lambda z:-z[1])[:400:50]])
ph=((t-T0)/230.2+.5)%1-.5; o=np.argsort(ph); print(' '.join('%.2f:%.2f'%(ph[i],y[i]) for i in o)); print('for P 228..236:',[(p,round(r2(t,y,p)[0],2)) for p in range(222,242,2)])
fig,ax=plt.subplots(1,2,figsize=(17,6))
for s in(-1,0,1): ax[0].errorbar(ph+s,y,V[:,4],fmt='s',c='r'); ax[0].plot(ph+s,V[:,1],'bo')
ax[0].invert_yaxis(); ax[0].set_xlim(-.7,.7); ax[1].plot(Ps,S); ax[1].axvline(230.2,c='r'); ax[1].set_xscale('log'); plt.savefig('pn/nw3.png',dpi=50)
