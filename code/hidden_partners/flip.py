import json,os,numpy as np,collections,sys
O=json.load(open('F:/Clusters/partner/pairs4.json')); fl=lambda v:float(v) if v not in(None,'','null') else np.nan; ang=lambda a,b:abs((a-b+180)%360-180)
rows=[]; seen=0; nocomp=0
for x in O:
    for tic in x['tic'][:1]:
        p=f'F:/Clusters/partner/exofop/{tic}.json'
        if not os.path.exists(p): continue
        seen+=1; S=json.load(open(p))['stellar_companions']; nocomp+=not S
        for s in S:
            sp,pa=fl(s['sep']),fl(s['pa'])
            if not(sp==sp and pa==pa): continue
            if abs(sp-x['sep'])<max(.04,.06*x['sep']):
                d={'ok':ang(pa,x['pa']),'half turn':ang(pa,x['pa']+180),'mirror':ang(-pa,x['pa']),'mirror+half':ang(180-pa,x['pa'])}; rows.append(dict(toi=(x['toi'] or [['CTOI/planet']])[0][0],tic=tic,cls=x['cls'],sep=x['sep'],pa=x['pa'],es=sp,ep=pa,d=d,s=s))
json.dump(rows,open('F:/Clusters/partner/flip.json','w'))
if __name__=='__main__':
    print('pairs with a file',seen,'without companions',nocomp,'matched entries',len(rows)); print(rows[0]['s'])
    c=collections.Counter()
    for r in rows: d=r['d']; k=min(d,key=d.get); c[k if d[k]<8 else 'none']+=1
    print(c); L=[r for r in rows if r['d']['ok']>12]
    for r in L: d=r['d']; k=min(d,key=d.get); s=r['s']; print(r['toi'],r['tic'],r['cls'],'Gaia %.3f %.0f'%(r['sep'],r['pa']),'ExoFOP %.3f %.0f'%(r['es'],r['ep']),{q:v for q,v in s.items() if v and q not in('sep','pa','sepe','pae','cid','ctag')},'best:',k,round(d[k]))
