"""J1539+0933: the gap in four stretches of years against what a star standing still far behind would do. Numbers in together.csv; the east side may equally be the west side."""
import csv,numpy as np,matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt
r=list(csv.DictReader(open('together.csv'))); f=lambda k:np.array([float(x[k]) for x in r]); t=f('mean_year'); y=-f('east_mas'); lo,hi=-f('east_hi'),-f('east_lo'); pm=7.02; m=t.mean()
fig,ax=plt.subplots(figsize=(8.6,4.6)); x=np.linspace(2014.9,2020.1,50)
for s in(1,-1): ax.plot(x,y.mean()+s*pm*(x-m),color='#f47230',lw=2,ls=(0,(6,3)))
ax.errorbar(t,y,yerr=[np.maximum(y-lo,0),np.maximum(hi-y,0)],xerr=[t-f('from_year'),f('to_year')-t],fmt='o',ms=9,color='#257de0',mec='white',ecolor='#257de0',elinewidth=1.5,zorder=3)
ax.set_xlim(2014.8,2020.2); ax.set_ylim(80,140); ax.set_ylabel('gap, east to west (thousandths of an arcsecond)'); ax.set_title('J1539+0933: the partner keeps its place',loc='left',fontsize=12)
ax.text(2015.0,116.5,'measured',fontsize=10.5,color='#333333'); ax.text(2015.75,131.5,'a star standing still far behind\nwould follow one of the dashed lines',fontsize=10.5,color='#333333')
ax.set_xticks(range(2015,2021)); ax.grid(axis='y',color='#e6e6e2',lw=.8); ax.set_axisbelow(True)
for k in('top','right'): ax.spines[k].set_visible(False)
fig.tight_layout(); fig.savefig('together.png',dpi=130); print('drift over the span: measured %.1f, stranger %.1f mas'%(y[-1]-y[0],pm*(t[-1]-t[0])))
