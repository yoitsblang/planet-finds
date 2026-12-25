# async job at the Gaia archive: ajob.py name "query"
import sys,time,urllib.request,urllib.parse,re
U='https://gea.esac.esa.int/tap-server/tap/async'
def op(u,d=None,t=300): return urllib.request.urlopen(urllib.request.Request(u,data=d,headers={'User-Agent':'research script'}),timeout=t)
def run(name,s,wait=7000):
    r=op(U,urllib.parse.urlencode(dict(REQUEST='doQuery',LANG='ADQL',FORMAT='csv',PHASE='RUN',QUERY=s)).encode()); u=r.geturl(); t=time.time()
    while time.time()-t<wait:
        time.sleep(5)
        try: p=op(u+'/phase').read().decode()
        except Exception as e: continue
        if p in('COMPLETED','ERROR','ABORTED'): break
    print(name,p,round(time.time()-t),'s',flush=True)
    if p!='COMPLETED': print(op(u+'/error').read().decode()[:3000]); return
    b=op(u+'/results/result',t=1200).read(); open(f'pn/{name}.csv','wb').write(b); print(name,b.count(b'\n')-1,'rows',flush=True)
if __name__=='__main__': run(sys.argv[1],sys.argv[2])
