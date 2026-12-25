import json,collections,numpy as np; O=json.load(open('F:/Clusters/partner/pairs4.json'))
N=[x for x in O if x['cls']!='old']; print('new+newest',len(N)); K=[x for x in N if not x['wds_same']]; print('not in WDS',len(K),'| with Gaia pair table',sum(x['rp'] is not None for x in K))
print('Gaia pair table for the ones IN WDS',sum(x['rp'] is not None for x in N if x['wds_same']),'of',sum(x['wds_same'] for x in N))
for a,b in((0,.2),(.2,.3),(.3,.5),(.5,1),(1,2),(2,5)):
    z=[x for x in N if a<=x['sep']<b]; print(a,b,len(z),'WDS',sum(x['wds_same'] for x in z),'pairtable',sum(x['rp'] is not None for x in z),'median |dG| %.2f'%np.median([abs(x['g'][1]-x['g'][0]) for x in z]) if z else '')
disp=collections.Counter(); D=collections.Counter(); A=[]
for x in K:
    dG=x['g'][1]-x['g'][0]; F=np.sqrt(1+10**(-.4*dG)) if dG>-5 else np.nan; x['F1']=F; x['F2']=np.sqrt(1+10**(.4*dG))
    for t in x['toi']: D[t[1]]+=1; A.append((F,t))
print('dispositions of planets at stars not in WDS',D); A=[a for a in A if a[1][1] in('PC','CP','KP','APC')]; F=np.array([a[0] for a in A]); print('planets/candidates',len(F),'light factor on the radius: over 1.05:',(F>1.05).sum(),' over 1.1:',(F>1.1).sum(),' over 1.2:',(F>1.2).sum(),' max %.3f'%F.max())
print('\nconfirmed planets (NASA), partner not in WDS, NASA says single:')
for x in sorted(K,key=lambda x:-x['F1']):
    if x['nasa'] and any(n[2]=='1' for n in x['nasa']): print([ (n[0],n[1]) for n in x['nasa']][:3],'sep %.2f'%x['sep'],'G %.1f %.1f'%tuple(x['g']),'factor %.3f'%x['F1'],x['cls'],'pairtable' if x['rp'] else '-','plx %.2f %.2f'%(x['plx'][0],x['plx'][2]),'ruwe %.1f %.1f'%tuple(x['ruwe']))
