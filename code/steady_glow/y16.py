import json,csv,numpy as np,matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt; import ep
I=dict(Y0='5350071233982711936',Y1='2925976745632534144',Y3='5852075425374215168',Y4='3394744250999062528',Y5='4479015857365129856'); N=dict(Y0='J1108-4952',Y1='J0649-2208',Y3='J1405-6438',Y4='J0512+1641',Y5='J1838+0818'); R=json.load(open('pn/groups.json'))
S='#fcfcfb'; ink='#0b0b0b'; soft='#52514e'; grid='#e6e5e1'; star='#898781'; glow='#0d8f7c'
plt.rcParams.update({'font.family':'Segoe UI','font.size':12,'axes.edgecolor':'#c3c2b7','text.color':ink,'axes.labelcolor':soft,'xtick.color':soft,'ytick.color':soft})
f,ax=plt.subplots(2,5,figsize=(17,8.6),facecolor=S,gridspec_kw=dict(hspace=.32,wspace=.24,left=.055,right=.985,top=.80,bottom=.085))
for j,k in enumerate(I):
    a,b=ax[0,j],ax[1,j]
    for c in(a,b): c.set_facecolor(S); c.grid(color=grid,lw=.8); c.set_axisbelow(True); [c.spines[z].set_visible(False) for z in('top','right')]
    o=np.array(ep.lc(I[k])); m=25.6237-2.5*np.log10(o[:,1]); y=2010+o[:,0]/365.25; a.plot(y,m,'o',ms=4,mfc=star,mec=S,mew=.4); a.set_ylim(m.max()+.15,m.min()-.15); a.set_title(N[k],loc='left',fontsize=14,fontweight='bold',color=ink); a.set_xticks([2015,2017,2019]); a.set_xlim(2014.4,2020.3)
    g=np.array(R[k]); W=1/g[:,2]**2; mu=(g[:,1]*W).sum()/W.sum(); x=g[:,0]/np.median(g[:,0]); a_=(g[:,0]*g[:,1]*W).sum()/(g[:,0]**2*W).sum()
    xx=np.array([0,x.max()*1.12]); b.plot(xx,a_*xx*np.median(g[:,0])/mu,'--',color=star,lw=1.6); b.plot(xx,[1,1],color=glow,lw=1.2,alpha=.45); b.errorbar(x,g[:,1]/mu,g[:,2]/mu,fmt='o',ms=9,color=glow,mec=S,mew=1.2,elinewidth=2,capsize=0); b.set_ylim(0,2.6); b.set_xlim(0,xx[1]); b.set_xlabel('Starlight (middle group = 1)')
ax[0,0].set_ylabel('Brightness (magnitude, up = brighter)'); ax[1,0].set_ylabel('Oxygen glow (average = 1)')
ax[1,0].text(.04,.95,'what a glow tied to\nthe star would do',transform=ax[1,0].transAxes,va='top',color=soft,fontsize=11.5); ax[1,0].annotate('',xy=(2.02,1.31),xytext=(1.25,2.02),arrowprops=dict(arrowstyle='-',color='#898781',lw=1))
f.text(.055,.945,'The stars fade. Their glow does not.',fontsize=23,fontweight='bold'); f.text(.055,.895,"Top: brightness over five years, Gaia. Bottom: light of the oxygen line at 500 nm in Gaia's single visits, in five groups from star faint to star bright.",fontsize=13.5,color=soft)
f.savefig('steady_glow.png',dpi=110,facecolor=S)
