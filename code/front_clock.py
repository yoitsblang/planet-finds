"""refine period + time of the main dip from all TESS sectors (box fit), keep the listed one as start"""
import sys,json,math; import numpy as np; sys.path.insert(0,'.'); from strict import load
O={o['id']:o for o in json.load(open('front/table.json'))}
def refine(i,rngP=None):
    o=O[i]; S=load(o['tic']); P,T0,D=o['P'],o['T0'],max(o['D'],1)/24; T=np.concatenate([q['T'] for q in S]); F=np.concatenate([q['F'] for q in S]); s=np.concatenate([np.full(len(q['T']),1.4826*np.median(np.abs(np.diff(q['F'])))/1.414) for q in S]); w=1/s**2
    k=np.isfinite(F)&(np.abs(F-1)<.05) if abs(np.median(F)-1)<.2 else np.isfinite(F)&(np.abs(F)<.05); T,F,w=T[k],F[k],w[k]; F=F-np.median(F); T1=T0+round((np.median(T)-T0)/P)*P; N=(T.max()-T.min())/P; dP=D/4/N*2; span=rngP or max(.0012*P,3*dP); best=(-9,)
    tab=[]
    for p in np.arange(P-span,P+span,dP):
        # anchor: time near first sectors where the listed clock was made is unknown, so scan t0 over +-0.6 day
        x=((T-T1+p/2)%p-p/2); h=np.arange(-p/2,p/2,D/8); j=np.clip(((x+p/2)/(D/8)).astype(int),0,len(h)); a=np.bincount(j,w*F,len(h)+1)[:-1]; b=np.bincount(j,w,len(h)+1)[:-1]; A=np.convolve(np.r_[a[-4:],a,a[:4]],np.ones(8),'same')[4:-4]; B=np.convolve(np.r_[b[-4:],b,b[:4]],np.ones(8),'same')[4:-4]; sn=np.where(B>0,-A/np.sqrt(np.maximum(B,1e-9)),0); m=int(np.argmax(sn)); tab.append((sn[m],p,T1+h[m]))
        if sn[m]>best[0]: best=(sn[m],p,T1+h[m],-A[m]/B[m])
    tab.sort(reverse=True); alt=[t for t in tab if abs(t[1]-best[1])>3*dP][:1]; return o,best,alt,S,dP
if __name__=='__main__':
    for i in sys.argv[1:]:
        o,b,alt,S,dP=refine(i); P=b[1]; ph=((o['T0']-b[2])/P+.5)%1-.5; print(i,'listed P %.5f -> %.5f (step %.5f) S/N %.1f depth %.0f ppm; next best %s; listed T0 off by %+.2f h'%(o['P'],P,dP,b[0],b[3]*1e6,['%.1f at %.5f'%(a[0],a[1]) for a in alt],ph*P*24)); T1=b[2]; D=max(o['D'],1)/24; r=[]
        for q in S:
            x=(q['T']-T1+P/2)%P-P/2; a=np.abs(x)<D*.4; u=(np.abs(x)>D*.65)&(np.abs(x)<D*2)
            if a.sum()>4 and u.sum()>8: sd=1.4826*np.median(np.abs(q['F'][u]-np.median(q['F'][u]))); r.append('%d:%.0f+-%.0f'%(q['sec'],1e6*(np.median(q['F'][u])-np.mean(q['F'][a])),1e6*sd/math.sqrt(a.sum())))
        print('    by sector',' '.join(r)); print('    Gaia period',o['Pg'],'+-',o['eP'],'| new T0 %.4f'%T1)
