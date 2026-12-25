import os,sys,json,numpy as np,time
from collections import Counter
me='F:/Clusters/'; os.chdir('F:/Clusters'); sys.path.insert(0,'F:/Clusters')
import gv
N='PlanetaryNebula'; W=[w for w in json.load(open('pn/pairs_u.json')) if w['l3'] or w['l4']]; Q=json.load(open('pn/pairs_lines.json')); os.chdir(me)
o=gv.spec([w['sid'] for w in W]); print('objects',len(W),'DR3 spectra',len(o),flush=True); x=400+10*np.arange(41)
def T(f,e,lo,hi,c):
    k=((x>=c[0])&(x<=c[1]))|((x>=c[2])&(x<=c[3])); b=np.median(f[k]); w=(x>=lo)&(x<=hi); j=np.argmax(np.where(w,f,-9e9)); return (f[j]-b)/e[j],f[j]/b if b>0 else 99
cls={}
for w in W:
    s=w['sid']
    if s in o and len(o[s][0])==41:
        f,e=o[s]; O=T(f,e,490,510,(455,475,535,560)); H=T(f,e,645,670,(610,630,690,710)); C1=T(f,e,460,480,(430,440,510,530)); C2=T(f,e,570,590,(530,550,610,630)); a=O[0]>=5 and O[1]>=1.3; h=H[0]>=5 and H[1]>=1.3; c=(C1[0]>=5 and C1[1]>=1.2)+(C2[0]>=5 and C2[1]>=1.2)
        cls[s]=(a,h,C1,C2)
    elif s in Q: cls[s]=(Q[s][0]>=5 and Q[s][1]>=1.3,Q[s][2]>=5 and Q[s][3]>=1.3,None,None)
print('measured',len(cls))
def tab(nm,z):
    b=[w for w in z if w['l3'] and w['l4']]; print(nm,len(z),'| DR3',Counter(w['l3'] or 'none' for w in z).most_common(),'| DR4',Counter(w['l4'] or 'none' for w in z).most_common(),'| both',len(b),'PN DR3',sum(w['l3']==N for w in b),'DR4',sum(w['l4']==N for w in b))
os.chdir('F:/Clusters'); json.dump({k:[bool(v[0]),bool(v[1]),bool(v[2] and v[2][0]>=5 and v[2][1]>=1.2)] for k,v in cls.items()},open('pn/cls.json','w')); np.savez('pn/pairs_spec.npz',i=np.array(list(o)),f=np.array([o[k][0] if len(o[k][0])==41 else np.full(41,np.nan) for k in o]),e=np.array([o[k][1] if len(o[k][1])==41 else np.full(41,np.nan) for k in o]))
