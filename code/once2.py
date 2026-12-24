"""once-seen planets, final table after the independent check. duo/final2.json + csv"""
import json,csv,collections,re
F=json.load(open('duo/final.json')); PV=json.load(open('duo/pixv.json')); P2=json.load(open('duo/pix2.json')); B={b['tic']:b for b in json.load(open('duo/behind.json'))}; N=json.load(open('duo/nss.json'))
MAN={'121389437':('121389438',5.3),'145913596':('145913583',15.4),'397762695':('397762689',13.3),'156457567':('156457565',18.0),'245750473':('245750460',31.3),'453444539':('453444538',6.9),'160041500':('160041520',23.8),'428976250':('428976256',13.5),'83580723':('83580765',17.3)} # independent checker
PUB={'349576261':'TOI-4562 b','306472057':'TOI-791 b'}; STAR={'412119488':'known massive double star BU 275 (Koubsky 2005)','53847727':'known double star','144440290':'TOI-222, low-mass star (Lendl 2020)'}; O=[]
for o in F:
    t=o['tic']; w=' '.join(o['why']); b=B.get(t); pv=PV.get(t); posn=pv['v'] if pv else 'not tested'; nb=None; reason=''
    arch=[p for p in o['posted'] if 'Archive' in p[1]]; m=re.search(r'companion (\d+) Jup',w); same=[x for x in N.get(t,[]) if x[1] and any(abs(x[1]/o['P']*k-1)<.01 for k in(1,.5,2))]
    if t in PUB or arch: v='published planet'; reason=PUB.get(t,'NASA archive')
    elif t in STAR: v='double star'; reason=STAR[t]
    elif t in MAN: v='dip on a neighbour'; nb=MAN[t]; reason='separate checker'
    elif posn=='neighbour': v='dip on a neighbour'; nb=(str(pv['nb']),pv['nbsep']); reason='probably' if t=='121389437' else 'pictures'
    elif b and b['v'] in('BEHIND','FRONT') and b['m']>85: v='double star'; reason='Gaia speeds: %.0f Jupiters, dip when it passes %s'%(b['m'],'behind' if b['v']=='BEHIND' else 'in front')
    elif m and int(m[1])>85 and same: v='double star'; reason='Gaia orbit at the same period, %s Jupiters'%m[1]
    elif o['Rp']>22: v='star-sized'; reason='%.0f Earths'%o['Rp']
    elif o['why']: v='unclear'; reason='; '.join(o['why'])[:120]
    elif posn=='on the star': v='candidate, dip on the star'
    else: v='candidate, dip position open'
    o.update(v2=v,reason=reason,nb2=nb,posn=posn,pv=pv); O.append(o)
c=collections.Counter(o['v2'] for o in O); print(len(O),dict(c)); U=[o for o in O if not o['posted']]; print('not posted',len(U),dict(collections.Counter(o['v2'] for o in U)))
for o in O:
    if 'candidate' in o['v2'] or o['v2'] in('unclear',) : print(o['tic'],'%.4f Rp %.1f'%(o['P'],o['Rp']),o['v2'],'|',o['reason'],'|',o['first'] or 'NOT POSTED')
json.dump(O,open('duo/final2.json','w'))
