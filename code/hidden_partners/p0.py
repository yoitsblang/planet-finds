import json,sys,os; sys.path.insert(0,'F:/Clusters'); os.chdir('F:/Clusters'); import ajob
from concurrent.futures import ThreadPoolExecutor as TP
T=json.load(open('F:/Clocks2/front/ticgaia.json')); ids=sorted({v[0] for v in T.values() if v[0]},key=int); C=[ids[i:i+1500] for i in range(0,len(ids),1500)]
with TP(2) as ex: list(ex.map(lambda k: ajob.run(f'ph_{k}',f"select source_id,ra,dec,pmra,pmdec,parallax,phot_g_mean_mag as g from gaiadr2.gaia_source where source_id in ({','.join(C[k])})",wait=80),range(len(C))))
