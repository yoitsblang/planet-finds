import csv,glob,json,math; import numpy as np
# mass from absolute G (Pecaut & Mamajek dwarf sequence, rounded)
MG=[3.5,4.0,4.5,5.0,5.5,6.0,6.5,7.0,7.5,8.0,8.5,9.0,9.5,10,11,12,13]; MM=[1.25,1.13,1.03,.95,.88,.82,.77,.72,.68,.64,.60,.55,.48,.41,.27,.18,.13]; RR=[1.5,1.25,1.08,.95,.86,.79,.74,.70,.66,.62,.58,.54,.47,.41,.28,.21,.16]
S={}
for f in glob.glob('wd/g*.csv'):
    for r in csv.DictReader(open(f)): S[r['source_id']]=r
O=[]; n=0; fl=lambda x:float(x) if x not in('',None) else float('nan')
for f in glob.glob('wd/n*.csv'):
    for r in csv.DictReader(open(f)):
        g=S.get(r['source_id']); n+=1
        if not g or not g['parallax'] or fl(g['parallax'])<1: continue
        G=fl(g['phot_g_mean_mag']); M=G+5*math.log10(fl(g['parallax']))-10; bp=fl(g['bp_rp'])
        if not M>4.6: continue
        P,K,e=fl(r['period']),fl(r['semi_amplitude_primary']),fl(r['eccentricity']); M1=float(np.interp(M,MG,MM)); R1=float(np.interp(M,MG,RR)); m=0.
        for _ in range(40): m=K*1000*math.sqrt(1-e*e)/28.4329*(P/365.25)**(1/3)*(M1+m/1047.6)**(2/3)
        m2=m/1047.6
        if not .35<m2<1.5: continue
        a=((M1+m2)*(P/365.25)**2)**(1/3)*215.03; O.append(dict(sid=r['source_id'],type=r['solution_type'],P=P,eP=fl(r['period_error']),tp=fl(r['t_periastron']),etp=fl(r['t_periastron_error']),e=e,ee=fl(r['eccentricity_error']),om=fl(r['arg_periastron']),K=K,eK=fl(r['semi_amplitude_primary_error']),gof=fl(r['gof']),n=fl(r['rv_n_good_obs_primary']),ra=fl(g['ra']),dec=fl(g['dec']),G=G,bp=bp,plx=fl(g['parallax']),ruwe=fl(g['ruwe']),MG=M,M1=M1,R1=R1,m2=m2,aR=a/R1,dur=P*24/math.pi/(a/R1)))
json.dump(O,open('wd/sel.json','w')); print(n,'orbits',len(S),'stars ->',len(O),'round, red, companion .35-1.5'); print('expected eclipsing if all edge random: %.0f'%sum(1/o['aR'] for o in O)); 
for a,b in((1,2),(2,3),(3,5),(5,8),(8,13),(13,20),(20,60),(60,120)): z=[o for o in O if a<=o['P']<b]; print(a,b,len(z),'dark-looking (m2>0.8 M1)',sum(o['m2']>.8*o['M1'] for o in z),'G<12.5',sum(o['G']<12.5 for o in z))
