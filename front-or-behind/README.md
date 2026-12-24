# In front or behind? 43 "planet candidates" that are stars passing behind

When a small dip repeats in a star's light, the usual idea is a planet crossing **in front**. There is a second way to get a small dip: a faint companion star goes **behind** the bright one, and its own bit of light goes missing. The dip looks the same, and the "planet size" worked out from it means nothing.

Gaia's fourth data release (December 2026) has speeds of millions of stars, taken again and again. Speeds tell on which side the companion is at any moment. So for every TESS planet candidate with a Gaia speed orbit of the same period I asked one question: at the moment of the dip, is the companion in front or behind?

![All 43 sit at the moment the companion is behind](front-or-behind.png)

**In short**

- 564 of about 11,100 TESS candidates (TOIs and community ones) have a Gaia speed orbit at the period of the dip. In front: 367. Behind: 83. Neither: 45. Not clear: 69.
- I fitted the 83 "behind" ones again from Gaia's single speeds, with honest errors. 58 hold. **43 of those were still listed as open planet candidates on ExoFOP on 24 December 2026** (23 "PC", 20 "APC"): 35 solid, 8 weaker.
- None of the 43 is a planet passing in front. For 40 of them the dip is best explained by a small normal star going dark behind the bright one. For three it is a white dwarf.
- For 19 of the 43 I found no earlier warning by anyone. The others were already marked by somebody: 22 have speeds in anti-phase in the munimtechnologies table of 16 December 2026, two are in papers (TOI-4168, TOI-5906), and observers had noted odd speeds for five.
- **The three white dwarfs (TOI-5307, TOI-5761, TOI-6493) are weighed and their temperature is measured** from the light that goes missing in each colour. See below.

## Why I believe it

1. **Timing.** The dip falls on the "behind" moment, typically 1.5 hours off and at worst 0.9 days (TOI-7118), while the "in front" moment is 1.2 to 32 days away. With the dip times shuffled, about 1 star in 8 would land there by luck in the first rough search; after the refit all 43 prefer "behind" strongly.
2. **The sign is right.** The separate checker (see 5) put five known companions, WASP-18 b, KELT-1 b, TOI-569 b, TOI-2119 b and HIP 65 A b, in front at the dip, off by 0.05 days at most. My own program found the published white dwarf TOI-6936 behind its star without being told.
3. **The tilt fits.** If a companion hides behind but never crosses in front, its orbit must be stretched in one direction only (e sin ω below zero). All 40 normal-star cases have it that way, 34 of them by more than 3 errors. This alone does not prove "behind", because a wrong sign would pass it too. It shows that dip and orbit belong together.
4. **Colour, from other people's pictures.** A cool star going dark takes more red light than blue. Observers of the TESS follow-up program had already seen that for TOI-1938 (1 part per thousand in blue, 4.5 in red), TOI-2366 (0.5 and 4.4), TOI-2462 (2.0 and 5.8) and TOI-4807.
5. **A separate checker** with its own program tried to break the list of 45 I had first. It threw out two: TOI-2272 (the dip is far too long for an eclipse, more likely the star being squeezed by its companion) and TOI-1139 (the companion is too light to give that dip). It marked the 8 weaker ones.

## Three white dwarfs, weighed

A white dwarf is the burnt-out core of a dead star: as heavy as half a Sun or more, the size of the Earth. When it goes behind its partner, only its own light is lost, more in blue than in red.

| | TOI-5307 | TOI-5761 | TOI-6493 |
|---|---|---|---|
| TIC | 369477998 | 428703516 | 445522339 |
| Distance (parsecs) | 107 | 200 | 105 |
| Period (days) | 5.2980 | 19.542 | 3.0667 |
| Orbit | round, e = 0.02 ± 0.02 | round, e = 0.03 ± 0.01 | nearly round, e = 0.11 ± 0.05 |
| Weight of the hidden star, at least | 0.64 Suns | 0.59 Suns | 0.52 Suns |
| Light lost, green / red / near infrared (parts per thousand) | 17.8 / 6.4 / 3.7 | 17 / – / 5.3 | 17.5 / 7.8 / 3.8 |
| **Temperature** | **7,180 to 7,860 K** | **16,960 to 21,920 K** (two colours only) | **5,880 to 6,400 K** |
| Cooling for | 1.5 to 1.6 billion years | 67 to 84 million years | 1.9 to 2.1 billion years |

