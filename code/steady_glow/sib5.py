import csv,numpy as np,json,known; from collections import Counter
z=np.load('pn/sib4.npz'); I=z['i'].astype(str); F,E=z['f'],z['e']; w=400+10*np.arange(41.); Q={r['source_id']:r for r in csv.DictReader(open('pn/d4var.csv'))}; pap=set(open('pn/paper_ids.txt').read().split()); f=lambda x:float(x) if x not in('','null') else np.nan
m=(w>=440)&(w<=560); x=w[m]-500
def fit(y,e,s=7.5):
    A=np.c_[np.ones_like(x),x,x**2,np.exp(-.5*((x+.6)/s)**2),np.exp(-.5*((x+13.9)/s)**2)]; W=A/e[:,None]; c,_,_,_=np.linalg.lstsq(W,y/e,rcond=None); C=np.linalg.pinv(W.T@W); r=(y-A@c)/e; h=max(1,(r**2).sum()/(len(x)-5)); return c[3]/np.sqrt(C[3,3]*h),c[3]/c[0],c[4]/c[0],h
O=[]
for i in range(len(I)):
    y,e=F[i][m],np.maximum(E[i][m],np.abs(F[i][m])*.004)
    if np.isfinite(y).all() and np.isfinite(e).all() and (e>0).all(): O.append((I[i],*fit(y,e)))
H=[o for o in O if o[1]>5 and o[2]>.12]; print(len(O),'hits',len(H)); K=[]
for o in sorted(H,key=lambda o:-o[2]):
    r=Q[o[0]]; a,d=f(r['ra']),f(r['dec']); n=known.near(a,d,5); kn=('paper ' if o[0] in pap else '')+(str(n[0][1:]) if n else ''); cl=r['phot_variable_best_class']
    if cl=='SYST' or n: K.append(o[0]); continue
    print(o[0],r['classlabel_espels'][:7],'G',r['phot_g_mean_mag'][:5],'bprp',r['bp_rp'][:4],'amp %.2f'%(1.0857*f(r['phot_g_n_obs'])**.5/f(r['phot_g_mean_flux_over_error'])),'O3 sn%.0f EW%.2f Hb %.2f chi%.1f'%o[1:],'lb',r['l'][:5],r['b'][:5],'plx',r['parallax'][:5],r['parallax_error'][:4],cl,kn[:50],r['ra'][:8],r['dec'][:8])
print('known or SYST',len(K))
