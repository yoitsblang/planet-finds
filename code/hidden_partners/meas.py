# measure separation and angle of the two stars in the public pictures, blind to Gaia's values except for the printout
from PIL import Image,ImageDraw; import json,math,numpy as np; from scipy import ndimage as nd
R={r['toi'][0].replace(' ',''):r for r in json.load(open('partner/p6.json'))}
F=[('TOI3521.01','TOI3521I-dc20210828-K.fits.jpg',7.69),('TOI3583.01','TOI3583I-dc20210828-K.fits.jpg',7.53),('TOI3532.01','TOI3532I-dc20210828-K.fits.jpg',7.55),('TOI5171.01','228720681I-dc20170128K.fits.jpg',8.69),('TOI7368.01','TOI7368I-dc20250807-Kcont.fits.jpg',12.1),('TOI6240.01','TOI6240I-dc20240820-Kcont.fits.jpg',11.8),('TOI4520.01','246067459I-dc20170910K.fits.jpg',7.51),('TOI6476.01','TOI6476I-dc20260407-Kcont.fits.jpg',12.1),('TOI2147.01','TOI2147I-dc20260407-Kcont.fits.jpg',11.2),('TOI5171.01','TOI5171I-dc20260202-Kcont.fits.jpg',12.4)]
W=Image.new('RGB',(5*380,2*410),'white'); d=ImageDraw.Draw(W)
for k,(t,f,hf) in enumerate(F):
    im=Image.open(f'partner/img/{t}__{f}').convert('RGB'); a=np.asarray(im).astype(float); w,h=im.size; r=R[t]
    red=(a[...,0]>90)&(a[...,1]<a[...,0]*.75)&(a[...,2]<a[...,0]*.6); c=np.where(red.mean(0)>.25)[0]; y=np.where(red.mean(1)>.25)[0]; x0,x1,y0,y1=c[0],c[-1],y[0],y[-1]; s=(x1-x0)/(2*hf)
    g=nd.gaussian_filter(a.sum(2)*red.max()*1.,1.5); m=np.zeros_like(g); cx,cy=(x0+x1)/2,(y0+y1)/2; q=int(2.6*s); m[int(cy-q):int(cy+q),int(cx-q):int(cx+q)]=1; g=g*m
    pk=(g==nd.maximum_filter(g,int(max(3,.08*s))))&(g>np.percentile(g[m>0],97)); Y,X=np.where(pk); o=np.argsort(-g[Y,X])[:6]; b=o[0]; L=[]
    for i in o[1:]:
        dx,dy=-(X[i]-X[b])/s,-(Y[i]-Y[b])/s; L.append('%.2f" pa %.0f (%.0f)'%(math.hypot(dx,dy),math.degrees(math.atan2(dx,dy))%360,g[Y[i],X[i]]))
    print(t,f[:26],'scale %.1f px/", frame %d-%d %d-%d'%(s,x0,x1,y0,y1),'GAIA %.2f" pa %.0f dG %.1f'%(r['sep'],r['pa'],r['dG']),'| PICTURE bright peak then:',L[:3])
    q=max(1.0,1.6*r['sep']); C=im.crop((int(X[b]-q*s),int(Y[b]-q*s),int(X[b]+q*s),int(Y[b]+q*s))).resize((380,380),Image.LANCZOS); e=ImageDraw.Draw(C); p=math.radians(r['pa']); z=380/(2*q); u,v=190-r['sep']*math.sin(p)*z,190-r['sep']*math.cos(p)*z; e.ellipse((u-24,v-24,u+24,v+24),outline='cyan'); W.paste(C,((k%5)*380,(k//5)*410+28)); d.text(((k%5)*380+4,(k//5)*410+8),f"{t} {r['sep']:.2f}\" pa {r['pa']:.0f} dG {r['dG']:.1f}",fill='black')
W.save('partner/img_b.png')
