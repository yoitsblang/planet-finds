"""test every star: strongest dip on Gaia's clock; is it at the BACK passage with nothing in FRONT? python wd/test.py k/n [ctl]"""
import json,os,sys,math; import numpy as np
from scipy.ndimage import median_filter
S={o['sid']:o for o in json.load(open('wd/sel.json'))}; R=json.load(open('wd/tic.json')) if os.path.exists('wd/tic.json') else {}; k,n=map(int,sys.argv[1].split('/')); ctl=sys.argv[2] if len(sys.argv)>2 else ''
def load(tic,path):
    Z=np.load(path%tic); S=[]
    for k in Z.files:
        a=Z[k]; ok=np.isfinite(a[0])&np.isfinite(a[1])
        if ok.sum()<200: continue
        t=a[0][ok]+(2457000 if np.nanmedian(a[0])<1e6 else 0); y=a[1][ok]; md=np.median(y)
        if md<=0: continue
        y=y/md-1; o=np.argsort(t); S.append(dict(T=t[o],F=y[o]))
    return S
def tof(nu,e): E=2*math.atan2(math.sqrt(1-e)*math.sin(nu/2),math.sqrt(1+e)*math.cos(nu/2)); return E-e*math.sin(E)
def flat(q,w):
    T,F=q['T'],q['F']; st=np.median(np.diff(T)); m=int(w/st)|1; g=np.r_[0,np.where(np.diff(T)>.4)[0]+1,len(T)]; out=np.full(len(F),np.nan)
    for a,b in zip(g[:-1],g[1:]):
        if b-a>m//2+5: out[a:b]=F[a:b]-median_filter(F[a:b],m,mode='nearest'); out[a:a+3]=out[b-3:b]=np.nan
    return out
def run(o,tic,path='wd/lc/%s.npz'):
    Q=load(tic,path); P,e,om=o['P'],o['e'],math.radians(o['om'] if o['om']==o['om'] else 0); D=max(o['dur'],1.)/24
    if not Q: return None
    T,F,W=[],[],[]
    for q in Q:
        f=flat(q,max(.7,5*D)); g=np.isfinite(f); s=1.4826*np.nanmedian(np.abs(f[g])) if g.any() else 1
        if g.sum()<200 or s>.02: continue
        if ctl=='up': f=-f
        g&=(np.abs(f)<.3)&(f<4*s+.0); T.append(q['T'][g]); F.append(f[g]); W.append(np.full(g.sum(),1/max(s,1e-4)**2))
    if not T: return None
    T,F,W=map(np.concatenate,(T,F,W)); t0=o['tp']+2457936.875; Tm=np.median(T); c=t0+round((Tm-t0)/P)*P; N=abs(Tm-t0)/P; span=T.max()-T.min()
    eP=min(4*o['eP'],.01*P); dP=min(D/4/(max(span,20)/P),max(eP,1e-9)); best=None; tb=max(int(round(P/(D/6))),12); w=6; tab=[]
    G=np.arange(-eP,eP+dP*.5,dP); G=G if len(G)<1500 else np.linspace(-eP,eP,1500)
    for d in G:
        p=P+d; x=((T-Tm)/p)%1; j=(x*tb).astype(int); a=np.bincount(j,W*F,tb); b=np.bincount(j,W,tb); A=np.convolve(np.r_[a[-w:],a,a[:w]],np.ones(w),'same')[w:-w]; B=np.convolve(np.r_[b[-w:],b,b[:w]],np.ones(w),'same')[w:-w]; sn=np.where(B>0,-A/np.sqrt(np.maximum(B,1e-9)),0); m=int(np.argmax(sn))
        if best is None or sn[m]>best[0]: best=(float(sn[m]),p,(m+.0)/tb,sn,A,B)
    s0,p,ph,sn,A,B=best; mad=1.4826*np.median(np.abs(sn-np.median(sn)))
    # refine centre with width, then depth at centre, elsewhere
    x=((T-Tm)/p-ph+.5)%1-.5; dep=lambda c,h=.35*D/p:(lambda i,u:(-(np.average(F[i],weights=W[i])-np.median(F[u])),1/math.sqrt(W[i].sum()),int(i.sum())) if i.sum()>4 and u.sum()>10 else (np.nan,np.nan,0))(np.abs((x-c+.5)%1-.5)<h,(np.abs((x-c+.5)%1-.5)>.75*D/p)&(np.abs((x-c+.5)%1-.5)<3*D/p))
    C=np.linspace(-.8*D/p,.8*D/p,33); v=[dep(c)[0] for c in C]; c0=C[int(np.nanargmax(v))] if np.isfinite(v).any() else 0; d0,s1,n1=dep(c0); tc=Tm+(ph+c0)*p
    # Gaia's passages near the middle of the TESS data
    ps=[c+tof(z*math.pi/2-om,e)*P/2/math.pi for z in(1,-1)]; w_=lambda y:((y/p+.5)%1-.5)*p; off=[w_(tc-z) for z in ps]; err=math.hypot(math.hypot(N*o['eP'],.012*P*max(1,20*o['eK']/o['K'])),.15*D)
    fr=((ps[0]-ps[1])/p)%1; g=np.linspace(-max(.03,1.5*D/p),max(.03,1.5*D/p),41); E=[dep(c0+fr+a) for a in g]; k_=int(np.nanargmax([a/b if a==a else -9 for a,b,_ in E])); dF,sF,nF=E[k_]; ne=len({int(round((t-tc)/p)) for t in T[np.abs(x-c0)<.35*D/p]})
    return dict(sid=o['sid'],tic=tic,P=p,PG=P,sn=s0,mad=float(mad),dep=d0,sd=s1,tc=tc,ne=ne,offF=off[0],offB=off[1],err=err,depF=dF,sF=sF,nF=nF,m1=o['M1'],m2=o['m2'],e=e,G=o['G'],R1=o['R1'],dur=o['dur'],nsec=len(Q),type=o['type'],K=o['K'],gof=o['gof'],ruwe=o['ruwe'],aR=o['aR'])
if ctl=='known':
    for t,sid in(('369477998','2581395161599229952'),('428703516','548058859427458688'),('445522339','5505926113861515392'),('63082902','668547707285277440')):
        if os.path.exists(f'duo/lc/{t}.npz'): print({a:(round(b,5) if isinstance(b,float) else b) for a,b in run(dict(S[sid]),t,'duo/lc/%s.npz').items()})
    sys.exit()
O=[]; J=[(s,min(x.items(),key=lambda z:z[1][0])[0]) for s,x in R.items()]; J=[j for j in J if os.path.exists(f'wd/lc/{j[1]}.npz')][k::n]
for s,t in J:
    o=dict(S[s]); 
    if ctl=='turn': o['tp']+=np.random.default_rng(int(s)%2**32).uniform(.12,.88)*o['P']
    try: r=run(o,t)
    except Exception as x: print(t,repr(x)[:80]); continue
    if r: O.append(r)
json.dump(O,open(f'wd/res{ctl}_{k}.json','w')); print('done',len(O))
