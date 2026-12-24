"""the final list: which TESS candidates are companions passing behind. Counts and table"""
import json,collections,math,os,zipfile,csv,io
O={o['id']:o for o in json.load(open('front/table.json'))}; F=json.load(open('front/fit2.json')); L={x['id']:x for x in json.load(open('front/lctest.json'))}; CK={**json.load(open('front/clock0.json')),**json.load(open('front/clock1.json'))}
z=zipfile.ZipFile('front/other/mun.zip'); R=list(csv.DictReader(io.StringIO(z.read('gaia-orbit-transits-main/data/toi-astro-amp/toi_astro_amp.csv').decode()))); fl=lambda x:float(x) if x else 0
MUN={'TOI-'+r['toi'] for r in R if fl(r['K_rv_kms'])<0 and fl(r['K_sig'])<-3}; BAD={'TOI-4661.01','TOI-3606.01','TOI-346.01','TOI-7895.01'}
T=[]
for i,o in O.items():
    if o['v']!='BEHIND': continue
    r=F.get(i); l=L.get(i); 
    live='?'; p=f"front/ex/{o['tic']}.json"
    if os.path.exists(p):
        for x in json.load(open(p,encoding='utf8'))['tois']:
            if x['toi'].split()[-1]==i[4:]: live=(x.get('disp_tfop') or x.get('disp_tfopwg') or x.get('disp_tess') or '?')
    sure=bool(r and r['v']=='BEHIND' and r['chi']<7); T.append(dict(id=i,tic=o['tic'],sid=o['sid'],disp=o['disp'],live=live,sure=sure,fit=r['v'] if r else 'no speeds yet',r=r,l=l,mun=i in MUN,bad=i in BAD,second=bool(l and l['ssn']>7 and l['main']>0 and l['second']>3*l['main']*.5)))
json.dump(T,open('front/final.json','w')); print(len(T),'sure',sum(t['sure'] for t in T),collections.Counter((t['live'],t['sure']) for t in T))
op=[t for t in T if t['sure'] and t['live'] in('PC','APC')]; print('open and sure',len(op),'of these in munim list',sum(t['mun'] for t in op),'not',sum(not t['mun'] for t in op)); print('not sure:',[(t['id'],t['fit'],t['live']) for t in T if not t['sure']])
es=[(t['r']['es'],t['r']['ses'],t['id'],t['second']) for t in T if t['sure']]; print('no second dip: e sin w <-2 sigma',sum(a<-2*b for a,b,_,s in es if not s),' within 2 sigma of 0',[(i,round(a,2),round(b,2)) for a,b,i,s in es if not s and abs(a)<=2*b],' > +2 sigma',[(i,round(a,2),round(b,2)) for a,b,i,s in es if not s and a>2*b]); print('second dip',[(i,round(a,2)) for a,b,i,s in es if s])
