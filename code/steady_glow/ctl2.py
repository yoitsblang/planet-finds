import json,os,subprocess,sys,re,numpy as np
S=json.load(open('pn/ctl24.json')); H=dict(Y0='pn/lead_EPOCH_SPECTRUM_XP.bin',Y1='pn/exp/2925976745632534144.csv',Y3='pn/exp/5852075425374215168.csv',Y4='pn/exp/3394744250999062528.csv',Y5='pn/exp/4479015857365129856.csv'); import y2; from xp import pwl
wl=np.arange(400,600,.5); u=pwl('bp',wl); U=lambda w:np.interp(w,wl,u); G=np.arange(6,54,.5); g0=(G>=min(U(466),U(535)))&(G<=max(U(466),U(535))); x=G[g0]
_,F,E=y2.load('pn/exp/4119330243430068480.csv','bp'); t=np.nanmedian(F,0)[g0]; k=np.r_[0:3,len(t)-3:len(t)]; t=t-np.polyval(np.polyfit(x[k],t[k],1),x); t/=t.max()
def one(p):
    G_,w,N,e,S_,L=y2.dec(p,'bp',(535,575)); y,s=N[g0],e[g0]; xx=x-x.mean(); A=np.c_[t,np.ones_like(x),xx,xx**2]; c=np.linalg.lstsq(A/s[:,None],y/s,rcond=None)[0]; r=(y-A@c)/s; C=np.linalg.inv((A/s[:,None]).T@(A/s[:,None])); chi=(r**2).sum()/(len(y)-4); return c[0],np.sqrt(C[0,0]*max(1,chi)*2),chi,np.median(L),len(L),L.max()/L.min()   # x2: half-step pixels are not independent
for n,p in list(H.items())+[(s,f'pn/exp/{s}.csv') for s in S]:
    if not os.path.exists(p): print(n,'missing'); continue
    try: a=one(p); print('%-20s steady %7.1f ± %5.1f  (%5.1f sigma)  %5.0f%% of level  chi %.1f  visits %d  range x%.1f  %s'%(n,a[0],a[1],a[0]/a[1],100*a[0]/a[3],a[2],a[4],a[5],'PASS' if a[0]/a[1]>5 and a[0]/a[3]>.1 else ''))
    except Exception as ex: print(n,repr(ex)[:80])
