"""the new hidden white dwarfs: speeds + clock + per-passage dips + temperature. python wd/final2.py tic:M1:R1:Tmag ..."""
import sys,json,math,os; import numpy as np; sys.path.insert(0,'.'); sys.path.insert(0,'front'); import fit2; from scipy.optimize import minimize
E={o['tic']:o for o in json.load(open('wd/eval.json'))}; S={o['sid']:o for o in json.load(open('wd/sel.json'))}
def light(t):
    Z=np.load(f'wd/lc/{t}.npz'); o=[]
    for k in Z.files:
        a=Z[k]; T=a[0]+(2457000 if np.nanmedian(a[0])<1e6 else 0); g=np.isfinite(T)&np.isfinite(a[1]); T,y=T[g],a[1][g]; y=y/np.median(y) if len(y) else y; (o.append((k,T,y)) if len(T)>=50 else None)
    return o
def passages(L,P,T0,ph,D,off=0,shape=None):
    v=[]
    for k,T,y in L:
        st=np.median(np.diff(T))
        for n in range(int((T[0]-T0)/P)-1,int((T[-1]-T0)/P)+2):
            c=T0+(n+ph)*P+off; x=(T-c)*24; W=max(2.6*D*24,3.2); h=np.abs(x)<W; i=np.abs(x)<D*12*.85
            if i.sum()<max(2,.5*D*.85/st) or (x[h]<-D*13).sum()<5 or (x[h]>D*13).sum()<5: continue
            X,q=x[h],y[h]; w=st*12; tr=np.clip((D*12-np.abs(X)+w)/(2*w),0,1); A=np.stack([np.ones_like(X),X,X*X,X**3,-tr],1); u=np.ones(len(X),bool)
            for _ in range(4): p,*_=np.linalg.lstsq(A[u],q[u],rcond=None); r=q-A@p; s=1.4826*np.median(np.abs(r[u])); u=np.abs(r)<4*s
            if u.sum()<9: continue
            if not (tr[u]>.5).any() or np.ptp(tr[u])==0: continue
            s=max(s,np.std(r[u])); C=np.linalg.pinv(A[u].T@A[u])*s*s; v.append((k,n,p[4]*1e3,max(C[4,4],1e-12)**.5*1e3))
    if not v: return None
    a=np.array([[z[2],z[3]] for z in v]); w=1/a[:,1]**2; m=(a[:,0]*w).sum()/w.sum(); c=(((a[:,0]-m)/a[:,1])**2).sum(); return m,w.sum()**-.5*max(1,(c/max(len(a)-1,1))**.5),c,len(a),float(np.median(a[:,0])),v
if __name__=='__main__':
    for q in sys.argv[1:]:
        t,M,R,Tm=q.split(':'); M,R,Tm=float(M),float(R),float(Tm); o=E[t]; s=S[o['sid']]; L=light(t); P,T0=o['P'],o['tc']; D=s['dur']/24*R/s['R1']*((s['M1']+s['m2'])/(M+.6))**(1/3)
        # clock: maximise the summed dip over P, T0, width
        f=lambda p:-(lambda z:z[0]/z[1] if z else 0)(passages(L,p[0]*1e-4+P,p[1]*.01+T0,0,D*p[2]))
        b=min([minimize(f,[a,c,w],method='Nelder-Mead',options=dict(maxiter=120,initial_simplex=[[a,c,w],[a+.5,c,w],[a,c+.6,w],[a,c,w*1.15]])) for a in(0,) for c in(-.5,.5) for w in(.9,)],key=lambda z:z.fun); P1,T1,w=b.x[0]*1e-4+P,b.x[1]*.01+T0,b.x[2]
        m=passages(L,P1,T1,0,D*w); fit2.CK={}; r=fit2.run(dict(id=t,tic=t,disp='',P=P1,T0=T1,M=M,D=D*24),f"wd/rv/{o['sid']}.ecsv"); fr=(r['back']-r['front']); g=passages(L,P1,T1,(fr/P1)%1,D*w)
        print('\nTIC',t,'Gaia DR4',o['sid'],'P %.6f T0 %.4f'%(P1,T1),'length %.2f h (full crossing of the star %.2f h)'%(D*w*24,D*24)); print(' behind: %.2f +- %.2f ppt, chi2 %.0f for %d passages, median %.2f'%m[:5],'| in front: %.2f +- %.2f, chi2 %.0f for %d, median %.2f'%g[:5])
        for k in sorted({z[0] for z in m[5]}): a=np.array([z[2:] for z in m[5] if z[0]==k]); ww=1/a[:,1]**2; print('   ',k,len(a),'%.2f +- %.2f'%((a[:,0]*ww).sum()/ww.sum(),ww.sum()**-.5),end=';')
        print('\n speeds: n %d, chi2 %.2f per point (%.0f without orbit), K %.1f, e %.3f, e sin w %.3f+-%.3f, companion >= %.3f Suns | dip is %.3f +- %.3f d from BEHIND, %.2f +- %.2f d from front -> %s'%(r['n'],r['chi'],r['chi0'],r['K'],r['e'],r['es'],r['ses'],r['m']/1047.6,r['back'],r['sb'],r['front'],r['sf'],r['v']))
        dm=5*math.log10(100/s['plx']); d=m[0]/1e3; ed=m[1]/1e3; TW=Tm-2.5*math.log10(d/(1-d)); eT=math.hypot(1.086*ed/d,.05); mm=min(max(r['m']/1047.6,.5),1.0); 
        for mt in sorted({'%.2f'%(round(mm*20)/20),'%.2f'%(round(mm*20)/20+.05)}):
            if not os.path.exists('front/da/T_'+mt): import urllib.request; open('front/da/T_'+mt,'wb').write(urllib.request.urlopen('https://www.astro.umontreal.ca/~bergeron/CoolingModels/Tables/Table_Mass_'+mt,timeout=40).read())
            l=[x.split() for x in open('front/da/T_'+mt)]; H=[i for i,x in enumerate(l) if x and x[0]=='Teff']; a=np.array([[float(z) for z in x] for x in l[H[0]+1:H[1]-1] if len(x)>40]); g_=lambda MT:float(np.interp(-MT,-a[:,8],a[:,0])); te=[g_(TW-dm+k*eT) for k in(1,0,-1)]; print('  hidden star T mag %.2f+-%.2f, absolute %.2f -> for %s Suns: %.0f K (%.0f to %.0f), cooling %.1f Gyr'%(TW,eT,TW-dm,mt,te[1],te[0],te[2],np.interp(te[1],a[:,0],a[:,-1])/1e9))
