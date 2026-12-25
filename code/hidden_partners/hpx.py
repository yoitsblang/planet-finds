import numpy as np
def ang2pix(ra,dec,k=12):
    """HEALPix nested pixel, order k (vectorised)"""
    ns=1<<k; z=np.sin(np.radians(dec)); za=np.abs(z); tt=(np.mod(ra,360)/90.)%4
    def spread(v):
        v=v.astype(np.int64); r=np.zeros_like(v)
        for b in range(k): r|=((v>>b)&1)<<(2*b)
        return r
    # equatorial
    t1=ns*(.5+tt); t2=ns*z*.75; jp=np.floor(t1-t2).astype(np.int64); jm=np.floor(t1+t2).astype(np.int64)
    ifp=jp>>k; ifm=jm>>k; f=np.where(ifp==ifm,(ifp&3)+4,np.where(ifp<ifm,ifp&3,(ifm&3)+8)); ix=jm&(ns-1); iy=ns-(jp&(ns-1))-1
    # polar
    nt=np.minimum(np.floor(tt).astype(np.int64),3); tp=tt-nt; tm=ns*np.sqrt(np.maximum(3*(1-za),0)); jp2=np.minimum(np.floor(tp*tm).astype(np.int64),ns-1); jm2=np.minimum(np.floor((1-tp)*tm).astype(np.int64),ns-1)
    fN=nt; ixN=ns-jm2-1; iyN=ns-jp2-1; fS=nt+8; ixS=jp2; iyS=jm2
    pol=za>2/3.; f=np.where(pol,np.where(z>=0,fN,fS),f); ix=np.where(pol,np.where(z>=0,ixN,ixS),ix); iy=np.where(pol,np.where(z>=0,iyN,iyS),iy)
    return f*(1<<(2*k))+spread(ix)+(spread(iy)<<1)
if __name__=='__main__':
    import csv,glob
    n=b=0
    for f in glob.glob('F:/Clusters/pn/lst_dr3.csv')+glob.glob('F:/Clusters/pn/*.csv')[:60]:
        try: R=[r for r in csv.DictReader(open(f)) if r.get('ra') and r.get('dec') and r.get('source_id')]
        except Exception: continue
        if not R: continue
        p=ang2pix(np.array([float(r['ra']) for r in R]),np.array([float(r['dec']) for r in R])); s=np.array([int(r['source_id'])//34359738368 for r in R]); n+=len(R); b+=(p!=s).sum()
    print('tested',n,'different pixel',b)
