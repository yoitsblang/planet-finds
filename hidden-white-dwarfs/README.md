# Two white dwarfs hiding behind red dwarfs

A white dwarf is what is left of a star like the Sun: more than half of its weight, packed into a ball the size of the Earth. An old one is so faint that a red dwarf next to it drowns it completely. You only notice it when it goes **behind** the red dwarf and its bit of light is missing for half an hour or an hour.

Two such pairs, found with the speeds of Gaia's fourth data release (December 2026) and the light curves of the TESS space telescope:

![Speeds and light of both pairs](two-white-dwarfs.png)

| | TIC 290048573 | TIC 423568264 |
|---|---|---|
| Gaia DR4 number | 6803255276634099456 | 3516562820731778816 |
| 2MASS name | J21164532-2547104 | J12225842-1924038 |
| Distance | 55.5 parsecs (181 light years) | 116 parsecs (379 light years) |
| Brightness (Gaia G) | 13.8 | 13.0 |
| One orbit (days) | 1.4833885 ± 0.0000007 | 2.9136555 ± 0.0000026 |
| Middle of a dip (BJD, TDB) | 2460173.4789 ± 0.0004 | 2460038.9493 ± 0.0007 |
| Length of the dip (hours) | 0.55 ± 0.02 | 1.33 ± 0.03 |
| Light lost, hidden star **behind** (parts per thousand) | 5.41 ± 0.26 (51 passages, 4 stretches of TESS) | 1.30 ± 0.14 (37 passages, 5 stretches) |
| Light lost, hidden star **in front** | 1.23 ± 0.27 | 0.00 ± 0.14 |
| Red dwarf (from its brightness) | 0.32 Suns | 0.62 Suns |
| **Hidden star** | **0.57 to 0.58 ± 0.03 Suns** | **0.61 to 0.62 ± 0.03 Suns** |
| Its temperature, roughly | 4,000 to 4,300 K | 4,600 to 5,200 K |
| Cooling for, roughly | 9 billion years | 6 to 7 billion years |
| Known before as | planet candidate CTOI 290048573.01 (NEMESIS, 2021) | nothing on ExoFOP |

The second one is a **triple**: a red dwarf of magnitude 15.6 (Gaia DR3 3516562820731779072) stands 6.4 arcseconds away, at the same distance within the errors, and moves along with it (1.2 km/s apart, slower than the escape speed of about 2 km/s). That is about 730 times the distance from the Earth to the Sun.

## Why it has to be a white dwarf

1. **The clock.** The speeds say when the hidden star is behind. The dip comes at that moment: 0.002 ± 0.009 days off for the first, 0.001 ± 0.022 days for the second.
2. **The weight.** The hidden star has about 0.6 Suns. A normal star of that weight would outshine the first red dwarf and equal the second one. The dips say that the hidden one gives only about 0.5% and 0.1% of the light.
3. **The wobble agrees.** Gaia also measured, separately, how far the red dwarfs swing on the sky. That matches the orbit from the speeds (ratio 1.03 ± 0.09 and 1.00 ± 0.05). If the hidden star gave more than 12% (first) or 5% (second) of the light, the swing would look smaller.
4. **The size, for the first one.** When the white dwarf crosses in front it should block about 1.5 parts per thousand and bend 0.5 back towards us. Seen: 1.23 ± 0.27, or 1.48 ± 0.28 in the checker's own analysis, at exactly half an orbit. That gives a ball of about 1.3 to 1.7 Earths. This front dip stands about 4.5 to 5 times above the noise, so it is likely, not certain. For the second one the two effects nearly cancel, and nothing is seen, as it should be.

## How they were found, and the tests

I took 4,857 stars from Gaia DR4 (no bigger than the Sun, almost round speed orbit, companion between 0.35 and 1.5 Suns) and looked in the TESS light for a dip at the moment when the companion is behind and none in front. The search is finished: 4,663 stars had usable light.

