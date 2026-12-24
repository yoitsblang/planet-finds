"""paired dip test in Gaia epoch photometry; rule in front/RULES_front.md. python wd/gpair.py (stars listed below)"""
import csv,json,os,sys,time,urllib.request,numpy as np
def fetch(tag,ra,de):
    f=f'wd/asn/ga_{tag}.csv'
    if os.path.exists(f): return f
    h={'User-Agent':'research script'}; g=lambda u:urllib.request.urlopen(urllib.request.Request('https://asassn-v3.ifa.hawaii.edu/v3/stars/'+u,headers=h),timeout=60).read()
    r=json.loads(g(f'cone?ra={ra}&dec={de}&r=5'))['rows']; time.sleep(1)
    if not r: return None
    i=min(r,key=lambda x:x['sep_arcsec'])['star_id']; b=g(f'{i}/gaia/photometry?format=csv'); time.sleep(1); open(f,'wb').write(b); return f
fl=lambda v:float(v) if v not in('',None) else np.nan
def pairs(f,P,T0,D,b,fr=.5,verbose=False):
    r=[x for x in csv.DictReader(l for l in open(f,encoding='utf8') if not l.startswith('#'))]
    t,m,e=(np.array([fl(x[k]) for x in r]) for k in('bjd_tdb_'+b,b+'_mag',b+'_mag_err')); q=np.array([int(fl(x['q_'+b])) if x.get('q_'+b) else 0 for x in r]); k=np.isfinite(t)&np.isfinite(m)&(q&55==0); t,m,e=t[k],m[k],e[k]*921; F=1e3*10**(-.4*(m-np.median(m))); W=lambda c:((((t-T0)/P-c)+.5)%1-.5)*P*24
    x,y=W(0),W(fr); out=(np.abs(x)>.6*D)&(np.abs(y)>.6*D)
    def ref(i):
        j=np.where(out&(np.abs(t-t[i])<4.5/24)&(np.arange(len(t))!=i))[0]
        if not len(j): return None
        w=1/e[j]**2; return F[i]-(F[j]*w).sum()/w.sum(),(e[i]**2+1/w.sum())**.5
    o=[ref(i) for i in np.where(out)[0]]; o=np.array([z for z in o if z]); sc=max(1,1.4826*np.median(np.abs(o[:,0]/o[:,1]))) if len(o)>4 else 1
    res={}
    for n,z in(('behind',x),('front',y)):
        a=[(ref(i),z[i]) for i in np.where(np.abs(z)<.42*D)[0]]; a=[(q[0],q[1]*sc,h) for q,h in a if q]
        if a: A=np.array(a); w=1/A[:,1]**2; res[n]=(-(A[:,0]*w).sum()/w.sum(),w.sum()**-.5,len(a),[tuple(np.round(v,1)) for v in a])
    return res,len(o),sc,float(1.4826*np.median(np.abs(o[:,0]))) if len(o) else np.nan,o
if __name__=='__main__':
    E={x['tic']:x for x in json.load(open('wd/gate.json'))}; S={o['sid']:o for o in json.load(open('wd/sel.json'))}; V={x['tic']:x for x in json.load(open('wd/eval.json'))}
    L=[('A',None,1.4833885,2460173.47888,.550,.5)]
    fj=json.load(open('front/final.json')); fj=fj if isinstance(fj,list) else list(fj.values()); FT={o['tic']:o for o in fj}
    for n,t in(('TOI-5307','369477998'),('TOI-6493','445522339'),('TOI-6936','63082902')):
        o=V[t]; s=S[o['sid']]; L.append((n,s,o['P'],o['tc'],o['dur']*E[t]['w'],.5))
    for n,s,P,T0,D,fr in L:
        f=fetch(n,s['ra'],s['dec']) if s else 'wd/asn/ga_A.csv'
        for b in('g','bp','rp'):
            r,no,sc,wd,_=pairs(f,P,T0,D,b,fr); print(n,'P %.5f D %.2f h'%(P,D),b.upper(),'ordinary pairs %d, their jump %.1f ppt, error factor %.2f'%(no,wd,sc),'|',' '.join('%s: dip %.1f +- %.1f (%d) %s'%(k,v[0],v[1],v[2],[tuple(float(q) for q in z) for z in v[3]]) for k,v in r.items()))
