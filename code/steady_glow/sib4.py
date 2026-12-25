import csv,numpy as np,time,gv,json; from collections import Counter
R=list(csv.DictReader(open('pn/d4var.csv'))); f=lambda x:float(x) if x not in('','null') else np.nan
for r in R: r['s']=1.0857*f(r['phot_g_n_obs'])**.5/f(r['phot_g_mean_flux_over_error'])
Q={r['source_id']:r for r in R}; old=np.load('pn/sib.npz')['i'].astype(str); T=[r['source_id'] for r in R if r['s']>.08 and f(r['phot_g_mean_mag'])<17.7 and r['source_id'] not in set(old)]; print(len(T),flush=True); t=time.time()
o=gv.spec(T,2,300); o={k:v for k,v in o.items() if len(v[0])==41}; z=np.load('pn/sib.npz'); I=list(z['i'].astype(str))+list(o); F=np.vstack([np.asarray(z['f'],float),np.array([o[k][0] for k in o])]); E=np.vstack([np.asarray(z['e'],float),np.array([o[k][1] for k in o])]); np.savez('pn/sib4.npz',i=np.array(I),f=F,e=E); print('spectra',len(I),round(time.time()-t),'s',flush=True)
