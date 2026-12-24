"""judge: back-only dips. python wd/eval.py [ctl]"""
import json,glob,sys
c=sys.argv[1] if len(sys.argv)>1 else ''; O=[]
for f in glob.glob(f'wd/res{c}_[0-9].json'): O+=json.load(open(f))
def judge(o):
    s=o['dep']/max(o['sd'],1e-9); z=(o['sn'])/max(o['mad'],1)   # strength against the star's own noise
    if z<6 or s<6 or o['ne']<2: return 'nothing'
    if o['dep']>.08 or o['depF']>.08: return 'big eclipse'
    b=abs(o['offB'])<3*o['err']+.02; f=abs(o['offF'])<3*o['err']+.02
    if b and f: return 'cannot tell'
    if b: return 'BACK only' if o['depF']<max(4*o['sF'],.25*o['dep']) else 'both, back deeper'
    if f: return 'FRONT'
    return 'elsewhere'
import collections
for o in O: o['v']=judge(o)
print(len(O),collections.Counter(o['v'] for o in O))
for o in sorted([o for o in O if o['v']=='BACK only'],key=lambda o:-o['sn']/max(o['mad'],1))[:60]: print(o['tic'],'P %.4f G %.1f M1 %.2f m2 %.2f e %.2f | dip %.2f+-%.2f ppt n %d z %.0f | offB %.2f offF %.2f err %.2f | front %.2f+-%.2f | dur %.1f K %.0f gof %.1f'%(o['P'],o['G'],o['m1'],o['m2'],o['e'],1e3*o['dep'],1e3*o['sd'],o['ne'],o['sn']/max(o['mad'],1),o['offB'],o['offF'],o['err'],1e3*o['depF'],1e3*o['sF'],o['dur'],o['K'],o['gof']))
json.dump(O,open(f'wd/eval{c}.json','w'))
