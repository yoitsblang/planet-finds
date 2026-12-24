"""where is the other eclipse? TESS light folded on the TESS clock, strongest second dip against the place Gaia's orbit predicts for the front passage"""
import json,os,math,sys; import numpy as np; sys.path.insert(0,'.'); from strict import load
O=[o for o in json.load(open('front/table.json')) if o['v']=='BEHIND']; R=json.load(open('front/fit.json')); CK={**json.load(open('front/clock0.json')),**json.load(open('front/clock1.json'))}; OUT=[]
for o in O:
    if not os.path.exists(f"duo/lc/{o['tic']}.npz"): continue
    try: S=load(o['tic'])
    except Exception as e: print(o['id'],repr(e)[:60]); continue
    if not S: continue
    T=np.concatenate([q['T'] for q in S]); F=np.concatenate([q['F'] for q in S]); P,T0=o['P'],o['T0']; ck=CK.get(o['id']); T00=T0; good=ck and abs(ck['off'])<4 and ck['sn']>8; P,T0=(ck['P'],ck['T0']) if good else (P,T0); shift=(((T00-T0)/P+.5)%1-.5)*P; D=(o['D'] if o['D']==o['D'] and o['D'] else 3)/24; ph=((T-T0+P/2)%P-P/2)
    # sharpen the clock on the dip itself
    def dep(c,w=D*.35):
        x=np.abs((ph-c+P/2)%P-P/2); i=x<w; u=(x>D*.7)&(x<D*1.8)
        if i.sum()<6 or u.sum()<12: return np.nan,np.nan
        sd=1.4826*np.median(np.abs(F[u]-np.median(F[u]))); return float((np.median(F[u])-np.median(F[i]))*1e6),float(1.25*sd*math.sqrt(1/i.sum()+1/u.sum())*1e6)
    C=np.arange(-.25*P if P>4 else -.1*P,.25*P if P>4 else .1*P,D/6); C=np.arange(-min(3*D,.1*P),min(3*D,.1*P),D/8); d0=[dep(c) for c in C]; k=int(np.nanargmax([a/max(b,1) if a==a else -9 for a,b in d0])); c0=C[k]; m,em=d0[k]
    G=np.arange(1.3*D,P-1.3*D,D/5); d=np.array([dep(c0+g) for g in G]); cov=np.isfinite(d[:,0]).mean(); sn=np.where(np.isfinite(d[:,0]),d[:,0]/np.maximum(d[:,1],1),-9); red=1.4826*np.nanmedian(np.abs(sn[sn>-9]-np.nanmedian(sn[sn>-9]))); j=int(np.argmax(sn)); r=R.get(o['id']); fr=(r['front']/P if r else o['a']); sf=(math.hypot(r['sf']/P,.006) if r else o['s'])
    pred=(fr*P-c0+shift)%P; q=(pred/P); off=((G[j]-pred)/P+.5)%1-.5; near=np.abs(((G-pred)/P+.5)%1-.5)<max(2.5*sf,D/P); covn=np.isfinite(d[near,0]).mean() if near.any() else 0
    x=dict(id=o['id'],tic=o['tic'],disp=o['disp'],P=P,main=m,emain=em,second=float(d[j,0]),esecond=float(d[j,1]),ssn=float(sn[j]/max(red,1)),where=float(G[j]/P),pred=float(q),spred=float(sf),off=float(off),cov=float(cov),covn=float(covn),nsec=len({q['sec'] for q in S}),D=D/P); OUT.append(x)
    print(x['id'],x['disp'],'P %.2f'%P,'sectors',x['nsec'],'dip %.0f+-%.0f ppm'%(m,em),'| strongest other dip %.0f ppm (%.1f) at %.3f'%(x['second'],x['ssn'],x['where']),'| Gaia says front at %.3f+-%.3f'%(q,sf),'seen %.0f%%'%(100*covn),'MATCH' if x['ssn']>7 and abs(off)<max(3*sf,D/P) else 'OTHER' if x['ssn']>7 else 'none',flush=True)
json.dump(OUT,open('front/lctest.json','w'))
