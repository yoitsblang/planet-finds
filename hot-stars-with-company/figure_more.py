# Draws more_pairs.png from more_pairs.csv: gap and brightness of every second star.
import csv, os, matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt
H = os.path.dirname(os.path.abspath(__file__)); R = list(csv.DictReader(open(os.path.join(H, 'more_pairs.csv'))))
new = [r for r in R if r['already_split_in_gaia'] == 'no']; old = [r for r in R if r['already_split_in_gaia'] == 'yes']; tog = [r for r in new if r['second_star'] == 'travels along']; lik = [r for r in new if r['second_star'] == 'likely travels along']; rest = [r for r in new if r not in tog and r not in lik]
xy = lambda L: ([float(r['gap_mas']) for r in L], [100 * float(r['light_ratio']) for r in L])
plt.rcParams.update({'font.family': ['Segoe UI', 'DejaVu Sans'], 'font.size': 11}); f, a = plt.subplots(figsize=(11, 6.8))
a.scatter(*xy(old), s=70, color='#b5b5b5', label=f'Gaia lists or flags two ({len(old)})', zorder=2)
a.scatter(*xy(rest), s=62, facecolor='white', edgecolor='#257de0', lw=2, label=f'new: open ({len(rest)})', zorder=3)
a.scatter(*xy(lik), s=62, facecolor='#a9cdf5', edgecolor='#257de0', lw=2, label=f'new: likely ({len(lik)})', zorder=3)
a.scatter(*xy(tog), s=78, color='#257de0', edgecolor='white', lw=1, label=f'new: they travel together ({len(tog)})', zorder=4)
a.set_yscale('log'); a.set_yticks([2, 5, 10, 20, 50, 100]); a.set_yticklabels(['2 %', '5 %', '10 %', '20 %', '50 %', '100 %']); a.minorticks_off(); a.set_ylim(1.8, 110); a.set_xlim(35, 260)
a.set_xlabel('gap between the two stars (thousandths of an arcsecond)'); a.set_ylabel('light of the second star, compared with the first'); a.grid(alpha=.18); [a.spines[s].set_visible(False) for s in ('top', 'right')]
f.suptitle(f'{len(new)} hot stars with a second star that Gaia does not list', x=.02, ha='left', weight='bold', fontsize=15); f.legend(loc='upper left', bbox_to_anchor=(.015, .935), ncol=4, frameon=False, fontsize=10.5)
f.tight_layout(rect=(0, 0, 1, .89)); f.savefig(os.path.join(H, 'more_pairs.png'), dpi=110)
