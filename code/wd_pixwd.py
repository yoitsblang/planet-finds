"""where on the sky does the dip happen, for the two new white dwarfs: pix2.py with the hunt's own light and clocks"""
import sys,json,io; import numpy as np; sys.path.insert(0,'.'); sys.path.insert(0,'wd'); A=sys.argv[1:]; sys.argv=['x']; import final2 as F, pix2, builtins
C={'290048573':dict(tic='290048573',P=1.4833885,T0=2460173.47888,T14=.62,d=.54,ra=319.18906,dec=-25.78723,Tmag=12.68),'423568264':dict(tic='423568264',P=2.9136555,T0=2460038.94927,T14=1.45,d=.13,ra=185.74335,dec=-19.40153,Tmag=12.156)}
class J:
    dumps=staticmethod(json.dumps); loads=staticmethod(json.loads); dump=staticmethod(json.dump)
    @staticmethod
    def load(f): n=getattr(f,'name',''); return list(C.values()) if 'vet' in n else (C if 'tic.json' in n else json.load(f))
pix2.json=J; pix2.load=lambda t:[dict(sec=k[1:].split('_')[0],T=T,F=y) for k,T,y in F.light(t)]
# short dips: the rule asks for points at 10 minute spacing; count by the real spacing instead
for t in A:
    o=pix2.one(t,5); json.dump(o,open(f'wd/pix_{t}.json','w'))
