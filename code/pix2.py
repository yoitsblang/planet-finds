"""second version, 24 Dec 14:40: pictures with a bad fit (chi above 4 or width at its limit) do not count.
pix.py TIC [maxsectors] : where on the sky does the dip happen? difference picture (before/after minus during) from raw camera pictures, fitted at every star nearby.
Rule written before looking: the dip is 'on the star' if (a) the free fitted centre, weighted over sectors, lies within 3 errors or 6 arcsec of the star and
(b) every other star able to make the dip (even if fully blocked) fits worse by chi2 > 9 summed over the sectors."""
import sys,json,math,io,zipfile,os,urllib.request,time; import numpy as np; from scipy.optimize import least_squares; from lc import table; from mast import mast; from strict import load
def cut(ra,dec,s,tic,n=11):
    f=f'duo/pix/{tic}_{s}.npz'
    if os.path.exists(f): return np.load(f)
    for k in range(3):
        try: b=urllib.request.urlopen(urllib.request.Request(f'https://mast.stsci.edu/tesscut/api/v0.1/astrocut?ra={ra}&dec={dec}&y={n}&x={n}&sector={s}',headers={'User-Agent':'research script'}),timeout=90).read(); break
        except Exception as e: time.sleep(3); b=b''
    if len(b)<5000: return None
    z=zipfile.ZipFile(io.BytesIO(b)); nm=z.namelist()[0]; h,a=table(z.read(nm)); F=np.array(a['FLUX'],dtype='f4').reshape(len(a),n,n); w={k:float(h[k]) for k in('1CRPX5','2CRPX5','1CRVL5','2CRVL5','1CDLT5','2CDLT5','11PC5','12PC5','21PC5','22PC5')}
    np.savez(f,t=np.array(a['TIME'],float),F=F,q=np.array(a['QUALITY'],int),w=json.dumps(w),nm=nm); return np.load(f)
def pixel(w,ra,dec):
    r,d,r0,d0=map(math.radians,(ra,dec,w['1CRVL5'],w['2CRVL5'])); c=math.sin(d0)*math.sin(d)+math.cos(d0)*math.cos(d)*math.cos(r-r0); X=math.degrees(math.cos(d)*math.sin(r-r0)/c); Y=math.degrees((math.cos(d0)*math.sin(d)-math.sin(d0)*math.cos(d)*math.cos(r-r0))/c)
    M=np.array([[w['11PC5']*w['1CDLT5'],w['12PC5']*w['1CDLT5']],[w['21PC5']*w['2CDLT5'],w['22PC5']*w['2CDLT5']]]); p=np.linalg.solve(M,[X,Y]); return p[0]+w['1CRPX5']-1,p[1]+w['2CRPX5']-1
def near(ra,dec):
    r=mast('Mast.Catalogs.Tic.Cone',dict(ra=ra,dec=dec,radius=0.03)); return r['data']
def fitat(D,E,x0,y0,s,free=False):
    n=D.shape[0]; yy,xx=np.mgrid[:n,:n]; m=(xx-x0)**2+(yy-y0)**2<4.2**2 if False else np.ones_like(D,bool)
    if not free:
        G=np.exp(-((xx-x0)**2+(yy-y0)**2)/2/s/s); A=np.c_[(G/E)[m],(1/E)[m]]; c,*_=np.linalg.lstsq(A,(D/E)[m],rcond=None); return float((((D/E)[m]-A@c)**2).sum()),c[0]
    f=lambda p:((D-p[0]*np.exp(-((xx-p[1])**2+(yy-p[2])**2)/2/p[3]**2)-p[4])/E).ravel(); r=least_squares(f,[max(D.max(),1e-3),x0,y0,s,0],bounds=([0,-1,-1,.5,-np.inf],[np.inf,n,n,1.6,np.inf])); C=np.linalg.pinv(r.jac.T@r.jac)*max(1,2*r.cost/(n*n-5)); return r.x,np.sqrt(np.diag(C)),2*r.cost
