"""Light of the two best pairs from ultraviolet to infrared: one star against two stars (black bodies, rough)."""
import numpy as np, matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt
Z=dict(U=(.366,1790,4.95),B=(.438,4063,4.1),V=(.545,3636,3.1),R=(.641,3064,2.5),I=(.798,2416,1.85),J=(1.235,1594,.87),H=(1.662,1024,.54),K=(2.159,666.7,.35),W1=(3.35,309.5,.2),W2=(4.6,171.8,.15)); ER=dict(U=.10,B=.04,V=.04,R=.04,I=.04,J=.07,H=.10,K=.12,W1=.06,W2=.08)
S=[('J1901+5141',.055,[14.862,15.589,15.550,15.439,15.240,14.874,14.446,14.510,14.355,14.368]),('J2002+4959',.124,[15.661,16.411,16.418,16.337,16.176,15.829,15.466,15.551,15.364,15.410])]
bb=lambda T,x:1/x**3/(np.exp(14388/(x*T))-1); n=list(Z); l,z,A=(np.array([Z[k][i] for k in n]) for i in range(3)); er=np.array([ER[k] for k in n]); x=np.geomspace(.33,5.2,300); K=x**-1
fig,ax=plt.subplots(1,2,figsize=(11,4.6),sharex=True); plt.rcParams['font.family']='DejaVu Sans'
for a,(name,E,m) in zip(ax,S):
    F=z*10**(-.4*(np.array(m)-A*E)); W=1/(er*F)
    def fit(two):
        b=(1e9,)
        for T1 in list(range(6000,20001,500))+[22500,25000,28000,32000,36000]:
            for T2 in(range(3500,7001,250) if two else [0]):
                M=np.c_[bb(T1,l),bb(T2,l)] if two else bb(T1,l)[:,None]; c=np.linalg.lstsq(M*W[:,None],F*W,rcond=None)[0]
                if (c<0).any(): continue
                q=(((M@c-F)*W)**2).sum()
                if q<b[0]: b=(q,T1,T2,c)
        return b
    o=fit(0); t=fit(1); s=F[2]; nu=lambda y,w:y/s/w
    a.plot(x,nu(o[3][0]*bb(o[1],x),x)*.545,color='#9a9a94',lw=2); a.plot(x,nu(t[3][0]*bb(t[1],x),x)*.545,color='#257de0',lw=2); a.plot(x,nu(t[3][1]*bb(t[2],x),x)*.545,color='#f47230',lw=2); a.plot(x,nu(t[3][0]*bb(t[1],x)+t[3][1]*bb(t[2],x),x)*.545,color='#222222',lw=2)
    a.errorbar(l,nu(F,l)*.545,yerr=nu(F*er,l)*.545,fmt='o',ms=8,mfc='#222222',mec='white',ecolor='#222222',zorder=5)
    a.set_xscale('log'); a.set_yscale('log'); a.set_ylim(.006,4); a.set_xticks([.4,.6,1,2,4]); a.set_xticklabels(['0.4','0.6','1','2','4']); a.minorticks_off(); a.set_xlabel('wavelength (thousandths of a millimetre)')
    for k in('top','right'): a.spines[k].set_visible(False)
    a.set_title(f'{name}: misfit {o[0]:.0f} with one star, {t[0]:.0f} with two',loc='left',fontsize=11)
    print(name,o[:3],t[:3])
ax[0].set_ylabel('light received (green light = 1)')
from matplotlib.lines import Line2D
fig.legend([Line2D([],[],color=c,lw=2) for c in('#222222','#257de0','#f47230','#9a9a94')]+[Line2D([],[],marker='o',ls='',color='#222222')],['both stars together','hot star','cool star','best single star','measured'],loc='lower center',ncol=5,frameon=False,fontsize=10)
fig.tight_layout(rect=(0,.07,1,1)); fig.savefig('light.png',dpi=130)
