import numpy as np; src=open('y20.py').read(); exec(src[:src.index("orb=lambda")]); print('chi2 without orbit %.1f for %d points'%(fit(M0,j,cl)[1],cl.sum()))
F,q,yr=d['F'],d['q'],d['yr']; f2=F/np.median(F)-1
orb=lambda P:np.c_[M0,*[a*g(2*np.pi*t/P) for a in(d['s'],d['c']) for g in(np.sin,np.cos)]]
def gain(y_,P):
    global y; keep=y; y=y_; a=fit(M0,j,cl)[1]; b=fit(orb(P),j,cl)[1]; y=keep; return a-b
g=gain(y,229.7); p0,_,r0,W0=fit(M0,j,cl); m0=M0@p0; res=(y-m0)
order=np.argsort(t); nights=np.split(order,np.where(np.diff(t[order])>1.5)[0]+1); rng=np.random.default_rng(7); H=[]
blocks=[np.concatenate(nights[i:i+3]) for i in range(0,len(nights),3)]
for _ in range(400):
    pr=rng.permutation(len(blocks)); src_=np.concatenate([blocks[i] for i in pr])[:len(y)]; rr=np.empty(len(y)); rr[order]=res[src_]*rng.choice([-1,1]); H.append(gain(m0+rr,229.7))
print('gain at 229.7 d %.1f; mocks as good %.3f; mock median %.1f'%(g,np.mean(np.array(H)>=g),np.median(H)))
Ps=1/np.linspace(1/1000,1/60,1500); G=np.array([gain(y,P) for P in Ps]); print('trial periods as good %.3f'%np.mean(G>=g),[(round(a,1),round(b,1)) for a,b in sorted(zip(Ps,G),key=lambda z:-z[1])[:60:6]])
p,x,r,W=fit(orb(229.7),j,cl); M=orb(229.7); C=np.linalg.inv((M*W[:,None]).T@(M*W[:,None])); a=np.linalg.svd(p[-4:].reshape(2,2))[1]; print('orbit terms',np.round(p[-4:],3),'+-',np.round(np.sqrt(np.diag(C))[-4:],3),'ellipse %.2f x %.2f mas, parallax %.2f+-%.2f'%(*a,p[4],C[4,4]**.5))
