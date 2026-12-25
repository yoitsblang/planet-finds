# is the steady 500 nm bump oxygen or iron? shape fitted with a real nebula and real iron stars, all in Gaia's own pixels
import json,numpy as np,y2; from xp import pwl; from scipy.optimize import nnls
T=json.load(open('pn/tmpl.json')); wl=np.arange(400,600,.5); u=pwl('bp',wl); U=lambda w:np.interp(w,wl,u); G=np.arange(6,54,.5); lo,hi=sorted((U(466),U(535))); m=(G>=lo)&(G<=hi); g=G[m]
def mean(s):
    G_,F,E=y2.load(f'pn/exp/{s}.csv','bp'); f=np.nanmedian(F,0)[m]; return f
def base(y,e=None):  # take off a straight line through both ends
    k=np.r_[0:3,len(y)-3:len(y)]; return y-np.polyval(np.polyfit(g[k],y[k],1),g)
t={k:base(mean(s)) for k,s in T.items()}
for k,y in t.items(): c=(np.clip(y,0,None)*g).sum()/np.clip(y,0,None).sum(); print('%-9s peak %6.1f nm, centre %6.1f nm, height %.0f'%(k,np.interp(-g[np.argmax(y)],-u if u[0]>u[-1] else u,wl) if u[0]>u[-1] else np.interp(g[np.argmax(y)],u,wl),np.interp(c,*( (u[::-1],wl[::-1]) if u[0]>u[-1] else (u,wl))),y.max()))
iw=lambda c:np.interp(c,*( (u[::-1],wl[::-1]) if u[0]>u[-1] else (u,wl)))
for k in('Y0','Y1','Y3'):
    z=np.load(f'pn/st_{k}_bp.npz'); y,e=z['N'][m],z['e'][m]; b=base(y); c=(np.clip(b,0,None)*g).sum()/np.clip(b,0,None).sum(); print(k,'peak %.1f centre %.1f'%(iw(g[np.argmax(y)]),iw(c)))
    for n in t:
        A=np.c_[t[n]/t[n].max(),np.ones_like(g),(g-g.mean())]; best=None
        q=np.linalg.lstsq(A/e[:,None],y/e,rcond=None)[0]; r=(y-A@q)/e; print('   as %-9s chi2/point %.2f'%(n,(r**2).sum()/(len(y)-3)),end='')
    print()
