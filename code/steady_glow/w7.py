import csv,numpy as np,sys,matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt; from xp import arr,pwl; csv.field_size_limit(10**9)
f=sys.argv[1]; out=sys.argv[2]; R=list(csv.DictReader(open(f))); wl=np.arange(330,1080,.5); ub,ur=pwl('bp',wl[wl<680]),pwl('rp',wl[wl>620]); wb,wr=wl[wl<680],wl[wl>620]
U=lambda w,b:np.interp(w,wb,ub) if b=='bp' else np.interp(w,wr,ur)
def meas(p,F,E,w0,b,lo,hi,h=2.6):
    c=U(w0,b); m=np.abs(p-c)<=h; L=(p>min(U(lo[0],b),U(lo[1],b)))&(p<max(U(lo[0],b),U(lo[1],b))); H=(p>min(U(hi[0],b),U(hi[1],b)))&(p<max(U(hi[0],b),U(hi[1],b))); k=(L|H)&np.isfinite(F); m&=np.isfinite(F)
    if L.sum()<1 or H.sum()<1 or m.sum()<4: return None
    q=np.polyfit(p[k],F[k],1,w=1/E[k]); cont=np.polyval(q,p[m]); ce=np.sqrt((E[k]**2).sum())/k.sum()*m.sum(); return (F[m]-cont).sum(),np.hypot(np.sqrt((E[m]**2).sum()),ce),cont.mean()
T={'O3':(500.7,'bp',(455,478),(530,565)),'ctrlB':(455,'bp',(425,440),(472,480)),'ctrlR':(560,'bp',(530,545),(577,600)),'Ha':(656.3,'rp',(632,641),(680,705))}
O={k:[] for k in T}; S=[]
for r in R:
    for k,(w0,b,lo,hi) in T.items():
        if not r[b+'_flux']: continue
        p,F,E=arr(r[b+'_pseudo_wavelength']),arr(r[b+'_flux']),arr(r[b+'_flux_error']); v=meas(p,F,E,w0,b,lo,hi)
        if v: O[k].append((float(r[b+'_obs_time']),*v))
        if k=='O3': S.append((v[2] if v else np.nan,p,F))
def fit(x,y,e):
    A=np.c_[np.ones_like(x),x]; e=e.copy()
    for _ in range(5):
        c,cov=np.linalg.lstsq(A/e[:,None],y/e,rcond=None)[0],np.linalg.inv((A/e[:,None]).T@(A/e[:,None])); r=(y-A@c)/e; g=np.abs(r)<4*max(1,np.median(np.abs(r))*1.48); x,y,e,A=x[g],y[g],e[g],A[g]
    chi=(((y-A@c)/e)**2).sum()/(len(y)-2); s=max(1,chi)**.5; return c,np.sqrt(np.diag(cov))*s,chi,len(y)
fg,ax=plt.subplots(2,3,figsize=(17,9)); 
for a,(k,o) in zip(ax.flat,O.items()):
    o=np.array(o); x,y,e=o[:,3],o[:,1],o[:,2]; c,ce,chi,n=fit(x,y,e); mean=np.average(y,weights=1/e**2); hi=x>np.median(x); print(k,'visits',len(o),'| at zero starlight %.1f±%.1f, slope %.2f±%.2f (per level), chi2 %.1f | mean %.1f | faint half %.1f bright half %.1f | level %.1f..%.1f'%(c[0],ce[0],c[1],ce[1],chi,mean,np.median(y[~hi]),np.median(y[hi]),x.min(),x.max()))
    a.errorbar(x,y,e,fmt='.',alpha=.6); g=np.array([0,x.max()]); a.plot(g,c[0]+c[1]*g,'r'); a.plot(g,np.median(y/np.maximum(x,.5))*g,'k:'); a.set_title(k); a.axhline(0,c='#aaa')
S=[z for z in S if np.isfinite(z[0])]; S.sort(key=lambda z:z[0]); n=len(S)//3; G=np.arange(5,55,.5)
for i,cl in enumerate('bgr'): a=ax.flat[4]; M=np.array([np.interp(G,p[np.argsort(p)],np.nan_to_num(F)[np.argsort(p)]) for _,p,F in S[i*n:(i+1)*n]]); a.plot(G,M.mean(0),cl); ax.flat[5].plot(G,M.mean(0)/np.mean([z[0] for z in S[i*n:(i+1)*n]]),cl)
for a in ax.flat[4:]: [a.axvline(U(w,'bp'),c='#aaa',lw=.6) for w in(486.1,495.9,500.7,656.3)]
plt.tight_layout(); plt.savefig(out,dpi=55)
