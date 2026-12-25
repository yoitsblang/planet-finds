# figure: spectra of catalogued nebulae and what the two Gaia releases call them
import json,numpy as np,matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt
plt.rcParams.update({'font.family':'DejaVu Sans','font.size':10}); S='#fcfcfb'; I='#0b0b0b'; I2='#52514e'; B='#2a78d6'; G='#d9d8d4'
P={w['name']:w for w in json.load(open('pn/pairs_u.json'))}; q=np.load('pn/pairs_spec.npz'); J={s:j for j,s in enumerate(q['i'].astype(str))}; x=400+10*np.arange(41)
nm={'PlanetaryNebula':'planetary nebula','TTauri':'T Tauri star','beStar':'Be star'}
T=['Hen 2-436','Th 4-9','K 5-28','PHR1004-5946','NGC 6905','IC 1747']
f=plt.figure(figsize=(11,8.2),facecolor=S); f.text(.05,.965,'The new Gaia release calls glowing nebulae young stars',fontsize=15,weight='bold',color=I); f.text(.05,.935,'Light of six catalogued planetary nebulae by color, from Gaia DR3. The label is what each release says the object is.',fontsize=10.5,color=I2)
for k,n in enumerate(T):
    a=f.add_axes([.05+.32*(k%3),.52-.42*(k//3),.27,.27]); a.set_facecolor(S); y=q['f'][J[P[n]['sid']]]; y=y/np.nanmax(y); a.plot(x,y,c=B,lw=2); a.set_xlim(400,790); a.set_ylim(min(-.05,np.nanmin(y)),1.18); a.set_yticks([])
    for v,t in (((500.7,'oxygen'),(656.3,'hydrogen')) if k<4 else ((465,'carbon or\nhelium'),(580,'carbon'))): a.axvline(v,c=G,lw=1,zorder=0); a.text(v+5,1.16,t,fontsize=8.5,color=I2,va='top')
    [a.spines[s].set_visible(False) for s in('top','right','left')]; a.spines['bottom'].set_color(G); a.tick_params(colors=I2,labelsize=9); a.set_xlabel('wavelength (nm)',fontsize=9,color=I2)
    w=P[n]; r=w['l4']=='PlanetaryNebula'; a.set_title(('PHR J1004-5946' if n.startswith('PHR') else n),loc='left',fontsize=11.5,weight='bold',color=I,pad=34); a.text(0,1.045,'old (DR3): '+nm[w['l3']] if w['l3'] else 'old (DR3): no label',transform=a.transAxes,fontsize=9.5,color=I2,va='bottom'); a.text(0,1.135-.005,'new (DR4): '+nm[w['l4']]+('  \u2713' if r else '  \u2717'),transform=a.transAxes,fontsize=9.5,color=I,weight='bold',va='bottom')
plt.savefig('gaia-nebula-labels/spectra.png',dpi=130,facecolor=S)
