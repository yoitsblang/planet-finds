import sys,numpy as np; sys.path.insert(0,'wd'); import gpair as G
r=np.random.default_rng(5); P,T0,D=1.4833885,2460173.47888,.55
for b in('g','bp','rp'):
    res,n,sc,wd,o=G.pairs('wd/asn/ga_A.csv',P,T0,D,b); d,e,k,l=res['behind']; z=o[:,0]/o[:,1]/sc; s=np.array([v[1] for v in l]); w=1/s**2
    m=np.array([-(r.choice(z,len(s))*s*w).sum()/w.sum() for _ in range(200000)]); print(b.upper(),'dip %.1f+-%.1f'%(d,e),'by luck from the star\'s own ordinary pairs: %d of 200000 as deep'%(m>=d).sum(),'all lower by luck %.4f'%np.mean(z<0)**1)
# the same clock moved to every other place on the orbit (G only): how often does a window with 3 or more transits look this good
t=np.linspace(0,1,1500,endpoint=False); H=[]
for c in t:
    if min(c,1-c)*P*24<.9: continue
    res,*_=G.pairs('wd/asn/ga_A.csv',P,T0+c*P,D,'g')
    if 'behind' in res and res['behind'][2]>=2: H.append((res['behind'][0]/res['behind'][1],c,res['behind'][2]))
H=np.array(H); print('other places with 2+ transits: %d, best %.1f sigma, share over 3 sigma %.3f'%(len(H),H[:,0].max(),(H[:,0]>3).mean()),'| here %.1f sigma'%(res0:=G.pairs('wd/asn/ga_A.csv',P,T0,D,'g')[0]['behind'][0]/G.pairs('wd/asn/ga_A.csv',P,T0,D,'g')[0]['behind'][1]))
