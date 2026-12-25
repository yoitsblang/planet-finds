import sys; sys.argv=['x','none']
exec(open('claimA.py').read().split("for k,V in sets.items()")[0])
v=visits(good(nw('Y5'))); v=v[v[:,5]>=5]
def des(t,P): return np.c_[np.ones_like(t),np.cos(2*np.pi*t/P),np.sin(2*np.pi*t/P)]
def ph(t,y,P=230.2): c=np.linalg.lstsq(des(t,P),y,rcond=None)[0]; return np.arctan2(-c[2],-c[1])/(2*np.pi)
wr=lambda x:(x+.5)%1-.5
V=sets['Y5 zr']; V=V[abs(V[:,1]-np.median(V[:,1]))<1.2]
w=v[(v[:,0]>58190)&(v[:,0]<60480)]
print('leave one W2 visit out lag:',sorted(round(230.2*wr(ph(np.delete(w[:,0],i),np.delete(w[:,3],i))-ph(V[:,0],V[:,1])),1) for i in range(len(w))))
blk=np.floor((V[:,0]-58150)/365.25).astype(int); print('leave one ZTF year out:',[round(230.2*wr(ph(w[:,0],w[:,3])-ph(V[blk!=b,0],V[blk!=b,1])),1) for b in np.unique(blk)])
print('peak phase of W2 first/second half',[round(wr(ph(v[q,0],v[q,3])-59606.5/230.2),3) for q in(v[:,0]<58500,v[:,0]>=58500)],'visible halves',[round(wr(ph(V[q,0],V[q,1])-59606.5/230.2),3) for q in(V[:,0]<59500,V[:,0]>=59500)])
# direct: visible at t+L vs W2 at t, median in +-12 d
for L in range(-230,231,10):
    x=np.array([np.median(V[abs(V[:,0]-t-L)<=12,1]) if (abs(V[:,0]-t-L)<=12).sum()>=2 else np.nan for t in w[:,0]]); b,e,n,r=slope(x,w[:,3]); print('visible %+d d after heat: n%d r %.2f slope %.2f±%.2f'%(L,n,r,b,e))
