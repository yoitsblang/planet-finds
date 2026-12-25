import json,os,numpy as np; src=open('y10.py').read(); src=src[:src.index('def pec(')].replace("with TP(2) as p: list(p.map(g,S.values()))",""); assert 'j=.5\n' in src; exec(src.replace("j=.5\n","j=max(.5,1.5*np.std(y))\n").replace("range(30)","range(60)").replace("A=np.array(R); A=A[np.isfinite(A).all(1)];","A=np.array(R); A=A[np.isfinite(A).all(1)]; md=np.median(A[:,2]); A=A[np.abs(A[:,2]-md)<8*1.4826*np.median(np.abs(A[:,2]-md))];"))
C=json.load(open('pn/ctl24.json')); n0=hit=0
for k,s in list(S.items())+[('ctl',c) for c in C]:
    if not(os.path.exists(f'pn/ast/{s}.csv') and os.path.exists(f'pn/ep/{s}.csv')): continue
    try: (p,c,j),(P,Cc,J),n,mF,mn=solve(s)
    except Exception as e: print(k,s,repr(e)[:60]); continue
    chi=(P[5]/Cc[5])**2+(P[6]/Cc[6])**2; q=np.hypot(P[5],P[6]); ok=chi>25 and J<.6*j
    if k=='ctl': n0+=1; hit+=ok
    print(k,s,n,'x%.1f'%(mF/mn),'%.2f -> %.2f mas'%(j,J),'term %.2f chi2 %.0f'%(q,chi),'>= %.1f mas'%(q*mF/mn) if ok else '')
print('controls with a steady second light:',hit,'of',n0)
