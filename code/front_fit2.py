"""passage times with honest errors. Free: h=e cos w, k=e sin w, mean longitude at the TESS time; period fixed to the corrected TESS clock. Errors: fit matrix scaled by the misfit, 600 draws. behind: the listed dip at t=0"""
import json,os,sys,math; import numpy as np; sys.path.insert(0,'.'); from scipy.optimize import least_squares; from rvfit import rd,sol
O=json.load(open('front/table.json')); CK={}
for f in('front/clock0.json','front/clock1.json'): CK.update(json.load(open(f)))
def tof(nu,e): E=2*math.atan2(math.sqrt(1-e)*math.sin(nu/2),math.sqrt(1+e)*math.cos(nu/2)); return E-e*math.sin(E)
def passes(p,P):
    e=min(math.hypot(p[0],p[1]),.95); om=math.atan2(p[1],p[0]); w=lambda x:(x+P/2)%P-P/2
    return [w((tof(s*math.pi/2-om,e)+om-p[2])*P/2/math.pi) for s in(1,-1)]
def run(o,path):
    ck=CK.get(o['id']); P,T0=o['P'],o['T0']
    if ck and abs(ck['off'])<4 and ck['sn']>8: P,T0=ck['P'],ck['T0']
    D=rd(path); T,v,s=D.T; md=np.median(v); g=np.abs(v-md)<max(8*1.4826*np.median(np.abs(v-md)),3); T,v,s=T[g],v[g],s[g]; c0=(((v-np.average(v,weights=1/s**2))/s)**2).sum()
    if len(T)<12 or c0/(len(T)-1)<4: return None
    def mod(p,T=T): e=min(math.hypot(p[0],p[1]),.95); om=math.atan2(p[1],p[0]); nu=sol((2*np.pi*(T-T0)/P+p[2]-om)%(2*np.pi),e); return np.cos(nu+om)+e*math.cos(om)
    def lin(p): b=mod(p); A=np.c_[np.ones(len(T)),b]/s[:,None]; q,*_=np.linalg.lstsq(A,v/s,rcond=None); return q,(v-q[0]-q[1]*b)/s
    res=lambda p:np.r_[lin(p)[1],max(0,math.hypot(p[0],p[1])-.93)*1e3]
    G=sorted([((res(p)**2).sum(),i,p) for i,p in enumerate([np.array([e*math.cos(a),e*math.sin(a),m]) for e in(.03,.3,.6,.8) for a in np.arange(0,6.28,math.pi/4) for m in np.arange(0,6.28,math.pi/4)])],key=lambda z:z[:2])[:12]
    f=min([least_squares(res,p,x_scale=.1,max_nfev=80) for _,_,p in G],key=lambda z:z.cost); p=f.x; q,r=lin(p)
    if q[1]<0: p=np.array([-p[0],-p[1],p[2]+math.pi]); q,r=lin(p); f=least_squares(res,p,x_scale=.1,max_nfev=60); p=f.x; q,r=lin(p)
    chi=(r**2).sum()/(len(T)-5); C=np.linalg.pinv(f.jac.T@f.jac)*max(1,chi); S=np.random.default_rng(1).multivariate_normal(p,C,600); a,b=passes(p,P); w=lambda x:(np.asarray(x)+P/2)%P-P/2; Q=np.array([passes(z,P) for z in S]); sa,sb=[1.4826*np.median(np.abs(w(Q[:,j]-c))) for j,c in((0,a),(1,b))]
    e,om=math.hypot(p[0],p[1]),math.degrees(math.atan2(p[1],p[0])); M=o['M']; m=0
    for _ in range(40): m=q[1]*1000*math.sqrt(1-e*e)/28.4329*(P/365.25)**(1/3)*(M+m/1047.6)**(2/3)
    ex=max((o['D'] if o['D']==o['D'] and o['D'] else 2)/24*.15,.01); za,zb=abs(a)/math.hypot(sa,ex),abs(b)/math.hypot(sb,ex)
    return dict(id=o['id'],tic=o['tic'],disp=o['disp'],P=P,T0=T0,n=len(T),chi0=c0/(len(T)-1),chi=chi,K=float(q[1]),e=e,om=om%360,es=float(p[1]),ses=float(C[1,1]**.5),m=m,front=a,sf=float(sa),back=b,sb=float(sb),za=za,zb=zb,v='FRONT' if za<4 and zb>6 else 'BEHIND' if zb<4 and za>6 else 'NEITHER' if min(za,zb)>6 else 'unsure')
if __name__=='__main__':
    R={}; import collections
    for o in O:
        p=f"front/rv/{o['sid']}.ecsv"
        if not os.path.exists(p): continue
        try: r=run(o,p)
        except Exception as x: print(o['id'],repr(x)[:80]); continue
        R[o['id']]=r
        if r: r['tab']=o['v']; print('%-19s %-4s tab %-7s fit %-7s P %7.3f n %d chi %.1f K %.1f e %.2f esinw %+.2f+-%.2f m %.0f | front %+.2f+-%.2f (%.0f) behind %+.3f+-%.3f d (%.1f)'%(r['id'],r['disp'],o['v'],r['v'],r['P'],r['n'],r['chi'],r['K'],r['e'],r['es'],r['ses'],r['m'],r['front'],r['sf'],r['za'],r['back'],r['sb'],r['zb']),flush=True)
    json.dump(R,open('front/fit2.json','w')); print(collections.Counter((r['tab'],r['v']) if r else 'none' for r in R.values()))
