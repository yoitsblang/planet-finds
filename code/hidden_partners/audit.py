# every ExoFOP companion entry against Gaia DR4 positions: is the listed angle right, turned by 180 degrees, or mirrored?
import csv,glob,json,collections,numpy as np
f=lambda x: float(x) if x not in('',None,'null') else np.nan
T=json.load(open('F:/Clocks2/front/ticgaia.json')); hid=json.load(open('F:/Clusters/partner/hosts.json')); D={}
for p in glob.glob('F:/Clusters/pn/pt_*.csv'):
    for r in csv.DictReader(open(p)): D[int(r['source_id'])]=(f(r['ra']),f(r['dec']),f(r['g']))
ids=np.array(sorted(D)); X=np.array([D[i] for i in ids]); o=np.argsort(X[:,1]); ids,X=ids[o],X[o]; ang=lambda a,b:abs((a-b+180)%360-180)
E=list(csv.DictReader(open('F:/Clusters/partner/t_download_stellarcomp.php.csv',encoding='utf8',errors='replace'))); out=[]; no=collections.Counter()
for r in E:
    t=r['TIC ID'].strip(); v=T.get(t); s,p=f(r['Separation (arcsec)']),f(r['Pos Angle E of N (deg)'])
    if not v or not v[0] or str(v[0]) not in hid: no['star not in my list']+=1; continue
    if not(s==s and p==p): no['no angle']+=1; continue
    h=D[hid[str(v[0])]]; i,j=np.searchsorted(X[:,1],[h[1]-(s*1.1+.2)/3600,h[1]+(s*1.1+.2)/3600]); q=np.arange(i,j); q=q[ids[q]!=hid[str(v[0])]]
    dx=(X[q,0]-h[0])*np.cos(np.radians(h[1]))*3600; dy=(X[q,1]-h[1])*3600; S=np.hypot(dx,dy); A=np.degrees(np.arctan2(dx,dy))%360; k=np.abs(S-s)<np.maximum(.04,.03*s)
    if not k.any(): no['nothing at that distance in Gaia']+=1; continue
    c=[(min((ang(p,a),'as listed'),(ang(p,a+180),'half turn'),(ang(-p,a),'mirrored'),(ang(180-p,a),'mirrored + half turn')),a,b) for a,b in zip(A[k],S[k])]; ok=[x for x in c if ang(p,x[1])<8]; best=ok[0] if ok else min(c); amb=min(p%90,90-p%90)<6
    out.append(dict(toi=r['TOI'],tic=t,sep=s,pa=p,gsep=round(float(best[2]),3),gpa=round(float(best[1]),1),kind='as listed' if ok else (best[0][1] if best[0][0]<6 else 'no match'),off=round(float(ang(p,best[1])),1),near_axis=bool(amb),n=int(k.sum()),night=r['Observation Date (UT)'][:10],put=r['Date'][:10],user=r['User'],filt=r['Filter'],dm=r['Delta Mag'],note=r['Notes']))
json.dump(out,open('F:/Clusters/partner/audit.json','w')); print(len(E),'entries;',len(out),'testable;',dict(no)); print(collections.Counter(o['kind'] for o in out))
g=collections.defaultdict(collections.Counter)
for o in out: g[(o['user'],o['night'])][o['kind']]+=1
print('nights with a mirror:')
for k,c in sorted(g.items(),key=lambda z:-z[1]['mirrored']-z[1]['mirrored + half turn']):
    if c['mirrored']+c['mirrored + half turn']: print(k,dict(c))
