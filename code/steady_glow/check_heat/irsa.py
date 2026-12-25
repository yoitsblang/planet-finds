import urllib.request,urllib.parse,time
P=dict(Y5=(279.6317,8.3097),Y0=(167.0363,-49.87497),Y1=None,Y3=None,Y4=None)
from base import *
for n in ID:
    if P[n] is None:
        d=nw(n); P[n]=(np.median(d['ra']),np.median(d['dec']))
def q(sql,out):
    if os.path.exists(out): return
    u='https://irsa.ipac.caltech.edu/TAP/sync?'+urllib.parse.urlencode(dict(QUERY=sql,FORMAT='csv'))
    try: open(out,'wb').write(urllib.request.urlopen(u,timeout=60).read())
    except Exception as e: print(out,repr(e),getattr(e,'read',lambda:b'')()[:300])
for n,(r,d) in P.items():
    if len(sys.argv)>1 and n not in sys.argv[1:]: continue
    c="CONTAINS(POINT('ICRS',ra,dec),CIRCLE('ICRS',%.6f,%.6f,%.6f))=1"%(r,d,20/3600)
    q("SELECT source_id,ra,dec,phot_g_mean_mag,bp_rp,parallax,parallax_error,ruwe FROM gaia_dr3_source WHERE "+c,n+'_gaia.csv')
    q("SELECT designation,ra,dec,j_m,j_cmsig,h_m,h_cmsig,k_m,k_cmsig,ph_qual,cc_flg,jdate FROM fp_psc WHERE "+c,n+'_2mass.csv')
    q("SELECT designation,ra,dec,w1mpro,w1sigmpro,w2mpro,w2sigmpro,w3mpro,w4mpro,w1rchi2,w2rchi2,nb,na,ext_flg,cc_flags,var_flg,w1sat,w2sat FROM allwise_p3as_psd WHERE "+c,n+'_allwise.csv')
    q("SELECT source_name,ra,dec,w1mpro,w1sigmpro,w2mpro,w2sigmpro,pmra,pmdec,w1rchi2,w2rchi2,nb,na FROM catwise_2020 WHERE "+c,n+'_catwise.csv')
    print(n,r,d)
    for k in 'gaia','2mass','allwise','catwise':
        f=n+'_'+k+'.csv'
        if not os.path.exists(f): continue
        L=list(csv.DictReader(open(f)))
        print('--',k,len(L))
        for x in sorted(L,key=lambda x:(float(x['ra'])-r)**2+(float(x['dec'])-d)**2):
            dx=(float(x['ra'])-r)*3600*np.cos(np.radians(d)); dy=(float(x['dec'])-d)*3600
            print('  %.2f (E %.2f, N %.2f)'%(np.hypot(dx,dy),dx,dy),{a:b[:12] for a,b in x.items() if a not in('ra','dec')})
