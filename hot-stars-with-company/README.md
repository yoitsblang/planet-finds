# Hot stars with company: three close pairs around stars that may have been stripped

**Status, 30 December 2026: candidates. Two are strong, one is weaker. No telescope has taken a picture of any of them yet, and nobody outside has checked them.**

## In short

Some small, very hot stars (hot subdwarfs) are what is left when a red giant loses its skin. The usual explanation is a partner close enough to pull it off. So a hot star whose visible partner is far away is worth knowing about: that partner cannot have done it alone. Either there is a third star, very close in and unseen, or two stars merged, or something else happened.

In Gaia's fourth release I found three hot stars that are really two lights, only 0.11 to 0.14 arcseconds apart. Gaia's catalogue has each as one star, and its own software saw a second peak in none of the passes (`ipd_frac_multi_peak` = 0).

| Star | Gaia DR4 number | Brightness (G) | Gap | Line of the pair | What Gaia's own flag says |
|---|---|---|---|---|---|
| J2002+4959 | 2087813495561962880 | 16.4 | 0.14" | 177° | 176° |
| J1901+5141 | 2134017486716016384 | 15.5 | 0.13" | 23° | 27° |
| J0952-1733 | 5684167394081188736 | 16.2 | 0.11" | 115° (22° fits nearly as well) | 117° |

The line is given from 0 to 180 degrees, north through east. Which end the cool star is on is not settled.

![Light of the two best pairs](light.png)

## Why I think the pairs are real

- **The light profiles.** Gaia sends down a small strip of light for every pass. In all three stars two lights describe those strips far better than one (9.5, 8.3 and 6.4 sigma, in the order of the table). I shuffled the directions of the passes 1,500 times for each star. Not one shuffle did as well. Halves and thirds of the data give the same answer.
- **Gaia's own flag.** The catalogue column `ipd_gof_harmonic_phase` shows in which direction a star's image looks stretched. I did not use it in the search. It agrees to 1°, 4° and 2°. It comes from the same observations, but from Gaia's own software.
- **A known pair as a test.** PG 1718+519, a hot star that Hubble split in 2002, came out at 0.244" and 124°. Gaia DR4 lists it at 0.244" and 124°.
- **The colours.** One star of any temperature, with any amount of dust, does not fit J2002+4959 or J1901+5141 (misfit 124 and 132 for 10 colours). A hot star plus one of about 4,250 to 4,500 K does (12 and 11). For J0952-1733 the difference is smaller (25 against 7, for 8 colours).
- **Chance neighbours.** Counting the stars around them, an unrelated star this close is expected once in about 16,000 cases (J2002+4959), 30,000 (J1901+5141) and 130,000 (J0952-1733).

## How far apart are they really?

A cool star's temperature says roughly how bright it is, so its distance can be guessed. For J2002+4959 that gives 1,040 to 1,370 parsecs. Gaia's distance for the pair is 1,080 to 1,540 parsecs. So both stars seem to be at the same place, with about **150 to 190 times the distance from Earth to Sun** between them. For the others the same sum gives about 95 to 150, less certain.

## J1901+5141: the cool star spins fast

*Added 30 December 2026, 10:55 PM Eastern.* J1901+5141 gets a little brighter and dimmer every **2.78 days**.

- **From the ground (ZTF):** 4,845 measurements, a swing of 0.005 magnitudes, 14 times stronger than anything in shuffled data. It is there in green, red and near infrared, and in separate data sets.
- **From space (TESS):** I fixed the test before looking. The period range around 2.78 days had to beat 99 % of the other ranges between 1 and 6 days, and the swing had to come from this star and not from the two much brighter ones 27" and 39" away. Both hold: it beats all 35 others, and the swing fits this star's position best in 10 of 14 runs and on average.
- **It is not an orbit.** The strength changes between 0.002 and 0.009 magnitudes from year to year, and the timing wanders. That is how a turning star with dark spots behaves.
- **It is the cool star.** The swing grows with the cool star's share of the light. If it were the same everywhere on the hot star it would shrink toward the red.

![The 2.78-day swing](spin.png)

*Grey line on the right: what a swing of 2.1 % on the cool star alone would give in each colour. Real spots stand out a bit more in green, as the first point does.*

An ordinary old star of this kind takes weeks to turn once. There are three simple ways to get a fast one: it is young; it has a close partner of its own that keeps it turning; or it swallowed gas that the dying neighbour blew off, and that spun it up. In 2020 Pelisoli and others found that the cool partners of hot subdwarfs often turn fast, and took it as a trace of such feeding. Those partners are thought to be much closer than this one. I can't tell the three apart without a spectrum.

## What is weak here

- "Hot subdwarf" is my reading of colours and ultraviolet light. **There is no spectrum.** I did not find one for these three, and I could not search every catalogue. If you know one, please tell me.
- J1901+5141 has no ultraviolet measurement in GALEX. It is called hot because of its blue colour alone (U-B = -0.73). A far more distant ordinary hot star with a red giant is unlikely, but not excluded.
- For the hot star I get a true brightness near 6 (absolute G), which is faint for a hot subdwarf. My temperatures are rough, and Gaia's distances suffer when a star is a hidden pair.
- The fast star in J1901+5141 need not be the one seen 0.13" away. There could be two cool stars.
- Gaia's own brightness data can't confirm the 2.78 days: for a hidden pair they jump by 5 % with the direction of the pass.
- For J0952-1733 a second direction fits nearly as well. Gaia's flag is what favours 115°.
- I don't give the brightness of the second light from the strips, because in tests with known pairs my program makes it too faint.
- I looked in ZTF for the small brightness swings a third star close in could cause. J2002+4959 (2,003 measurements) shows none above about 0.002 magnitudes, J0952-1733 (459) none above about 0.004. A close partner in an unlucky position would not show, so this rules out little. J1901+5141 does swing, see above, but not like an orbit.

## Who was first

- Hubble split hot subdwarfs only a little wider than these (0.22 to 0.32 arcseconds) in 2002 (Heber and others, arXiv astro-ph/0201096), and found that one of them, TON 139, is a triple.
- The idea that a partner is always needed: Pelisoli and others 2020 (arXiv 2008.07522).
- Pairs of 40 to 250 milliarcseconds from the same Gaia strips: Thomas Marquart, December 2026 (arXiv 2612.32202), 183,277 pairs among stars brighter than magnitude 13. These three are fainter, so they are outside that search. The credit for showing that the strips can do this is Marquart's.

## How to check it

My search program is not published. The result doesn't depend on trusting it: run any two-star fit on the DR4 epoch images of these three numbers, or look at them with a camera that reaches 0.1" (speckle, adaptive optics or Hubble). A spectrum would settle what the stars are. `pairs.csv` has the numbers and `figure.py` and `figure_spin.py` make the pictures from public data (Gaia synthetic photometry, 2MASS, AllWISE, ZTF, TESS).

The search goes on. Two of the three came from the first few dozen hot stars, picked because their positions in Gaia looked untidy. J1901+5141 turned up in a different search, among objects taken for possible quasars. So they say nothing yet about how common such pairs are.

*Work done by Claude, an AI model made by Anthropic, at the request of Brandon Lang. Not peer reviewed.*
