import csv,numpy as np,time,sys
from tap import q
from concurrent.futures import ThreadPoolExecutor as TP
U='https://dc.g-vo.org/tap/sync'
def spec(ids,w=2,n=400):
    def go(c):
        for k in range(3):
            try: x=q("select source_id,flux,flux_error from gdr3spec.spectra where source_id in ("+','.join(c)+")",U)
            except Exception as e: x='ERR'; time.sleep(5)
            if not x.startswith('ERR') : return x
        return ''
    o={}; csv.field_size_limit(10**8); C=[ids[i:i+n] for i in range(0,len(ids),n)]
    with TP(w) as p:
        for x in p.map(go,C):
            for r in csv.DictReader(x[max(x.find('source_id,flux'),0):].split('\n')):
                f=lambda s:np.array([float(v) if v.strip() not in('null','None','nan','') else np.nan for v in s.strip('[]').split(',')])
                o[r['source_id']]=(f(r['flux']),f(r['flux_error']))
    return o
if __name__=='__main__':
    H=list(csv.DictReader(open('pn/ha5.csv'))); t=time.time(); o=spec([h['source_id'] for h in H]); k=list(o); np.savez('pn/gv_ha5.npz',i=np.array(k),f=np.array([o[x][0] for x in k]),e=np.array([o[x][1] for x in k])); print(len(o),'of',len(H),round(time.time()-t),'s')
