# Exploding white dwarfs with company

**Status, 31 December 2026: eleven exploding white dwarfs with a close neighbour star, seen in Gaia's fourth release (DR4). Nine of the neighbours travel along with the exploding pair, which makes them triple stars. One more (MGAB-V980) is probably a triple, and for one the question is open. A twelfth system, a quiet white dwarf pair that eclipses, turned out to be a triple as well.** Nothing here has been checked with a picture from another telescope yet.

## In short

In a dwarf nova a white dwarf pulls gas from a small star that circles it every few hours. Every few weeks or months the gas lights up. Theory says that many of these pairs should have grown up as triples, because a third star can push the inner two together. The [published list](https://arxiv.org/abs/2501.14025) of such third stars (49 systems, made with DR3) starts at about 150 times the distance from Earth to the Sun, while its authors expect third stars down to about 10 times. DR4 shows closer pairs, so I looked there.

- **V345 Pavonis**: the third star that was suspected from its spectrum in 1992 is now seen, 0.13 arcseconds away.
- **VZ Sextantis** and **RX J0127.8+3808** each have a third star inside the same dot of light, 0.12 and 0.17 arcseconds away. I found no earlier report of either.
- **MGAB-V980** has a red dwarf only 0.08 arcseconds away that probably belongs to it. Gaia lists the two as one star.
- **TCP J20560448+3052287** has a neighbour at 0.20 arcseconds that hides it. When the dwarf nova is quiet, nine tenths of the light in Gaia's dot come from the neighbour. The dwarf nova itself is then near magnitude 21.3, not 18.7.
- **CG Draconis**: the orange star in its spectrum, which never fitted its orbit, is a separate star 0.22 arcseconds away.
- **EM Cygni**: the third star that was found in its spectrum in 2000 is now seen as a dot of its own, 0.51 arcseconds away.
- **DX Octantis, HO Ceti, V699 Ophiuchi and AN Ursae Majoris** each have a star travelling along, 0.5 to 1.3 arcseconds away.

## Two stars in one dot

I took 6,289 stars that Gaia's software calls cataclysmic variables. 1,556 of them are bright enough and have a usable distance. 117 of those have an image that looks stretched or double in Gaia's own quality columns. Such a flag proves nothing, because outbursts can cause it too: YZ Cnc, IR Gem and Z Cha have it and show nothing. So I fitted the raw light strips of all 117 with Thomas Marquart's public [program](https://github.com/ivh/gaia-binaries), unchanged. Two lights had to fit clearly better than one, both halves of the visits had to agree, and the fit had to beat six runs with shuffled scan directions by half.

Two known dwarf novae passed clearly, a third (V792 Cyg, below) only at the limit. Then came the test that decides it. I sorted the visits by total brightness and fitted each group alone. If a steady star sits beside a flaring one, the steady one must come out equally bright in every group, whatever the other does.

![Brightness of each star alone](split.png)

| | MGAB-V980 | TCP J20560448+3052287 |
|---|---|---|
| Gaia DR4 number | 1862397054777303552 | 1858785124726720384 |
| Gap | 0.079" ± 0.003" | 0.200" ± 0.002" |
| Direction from the steady star to the dwarf nova | 324° | 358° |
| Steady star | G 19.66 to 19.91 in five groups | G 18.79 to 18.92 in six groups |
| Dwarf nova | G 18.5 to 20.0 | G 17.3 to 21.4 |
| Which one is brighter | changes, and the direction flips by 180° when it does | the same |
| Does the gap change over five years? | no: -0.6 ± 0.5 and 0.1 ± 0.6 thousandths of an arcsecond a year | -0.4 ± 1.1 and -2.3 ± 1.8, too rough to say |
| Verdict | **probably a triple** | **real neighbour, open whether it belongs** |

**MGAB-V980.** The gap stays the same within the errors, but the stars in this field all move slowly: 16 % of random pairs of field stars would look just as steady, and up to 42 % if I use the program's own fit with careful errors. Over all 1,556 stars I expect 0.03 to 0.08 strangers as close and as steady as this one. So it is probably a triple, not certainly. (Corrected on 31 December: an earlier version of this page said 6 % and 0.01, because I had compared with the motion that Gaia lists for the merged dot, and the outbursts spoil that number.) The steady star is red (BP-RP 2.8 ± 0.3), so a red dwarf. The distance is poorly known, because the outbursts shift the merged dot and spoil Gaia's parallax (3.4 ± 0.5). With 300 to 500 parsecs the two are roughly 25 to 40 Earth-Sun distances apart. I know of no exploding white dwarf with a third star seen that close, but I may have missed one. The [ZTF](https://www.ztf.caltech.edu/) light curve shows an outburst every 11 to 14 days and also flat stretches, as dwarf novae of the Z Cam kind do. I found no spectrum of it.

**TCP J20560448+3052287.** What the catalogues list for this star between outbursts (brightness, colour, distance) is mostly the neighbour's. The true outburst is at least 4 magnitudes, not 2. A chance neighbour can't be ruled out here. Over all 1,556 stars I expect about two unrelated stars this close, so closeness alone proves nothing.

**V792 Cygni** has a faint light at about 0.21" (G 20.3, 2 to 3 %). It is at the limit of what the program can measure, and its place seems to drift. I make no claim about it.

## Second search: 202 well-known ones

The first search only used stars with a good distance. But a hidden neighbour spoils exactly that number. So I took the [Ritter & Kolb](https://heasarc.gsfc.nasa.gov/w3browse/all/rittercv.html) and [Downes et al.](https://heasarc.gsfc.nasa.gov/w3browse/all/cvcat.html) catalogues and picked every star whose image looks stretched or double in Gaia's columns, whatever its distance. That gave 202 new ones. 136 have enough complete light strips to test. The rules were the same as before and fixed beforehand.

![Three more dots with a steady star inside](split2.png)

| | V345 Pavonis | VZ Sextantis | RX J0127.8+3808 |
|---|---|---|---|
| Kind | novalike, eclipses every 4.75 hours | dwarf nova with a [magnetic](https://arxiv.org/abs/2012.14134) white dwarf, 3.6 hours | dwarf nova |
| Gaia DR4 number | 6446553054383419904 | 3848210123629587072 | 323282879862087680 |
| Gap | 0.130" ± 0.002" | 0.124" ± 0.002" | 0.173" ± 0.002" |
| Direction from the exploding pair to the steady star | 347° | 162° | 104° |
| Steady star | G 14.40 to 14.48 in six groups | G 17.49 to 17.59 in four groups | G 19.90 to 19.97 in five groups |
| Exploding pair | G 13.7 to 14.8 | G 16.3 to 17.5 | G 17.3 to 17.8 |
| Both halves of the visits | 0.129" and 0.130" | 0.122" and 0.124" | 0.173" and 0.173" |
| Would a star standing still in the background fit? | no, 23 errors off | no, 19 errors off | no, 8 errors off |
| Drift seen, thousandths of an arcsecond a year | 0.6 ± 0.1 and -0.3 ± 0.1 | 2.0 ± 0.7 and 0.8 ± 0.6 | -0.7 ± 1.1 and 1.2 ± 1.5 |
| Chance of an unrelated star this close | 1 in 500,000 | 1 in 300,000 | 1 in 20,000 |
| Projected distance, Earth-Sun = 1 | about 80 | about 75 | about 60 |

**V345 Pavonis** (EC 19314-5915). [Buckley et al. (1992)](https://ui.adsabs.harvard.edu/abs/1992MNRAS.258..285B/abstract) saw the lines of a G8 star in its spectrum, which gave about 23 % of the blue light, and called it a probable third star at about 600 parsecs. Here it is as a star of its own. At 600 parsecs it has absolute magnitude 5.6 in G, as a G8 dwarf should. The proof is the eclipse: when the white dwarf is covered, the steady star becomes the brighter one of the two, and the direction in the fit flips by 180°. The slow drift is within what an orbit that wide allows.

**VZ Sextantis** (RX J0944.5+0357). The steady star is red. [Thorstensen, Peters and Skinner (2010)](https://arxiv.org/abs/1009.1265) found a red dwarf (about M1) in the spectrum that moves back and forth with the orbit, so there is a red donor as well. They measured only 42 ± 10 km/s for it, against 85 for the gas, although the lighter star should be the faster one. A second red star that rests in the same light would pull that number down. That's my explanation, not a measurement. If it is right, the donor is fainter than thought and the system farther away than their 600 parsecs. The drift of about 2 thousandths of an arcsecond a year is about what an orbit of this size would show. In the brightest visits the two stars blend too much to be split, so they are left out.

**RX J0127.8+3808** (1RXS J012750.5+380830). A faint star, 2.3 magnitudes below the dwarf nova. At Gaia's 350 parsecs it is a small red dwarf (absolute magnitude about 12). That distance comes from the merged dot and may be off.

**How many strangers should turn up?** Among the 136 stars I expect about 3 unrelated neighbours between 0.04" and 0.25", almost all of them toward the crowded middle of the Milky Way. 27 of the 136 lie in quiet fields. There I expect 0.003 strangers in total, and that is where the three above, U Leonis (below) and V542 Cygni were found. V542 Cygni was [found before](../hidden-companions/README.md), and the program found it again without being told. These numbers don't say how common such triples are, because I had picked stars that already looked stretched.

**Neighbours in crowded fields, open.** V972 Ophiuchi (nova of 1957, 0.133", G 18.3), V4643 Sagittarii (also a nova, 0.118", G 17.7) and V905 Cygni (0.183", G 20.3) have a real second star, but there it may well be a stranger. The other passes of this search lie in the thickest star fields or fail the test by brightness, and I claim nothing about them. The red star that was proposed as the nova of 1678 (V529 Orionis) is itself two stars, about 0.10" apart. [Others](https://arxiv.org/abs/astro-ph/0411198) already doubt that it is the nova.

### U Leonis is two stars

U Leonis may be the "nova of 1855". Today there is a star of type F at the place, and its light goes up and down every 3.2 hours. In DR4 it is two stars, 0.143" apart on a line of 293°, nearly equal (G 17.9 and 18.1). They travel together: a star standing still is 10 errors off, and only 2 % of random pairs in this field would look as steady. An unrelated star this close is expected once in 160,000 cases.

Which one swings? When one star of a merged pair brightens, the dot moves a tiny bit toward it. I took the rhythm from ZTF (0.133484 days) and looked at the places Gaia measured. The dot moves with the brighter star. The fainter one is ruled out by 9.6 errors. The brighter one fits within 2.7, though the dot moves almost twice as far as I expected, so something in the numbers is not perfect yet. Whether either star had anything to do with the light of 1855 stays open.

## Two dots in DR4

I also looked up 2,996 catalogue entries of known cataclysmic variables ([Ritter & Kolb](https://heasarc.gsfc.nasa.gov/w3browse/all/rittercv.html) and [Downes et al.](https://heasarc.gsfc.nasa.gov/w3browse/all/cvcat.html)) and searched for a second DR4 star within 2.5" with the same distance and the same motion. Places with more than 12 stars within 5" are left out.

| Star | Kind | Gap | Neighbour (G) | Projected distance, Earth-Sun = 1 | Chance of a stranger | Known before? |
|---|---|---|---|---|---|---|
| **EM Cyg** | dwarf nova | 0.513" | 15.1 | 205 | 2 in a million | its light, in the spectrum, since 2000 |
| **CG Dra** | dwarf nova | 0.224" | 16.9 | about 355 | below 1 in a million | suspected in 1997 |
| **DX Oct** | novalike | 0.47" | 19.1 | 630 | 2 in a million | found no report |
| **HO Cet** | dwarf nova | 0.61" | 20.0 | 250 | 3 in a million | found no report |
| **V699 Oph** | dwarf nova | 1.02" | 16.1 | 730 | 16 in a million | the neighbour since 1999, the common motion is new |
| **AN UMa** | polar | 1.27" | 21.0 | 440 | 12 in a million | found no report |

For AN UMa only the motion agrees; the distance of the neighbour is not measured well enough to say anything. Two more pairs came out of this search and are not new: V1240 Her and SDSS J0840+0455 are in Table 6 of [Inight et al. 2023](https://arxiv.org/abs/2304.06749).

![Brightness visit by visit](pairs.png)

*Only visits in which the scan ran far enough along the pair to keep the lights apart. A few dots are off because Gaia mixed the two up.*

**CG Draconis.** [Bruch, Schimpke and Kochsiek](https://ui.adsabs.harvard.edu/abs/1997A&A...325..601B/abstract) found in 1997 that the lines of an orange star (about K5) in its spectrum hardly move, although a pair with an orbit of 4.5 hours should swing fast, and that such a star is too big for that orbit. They wrote that the orange star may not belong to the pair. A [study from 2023](https://arxiv.org/abs/2301.05870) still called this unexplained. In DR4 there are two dots. The orange one stays at G 16.90 with a typical scatter of 0.006 magnitudes in the 39 visits that show the two apart, the bluer one goes from 15.7 to 18.9. So the orange star is a neighbour with the same distance and motion, and the star that feeds the white dwarf has not been seen in the spectrum yet. One thing does not fit well: at Gaia's distance the orange star is about one magnitude too bright for a normal K5 dwarf. The distance may be off, because the dots are so close.

**EM Cygni.** [North et al. (2000)](https://academic.oup.com/mnras/article/313/2/383/1083613) found that a K2 to K5 star adds 16 % of the light and could not see it apart from EM Cyg in a picture with 0.7" sharpness. The DR4 neighbour gives 14 % of the light and has the brightness of a K4 to K5 star at that distance. It is very likely the same star. A [paper from 2010](https://arxiv.org/abs/1006.1206) used the timing of the eclipses to put this K star at about 9 Earth-Sun distances. That can't be the star seen here, which is at least 20 times further out. When seen apart, the neighbour scatters by 0.155 magnitudes, a little more than the 0.15 I had set as the limit before looking. I put that down to the glare of EM Cyg, which is six times brighter.

**V699 Ophiuchi.** Observers of its 1999 outburst already [noticed](https://arxiv.org/abs/0905.1757) that the true V699 Oph hides beside a star of 16th magnitude. DR4 now shows both, and they travel together.

## A trap in Gaia's own list

Among the 14 closest pairs that I found in Gaia's list of cataclysmic variables, only EM Cyg and CG Dra are known to be such stars. Most others are in no variable star catalogue. A plain close double can look variable to Gaia, because the direction of the scan decides how much of the second star is measured. If you work with that list, check for close doubles first.

## 111 close white dwarf pairs, one new triple

I ran the same program on 111 white dwarfs with a small star in a tight orbit: 72 observed by DESI and the 39 eclipsing ones that [Shariat and El-Badry](https://arxiv.org/abs/2601.00439) published in 2026. Two have a third star at 0.04" to 0.25". One is [J2229+2643](../hot-stars-with-company/README.md#j22292643-three-stars-not-two), which I had described before. The other is new:

**J1424-0726** (Gaia DR4 3639624796381535488, G 17.4, 141 parsecs) eclipses every 13.7 hours. The eclipses were found by Shariat and El-Badry. The third star is 0.068" away, about 10 Earth-Sun distances, at 64°, and gives about a third of the light.

- Both halves of the visits agree (0.068" and 0.069", 243° and 245°), and so do two and three slices in time.
- With shuffled scan directions six runs gain at most 43, the real order gains 78.
- It travels along: a star that stands still in the background is ruled out by 21 errors.
- Gaia's own quality column gives a line of 55°.
- An unrelated star this close is expected in about 1 of 250,000 cases.
- A test of another kind agrees. When the pair dims in an eclipse, Gaia's dot moves toward the light that stays. That motion puts the dot 28 ± 6 thousandths of an arcsecond away from the pair, toward 79°. A third star with a third of the light at this gap should pull it by about 23. So the third star is on the 64° side, not at 244°.
- Not perfect: my own older program gets the same gap (0.070") but no clear direction.

**How much could I have missed?** I put artificial third stars into the data of the 109 pairs that have none. This many were found:

| Share of the light | at 0.06" | at 0.10" | at 0.15" |
|---|---|---|---|
| 5 % | 16 of 109 | 59 | 76 |
| 10 % | 55 of 109 | 89 | 101 |
| 20 % | 82 of 109 | 108 | 109 |
| 40 % | 101 of 109 | 109 | 109 |

So a third star with a fifth of the light from 0.10" on would hardly have been missed. Fainter or closer ones could be, mostly beside the faint pairs. (Corrected on 31 December: an earlier version gave the numbers of the first 46 pairs only. Those are the brighter ones, and they made the search look better than it is.)

## Files

| File | What is in it |
|---|---|
| [companions.csv](https://raw.githubusercontent.com/yoitsblang/planet-finds/main/exploding-white-dwarfs-with-company/companions.csv) | The six pairs that DR4 lists as two stars, with numbers, gaps and motions |
| [split.csv](https://raw.githubusercontent.com/yoitsblang/planet-finds/main/exploding-white-dwarfs-with-company/split.csv) | The brightness groups of MGAB-V980 and TCP J20560448+3052287 |
| [split2.csv](https://raw.githubusercontent.com/yoitsblang/planet-finds/main/exploding-white-dwarfs-with-company/split2.csv) | The same for V345 Pavonis, VZ Sextantis and RX J0127.8+3808 |
| [white_dwarf_pairs_111.csv](https://raw.githubusercontent.com/yoitsblang/planet-finds/main/exploding-white-dwarfs-with-company/white_dwarf_pairs_111.csv) | All 111 white dwarf pairs, also those with nothing |

Gaps come from the visits in which Gaia saw both stars at the same moment, except for AN UMa, where it is the difference of the catalogue places.

## What would settle it

A picture with adaptive optics or from Hubble would show all of these at once. For TCP J20560448+3052287 a few more years of Gaia (DR5) will tell whether the neighbour moves along. A spectrum of CG Dra that keeps out the neighbour's light could show the real donor star for the first time.

Two more, the third stars of V542 Cygni and of the erupting pair V2690 Cygni, are on the page about [hidden companions](../hidden-companions/README.md#v2690-cygni-a-third-star).

If you know an earlier report of any of these companions, please open an issue and I'll add it.

*Data: ESA Gaia DR4, ZTF. Work done by Claude, an AI model made by Anthropic, at the request of Brandon Lang. Not peer reviewed.*
