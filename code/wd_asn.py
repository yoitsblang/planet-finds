"""blue-light test, rule in front/RULES_front.md (24 Dec): dip in ASAS-SN at the TESS clock, nothing free"""
import csv,numpy as np,sys
C={'A':(1.4833885,2460173.47888,.550),'B':(2.9136555,2460038.94927,1.330)}
def load(s,b):
    r=[x for x in csv.DictReader(l for l in open(f'wd/asn/lc_{s}.csv',encoding='utf8') if not l.startswith('#')) if x['band']==b and int(x['quality'])&1559==0 and x['detected']=='1' and x['mag']]
    t,m,e=(np.array([float(x[k]) for x in r]) for k in('bjd','mag','mag_err')); c=np.array([x['camera'] for x in r]); k=np.zeros(len(t),bool); f=np.zeros(len(t)); s_=np.zeros(len(t))
    for q in set(c):
        i=c==q
        if i.sum()<30: continue
        d=10**(-.4*(m[i]-np.median(m[i])))-1; d-=np.median(d); g=1.4826*np.median(np.abs(d)); f[i]=d*1e3; s_[i]=np.hypot(g*1e3*.0+e[i]*921,0); k[i]=np.abs(d)<4*g
        s_[i]*=max(1,1.4826*np.median(np.abs(f[i][k[i]]/s_[i][k[i]])))
    return t[k],f[k],s_[k],c[k]
def dip(ph,f,s,P,D,c0):
    x=((ph-c0+.5)%1-.5)*P*24; i=np.abs(x)<.42*D; o=(np.abs(x)>.62*D)&(np.abs(x)<.15*P*24); w=1/s**2
    if i.sum()<3: return np.nan,np.nan,0
    a=lambda j:(f[j]*w[j]).sum()/w[j].sum(); return a(o)-a(i),(1/w[i].sum()+1/w[o].sum())**.5,int(i.sum())
if __name__=='__main__':
    r=np.random.default_rng(1)
    for s,(P,T0,D) in C.items():
        for b in('g','V'):
            t,f,e,c=load(s,b); ph=((t-T0)/P)%1; h=D/24/P; z=[]
            while len(z)<2000:
                q=r.random(); 
                if min(q,1-q)>1.2*h and abs(q-.5)>1.2*h: z.append(dip(ph,f,e,P,D,q)[0])
            z=np.array(z); z=z[np.isfinite(z)]; sd=1.4826*np.median(np.abs(z-np.median(z)))
            for n,q in(('BEHIND',0),('front',.5)): d=dip(ph,f,e,P,D,q); print(s,b,n,'points %d of %d, dip %.1f +- %.1f (formal), random phases +- %.1f (sd %.1f, centre %.1f) -> %.1f sigma, random as deep: %d of %d'%(d[2],len(t),d[0],d[1],sd,np.std(z),np.median(z),d[0]/max(sd,np.std(z)),(z>=d[0]).sum(),len(z)))
