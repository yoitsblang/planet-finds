import urllib.request,urllib.parse,os,csv,time; from concurrent.futures import ThreadPoolExecutor as TP
P=dict(Y0=(167.036296,-49.874987),Y1=(102.458900,-22.134930),Y3=(211.268633,-64.641212),Y4=(78.140461,16.699869),Y5=(279.631721,8.309761)); os.makedirs('pn/nw',exist_ok=True)
def g(k):
    a,d=P[k]; f=f'pn/nw/{k}.csv'
    if os.path.exists(f): return
    q=f"select ra,dec,mjd,w1mpro,w1sigmpro,w2mpro,w2sigmpro,cc_flags,qual_frame,qi_fact,saa_sep,moon_masked,w1rchi2,w2rchi2,nb from neowiser_p1bs_psd where contains(point('ICRS',ra,dec),circle('ICRS',{a},{d},0.0009))=1"
    for t in range(12):
        try: b=urllib.request.urlopen(urllib.request.Request('https://irsa.ipac.caltech.edu/TAP/sync?'+urllib.parse.urlencode(dict(QUERY=q,FORMAT='csv')),headers={'User-Agent':'research script'}),timeout=300).read(); open(f,'wb').write(b); print(k,len(b),b[:60],flush=True); return
        except Exception as e: print(k,repr(e)[:90],flush=True); time.sleep(45)
with TP(1) as p: list(p.map(g,P))
print('END')
