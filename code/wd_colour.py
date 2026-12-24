"""forecast: how deep the dip should be in blue, green and red if the hidden star is a white dwarf of the TESS temperature"""
import numpy as np,json
def tab(m): l=[x.split() for x in open('front/da/T_'+m)]; H=[i for i,x in enumerate(l) if x and x[0]=='Teff']; return np.array([[float(z) for z in x] for x in l[H[0]+1:H[1]-1] if len(x)>40])
out={}
for t,G,x,plx,ms,TT in(('290048573',13.84,15.061504-12.707707,18.005,('0.55','0.60'),((3950,4300),)),('423568264',12.99,13.774706-12.079335,8.595,('0.60','0.65'),((4600,5200),))):
    dm=5*np.log10(100/plx); V=G-(-.02704+.01424*x-.2156*x*x+.01426*x**3); g=G-(.2199-.6365*x-.1548*x*x+.0064*x**3); r=G-(-.09837+.08592*x+.1907*x*x-.1701*x**3+.02263*x**4); I=G-(.01753+.76*x-.0991*x*x); r_={}
    for m in ms:
        a=tab(m)
        for T in(TT[0][0],np.mean(TT[0]),TT[0][1]):
            q=lambda c:float(np.interp(T,a[:,0],a[:,c])); f=[10**(-.4*(q(c)+dm-s)) for c,s in((25,g),(6,V),(26,r),(8,I))]; r_[(m,int(T))]=[round(1e3*z/(1+z),1) for z in f]
    print(t,'star g %.2f V %.2f r %.2f I %.2f'%(g,V,r,I)); [print('  ',k,'dip ppt g, V, r, I:',v) for k,v in r_.items()]
if __name__=='__main__':
    print('Gaia bands')
    for t,G,BP,RP,plx,ms,Ts in(('290048573',13.84,15.061504,12.707707,18.005,('0.55','0.60'),(3950,4125,4300)),('423568264',12.99,13.774706,12.079335,8.595,('0.60','0.65'),(4600,4900,5200))):
        dm=5*np.log10(100/plx)
        for m in ms:
            a=tab(m)
            for T in Ts: print(t,m,T,'dip in G, BP, RP (ppt):',[round(float(1e3/(1+10**(.4*(np.interp(T,a[:,0],a[:,c])+dm-s)))),1) for c,s in((37,G),(38,BP),(39,RP))])
