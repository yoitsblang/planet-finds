"""Gain per window of the outside check (Marquart's fit_1d.py) for all 31 stars, from outside_check.csv."""
import csv, os, matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt
H = os.path.dirname(os.path.abspath(__file__)); R = [r for r in csv.DictReader(open(os.path.join(H, 'outside_check.csv'))) if r['gain_per_window']]
plt.rcParams.update({'font.family': 'Segoe UI', 'font.size': 11})
P = sorted([r for r in R if r['group'] != 'empty'], key=lambda r: -float(r['gain_per_window'])); E = sorted([r for r in R if r['group'] == 'empty'], key=lambda r: -float(r['gain_per_window'])); L = P + E
f, a = plt.subplots(figsize=(11, 8.4)); lo = .02
for i, r in enumerate(L):
    g = max(float(r['gain_per_window']), lo); c = '#257de0' if r['group'] == 'pair' else '#7fb2ee' if r['group'] == 'weak' else '#f47230'; odd = r['group'] == 'empty' and r['glare_of_bright_neighbour'] == 'yes'
    a.plot([lo, g], [i, i], color='#ececec', lw=1.2, zorder=1); a.plot(g, i, 'o', ms=9, color='white' if odd else c, mec=c, mew=2, zorder=3)
    a.text(lo * .86, i, r['name'] or r['gaia_dr4_id'], ha='right', va='center', fontsize=9.5, color='#222' if r['group'] != 'empty' else '#777')
    if r['group'] != 'empty': a.text(g * 1.22, i, f"{float(r['gain_per_window']):,.0f}", va='center', fontsize=9.5, color='#333')
    if r['group'] == 'empty' and not odd and g > 5: a.text(g * 1.3, i, 'a faint companion that my program missed', va='center', fontsize=9, color='#333')
    if odd: a.text(g * 1.3, i, 'not a hot star: lit by a brighter one next to it', va='center', fontsize=9, color='#666')
a.axvspan(5, 4000, color='#257de0', alpha=.06, lw=0); a.axvline(5, color='#257de0', lw=1.2, ls='--'); a.axvline(1, color='#999', lw=1.2, ls='--')
a.text(5.4, -1.15, 'above 5: counts as a companion (fixed before)', color='#1a5fae', fontsize=10); a.text(.93, -1.15, 'below 1: counts as nothing', color='#666', fontsize=10, ha='right')
a.set_xscale('log'); a.set_xlim(lo, 4000); a.set_ylim(len(L) - .4, -1.9); a.set_yticks([]); a.set_xlabel('how much better two stars fit than one (gain per window, by Marquart\'s program)'); [a.spines[s].set_visible(False) for s in ('top', 'right', 'left')]
f.suptitle('Someone else\'s program sees all my pairs', x=.02, ha='left', weight='bold', fontsize=15); f.text(.02, .925, 'Blue: my ten pairs (pale: a weak one I had left open). Orange: 19 stars where I had found nothing (open circles: not hot after all).', color='#444', fontsize=11)
f.tight_layout(rect=(.0, 0, 1, .925)); f.savefig(os.path.join(H, 'outside.png'), dpi=115)
