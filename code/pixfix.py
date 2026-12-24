"""offsets turned from camera to sky directions (the camera is rotated differently each sector), then final verdict"""
import json,math,numpy as np
R=json.load(open('duo/pix2.json')); OUT={}
for t,r in R.items():
    S=[]
    for z in r['sectors']:
        w=json.loads(str(np.load(f"duo/pix/{t}_{z['s']}.npz")['w'])); M=np.array([[w['11PC5']*w['1CDLT5'],w['12PC5']*w['1CDLT5']],[w['21PC5']*w['2CDLT5'],w['22PC5']*w['2CDLT5']]])*3600; e,n=M@[z['dx']/21,z['dy']/21]; z['E'],z['N']=float(e),float(n); z['err']=math.hypot(max(z['ex'],z['ey']),2.5); S.append(z)
    G=[z for z in S if z['snr']>4]; o=dict(tic=t,npic=len(G),v='no usable picture')
    if G:
        W=np.array([1/z['err']**2 for z in G]); E=(W*[z['E'] for z in G]).sum()/W.sum(); N=(W*[z['N'] for z in G]).sum()/W.sum(); s=W.sum()**-.5; off=math.hypot(E,N); nb=[n for n in r['nb'] if n['need']<1.1]; b=nb[0] if nb else None; m=max(z['snr'] for z in G)
        o.update(E=float(E),N=float(N),err=float(s),off=off,noff=off/s,snr=m)
        if b and b['dchi']<-25 and off/s>3 and (len(G)>1 or m>=10): o.update(v='neighbour',nb=b['id'],nbsep=b['sep'],nbT=b['T'],dchi=b['dchi'])
        elif (off<6 or off/s<3) and all(n['dchi']>9 for n in nb): o['v']='on the star'
        else: o['v']='not settled'; o.update(nb=b and b['id'],nbsep=b and b['sep'],dchi=b and b['dchi'])
    OUT[t]=o
json.dump(OUT,open('duo/pixv.json','w'))
if __name__=='__main__':
    import collections; print(len(OUT),collections.Counter(o['v'] for o in OUT.values()))
    for t,o in sorted(OUT.items(),key=lambda z:z[1]['v']):
        if o['v']!='on the star': print(t,o['v'],o['npic'],'offset %.1f +- %.1f'%(o.get('off',-1),o.get('err',-1)),o.get('nb'),o.get('nbsep') and round(o['nbsep'],1),o.get('dchi') and round(o['dchi']))
