import csv,numpy as np,matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt; csv.field_size_limit(10**9)
arr=lambda s:np.array([float(x) if x.strip() not in('','null','NaN','nan') else np.nan for x in s.strip('"[]() ').split(',')])
I=dict(WeSb1='423384961080344960',J1108='5350071233982711936',J0649='2925976745632534144',J0512='3394744250999062528',J1838='4479015857365129856',J1405='5852075425374215168')
f,ax=plt.subplots(6,1,figsize=(17,17),sharex=True)
for a,(k,s) in zip(ax,I.items()):
    R=list(csv.DictReader(open(f'pn/rvs/MEAN_SPECTRUM_RVS_{s}.csv')))
    if not R or 'flux' not in R[0]: print(k,'none'); continue
    r=R[0]; F,E=arr(r['flux']),arr(r['flux_error']); w=846+.025*np.arange(len(F)); d=5 if k in('WeSb1','J1405') else 9; kx=np.arange(-4*d,4*d+1); q=np.exp(-.5*(kx/d)**2); g=np.isfinite(F)&np.isfinite(E)&(E>0); W=np.where(g,1/np.where(g,E,1)**2,0); den=np.convolve(W,q,'same'); S=np.convolve(np.where(g,F,0)*W,q,'same')/den; se=np.sqrt(np.convolve(W,q**2,'same'))/den
    a.fill_between(w,S-se,S+se,alpha=.3); a.plot(w,S,lw=1.2); a.set_title(f"{k} visits {r['combined_transits']} invalid RV {r['invalid_radial_velocity']} contaminated {r['is_contaminated']} median err {np.nanmedian(E):.2f}"); m=S[30:-30]; a.set_ylim(np.nanmin(m)-.1,np.nanmax(m)+.1)
    for l,c in((850.04,'r'),(854.44,'r'),(866.45,'r'),(846.96,'#bbb'),(850.48,'#bbb'),(854.77,'#bbb'),(860.08,'#bbb'),(866.74,'#bbb')): a.axvline(l,c=c,lw=.8)
    o=[]
    for l in(850.04,854.44,866.45):
        z=np.abs(w-l)<.5; cc=(np.abs(w-l)>.9)&(np.abs(w-l)<2.2)&g; lv=np.average(F[cc],weights=W[cc]); z&=g; o.append('%.2f±%.2f'%(-((F[z]/lv-1)*.25).sum()/10*1,np.sqrt(((E[z]/lv)**2).sum())*.025))
    print(k,'Ca II absorption (nm, + dark, - bright):',o)
plt.tight_layout(); plt.savefig('pn/rvs3.png',dpi=55)
