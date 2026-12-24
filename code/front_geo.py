"""test A (geometry) and test B (light) for BEHIND stars without a second dip"""
import json,math,numpy as np
O={o['id']:o for o in json.load(open('front/table.json'))}; R=json.load(open('front/fit.json')); L=json.load(open('front/lctest.json'))
# TESS-band absolute magnitude of normal dwarfs by mass (Pecaut & Mamajek 2013 table, rounded)
MM=[.08,.1,.12,.15,.2,.25,.3,.35,.4,.45,.5,.55,.6,.65,.7,.75,.8,.9,1.,1.1,1.2,1.4,1.6,2.]; MT=[15.5,13.2,12.1,11.2,10.2,9.6,9.1,8.7,8.3,8.0,7.6,7.2,6.8,6.4,6.05,5.75,5.45,4.9,4.4,3.95,3.6,2.95,2.4,1.5]
mt=lambda m:np.interp(m,MM,MT); out=[]
for x in L:
    o=O[x['id']]; r=R.get(x['id']); e,w=(r['e'],r['om']) if r else (o['e'],o['om']); es=e*math.sin(math.radians(w)); q=(1-es)/(1+es) # r_front/r_back... front ~1/(1+es), back ~1/(1-es)
    m=o['m']/1047.6; Rs=o['Rs'] if o['Rs']==o['Rs'] and o['Rs'] else 1; Te=o['Te'] if o['Te']==o['Te'] and o['Te'] else 5700
    MS=mt(o['M']) ; Mstar=4.4-5*math.log10(Rs)-10*math.log10(Te/5772)*.75; sh=10**(-.4*(mt(m)-Mstar)); second=x['ssn']>7
    out.append(dict(id=x['id'],disp=x['disp'],P=o['P'],e=e,es=es,ratio=(1-es)/(1+es) if True else 0,m=m,M=o['M'],Rs=Rs,dep=x['main']/1e6,share=sh,second=second,Tmag=o['Tmag'],tic=o['tic'],type=o['type'],D=o['D'],sid=o['sid'],n=x['nsec']))
S=[a for a in out if not a['second'] and a['dep']==a['dep']]; ok=[a for a in S if a['es']<-.03]; no=[a for a in S if a['es']>.03]; z=[a for a in S if abs(a['es'])<=.03]
print('no second dip',len(S),'| nearer when behind (needed)',len(ok),'| round/undecided',len(z),'| farther when behind (contradiction)',len(no))
for a in sorted(S,key=lambda a:a['es']): print('%-20s %-4s P %7.3f e %.2f esinw %+.2f m %.2f Ms %.2f Rs %.1f dip %.2f%% share of light if normal star %.2f%% T %.1f D %.1fh %s'%(a['id'],a['disp'],a['P'],a['e'],a['es'],a['m'],a['M'],a['Rs'],100*a['dep'],100*a['share'],a['Tmag'],a['D'] or 0,a['type']))
json.dump(out,open('front/geo.json','w'))
