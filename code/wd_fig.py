"""evidence figure for the new hidden white dwarfs"""
import sys,json,math; import numpy as np, matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt; sys.path.insert(0,'.'); sys.path.insert(0,'wd'); sys.path.insert(0,'front'); sys.argv=['x']; import final2 as F, fit2; from rvfit import rd,sol
fit2.CK={}
OB=[('290048573',1.4833885,2460173.47888,.550,.318,5.41,1.23,'3 minutes'),('423568264',2.9136555,2460038.94927,1.330,.637,1.30,0.0,'')]
plt.rcParams.update({'font.family':'DejaVu Sans','font.size':10}); fig,ax=plt.subplots(2,3,figsize=(12,6.6),facecolor='#fcfcfb',gridspec_kw=dict(width_ratios=[1.25,1,1]))
for i,(t,P,T0,D,M,d0,d1,_) in enumerate(OB):
    sid=F.E[t]['sid']; r=fit2.run(dict(id=t,tic=t,disp='',P=P,T0=T0,M=M,D=D),f'wd/rv/{sid}.ecsv'); T,v,s=rd(f'wd/rv/{sid}.ecsv').T; md=np.median(v); g=np.abs(v-md)<8*1.4826*np.median(np.abs(v-md)); T,v,s=T[g],v[g],s[g]
    a=ax[i,0]; a.set_facecolor('#fcfcfb'); e,om=r['e'],math.radians(r['om']); 
    def mod(x): # x phase from the behind moment
        tb=fit2.tof(-math.pi/2-om,e); m=2*np.pi*np.asarray(x)+tb; nu=sol(m%(2*np.pi),e); return np.cos(nu+om)+e*math.cos(om)
    ph=((T-T0)/P)%1; A=np.c_[np.ones(len(T)),mod(ph)]/s[:,None]; q,*_=np.linalg.lstsq(A,v/s,rcond=None); x=np.linspace(-.25,.75,300); a.plot(x,q[1]*mod(x),color='#2a78d6',lw=1.5); p=(ph+.25)%1-.25; a.errorbar(p,v-q[0],s,fmt='o',ms=4,color='#333',lw=1); a.axvline(0,color='#eb6834',lw=1.2,ls='--'); a.axvline(.5,color='#1baf7a',lw=1.2,ls='--'); yl=a.get_ylim(); a.set_ylim(yl[0],yl[1]*1.25); a.text(.01,yl[1]*1.08,'behind',color='#c5521f'); a.text(.51,yl[1]*1.08,'in front',color='#14805a'); a.set_ylabel('speed of the red dwarf (km/s)'); a.set_xlabel('part of the orbit'); a.set_title('TIC %s: Gaia speeds, one lap in %.4f days'%(t,P),loc='left',fontsize=10)
    L=F.light(t)
    for j,(c,col,nm) in enumerate(((0,'#eb6834','white dwarf BEHIND the red dwarf'),(.5,'#1baf7a','white dwarf IN FRONT')),1):
        X,Y=[],[]
        for k,Tt,y in L:
            st=max(np.median(np.diff(Tt)),200/86400)
            for n in range(int((Tt[0]-T0)/P)-1,int((Tt[-1]-T0)/P)+2):
                z=(Tt-T0-(n+c)*P)*24; h=np.abs(z)<max(3*D,3); o=np.abs(z)>D*.62
                if (h&o).sum()<10 or (np.abs(z)<D*.5).sum()<1: continue
                B=np.stack([z**m for m in range(4)],1); w=h&o; pp,*_=np.linalg.lstsq(B[w],y[w],rcond=None); rr=(y-B@pp)[h]; sg=1.4826*np.median(np.abs(rr)); u=np.abs(rr)<5*sg; X.append(z[h][u]); Y.append(rr[u]*1e3)
        X,Y=np.concatenate(X),np.concatenate(Y); b=ax[i,j]; b.set_facecolor('#fcfcfb'); W=max(3*D,3)*.92; E=np.linspace(-W,W,int(2*W/(D/5))|1); I=np.digitize(X,E); q=np.array([(X[I==k].mean(),Y[I==k].mean(),Y[I==k].std()/(I==k).sum()**.5) for k in range(1,len(E)) if (I==k).sum()>5]); b.errorbar(q[:,0],q[:,1],q[:,2],fmt='o',ms=4,color=col,lw=1); zz=np.linspace(-W,W,800); st=.12; b.plot(zz,-(d0 if j==1 else d1)*np.clip((D/2-np.abs(zz)+st/2)/st,0,1),color='#333',lw=1.2); b.axhline(0,color='#bbb',lw=.6,zorder=0); b.set_title(nm,loc='left',fontsize=10); b.set_xlabel('hours'); b.set_ylabel('light (parts per thousand)' if j==1 else '')
    lo=ax[i,1].get_ylim(); ax[i,1].set_ylim(lo); ax[i,2].set_ylim(lo)
for q in ax.flat: [q.spines[s].set_visible(False) for s in('top','right')]
plt.tight_layout(); plt.savefig('wd/fig.png',dpi=150)
