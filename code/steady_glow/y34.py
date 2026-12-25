# two panels: visible light and heat light of J1838+0818 on the same 230-day clock
import re; s=open('y24.py').read(); a=s.index("f,ax=plt.subplots"); exec(s[:a].replace("'150'","'12'")); V2=__import__('types').SimpleNamespace(); src2=open('nw2.py').read(); ns={}; exec(src2[:src2.index('fig,ax=')],ns); V=ns['vis']('Y5')
OUT=__import__('sys').argv[1]; th=V[:,0]+2400000.5-2458000; oph=lambda t:((t-1607)/230.2+.5)%1-.5
off=np.median(m[k][np.abs(oph(t[k]))>.2])-np.median(r[np.abs(oph(r[:,0]))>.2,1])
f,(ax,bx)=plt.subplots(2,1,figsize=(12.5,9.6),facecolor=S,sharex=True,gridspec_kw=dict(height_ratios=(1.25,1),hspace=.16))
for z in(ax,bx): z.set_facecolor(S); z.grid(color='#e6e5e1',lw=.8); z.set_axisbelow(True); [z.spines[q].set_visible(False) for q in('top','right')]
for s_ in(-1,0,1):
    ax.plot(oph(r[:,0])*230.2+s_*230.2,r[:,1],'o',ms=4.2,color='#b9b7b1',mec=S,mew=.3,label='ZTF telescope, 2018 to 2025' if s_==0 else None); ax.plot(oph(t[k])*230.2+s_*230.2,m[k]-off,'o',ms=8.5,color='#0d8f7c',mec=S,mew=1.2,label='Gaia satellite, 2014 to 2018' if s_==0 else None)
    bx.plot(oph(th)*230.2+s_*230.2,V[:,3],'o',ms=10,color='#c2410c',mec=S,mew=1.3)
A=lambda x:np.c_[np.ones_like(x),np.sin(2*np.pi*x),np.cos(2*np.pi*x)]; c=np.linalg.lstsq(A(oph(th)),V[:,3],rcond=None)[0]; xx=np.linspace(-.8,.8,400); bx.plot(xx*230.2,A(xx)@c,color='#c2410c',lw=2,alpha=.45,zorder=1)
ax.set_xlim(-170,170); ax.set_ylim(16.75,14.45); bx.set_ylim(11.35,9.6); bx.set_xlabel('Days before and after the brightest moment in visible light'); ax.set_ylabel('Visible light (magnitude)'); bx.set_ylabel('Heat light, 4.6 microns (magnitude)'); ax.legend(loc=(.5,.04),frameon=False,fontsize=12.5,labelcolor=ink)
bx.text(166,9.72,'NEOWISE satellite, 2014 to 2024, one dot per half-yearly visit',fontsize=12.5,color=ink,ha='right',va='center')
f.subplots_adjust(left=.08,right=.975,top=.875,bottom=.075); f.text(.08,.95,'J1838+0818: the 230-day clock also shows in heat light',fontsize=21,fontweight='bold',color=ink); f.text(.08,.912,'All visits folded onto one 230-day cycle. Up means brighter. The clock was set from the ZTF dots alone.',fontsize=13.5,color=soft); f.savefig(OUT,dpi=110,facecolor=S)