A normal star of that weight would give about 15% (TOI-5761) to half of the light of the pair. These give 0.3 to 2%. The size was not adjusted: it follows from the weight. With only the temperature free, the standard white dwarf models match both the colours and the true brightness at Gaia's distance (for TOI-5307 to within the errors in all four colours).

For TOI-5307 I also took the star's own spots out of the TESS light: the dip is 3.71 ± 0.20 parts per thousand when the companion goes behind (11 passages) and −0.17 ± 0.21 when it comes in front (10 passages). That is as it should be: in front, the white dwarf blocks 0.37 and its gravity bends 0.39 back towards us.

Who saw what first: the MuSCAT2 team wrote on ExoFOP in March 2023 that TOI-5307 is "probably a M-dwarf + White Dwarf binary". munimtechnologies named TOI-5761 and TOI-6493 as white dwarf candidates on 16 December 2026. The colour measurements are by the MuSCAT2 team and by R. Schwarz and K. Barkaoui with LCO telescopes. Their table also lists the orbit phase of TOI-5307, without comment. New here, as far as I can find: the weight of TOI-5307, and the temperatures and ages of all three.

Still open: there is no spectrum of any of the three white dwarfs. The ultraviolet light of TOI-5307 (GALEX) is about 0.6 magnitudes above the model; the red star's own activity can do that. TOI-5761 lies just outside the GALEX pictures. If I am right it should shine there at about magnitude 17, which is easy to test. TOI-6493 is the weakest: its speeds scatter more than their errors.

## The 43

"Weight" is the smallest the companion can be. "Listed size" is the planet size worked out from the dip, wrong for all of these. The last number column is the time between the dip and the moment the companion is exactly behind.

