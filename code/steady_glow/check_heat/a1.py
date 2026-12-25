from base import *
from collections import Counter
for n in ID:
    d=nw(n); g=good(d); print('\n==',n,len(d['mjd']),'good',len(g['mjd']),'nb',Counter(d['nb']),'cc',Counter(d['cc']).most_common(6),'moon',Counter(d['moon']),'qual',Counter(d['qual_frame']))
    ga=gaia(n)['g']; print('gaia G n',len(ga),'range %.2f %.2f sd %.2f'%(ga[:,1].min(),ga[:,1].max(),ga[:,1].std()),'mjd %.0f-%.0f'%(ga[0,0],ga[:,0].max()))
    if n in('Y1','Y4','Y5'):
        for f in 'zg','zr','zi':
            z=ztf(n,f)
            if len(z): print(f,len(z),'oids',Counter(z[:,3].astype('int64')).most_common(5),'range %.2f %.2f sd %.2f'%(z[:,1].min(),z[:,1].max(),z[:,1].std()),'mjd %.0f-%.0f'%(z[0,0],z[-1,0]))
    v=visits(g)
    for r in v: 
        j=np.argmin(abs(ga[:,0]-r[0])); 
        print('%.1f W1 %.3f±%.3f W2 %.3f±%.3f c %.3f n%d rchi1 %.1f rchi2 %.1f nb %.2f span %.1f dra %.2f ddec %.2f | G %.2f dt %.0f'%(r[0],r[1],r[2],r[3],r[4],r[1]-r[3],r[5],r[8],r[9],r[10],r[11],(r[6]-v[:,6].mean())*3600*np.cos(np.radians(r[7])),(r[7]-v[:,7].mean())*3600,ga[j,1],ga[j,0]-r[0]))
