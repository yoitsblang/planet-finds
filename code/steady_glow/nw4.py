import urllib.request,urllib.parse,csv,io,numpy as np
q="select mjd,w1mpro_ep,w1sigmpro_ep,w2mpro_ep,w2sigmpro_ep,w3mpro_ep,w4mpro_ep,cc_flags,qi_fact,saa_sep from allwise_p3as_mep where contains(point('ICRS',ra,dec),circle('ICRS',279.631721,8.309761,0.0009))=1"
import time
for k in range(6):
    try: b=urllib.request.urlopen(urllib.request.Request('https://irsa.ipac.caltech.edu/TAP/sync?'+urllib.parse.urlencode(dict(QUERY=q,FORMAT='csv')),headers={'User-Agent':'research script'}),timeout=100).read().decode(); break
    except Exception as e: print(repr(e)[:80],flush=True); time.sleep(10)
open('pn/nw/Y5_2010.csv','w').write(b); print(len(b),b[:200])
