import sys,os,csv,json,re,time,urllib.request,numpy as np; sys.path[:0]=['F:/Clusters','F:/Clusters/partner']; import ajob,hpx
os.chdir('F:/Clusters'); N=[r for r in csv.DictReader(open('partner/t_download_stellarcomp.php.csv',encoding='utf8',errors='replace')) if r['Observation Date (UT)'].startswith('2021-08-28')]; D='partner/exofop/'; P={}
for t in sorted({r['TIC ID'] for r in N}):
    if not os.path.exists(D+t+'.json'):
        for k in range(4):
            try: b=urllib.request.urlopen(urllib.request.Request(f'https://exofop.ipac.caltech.edu/tess/target.php?id={t}&json',headers={'User-Agent':'research script'}),timeout=60).read(); json.loads(b); open(D+t+'.json','wb').write(b); break
            except Exception as e: print(t,repr(e)[:80]); time.sleep(6)
        time.sleep(1)
    c=json.load(open(D+t+'.json'))['coordinates']; P[t]=(float(c['ra']),float(c['dec']))
h=set()
for a,d in P.values():
    q=np.linspace(-12,12,25)/3600; X,Y=np.meshgrid(q,q); h|=set(hpx.ang2pix(a+X.ravel()/np.cos(np.radians(d)),d+Y.ravel()).tolist())
w=' or '.join(f'(source_id between {p*34359738368} and {(p+1)*34359738368-1})' for p in sorted(h))
ajob.run('knight','select source_id, ra, dec, phot_g_mean_mag as g, phot_rp_mean_mag as rp, parallax, parallax_error, ruwe from gaiadr4.gaia_source where '+w,wait=900); json.dump(P,open('partner/night.json','w'))
