"""strict gate on the BACK-only stars, same for real and control runs: python wd/gate.py [ctl]"""
import json,sys; import numpy as np; sys.path.insert(0,'.'); sys.path.insert(0,'wd'); sys.path.insert(0,'front'); c=sys.argv[1] if len(sys.argv)>1 else ''; sys.argv=['x']; import final2 as F
E=json.load(open(f'wd/eval{c}.json')); S=F.S; out=[]
for o in E:
    if o['v'] not in('BACK only','both, back deeper') or o['type'] in('SB2',): continue
    s=S[o['sid']]; L=F.light(o['tic']); 
    if c=='up': L=[(k,T,2-y) for k,T,y in L]
    D=o['dur']/24; best=None
    for w in(.6,.85,1.1):
        for off in np.linspace(-.35,.35,8)*D:
            m=F.passages(L,o['P'],o['tc'],0,D*w,off)
            if m and (best is None or m[0]/m[1]>best[0][0]/best[0][1]): best=(m,w,off)
    if not best: continue
    m,w,off=best; fr=((o['offB']-o['offF'])/o['P'])%1; g=[F.passages(L,o['P'],o['tc'],fr,D*w,off+z*D) for z in np.arange(-.06*o['P']/D,.06*o['P']/D+.1,.35)]; g=[z for z in g if z and z[3]>=.5*m[3]]; g=max(g,key=lambda z:z[0]/z[1]) if g else (0,9,0,0,0,[])
    se=[]
    for k in sorted({z[0] for z in m[5]}): a=np.array([z[2:] for z in m[5] if z[0]==k]); ww=1/a[:,1]**2; se.append(((a[:,0]*ww).sum()/ww.sum())*ww.sum()**.5)
    ok=m[0]/m[1]>6 and m[4]>.5*m[0] and sum(x>2 for x in se)>=max(2,.6*len(se)) and (g[0]<.35*m[0] or g[0]<3.5*g[1]) and g[1]<.4*m[0]
    out.append(dict(tic=o['tic'],sid=o['sid'],P=o['P'],ok=bool(ok),d=m[0],e=m[1],n=m[3],med=m[4],front=g[0],ef=g[1],sec=[round(x,1) for x in se],w=w,G=o['G'],M1=o['m1'],m2=o['m2'],ecc=o['e'],offB=o['offB'],err=o['err']))
json.dump(out,open(f'wd/gate{c}.json','w')); print(c or 'real',len(E),'stars; back-only',len(out),'pass',sum(x['ok'] for x in out))
for x in sorted(out,key=lambda x:(-x['ok'],-x['d']/x['e'])): print('PASS' if x['ok'] else '  no',x['tic'],'P %.4f G %.1f M1 %.2f m2 %.2f e %.2f behind %.2f+-%.2f (%.0f) n %d med %.2f front %.2f+-%.2f sectors %s off %.2f/%.2f'%(x['P'],x['G'],x['M1'],x['m2'],x['ecc'],x['d'],x['e'],x['d']/x['e'],x['n'],x['med'],x['front'],x['ef'],x['sec'],x['offB'],x['err']))
