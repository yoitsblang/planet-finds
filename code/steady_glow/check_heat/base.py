import csv,sys,os,numpy as np
R='F:/Clusters/pn/'
ID=dict(Y0='5350071233982711936',Y1='2925976745632534144',Y3='5852075425374215168',Y4='3394744250999062528',Y5='4479015857365129856')
def fl(x):
    try: return float(x)
    except: return np.nan
def nw(n):
    rows=list(csv.DictReader(open(R+'nw/%s.csv'%n)))
    d={k:np.array([fl(r[k]) for r in rows]) for k in ['ra','dec','mjd','w1mpro','w1sigmpro','w2mpro','w2sigmpro','qual_frame','qi_fact','saa_sep','w1rchi2','w2rchi2','nb']}
    d['cc']=np.array([r['cc_flags'] for r in rows]); d['moon']=np.array([r['moon_masked'] for r in rows])
    o=np.argsort(d['mjd']); return {k:v[o] for k,v in d.items()}
def good(d,strict=True):
    g=np.isfinite(d['w2mpro'])&np.isfinite(d['w2sigmpro'])&np.isfinite(d['w1mpro'])&np.isfinite(d['w1sigmpro'])
    if strict: g&=(d['qual_frame']>0)&(d['qi_fact']>=.5)&(d['saa_sep']>5)&(d['moon']=='00')&np.array([c[:2]=='00' for c in d['cc']])
    return {k:v[g] for k,v in d.items()}
def visits(d,gap=20,how='med'):
    t=d['mjd']; b=np.r_[0,np.cumsum(np.diff(t)>gap)]; o=[]
    for i in range(b.max()+1):
        s=b==i; n=s.sum()
        if n<3: continue
        f=np.median if how=='med' else np.mean
        w1=d['w1mpro'][s]; w2=d['w2mpro'][s]
        mad=lambda x:1.4826*np.median(abs(x-np.median(x)))
        o.append((f(t[s]),f(w1),max(mad(w1),.01)/np.sqrt(n),f(w2),max(mad(w2),.01)/np.sqrt(n),n,np.median(d['ra'][s]),np.median(d['dec'][s]),np.median(d['w1rchi2'][s]),np.median(d['w2rchi2'][s]),d['nb'][s].mean(),np.ptp(t[s])))
    return np.array(o)
def gaia(n):
    p=os.getcwd(); os.chdir('F:/Clusters'); sys.dont_write_bytecode=True; sys.path.insert(0,'F:/Clusters'); import ep
    out={}
    for b in 'g','bp','rp':
        try:
            a=ep.lc(ID[n],b); a=a[(a[:,1]>0)]; out[b]=np.c_[a[:,0]+55197.0,25.6237-2.5*np.log10(a[:,1]),1.0857*a[:,2]/a[:,1]]
        except Exception as e: out[b]=np.zeros((0,3))
    os.chdir(p); return out
def ztf(n,f):
    o=[]
    for r in csv.DictReader(open(R+'ztf/%s.csv'%n)):
        if r['filtercode']==f and int(r['catflags'])<32768 : o.append((fl(r['mjd']),fl(r['mag']),fl(r['magerr']),int(r['oid']),fl(r['chi']),fl(r['ra']),fl(r['dec'])))
    o=np.array(o); return o[np.argsort(o[:,0])] if len(o) else o
