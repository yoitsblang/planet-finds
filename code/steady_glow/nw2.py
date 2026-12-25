import csv,numpy as np,ep,os,matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt
I=dict(Y0=('J1108','5350071233982711936'),Y1=('J0649','2925976745632534144'),Y3=('J1405','5852075425374215168'),Y4=('J0512','3394744250999062528'),Y5=('J1838','4479015857365129856'))
f=lambda x:float(x) if x not in('','null') else np.nan
def vis(k):
    R=[r for r in csv.DictReader(open(f'pn/nw/{k}.csv')) if f(r['qual_frame'])>0 and f(r['qi_fact'])>0 and r['cc_flags'][:2]=='00' and (f(r['saa_sep'])>5 or f(r['saa_sep'])<-5)]
    A=np.array([(f(r['mjd']),f(r['w1mpro']),f(r['w1sigmpro']),f(r['w2mpro']),f(r['w2sigmpro'])) for r in R]); A=A[np.isfinite(A).all(1)]; A=A[np.argsort(A[:,0])]; O=[]
    for g in np.split(A,np.where(np.diff(A[:,0])>20)[0]+1):
        if len(g)<4: continue
        o=[g[:,0].mean()]
        for c in(1,3): m=np.median(g[:,c]); s=1.4826*np.median(np.abs(g[:,c]-m)); o+=[m,max(s/len(g)**.5,.008)]
        O.append(o+[len(g)])
    return np.array(O)
fig,ax=plt.subplots(5,2,figsize=(17,20),gridspec_kw=dict(width_ratios=(3,1)))
for (k,(n,s)),a in zip(I.items(),ax):
    if not os.path.exists(f'pn/nw/{k}.csv'): continue
    V=vis(k); o=np.array(ep.lc(s)); t=o[:,0]+55197.0; m=25.6237-2.5*np.log10(o[:,1]); Z=None
    if os.path.exists(f'pn/ztf/{k}.csv'):
        r=np.array([(float(x['mjd']) if 'mjd' in x else float(x['hjd'])-2400000.5,float(x['mag'])) for x in csv.DictReader(open(f'pn/ztf/{k}.csv')) if x['filtercode']=='zr'])
        d=[np.median(r[np.abs(r[:,0]-u)<1.5,1])-v for u,v in zip(t,m) if (np.abs(r[:,0]-u)<1.5).any()]; off=np.median(d) if d else np.nan; Z=r.copy(); Z[:,1]-=off; print(n,'ZTF minus Gaia %.2f from %d'%(off,len(d)))
    T=np.r_[t,Z[:,0]] if Z is not None and np.isfinite(off) else t; Mg=np.r_[m,Z[:,1]] if Z is not None and np.isfinite(off) else m; P=[]
    for v in V:
        q=np.abs(T-v[0])<15
        if q.sum(): P.append((np.median(Mg[q]),v[1],v[3],v[4],q.sum(),np.ptp(Mg[q])))
    P=np.array(P); a[0].plot(T,Mg-np.median(Mg),'.',c='#bbb',ms=3); a[0].errorbar(V[:,0],V[:,1]-np.median(V[:,1]),V[:,2],fmt='o',c='b'); a[0].errorbar(V[:,0],V[:,3]-np.median(V[:,3]),V[:,4],fmt='s',c='r'); a[0].invert_yaxis(); a[0].set_title(f'{n}: grey optical, blue W1, red W2')
    msg=f'{n} visits {len(V)} matched {len(P)} | W1 std {V[:,1].std():.3f} range {np.ptp(V[:,1]):.2f}, W2 std {V[:,3].std():.3f} range {np.ptp(V[:,3]):.2f}, typical err {np.median(V[:,4]):.3f} | optical std {Mg.std():.2f}'
    if len(P)>=4:
        x=P[:,0]
        for c,b in((1,'W1'),(2,'W2')):
            y=P[:,c]; sl,ic=np.polyfit(x,y,1); r=np.corrcoef(x,y)[0,1]; bs=[np.polyfit(x[j],y[j],1)[0] for j in np.random.default_rng(1).integers(0,len(x),(2000,len(x))) if np.ptp(x[j])>0]; msg+=f' | {b} slope {sl:.2f} ({np.percentile(bs,2.5):.2f} to {np.percentile(bs,97.5):.2f}) r {r:.2f}'
            a[1].plot(x,y-np.median(y),'o',label=b)
        msg+=f' | matched optical range {np.ptp(x):.2f}'; a[1].legend(); a[1].invert_yaxis()
    print(msg)
plt.tight_layout(); plt.savefig('pn/nw.png',dpi=50)
