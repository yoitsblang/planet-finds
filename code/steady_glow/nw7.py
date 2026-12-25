# without matching: can W2 follow the visible light at all? and what slope would matching return if it did
import numpy as np; src=open('nw2.py').read(); exec(src[:src.index('fig,ax=')]); rng=np.random.default_rng(3)
for k in('Y0','Y1','Y3','Y4'):
    n,s=I[k]; V=vis(k); o=np.array(ep.lc(s)); t=o[:,0]+55197.0; m=25.6237-2.5*np.log10(o[:,1]); T,Mg=t,m
    if os.path.exists(f'pn/ztf/{k}.csv'):
        r=np.array([(float(x['mjd']) if 'mjd' in x else float(x['hjd'])-2400000.5,float(x['mag'])) for x in csv.DictReader(open(f'pn/ztf/{k}.csv')) if x['filtercode']=='zr']); d=[np.median(r[np.abs(r[:,0]-u)<1.5,1])-v for u,v in zip(t,m) if (np.abs(r[:,0]-u)<1.5).any()]; r[:,1]-=np.median(d); T,Mg=np.r_[t,r[:,0]],np.r_[m,r[:,1]]
    # one value per 10 days
    b=np.floor(T/10); X=np.array([np.median(Mg[b==u]) for u in np.unique(b)]); H=[np.std(rng.choice(X,len(V),replace=False if len(X)>=len(V) else True)) for _ in range(5000)]; lo=np.percentile(H,2.5)
    print(n,'W2 scatter %.3f | visible scatter %.2f, in random sets of %d visits at least %.2f -> largest slope the scatter allows %.2f'%(V[:,3].std(),X.std(),len(V),lo,V[:,3].std()/lo),end=' | ')
    # injection: true visible at the W2 date = nearest single point within 15 d, matching uses median of the OTHER points
    for sl in(.5,1.):
        out=[]
        for _ in range(400):
            P=[]
            for v in V:
                q=np.where(np.abs(T-v[0])<15)[0]
                if len(q)<2: continue
                j=rng.choice(q); P.append((np.median(Mg[q]),sl*Mg[j]+rng.normal(0,.08)))
            P=np.array(P); out.append(np.polyfit(P[:,0],P[:,1],1)[0]) if len(P)>4 else None
        if out: print('fake slope %.1f comes back as %.2f (%.2f to %.2f)'%(sl,np.median(out),*np.percentile(out,(2.5,97.5))),end='; ')
    print()
