import json,os,time,urllib.request; from concurrent.futures import ThreadPoolExecutor as TP
D='F:/Clusters/partner/exofop/'; os.makedirs(D,exist_ok=True); O=json.load(open('F:/Clusters/partner/pairs4.json')); import csv
nas={}
for r in csv.DictReader(open('F:/Clusters/partner/ps.csv',encoding='utf8')): nas['g'+(r['gaia_dr3_id'].split() or ['?'])[-1]]=r['tic_id'].replace('TIC ','')
L=[]
for x in O:
    t=(x['tic'] or [None])[0] or nas.get('g'+x['d2']); 
    if x['cls']!='old' and t and t not in L: L.append(t)
L=[t for t in L if not os.path.exists(D+t+'.json')]; print(len(L),flush=True); t0=time.time(); n=0
def go(t):
    global n
    for k in range(3):
        try: b=urllib.request.urlopen(urllib.request.Request(f'https://exofop.ipac.caltech.edu/tess/target.php?id={t}&json',headers={'User-Agent':'research script'}),timeout=60).read(); json.loads(b); open(D+t+'.json','wb').write(b); break
        except Exception as e: time.sleep(5)
    n+=1; time.sleep(.5)
    if n%50==0: print(n,round(time.time()-t0),'s',flush=True)
with TP(2) as ex: list(ex.map(go,L))
print('END',len(os.listdir(D)),flush=True)
