"""front or behind from Gaia's published orbit elements alone. Error of the passage time ~ P/(2 pi) * errK/K * 1.3 plus the TESS clock error"""
import json,csv,glob,math,collections,sys; import numpy as np
f=lambda x:float(x) if x not in('',None) else float('nan'); N=collections.defaultdict(list)
for fn in glob.glob('front/nss*.csv'):
    for r in csv.DictReader(open(fn)): N[r['source_id']].append(r)
EP={}
for r in csv.DictReader(open('exofop_toi.csv',encoding='utf8')): EP['TOI-'+r['TOI']]=f(r['Period (days) err'])
for r in csv.DictReader(open('exofop_ctoi.csv',encoding='utf8')): EP['CTOI '+r['CTOI']]=f(r['Period (days) Error'])
L=[o for o in json.load(open('front/sel.json')) if o['k']==1]; O=[]; J=2457936.875; rng=np.random.default_rng(int(sys.argv[1]) if len(sys.argv)>1 else 0); fake=len(sys.argv)>1
def pas(e,om,tp,P,front):
    nu=(math.pi/2-om) if front else (-math.pi/2-om); E=2*math.atan2(math.sqrt(1-e)*math.sin(nu/2),math.sqrt(1+e)*math.cos(nu/2)); return tp+(E-e*math.sin(E))*P/2/math.pi
def mass(K,e,P,M):
    m=0.
    for _ in range(60): m=K*1000*math.sqrt(1-e*e)/28.4329*(P/365.25)**(1/3)*(M+m/1047.6)**(2/3)
    return m
for o in L:
    r=next(r for r in N[o['sid']] if abs(f(r['period'])/o['P']-1)<.01 and f(r['semi_amplitude_primary'])==o['K']); e=f(r['eccentricity']); om=math.radians(f(r['arg_periastron'])); tp=J+f(r['t_periastron']); eK=f(r['semi_amplitude_primary_error'])
    if not e==e: e=0.
    if not om==om: om=0.
    P=o['P']; T0=o['T0']+(rng.random()*P if fake else 0); n=round((T0-tp)/P); ep=EP.get(o['id'],float('nan')); ep=ep if ep==ep else 3e-5*P; sc=min(abs(n)*ep,.5*P); sp=P/2/math.pi*eK/o['K']*1.3; s=math.sqrt(sc**2+sp**2+(.004*P)**2)
    w=lambda x:(x-T0+P/2)%P-P/2; a,b=w(pas(e,om,tp,f(r['period']),True)),w(pas(e,om,tp,f(r['period']),False)); sep=abs((a-b+P/2)%P-P/2)
    v='unsure'
    if s<sep/8: v='FRONT' if abs(a)<3.5*s and abs(b)>5*s else 'BEHIND' if abs(b)<3.5*s and abs(a)>5*s else 'NEITHER' if min(abs(a),abs(b))>5*s else 'unsure'
    M=o['Ms'] or (o['Rs'] if o['Rs'] and o['Rs']<1.3 else 1.1); M=M if M==M else 1.
    O.append(dict(o,e=e,om=math.degrees(om),eK=eK,a=a/P,b=b/P,s=s/P,sc=sc/P,v=v,m=mass(o['K'],e,P,M),M=M,nrv=f(r['rv_n_good_obs_primary']),sig=f(r['significance']),gof=f(r['gof'])))
print('all',collections.Counter(o['v'] for o in O)); 
if not fake:
    json.dump(O,open('front/table.json','w'))
    print('by status',sorted(collections.Counter((o['disp'],o['v']) for o in O).items()))
    print('type',sorted(collections.Counter((o['type'],o['v']) for o in O).items()))
    print('Jupiters',[(lo,hi,sum(lo<=o['m']<hi for o in O)) for lo,hi in((0,13),(13,80),(80,200),(200,600),(600,3000))])
    for o in O:
        if o['disp'] in('CP','KP'): print(o['id'],'P %.4f K %.3f+-%.3f m %.1f e %.2f'%(o['P'],o['K'],o['eK'],o['m'],o['e']),'front %+.3f behind %+.3f +- %.3f'%(o['a'],o['b'],o['s']),o['v'],o['com'][:40])
