# join pairs with planet lists, WDS, Gaia's own pair table
import json,csv,os,sys,collections,numpy as np; sys.path.insert(0,'F:/Clusters'); os.chdir('F:/Clusters'); import ajob
O=json.load(open('partner/pairs3.json')); f=lambda x: float(x) if x not in('',None) else np.nan
def cls(x):
    if x['part_dr3'] is None or x['host_dr3'] is None: return 'newest'
    return 'old' if x['part_dr3'][3] and x['host_dr3'][3] else 'new'
W=[]
for n in(1,2,3,4):
    for l in open(f'wds/wds{n}.txt',encoding='latin1'):
        c=l[112:130].strip()
        if len(c)<17 or not l[:5].isdigit(): continue
        try: ra=(int(c[0:2])+int(c[2:4])/60+float(c[4:9])/3600)*15; s=c[9]; de=int(c[10:12])+int(c[12:14])/60+float(c[14:])/3600; W.append((ra,-de if s=='-' else de,l[:97].rstrip()))
        except ValueError: pass
W.sort(key=lambda z:z[1]); wd=np.array([z[1] for z in W]); wr=np.array([z[0] for z in W]); print('WDS rows',len(W))
C=[O[i:i+400] for i in range(0,len(O),400)]
for k,c in enumerate(C):
    if not os.path.exists(f'pn/pr_{k}.csv'):
        L=','.join(str(x['host']) for x in c)+','+','.join(str(x['part']) for x in c); ajob.run(f'pr_{k}',f"select source_id,source_id_secondary,solution_type,separation,separation_au,parallax,significance_of_additional_parameters as sig,total_mass_from_separation_au as mt from gaiadr4.nss_resolved_pair where source_id in ({L})",wait=100)
        ajob.run(f'pg_{k}',f"select source_id1,source_id2,multiplicity,binding_energy,r_ratio from gaiadr4.gbms_multiples where source_id1 in ({L}) or source_id2 in ({L})",wait=100)
R={}; G={}
for k in range(len(C)):
    for r in csv.DictReader(open(f'pn/pr_{k}.csv')): R[frozenset((int(r['source_id']),int(r['source_id_secondary'])))]=r
    if os.path.exists(f'pn/pg_{k}.csv'):
        for r in csv.DictReader(open(f'pn/pg_{k}.csv')): G[frozenset((int(r['source_id1']),int(r['source_id2'])))]=r
toi=collections.defaultdict(list); [toi[r['TIC ID']].append(r) for r in csv.DictReader(open('F:/Clocks2/exofop_toi.csv',encoding='utf8'))]
cto=collections.defaultdict(list); [cto[r['TIC ID']].append(r) for r in csv.DictReader(open('F:/Clocks2/exofop_ctoi.csv',encoding='utf8'))]
nas=collections.defaultdict(list)
for r in csv.DictReader(open('partner/ps.csv',encoding='utf8')): nas[r['tic_id'].replace('TIC ','')].append(r); nas['g'+(r['gaia_dr3_id'].split() or ['?'])[-1]].append(r)
for x in O:
    x['cls']=cls(x); i,j=np.searchsorted(wd,[x['dec']-.003,x['dec']+.003]); q=[k for k in range(i,j) if abs((wr[k]-x['ra'])*np.cos(np.radians(x['dec'])))<.003]; x['wds']=[W[k][2] for k in q]
    def near(l):
        try: return abs(float(l[52:57])-x['sep'])<max(.3,.25*x['sep'])
        except ValueError: return False
    x['wds_same']=any(near(l) for l in x['wds']); k=frozenset((x['host'],x['part'])); x['rp']=R.get(k); x['gb']=G.get(k)
    t=x['tic'][0] if x['tic'] else None; x['toi']=[(r['TOI'],r['TFOPWG Disposition'],f(r['Planet Radius (R_Earth)']),f(r['Period (days)']),f(r['Depth (ppm)']),f(r['Stellar Distance (pc)'])) for r in toi.get(t,[])]; x['ctoi']=[(r['CTOI'],r['TFOPWG Disposition'] or r['User Disposition']) for r in cto.get(t,[])]
    N=nas.get(t,[]) or nas.get('g'+x['d2'],[]); x['nasa']=[(r['pl_name'],f(r['pl_rade']),r['sy_snum']) for r in N]
json.dump(O,open('partner/pairs4.json','w'))
for c in('old','new','newest'):
    X=[x for x in O if x['cls']==c]; a=np.array([x['sep'] for x in X]); print(f"{c:7s} {len(X):5d} | in WDS (same sep) {sum(x['wds_same'] for x in X)} | in Gaia's pair table {sum(x['rp'] is not None for x in X)} | in gbms_multiples {sum(x['gb'] is not None for x in X)} | median sep {np.median(a):.2f} | NASA planets {sum(bool(x['nasa']) for x in X)}, of these listed as single {sum(any(n[2]=='1' for n in x['nasa']) for x in X)} | TOI {sum(bool(x['toi']) for x in X)}")