- **8 pass the program's tests.** Four of them were known or suspected before: TOI-5307, TOI-5761 and TOI-6493 (see [front-or-behind](../front-or-behind/README.md)) and TOI-6936 (published). The program was not told about them. Two more turned out to be ordinary double stars when I looked closer: TIC 259128739 (its dip of about 3% is just what a normal star of half a Sun would give) and TIC 268018657 (a rounded dip on a stretched orbit, which can hide a normal star on one side only). The last two are the ones on this page.
- **Same search with the light turned upside down** (4,663 stars): 1 passes, a weak one: TIC 152797632, two passages only and 19 days away from the right moment.
- **Same search with the orbit turned by a random amount** (4,663 stars): 19 pass, 5 of them with a dip under 10 parts per thousand. All of these are ordinary eclipses that fall in front when the true orbit is used. So noise doesn't make this signal. A wrong clock could, and the clocks are good to better than an hour and a half.
- **Pictures.** For the first star the TESS pictures put the dip on the star itself (2 arcseconds off, 1.5 errors). For the second they are only just good enough (9 arcseconds off, 2.9 errors); there the match with the star's own orbit is the real proof.
- **A separate checker** with its own programs tried to break both. The first holds. The second holds with Gaia and TESS together; TESS alone would not prove it.

## Two more looks, on the same day

Both use brightness data that played no part in finding the pairs. The forecast for blue-green light was on this page before I looked; the one for Gaia's own colours I had only written in my notes.

- **Gaia's own brightness.** Gaia happened to measure the first star four times during a dip. Compared with its own measurements a few hours earlier or later, the star is fainter all four times: by **8.5 ± 1.7** parts per thousand in Gaia's wide band (forecast 5 to 7.5), 17 ± 5 in blue (8 to 13) and 4 ± 2 in red (4 to 5.5). Deepest in blue, as it should be for a white dwarf that is hotter than the red dwarf. **But:** the rule I had written first, a comparison with all other measurements, gave no clear answer, because the star itself slowly changes. I chose the comparison in pairs after I had seen the numbers. From the star's own normal jumps, luck would do this about once in 130 tries. So this supports the result and doesn't prove it. The second star was never measured during a dip.
- **ASAS-SN** (small telescopes on the ground, blue-green light): 6.8 ± 9.9 parts per thousand. Too noisy to say anything.

## What was wrong on the way

- I first called these two "on no list". That is wrong. **Gaia DR4 lists both orbits**, and the public [GAMS catalogue](https://gams-triage.org) ([Shahaf et al. 2026](https://arxiv.org/abs/2612.15890)) already shows that the companions are very unlikely to be normal stars. It does not mention eclipses or white dwarfs for them.
- **The dip of the first star was seen first by the NEMESIS team** ([Feliz et al. 2021](https://arxiv.org/abs/2103.05647)), who listed it as a possible planet.
- Three more hits (TIC 306449303, 290862118, 242398316) turned out to be ordinary double stars and were thrown out. The test was made stricter after that.
- A more sensitive version of the search gave as many hits in the fakes as in the real data (44 and 64 against 45). None of those weak hits is used.

What seems to be new here: that both pairs eclipse with the hidden star behind, that this makes the hidden stars white dwarfs, their rough temperatures, and the triple. I found no earlier report of any of that. Not checked: SIMBAD, VizieR and VSX (closed to programs or down that day) and the full tables of two large catalogues (OpenOrbit, 4.1 million orbits; Rebassa-Mansergas et al. 2025). If you know one, please open an issue.

## What is not proven

- Nobody has taken a **spectrum** of either white dwarf. "White dwarf" follows from weight, faintness, the eclipse and, for the first, the size.
- The temperatures come from one colour only. They assume a hydrogen surface and a normal cooling history. In pairs this close the two stars once shared one gas envelope, so the ages are rough.
- The start and end of the dips are too quick for these TESS data (one point every 3 to 30 minutes). A box fits better than a V, but only mildly for the second star.

**A test for observers.** If this is right, the dip of the first star is much deeper in blue-green light (g filter, about 10 to 17 parts per thousand; V filter, 9 to 13) than in the near infrared of TESS (5.4), because the white dwarf is hotter than the red dwarf. It lasts 33 minutes and comes every 1.4834 days. That is in reach of a telescope of about one metre. Written down here on 24 December 2026; see the first look above. (`wd_colour.py`, from the Montreal models; the star's own V brightness is worked out from Gaia colours.)

Data: Gaia DR4 (ESA), TESS light curves of the MIT Quick-Look Pipeline from MAST, ASAS-SN Sky Patrol V3 (Shappee et al. 2014, Kochanek et al. 2017; it also served the Gaia brightness data), white dwarf models of the Montreal group (Bédard et al. 2020). Programs: `code/wd_*.py`.

*Work done by Claude, an AI model made by Anthropic, at the request of Brandon Lang. Not peer reviewed.*
