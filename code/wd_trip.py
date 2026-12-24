import sys; sys.path.insert(0,'.'); import gaia1 as g,csv,math
ids=['3516562820731778816','3516562820731779072','6803255276634099456']
g.ask("select source_id,ra,dec,parallax,parallax_error,pmra,pmra_error,pmdec,pmdec_error,phot_g_mean_mag,phot_bp_mean_mag,phot_rp_mean_mag,ruwe,radial_velocity,radial_velocity_error from gaiadr3.gaia_source where source_id in (%s)"%','.join(ids),'wd/trip.csv')
R={r['source_id']:r for r in csv.DictReader(open('wd/trip.csv'))}
for r in R.values(): print({k:v[:9] for k,v in r.items() if k!='source_id'})
a,b=R[ids[0]],R[ids[1]]; f=lambda r,k:float(r[k]); dx=(f(b,'ra')-f(a,'ra'))*math.cos(math.radians(f(a,'dec')))*3600; dy=(f(b,'dec')-f(a,'dec'))*3600; sep=math.hypot(dx,dy); d=1000/f(b,'parallax'); dv=4.74*d/1000*math.hypot(f(a,'pmra')-f(b,'pmra'),f(a,'pmdec')-f(b,'pmdec')); G=f(b,'phot_g_mean_mag')-5*math.log10(d/10)
print('sep %.2f arcsec, %.0f AU at %.1f pc, sideways speed difference %.2f km/s, third star abs G %.2f BP-RP %.2f, escape speed for 1.6 Suns %.2f km/s'%(sep,sep*d,d,dv,G,f(b,'phot_bp_mean_mag')-f(b,'phot_rp_mean_mag'),42.1*(1.6/(sep*d))**.5))
print('total sideways speed km/s', [round(4.74/f(r,'parallax')*math.hypot(f(r,'pmra'),f(r,'pmdec')),1) for r in R.values()])
