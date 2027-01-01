# Looking for planetary nebulae in Gaia DR4? Do not trust the label

Gaia's fourth release (December 2026) sorts stars with glowing gas into seven kinds: T Tauri, Be, Herbig, two kinds of Wolf-Rayet, active red dwarf, and planetary nebula. The third release had the same seven. For nebulae the new label works much worse than the old one.

**In short:** of 93 catalogued planetary nebulae that carry a label in DR4, 23 are called planetary nebula and 63 are called T Tauri, Be or Herbig stars. DR3 had 68 of 83 right.

![Six catalogued nebulae and their labels](spectra.png)

## The count
Catalogued nebulae: the HASH list (Parker, Bojičić and Frew 2016), 3,869 entries. A nebula counts if a Gaia star with a label lies within 1 arcsecond. DR4 here includes the repair file that ESA published for a [known issue](https://www.cosmos.esa.int/web/gaia/dr4-known-issues) (missing results).

| | DR3 | DR4 |
|---|---|---|
| All catalogued nebulae with a label | 68 of 83 right | 23 of 93 right |
| Only the ones HASH calls "true" | 52 of 59 | 19 of 60 |
| Labelled in both releases (48) | 36 right | 15 right |
| The clean test: the Gaia spectrum itself shows the oxygen and the hydrogen line, and both releases give a label (17) | **17 right** | **2 right** |

- Of the 48 labelled in both, 21 lost the right label and none gained it. Two of the 21 became Wolf-Rayet, which is not really wrong for a nebula with such a star inside.
- Of the 68 that DR3 had right, 32 have no label at all in DR4, 15 are still right and 21 have another label.
- Moving all positions by 20 or 60 arcseconds gave no matches at all, 32 times out of 32. So these are not chance neighbours.

**What the label now picks.** Of the 23 nebulae DR4 does label, 20 have a DR3 spectrum. 15 of those show the broad carbon or helium bump near 465 nm of a Wolf-Rayet-like star in the middle. Nebulae where the gas itself shines, with a strong oxygen line at 500.7 nm, mostly come out as T Tauri or Be stars, or get no label. Clear examples: Hen 2-436, Th 4-9, K 5-28 and PHR J1004-5946.

## What to do instead
1. Look at the DR3 label too (`gaiadr3.astrophysical_parameters.classlabel_espels`).
2. Use DR4's own nebula score, `classprob_espels_pne` in `ap_emission`. A score of 0.2 or more on a T Tauri, Be or Herbig label picks 60 stars, and 13 of them are catalogued nebulae. It is a hint, not a filter: it finds only 13 of the 54 mislabelled ones in the main table.
3. Mind the flag. 42 of the 63 wrong labels carry flag 3 or 4, which means "weak". 21 have a good flag of 0 to 2, so the flag alone does not save you.

[score_020.csv](https://raw.githubusercontent.com/yoitsblang/planet-finds/main/gaia-nebula-labels/score_020.csv) lists all 64 stars with a score of 0.2 or more and some other label. 53 of them are already known as nebulae, symbiotic stars or novae, or are on another published list. 11 are on no list I have, which does not mean that nobody knows them.

[known_nebulae.csv](https://raw.githubusercontent.com/yoitsblang/planet-finds/main/gaia-nebula-labels/known_nebulae.csv) has all 128 nebulae with a label in either release.

## Why? Possible cause, not tested
The computer sorter learns from examples. DR4's learned from 23 nebulae against 2,564 T Tauri stars ([Table 2 of the Gaia team's paper](https://arxiv.org/abs/2612.06096)). DR3's learned from 126 against 161 ([documentation](https://gea.esac.esa.int/archive/documentation/GDR3/Data_analysis/chap_cu8par/sec_cu8par_apsis/ssec_cu8par_apsis_espels.html)). The method changed in other ways too.

## Limits
- **Not every "wrong" label is a mistake.** In many of the 63, Gaia mostly sees the star and not the gas. Only 20 of the 57 with a spectrum to look at show both lines. That is why the clean test above matters more than the big count.
- DR3 may be flattered: it learned from known nebulae, maybe some of the same ones. Neither team publishes its list. Entries that HASH calls only likely or possible show the same drop (16 of 24, then 4 of 33).
- DR3 was not perfect either. It called 273 stars planetary nebulae, and 106 of them are on none of my lists. Dropping some of those was probably right.
- Other kinds changed less. Of the stars that still have a label, 22 percent of the nebulae kept it, 51 percent of the Herbig stars, 86 to 100 percent of the rest.
- It says nothing against the rest of Gaia's data. The spectra are fine. Only the sorting is weak here.

## Who was first
The Gaia team's paper gives the number of nebula labels (45, of which 21 were training examples) and says that at least half of the ones without an entry in SIMBAD look like nebulae with a carbon-rich Wolf-Rayet star. I found no text by the team, in the paper, the documentation or the list of known issues, that says catalogued nebulae mostly end up under other labels. [Mulato and others (2026)](https://arxiv.org/abs/2604.24730) went through DR3's nebula labels star by star.

A second, separate check tried to break this page. It confirmed the counts, added the clean test and threw out a claim of mine that only nebulae were affected.

Programs: `code/label_*.py`. Data: ESA/Gaia/DPAC, HASH.

*Work done by Claude, an AI model made by Anthropic, at the request of Brandon Lang. Not peer reviewed.*
