"""J1901+5141: the 2.78-day swing. Left: TESS, mean of 14 sectors. Right: ZTF swing per colour against the cool star's share of the light."""
import numpy as np,matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt
f,P=np.loadtxt('spin_tess.csv',delimiter=',',skiprows=1).T
bb=lambda T,x:1/x**3/(np.exp(14388/(x*T))-1); x=np.array([.472,.634,.788]); G=[]
for T1,T2,s in((17000,4250,None),(19000,4500,None),(28000,4500,None)):
    sG={4250:.24,4500:.27}[T2]; k=sG/(1-sG)*bb(T1,.62)/bb(T2,.62); G.append(k*bb(T2,x)/(k*bb(T2,x)+bb(T1,x)))
G=np.array(G); a=np.array([3.43,5.70,7.54]); e=np.array([.34,.36,1.23]); sp=a/G[1]/10; se=e/G[1]/10; m=(sp/se**2).sum()/(1/se**2).sum(); m1=(a/e**2).sum()/(1/e**2).sum()
print('cool share g r i',G.round(2).tolist()); print('swing of the cool star itself, percent',sp.round(2),'+-',se.round(2),'mean %.2f'%m,'chi2 same spots on cool star %.1f'%(((sp-m)/se)**2).sum(),'| chi2 same swing in all colours %.1f'%(((a-m1)/e)**2).sum(),'| on hot star %.1f'%min((((a-c*(1-G[1])*10)/e)**2).sum() for c in np.arange(.1,3,.01)))
fig,ax=plt.subplots(1,2,figsize=(11,4.3),gridspec_kw=dict(width_ratios=(1.5,1)))
ax[0].plot(1/f,P,color='#257de0',lw=2); ax[0].set_xlim(1,6); ax[0].set_ylim(0,46); ax[0].set_xlabel('period (days)'); ax[0].set_ylabel('strength of the swing'); ax[0].set_title('TESS, mean of 14 runs of about a month',loc='left',fontsize=11); ax[0].annotate('ZTF from the ground:\n2.78 days',(2.80,40),(3.25,38),fontsize=10,arrowprops=dict(arrowstyle='-',color='#555555')); ax[0].axvline(2.7816,color='#555555',lw=1,ls=(0,(4,3)),zorder=0)
xs=np.linspace(0,.5,5); ax[1].plot(xs*100,xs*m*10,color='#9a9a94',lw=2); ax[1].errorbar(G[1]*100,a,yerr=e,fmt='o',ms=9,color='#f47230',mec='white',ecolor='#f47230')
for X,Y,n in zip(G[1]*100,a,('green','red','near infrared')): ax[1].annotate(n,(X,Y),((-14,16) if n=='green' else (11,-12)),textcoords='offset points',fontsize=10)
ax[1].set_xlim(0,50); ax[1].set_ylim(0,10); ax[1].set_xlabel("cool star's share of the light (%)"); ax[1].set_ylabel('swing (thousandths of a magnitude)'); ax[1].set_title('ZTF: the swing follows the cool star',loc='left',fontsize=11)
for q in ax:
    for k in('top','right'): q.spines[k].set_visible(False)
ax[0].text(5.93,33,'slow drift',ha='right',fontsize=10,color='#555555')
fig.tight_layout(); fig.savefig('spin.png',dpi=130)
