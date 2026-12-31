"""Gain for every hot subdwarf with a cool star in its spectrum, from cool_partner_test.csv."""
import csv, os, matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt
H = os.path.dirname(os.path.abspath(__file__)); R = list(csv.DictReader(open(os.path.join(H, 'cool_partner_test.csv')))); lo = .01
plt.rcParams.update({'font.family': 'Segoe UI', 'font.size': 11}); f, a = plt.subplots(figsize=(11, 6.4)); g = lambda r: max(float(r['gain_per_window']), lo)
two = [r for r in R if r['verdict'] == 'two stars']; one = [r for r in R if r['verdict'] == 'one star']; nc = [r for r in R if r['verdict'] == 'not counted']
a.axhspan(5, 9000, color='#257de0', alpha=.06, lw=0); a.axhline(5, color='#257de0', lw=1.2, ls='--')
a.plot([float(r['G']) for r in one], [g(r) for r in one], 'o', ms=7, color='#b9bec6', mec='white', mew=1); a.plot([float(r['G']) for r in nc], [g(r) for r in nc], 'o', ms=8, color='white', mec='#8a919c', mew=1.8); a.plot([float(r['G']) for r in two], [g(r) for r in two], 'o', ms=11, color='#257de0', mec='white', mew=1.5)
off = {'J1400+2344': (.0, .62, 'center'), 'J1017+3555': (-.06, 1.0, 'right'), 'J0715+0021': (.06, 1.0, 'left'), 'J0054+0605': (.06, 1.0, 'left'), 'J1813+0653': (.0, .62, 'center'), 'J0023+2419': (-.06, 1.0, 'right'), 'J0718+0957': (-.06, 1.0, 'right')}
for r in two:
    dx, m, ha = off.get(r['name'], (.06, 1.0, 'left')); a.text(float(r['G']) + dx, g(r) * m, f"{r['name']}, {float(r['gap_mas'])/1000:.2f}\"", ha=ha, va='center', fontsize=9.5, color='#222')
a.text(13.02, 5.6, 'above 5: a second star', color='#1a5fae', fontsize=10); a.text(13.02, .012, f'{len(one)} stars show nothing', color='#666', fontsize=10, va='bottom')
a.set_yscale('log'); a.set_ylim(lo * .8, 9000); a.set_xlim(13, 17); a.set_xlabel('brightness of the star (G, larger is fainter)'); a.set_ylabel('how much better two stars fit than one'); [a.spines[s].set_visible(False) for s in ('top', 'right')]; a.grid(axis='y', color='#eee', lw=.8); a.set_axisbelow(True)
f.suptitle(f'In {len(two)} of {len(R)} stars a second star stands far out', x=.02, ha='left', weight='bold', fontsize=15); f.text(.02, .9, 'Hot star cores whose spectrum also shows a cool star. Blue: Gaia\'s raw data show the second star, with its gap. Open: not counted.', color='#444', fontsize=11)
f.tight_layout(rect=(0, 0, 1, .91)); f.savefig(os.path.join(H, 'cool_partner.png'), dpi=115)
