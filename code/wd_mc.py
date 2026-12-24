"""companion mass, orbit size and white dwarf radius from everything, with errors by drawing. TIC 290048573 and 423568264"""
import numpy as np, math; r=np.random.default_rng(3); N=200000; G=1.32712e11
for t,P,K,eK,e,plx,mK,D,eD,d1,ed1,i in(('290048573',1.4833885,115.0,2.2,.035,18.005,10.514,.550,.020,1.23,.27,97.6),('423568264',2.9136555,79.6,1.3,.027,8.595,10.175,1.330,.028,0.0,.14,83.5)):
    MK=mK+5*math.log10(plx/100)+r.normal(0,.02,N); a=(-.642,-.208,-8.43e-4,7.87e-3,1.42e-4,-2.13e-4); z=MK-7.5; M1=10**sum(a[k]*z**k for k in range(6))*r.normal(1,.025,N); R1=(1.9515-.3520*MK+.01680*MK**2)*r.normal(1,.03,N)
    KK=r.normal(K,eK,N); f=P*86400*KK**3*(1-e*e)**1.5/2/math.pi/G; M2=np.full(N,.6)
    for _ in range(60): M2=(f*(M1+M2)**2)**(1/3)
    aa=((M1+M2)*(P/365.25)**2)**(1/3)*215.03; RE2=4*1.47663*M2*aa/6.957e5; b2=(1.08*R1)**2-(np.pi*aa*r.normal(D,eD,N)/24/P)**2; q=lambda x:'%.3f (%.3f to %.3f)'%tuple(np.percentile(x,[50,16,84]))
    print(t,'M_K %.2f'%np.median(MK),'M1',q(M1),'R1',q(R1),'M2 min',q(M2),'distance a',q(aa)); full=P*24/np.pi*R1/aa; print('   full central crossing h',q(full),'-> impact',q(np.sqrt(np.clip(1-(r.normal(D,eD,N)/full)**2,0,1))),'inclination',q(90-np.degrees(np.sqrt(np.clip(1-(r.normal(D,eD,N)/full)**2,0,1))*R1/aa)))
    lens=2*RE2/R1**2*1e3; sh=(r.normal(d1,ed1,N)+lens); print('   lens gain ppt',q(lens),'shade ppt',q(sh),'white dwarf radius (Suns)',q(np.sqrt(np.clip(sh,0,None)/1e3)*R1),'Earths',q(np.sqrt(np.clip(sh,0,None)/1e3)*R1*109.1),'(no limb darkening)')
