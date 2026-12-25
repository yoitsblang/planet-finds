# steady light N(u) and star shape S(u): F_i(u)=L_i*S(u)+N(u), with N=0 at the level windows by definition
import csv,numpy as np,sys,matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt; from xp import arr,pwl; csv.field_size_limit(10**9)
def load(f,b):
    G=np.arange(6,54,.5); O=[]; 
    for r in csv.DictReader(open(f)):
        if not r[b+'_flux']: continue
        p,F,E=arr(r[b+'_pseudo_wavelength']),arr(r[b+'_flux']),arr(r[b+'_flux_error']); o=np.argsort(p); g=np.isfinite(F[o])&np.isfinite(E[o])&(E[o]>0); p,F,E=p[o][g],F[o][g],E[o][g]
        if len(p)<30: continue
        O.append((np.interp(G,p,F,np.nan,np.nan),np.interp(G,p,E,np.nan,np.nan)))
    return G,np.array([o[0] for o in O]),np.array([o[1] for o in O])
wl=np.arange(330,1080,.5)
def dec(f,b,win):
    G,F,E=load(f,b); u=pwl(b,wl if 0 else wl[wl<680] if b=='bp' else wl[wl>620]); w=np.interp(G,*( (u,wl[wl<680]) if b=='bp' and u[0]<u[-1] else (u[::-1],wl[wl<680][::-1]) if b=='bp' else (u,wl[wl>620]) if u[0]<u[-1] else (u[::-1],wl[wl>620][::-1])))
    m=(w>win[0])&(w<win[1]); L=np.nanmean(F[:,m],1); g=np.isfinite(L)&(L>0); med=np.median(L[g]); g&=(L<6*med); F,E,L=F[g],E[g],L[g]; N=[];S=[];e=[]
    for k in range(len(G)):
        y,s=F[:,k],E[:,k]; q=np.isfinite(y)&np.isfinite(s); A=np.c_[np.ones(q.sum()),L[q]]; y,s=y[q],s[q]
        if len(y)<20: N.append(np.nan);S.append(np.nan);e.append(np.nan); continue
        for _ in range(6):
            c=np.linalg.lstsq(A/s[:,None],y/s,rcond=None)[0]; r=(y-A@c)/s; z=np.abs(r)<4*max(1,1.48*np.median(np.abs(r))); y,s,A=y[z],s[z],A[z]
        cv=np.linalg.inv((A/s[:,None]).T@(A/s[:,None])); chi=max(1,(((y-A@c)/s)**2).sum()/(len(y)-2)); N.append(c[0]);S.append(c[1]);e.append((cv[0,0]*chi)**.5)
    return G,w,np.array(N),np.array(e),np.array(S),L
if __name__=='__main__':
    f,ax=plt.subplots(len(sys.argv)-1,2,figsize=(18,4*(len(sys.argv)-1)),squeeze=False)
    for a,x in zip(ax,sys.argv[1:]):
        k,p=x.split('=')
        for b,win,c in(('bp',(535,575),a[0]),('rp',(685,740),a[1])):
            G,w,N,e,S,L=dec(p,b,win); c.errorbar(w,N,e,fmt='.-',ms=3); c.plot(w,S/np.nanmax(S)*np.nanmax(N),'#bbb'); c.axhline(0,c='k',lw=.5); c.set_title(f'{k} {b} n={len(L)} level {L.min():.0f}..{L.max():.0f}')
            for l,t in((372.7,'OII'),(434,'Hg'),(468.6,'HeII'),(486.1,'Hb'),(492.4,'Fe'),(500.7,'OIII'),(516.9,'Fe'),(531.7,'Fe'),(587.6,'HeI'),(630,'OI'),(656.3,'Ha'),(672,'SII'),(907,'SIII'),(953,'SIII'),(854,'CaII'),(1012,'HeII')):
                if (b=='bp')==(l<640): c.axvline(l,c='r' if t in('OIII','Ha') else '#ddd',lw=.7); c.text(l,np.nanmax(N),t,fontsize=8)
            c.set_xlim(*( (380,660) if b=='bp' else (630,1000)))
            np.savez(f'pn/st_{k}_{b}.npz',G=G,w=w,N=N,e=e,S=S)
    plt.tight_layout(); plt.savefig('pn/steady.png',dpi=65)
