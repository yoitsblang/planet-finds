"""all three: hidden object's brightness in each colour = star x depth; compared with Montreal white dwarf models at the Gaia distance; radius follows from the mass"""
import numpy as np, json
def star(G,x,J): return dict(r=G-(-0.09837+0.08592*x+0.1907*x*x-0.1701*x**3+0.02263*x**4),i=G-(-0.293+0.6404*x-0.09609*x*x-0.002104*x**3),g=G-(0.2199-0.6365*x-0.1548*x*x+0.0064*x**3),z=(J+1.25) if x>1.5 else J+.95)
C=dict(g=25,r=26,i=27,z=28); SY=dict(g=.08,r=.05,i=.05,z=.12)
def tab(m): 
    L=[l.split() for l in open('front/da/T_'+m)]; H=[k for k,l in enumerate(L) if l and l[0]=='Teff']; return np.array([[float(v) for v in l] for l in L[H[0]+1:H[1]-1] if len(l)>40])
Q=[('TOI-5307',12.9733,1.7354,9.3093,10.900,dict(g=(17.75,.85),r=(6.4,.35),i=(3.7,.35),z=(3.15,.35)),('0.60','0.65','0.70'),'mean of the two MuSCAT2 nights'),
   ('TOI-6493',13.4745,1.9608,9.5216,11.211,dict(g=(17.5,1.8),r=(7.8,.7),i=(3.8,.3),z=(3.4,.25)),('0.50','0.55','0.60'),'LCO MuSCAT4, between the two depths given'),
   ('TOI-5761',12.2665,1.0430,4.9910,10.932,dict(g=(17.2,2.3),i=(5.3,.6)),('0.55','0.60','0.65'),'LCO, g and i only')]
out={}
for nm,G,x,plx,J,D,ms,src in Q:
    s=star(G,x,J); dm=5*np.log10(100/plx); b=list(D); d=np.array([D[k][0] for k in b])/1e3; e=np.array([D[k][1] for k in b])/1e3; wd=np.array([s[k] for k in b])-2.5*np.log10(d/(1-d)); ew=np.hypot(1.086*e/d,[SY[k] for k in b])
    print(nm,src,'| star',{k:round(s[k],2) for k in b},'| hidden',dict(zip(b,wd.round(2))),'+-',ew.round(2),'dist %.0f pc'%(1000/plx)); out[nm]=[]
    for m in ms:
        a=tab(m); t=np.arange(4500,40000,20); M=np.stack([np.interp(t,a[:,0],a[:,C[k]]) for k in b],1)+dm; c=(((wd-M)/ew)**2).sum(1); j=int(c.argmin()); ok=t[c<c.min()+1]; f=lambda k:np.interp(t[j],a[:,0],a[:,k]); print('   %s Suns: %d K (%d to %d) chi2 %.1f for %d, log g %.2f, cooling %.2f Gyr, NUV %.2f FUV %.2f'%(m,t[j],ok[0],ok[-1],c.min(),len(b)-1,f(1),f(-1)/1e9,f(41)+dm,f(40)+dm)); out[nm].append((m,int(t[j]),int(ok[0]),int(ok[-1]),float(c.min()),len(b)-1,f(-1)/1e9))
json.dump(out,open('front/wdfit3.json','w'))