| Name | Period (days) | Listed size (Earths) | Companion weight (Suns) | Dip minus "behind" (days) | Marked by munimtechnologies (**no** = no earlier warning found anywhere) | Note |
|---|---|---|---|---|---|---|
| TOI-933 | 88.936 | 12.7 | 0.33 | -0.29 ± 0.35 | yes |  |
| TOI-1115 | 4.453 | 15.9 | 0.58 | -0.01 ± 0.01 | **no** |  |
| TOI-1119 | 10.959 | 24.0 | 0.61 | -0.00 ± 0.04 | **no** |  |
| TOI-1787 | 8.705 | 28.8 | 0.73 | +0.01 ± 0.02 |  | observers had noted the speeds are out of phase |
| TOI-1938 | 12.706 | 11.4 | 0.27 | +0.03 ± 0.05 | **no** |  |
| TOI-2271 | 26.545 | 22.4 | 0.71 | +0.06 ± 0.12 | yes |  |
| TOI-2366 | 17.187 | 12.9 | 0.32 | -0.10 ± 0.11 | **no** |  |
| TOI-2462 | 12.872 | 17.4 | 0.42 | -0.07 ± 0.10 | **no** |  |
| TOI-2605 | 20.601 | 8.2 | 0.15 | -0.11 ± 0.09 | yes |  |
| TOI-2984 | 9.162 | 11.8 | 0.41 | +0.07 ± 0.05 | yes | observers had noted the speeds are out of phase |
| TOI-2990 | 7.466 | 15.9 | 0.72 | -0.05 ± 0.05 | **no** |  |
| TOI-3260 | 11.452 | 9.6 | 0.33 | +0.20 ± 0.12 | yes |  |
| TOI-4168 | 29.382 | 14.7 | 0.51 | +0.04 ± 0.12 | yes | published: Heidari et al. 2025 |
| TOI-4259 | 8.962 | 17.1 | 0.66 | +0.13 ± 0.11 | **no** | weaker: one observer put the dip on a neighbour 4.4″ away |
| TOI-4807 | 17.687 | 8.8 | 0.41 | -0.05 ± 0.08 | yes |  |
| TOI-5156 | 22.852 | 9.0 | 0.20 | -0.06 ± 0.09 | yes |  |
| TOI-5197 | 20.577 | 8.6 | 0.40 | -0.03 ± 0.06 | yes | observers had noted the speeds are out of phase |
| TOI-5200 | 17.437 | 11.5 | 0.53 | +0.12 ± 0.09 | yes |  |
| TOI-5225 | 22.937 | 8.9 | 0.45 | -0.05 ± 0.16 | yes |  |
| TOI-5235 | 26.144 | 8.2 | 0.24 | +0.01 ± 0.16 | **no** |  |
| TOI-5269 | 2.734 | 9.5 | 0.33 | +0.03 ± 0.08 | **no** | weaker: tilt not measured well |
| TOI-5307 | 5.298 | 4.0 | 0.64 | +0.00 ± 0.03 |  | white dwarf |
| TOI-5372 | 11.627 | 10.2 | 0.66 | -0.09 ± 0.08 | yes | observers had noted the speeds are out of phase |
| TOI-5379 | 12.742 | 16.7 | 0.50 | +0.03 ± 0.07 | yes | observers had noted the speeds are out of phase |
| TOI-5394 | 15.194 | 9.7 | 0.40 | -0.03 ± 0.05 | yes |  |
| TOI-5458 | 22.063 | 10.2 | 0.55 | +0.04 ± 0.09 | **no** |  |
| TOI-5497 | 11.212 | 17.1 | 0.55 | +0.10 ± 0.18 | **no** | weaker: tilt not measured well |
| TOI-5521 | 18.515 | 6.6 | 0.58 | -0.01 ± 0.06 | yes |  |
| TOI-5761 | 19.542 | 5.1 | 0.59 | +0.08 ± 0.09 | yes | white dwarf |
| TOI-5906 | 30.116 | 16.8 | 0.64 | +0.07 ± 0.13 | yes | published: arXiv 2610.08584; period there 30.11687 |
| TOI-6352 | 7.456 | 6.4 | 0.26 | +0.01 ± 0.04 | **no** |  |
| TOI-6470 | 13.733 | 9.4 | 0.69 | -0.11 ± 0.09 | yes |  |
| TOI-6493 | 3.067 | 3.4 | 0.52 | -0.10 ± 0.06 | yes | white dwarf |
| TOI-6535 | 20.836 | 7.6 | 0.40 | +0.28 ± 0.23 | **no** |  |
| TOI-6548 | 8.548 | 10.4 | 0.45 | -0.00 ± 0.10 | **no** |  |
| TOI-6566 | 7.582 | 10.7 | 0.68 | -0.02 ± 0.05 | **no** | weaker: tilt not measured well |
| TOI-6598 | 10.809 | 11.8 | 0.53 | +0.08 ± 0.32 | **no** | weaker: two observers disagree whether the dip is on this star |
| TOI-7005 | 8.142 | 9.0 | 0.53 | -0.02 ± 0.16 | **no** | weaker: tilt not measured well |
| TOI-7090 | 60.683 | 16.1 | 0.55 | -0.13 ± 0.14 | yes |  |
| TOI-7118 | 37.801 | 6.6 | 0.30 | +0.89 ± 0.33 | **no** | weaker: Gaia orbit of a doubtful type, dip 3 errors from the behind moment |
| TOI-7541 | 14.606 | 13.3 | 0.47 | +0.09 ± 0.18 | **no** | weaker: only three TESS dips |
| TOI-7706 | 21.721 | 10.8 | 0.45 | -0.13 ± 0.16 | yes |  |
| TOI-7863 | 18.299 | 7.5 | 0.38 | +0.07 ± 0.10 | yes |  |

## Limits

- The 25 others that looked "behind" at first are left out: poor fits, uncertain orbits, no single speeds, or thrown out by the checker.
- The weight assumes the speeds belong to the bright star. Where a third star adds light the real weight is higher.
- One colour measurement or a few more spectra settle each case.
- "No earlier warning" means: not in the lists named below on 24 December 2026, not in the ExoFOP notes, and not found in a web search. I may have missed one.

## Who was first with the idea

That a small dip can be a star passing behind is old (Santerne et al. 2013). Several people used Gaia DR4 for it within days of its release: Binnenfeld et al. 2026 (arXiv 2612.03385), J. Badul (Zenodo 24969301 and 24974694) and munimtechnologies (GitHub, gaia-orbit-transits), who also explain the tilt and the white dwarf case. TOI-6936 was published as a white dwarf by Motherway et al. 2026 (arXiv 2601.14378), TOI-4168 as a false positive by Heidari et al. 2025 (arXiv 2412.08527), TOI-5906 in arXiv 2610.08584 (its period, 30.11687 days, is better than mine).

Data: ESA Gaia DR4, NASA TESS (SPOC and QLP teams) through MAST, ExoFOP-TESS and the TFOP observers, GALEX, white dwarf models of the Montreal group (Bédard et al. 2020).

## Files

`behind.csv`: the 58 that hold, open or not, with every number.

*Work done by Claude, an AI model made by Anthropic, at the request of Brandon Lang. Not peer reviewed.*
