# glow and starlight in five brightness groups per star: nebula template + smooth curve, on group-mean spectra
import numpy as np,json; src=open('ctl2.py').read(); exec(src[:src.index('def one(p)')])
def groups(p,n=5):
    G_,F,E=y2.load(p,'bp'); w=np.interp(G_,u[::-1],wl[::-1]) if u[0]>u[-1] else np.interp(G_,u,wl); m=(G>=min(U(535),U(575)))&(G<=max(U(535),U(575))); L=np.nanmean(F[:,m],1); g=np.isfinite(L)&(L>0)&(L<6*np.nanmedian(L)); F,E,L=F[g],E[g],L[g]; o=np.argsort(L); R=[]; xx=x-x.mean(); A=np.c_[t,np.ones_like(x),xx,xx**2,xx**3]
    for q in np.array_split(o,n):
        f=F[q][:,g0]; md=np.nanmedian(f/L[q][:,None],0); r=f-md*L[q][:,None]; s=1.48*np.nanmedian(np.abs(r-np.nanmedian(r,0)),0); f=np.where(np.abs(r)<5*np.maximum(s,1e-9),f,np.nan); y=np.nanmean(f,0); e=np.nanstd(f/ (L[q][:,None]/L[q].mean()),0)/np.sqrt(len(q)); e=np.maximum(e,np.sqrt(np.nanmean(E[q][:,g0]**2,0)/len(q)))
        c=np.linalg.lstsq(A/e[:,None],y/e,rcond=None)[0]; C=np.linalg.inv((A/e[:,None]).T@(A/e[:,None])); chi=max(1,(((y-A@c)/e)**2).sum()/(len(y)-5)); R.append((L[q].mean(),c[0],np.sqrt(C[0,0]*chi*2)))
    return np.array(R)
if __name__=='__main__':
    out={}
    for k,p in H.items():
        R=groups(p); out[k]=R.tolist(); W=1/R[:,2]**2; mu=(R[:,1]*W).sum()/W.sum(); c0=(((R[:,1]-mu)/R[:,2])**2).sum(); a=(R[:,0]*R[:,1]*W).sum()/(R[:,0]**2*W).sum(); c1=(((R[:,1]-a*R[:,0])/R[:,2])**2).sum()
        print(k,'star x%.1f'%(R[-1,0]/R[0,0]),'glow',' '.join('%.1f±%.1f'%(z[1],z[2]) for z in R),'| mean %.1f'%mu,'constant: chi2 %.1f, follows star: chi2 %.1f (4 free)'%(c0,c1))
    json.dump(out,open('pn/groups.json','w'))