def one(tic,mx=3,verbose=True):
    V={o['tic']:o for o in json.load(open('duo/vet.json'))}; o=V[tic]; I=json.load(open('duo/tic.json'))[tic]; S=load(tic); P,T0,D=o['P'],o['T0'],o['T14']/24; ev={}
    for q in S:
        for k in range(math.ceil((q['T'][0]-T0)/P),math.floor((q['T'][-1]-T0)/P)+1):
            tm=T0+k*P; x=q['T']-tm
            if (np.abs(x)<D/2).sum()>=.6*D*144 and ((x<-.6*D)&(x>-1.6*D)).sum()>.4*D*144*.6 and ((x>.6*D)&(x<1.6*D)).sum()>.4*D*144*.6: ev.setdefault(int(q['sec']),[]).append(tm)
    N=near(I['ra'],I['dec']); T=I['Tmag']; d=o['d']/100; out=dict(tic=tic,P=P,sectors=[]); ND=[]
    for x in N:
        if x['ID']==int(tic) or x['Tmag'] is None: continue
        need=d*10**(.4*(x['Tmag']-T)); ND.append(dict(id=int(x['ID']),ra=x['ra'],dec=x['dec'],T=x['Tmag'],need=need,sep=math.hypot((x['ra']-I['ra'])*math.cos(math.radians(I['dec'])),x['dec']-I['dec'])*3600,dchi=0.,rad=x.get('rad')))
    ND=[x for x in ND if x['need']<1.3]; yr=lambda s:0
    use=sorted(ev,key=lambda s:(-len(ev[s]),s)); use=[s for s in use if s<27][:1]+[s for s in use if s>=27]; use=use[:mx+3]
    for s in use:
        Z=cut(I['ra'],I['dec'],s,tic)
        if Z is None: print(tic,'no picture for sector',s); continue
        w=json.loads(str(Z['w'])); t=Z['t']+2457000; F=Z['F']; g=np.isfinite(t)&(Z['q']==0)&np.isfinite(F).all((1,2)); t,F=t[g],F[g]; Ds=[];Ws=[]
        for tm in ev[s]:
            x=t-tm; W=max(1.6*D,D/2+.15); i=np.abs(x)<.36*D; u=(np.abs(x)>.62*D)&(np.abs(x)<W)
            if i.sum()<2 or (x[u]<0).sum()<2 or (x[u]>0).sum()<2: continue
            A=np.c_[np.ones(u.sum()),x[u]]; Y=F[u].reshape(u.sum(),-1); c,*_=np.linalg.lstsq(A,Y,rcond=None); r=Y-A@c; sd=1.4826*np.median(np.abs(r),0); I_=F[i].reshape(i.sum(),-1); Ds.append((-(I_-np.c_[np.ones(i.sum()),x[i]]@c).mean(0)).reshape(F.shape[1:])); Ws.append((sd*math.sqrt(1/i.sum()+1/u.sum())).reshape(F.shape[1:]))
        if not Ds: print(tic,'sector',s,'no usable crossing in the pictures'); continue
        E=1/np.sqrt(sum(1/np.maximum(e,1e-3)**2 for e in Ws)); Dm=sum(a/np.maximum(e,1e-3)**2 for a,e in zip(Ds,Ws))*E**2; E=np.maximum(E,np.median(E)); x0,y0=pixel(w,I['ra'],I['dec'])
        p,ep,c2=fitat(Dm,E,x0,y0,.8,True); sc=max(1,c2/(Dm.size-5)); base,a0=fitat(Dm,E,x0,y0,p[3]); chi_=c2/(Dm.size-5); badp=chi_>4 or p[3]<.51 or p[3]>1.59
        if badp: out.setdefault('rejected',[]).append(dict(s=s,chi=float(chi_),sig=float(p[3]))); continue
        if len(out['sectors'])>=mx: break
        for n in ND: xn,yn=pixel(w,n['ra'],n['dec']); c,a=fitat(Dm,E,xn,yn,p[3]); n['dchi']+=(c-base)/sc
        med=np.median(F,0)-np.percentile(np.median(F,0),10); out['sectors'].append(dict(s=s,n=len(Ds),snr=float(p[0]/ep[0]),dx=float((p[1]-x0)*21),dy=float((p[2]-y0)*21),ex=float(ep[1]*21),ey=float(ep[2]*21),sig=float(p[3]),chi=float(c2/(Dm.size-5)),dchifree=float((base-c2)/sc)))
    S_=[z for z in out['sectors'] if z['snr']>4]
    if S_:
        for a,e in(('dx','ex'),('dy','ey')): W=np.array([1/(z[e]**2+2.5**2) for z in S_]); out[a]=float((W*[z[a] for z in S_]).sum()/W.sum()); out[e]=float(W.sum()**-.5)
        out['off']=math.hypot(out['dx'],out['dy']); out['noff']=math.hypot(out['dx']/out['ex'],out['dy']/out['ey'])
    ND.sort(key=lambda n:n['dchi']); out['nb']=ND; out['clear']=bool(S_) and (out['off']<6 or out['noff']<3) and all(n['dchi']>9 for n in ND)
    if verbose:
        print('TIC',tic,'P %.4f'%P,'| pictures',[(z['s'],z['n'],'snr %.0f'%z['snr'],'%+.1f %+.1f +- %.1f'%(z['dx'],z['dy'],z['ex']),'chi %.1f'%z['chi']) for z in out['sectors']],'| mean offset %.1f arcsec (%.1f errors)'%(out.get('off',-1),out.get('noff',-1)),'| ON STAR' if out['clear'] else '| NOT CLEAR'); 
        for n in ND[:4]: print('     neighbour',n['id'],'T %.1f'%n['T'],'at %.1f arcsec'%n['sep'],'would have to dim %.1f %%'%(100*n['need']),'fits worse by %.0f'%n['dchi'])
    return out
if __name__=='__main__':
    try: R=json.load(open('duo/pix2.json'))
    except Exception: R={}
    for t in sys.argv[2:]:
        try: o=one(t,int(sys.argv[1])); R=json.load(open('duo/pix2.json')) if os.path.exists('duo/pix2.json') else {}; R[t]=o; json.dump(R,open('duo/pix2.json','w'))
        except Exception as e: print(t,'failed',repr(e)[:200])
        sys.stdout.flush()
