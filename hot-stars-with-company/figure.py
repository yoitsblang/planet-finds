"""Light of the four pairs from blue to infrared: best single star against a 28,000 K hot star plus a cool one (black bodies, rough)."""
import numpy as np, matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt; from matplotlib.lines import Line2D
bb=lambda T,x:1/x**3/(np.exp(14388/(x*T))-1); x=np.geomspace(.4,5.2,300)
V=dict(B=(.438,4063,4.1,.04),V=(.545,3636,3.1,.04),R=(.641,3064,2.5,.04),I=(.798,2416,1.85,.04),J=(1.235,1594,.87,.07),H=(1.662,1024,.54,.10),K=(2.159,666.7,.35,.12),W1=(3.35,309.5,.2,.06),W2=(4.6,171.8,.15,.08)); AB=dict(g=(.469,3631,3.30,.03),r=(.617,3631,2.29,.03),i=(.748,3631,1.70,.03),z=(.893,3631,1.26,.03)); AB.update({k:V[k] for k in('J','H','K','W1','W2')})
S=[('J1539+0933',.032,AB,[14.66,14.86,15.01,15.13,14.536,14.347,14.605,14.300,14.380]),('J2002+4959',.124,V,[16.411,16.418,16.337,16.176,15.829,15.466,15.551,15.364,15.410]),('J1901+5141',.055,V,[15.589,15.550,15.439,15.240,14.874,14.446,14.510,14.355,14.368]),('J0952-1733',.047,{k:V[k] for k in 'B V R I J H K'.split()},[16.395,16.249,16.093,15.887,15.535,15.326,15.415])]
fig,ax=plt.subplots(2,2,figsize=(11,8),sharex=True,sharey=True)
for a,(name,E,D,m) in zip(ax.ravel(),S):
    n=list(D); l,z,A,e=(np.array([D[k][i] for k in n]) for i in range(4)); F=z*10**(-.4*(np.array(m)-A*E)); W=1/(e*F)
    def ls(M): c=np.linalg.lstsq(M*W[:,None],F*W,rcond=None)[0]; return (((M@c-F)*W)**2).sum(),c
    o=min(((*ls(bb(T,l)[:,None]),T) for T in range(5000,37000,500)),key=lambda q:q[0]); t=min(((*ls(np.c_[bb(28000,l),bb(T,l)]),T) for T in range(3500,7001,50)),key=lambda q:q[0]); c=t[1]
    k=(c[0]*bb(28000,.545)+c[1]*bb(t[2],.545))/.545; nu=lambda y,w:y/w/k
    a.plot(x,nu(o[1][0]*bb(o[2],x),x),color='#9a9a94',lw=2); a.plot(x,nu(c[0]*bb(28000,x),x),color='#257de0',lw=2); a.plot(x,nu(c[1]*bb(t[2],x),x),color='#f47230',lw=2); a.plot(x,nu(c[0]*bb(28000,x)+c[1]*bb(t[2],x),x),color='#222222',lw=2)
    a.errorbar(l,nu(F,l),yerr=nu(F*e,l),fmt='o',ms=8,mfc='#222222',mec='white',ecolor='#222222',zorder=5); a.set_xscale('log'); a.set_yscale('log'); a.set_ylim(.006,3); a.set_xticks([.4,.6,1,2,4]); a.set_xticklabels(['0.4','0.6','1','2','4']); a.minorticks_off(); a.set_yticks([.01,.1,1]); a.set_yticklabels(['0.01','0.1','1'])
    for q in('top','right'): a.spines[q].set_visible(False)
    a.set_title(f'{name}: misfit {o[0]:.0f} with one star, {t[0]:.0f} with two',loc='left',fontsize=11); print(name,o[0],o[2],t[0],t[2])
for a in ax[1]: a.set_xlabel('wavelength (thousandths of a millimetre)')
for a in ax[:,0]: a.set_ylabel('light received (green light = 1)')
fig.legend([Line2D([],[],color=c,lw=2) for c in('#222222','#257de0','#f47230','#9a9a94')]+[Line2D([],[],marker='o',ls='',color='#222222')],['both stars together','hot star','cool star','best single star','measured'],loc='lower center',ncol=5,frameon=False,fontsize=10); fig.tight_layout(rect=(0,.04,1,1)); fig.savefig('light.png',dpi=120)
