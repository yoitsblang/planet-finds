# unlisted partners of stars with a live TESS planet or candidate: quality rule, WDS, ExoFOP companions and pictures, light factor
import json,os,numpy as np
D='F:/Clusters/partner/'; O=json.load(open(D+'pairs4.json')); fl=lambda v:float(v) if v not in(None,'','null') else np.nan
R=[]; miss=0; ang=lambda a,b:abs((a-b+180)%360-180); C=dict(new=0,quality=0,live=0,wds=0,exo=0)
for x in O:
    if x['cls']=='old': continue
    C['new']+=1; p1,e1,p2,e2=x['plx']; d=abs(p2-p1)/p1; gr='A' if x['rp'] and d<.3 else 'B' if d<.2 else None
    if not gr: continue
    C['quality']+=1; L=[t for t in x['toi'] if t[1] in('PC','APC','CP','KP')]
    if not L or not x['tic']: continue
    p=D+f"exofop/{x['tic'][0]}.json"
    if not os.path.exists(p): miss+=1; continue
    E=json.load(open(p)); S=E['stellar_companions']; same=[s for s in S if abs(fl(s['sep'])-x['sep'])<max(.25,.2*x['sep']) and (not s['pa'] or ang(fl(s['pa']),x['pa'])<25 or ang(fl(s['pa']),x['pa']+180)<25)]
    dead=[t['disp_tfop'] for t in E['tois'] if t['disp_tfop'] in('FP','FA')]; alive=[t for t in E['tois'] if t['disp_tfop'] not in('FP','FA') and t['disp_tess'] not in('EB','IS','O')]
    if not alive: continue
    C['live']+=1; C['wds']+=x['wds_same']; C['exo']+=bool(same)
    dG=x['g'][1]-x['g'][0]; I=E['imaging']; im=sorted({(i['itel'].split(' (')[0],i['icont'][:24]) for i in I})
    R.append(dict(tic=x['tic'][0],toi=[t['toi'] for t in alive],grade=gr,cls=x['cls'],sep=x['sep'],pa=x['pa'],g=x['g'],dG=dG,plx=x['plx'],ruwe=x['ruwe'],toid=L,disp=[(t['disp_tess'],t['disp_tfop']) for t in alive],F1=float((1+10**(-.4*dG))**.5),F2=float((1+10**(.4*dG))**.5),wds=x['wds_same'],exo=[(s['sep'],s['pa'],s['dmag'],s['odate']) for s in same],other=len(S),im=im,part=x['part'],host=x['host'],nasa=x['nasa'],notes=[t['notes'] for t in alive]))
json.dump(R,open(D+'p6.json','w')); print(C,'files missing',miss,'| rows',len(R))
U=[r for r in R if not r['wds'] and not r['exo']]; print('not in WDS and not on ExoFOP:',len(U),'| with pictures there:',sum(bool(r['im']) for r in U),'| factor over 1.05:',sum(r['F1']>1.05 for r in U),'over 1.2:',sum(r['F1']>1.2 for r in U))
for r in sorted(U,key=lambda r:-r['F1'])[:70]: print(' '.join(r['toi'])[:22],r['disp'][0],r['grade'],r['cls'],'sep %.2f'%r['sep'],'G %.1f+%.1f'%(r['g'][0],r['dG']),'F %.2f'%r['F1'],'plx %.2f %.2f'%(r['plx'][0],r['plx'][2]),'ruwe %.1f %.1f'%tuple(r['ruwe']),'Rp',[round(t[3],1) for t in r['toid']],'pics',len(r['im']),(r['im'] or [''])[0],r['notes'][0][:60])
