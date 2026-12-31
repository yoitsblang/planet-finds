# Hot stars with company: four close pairs around stars that may have been stripped

**Status, 31 December 2026: candidates, but strong ones. One of the four is a known hot subdwarf, and its partner has now been seen to travel with it. The other three are called hot from their colours. No telescope has taken a picture of the pairs yet, and nobody outside has checked them. An independent check has been asked for.**

## In short

Some small, very hot stars (hot subdwarfs) are what is left when a red giant loses its skin. The usual explanation is a partner close enough to pull it off. So a hot star whose visible partner is far away is worth knowing about: that partner cannot have done it alone. Either there is a third star, very close in and unseen, or two stars merged, or something else happened.

In Gaia's fourth release I found four hot stars that are really two lights, only 0.11 to 0.14 arcseconds apart. Gaia's catalogue has each as one star, and its own software saw a second peak in none of the passes (`ipd_frac_multi_peak` = 0).

| Star | Gaia DR4 number | Brightness (G) | Gap | Line of the pair | What Gaia's own flag says |
|---|---|---|---|---|---|
| **J1539+0933 = PG 1536+097B**, a known hot subdwarf (sdB) | 1164883851816155904 | 14.8 | 0.111" | 89° | 91° |
| J2002+4959 | 2087813495561962880 | 16.4 | 0.139" | 177° | 176° |
| J1901+5141 | 2134017486716016384 | 15.5 | 0.132" | 23° | 27° |
| J0952-1733 | 5684167394081188736 | 16.2 | 0.107" | 118° | 117° |

The line is given from 0 to 180 degrees, north through east. Which end the cool star is on can't be told from these data: both ends fit equally well.

![Light of the four pairs](light.png)

## Why I think the pairs are real

- **The light profiles.** Gaia sends down a small strip of light for every pass. In all four stars two lights describe those strips far better than one (6.1, 9.5, 8.3 and 6.4 sigma, in the order of the table). I shuffled the directions of the passes 1,500 times for each star. Not one shuffle did as well. Halves and thirds of the data give the same answer.
- **Gaia's own flag.** The catalogue column `ipd_gof_harmonic_phase` shows in which direction a star's image looks stretched. I did not use it in the search. It agrees to 2°, 1°, 4° and 1°. It comes from the same observations, but from Gaia's own software.
- **A known pair as a test.** PG 1718+519, a hot star that Hubble split in 2002, came out at 0.244" and 124°. Gaia DR4 lists it at 0.244" and 124°.
- **The colours.** With the dust the map shows, no single star fits the measured light. A hot star plus a cool one does: misfit 41 against 6, 117 against 8, 119 against 7 and 32 against 4.
- **Chance neighbours.** Counting the stars around them (within 3 arcminutes, down to 2.5 magnitudes fainter), an unrelated star this close is expected once in about 240,000 cases (J1539+0933), 7,800 (J2002+4959), 39,000 (J1901+5141) and 74,000 (J0952-1733).

## J1539+0933: the two stars travel together

*Added 31 December 2026, 2:49 AM Eastern.* This is the best single proof on this page. J1539+0933 moves across the sky by 7.1 thousandths of an arcsecond a year. A star that only happens to stand behind it would be left behind, and between 2015 and 2019 the gap would have changed by about 29. It changed by 1.

![The gap over the years](together.png)

- **The numbers.** Left free, the second star moves against the first by 0.3 ± 0.3 (east) and -0.7 ± 0.4 (north) thousandths of an arcsecond a year. That is zero within the errors, or a very slow drift as wide pairs have.
- **Could a stranger happen to move the same way?** Of 906 stars within half a degree (down to 2.5 magnitudes fainter), 13 move like J1539+0933 to within 1.5 thousandths of an arcsecond a year. That is about 1 in 70, on top of the 1 in 240,000 for being in the same place.
- **I tested the test.** I planted false second stars in hot stars that have none, some standing still behind, some travelling along. My first rule got one of ten strangers wrong, so I made it stricter and tried again on 24 fresh stars. No stranger passed as a partner and no partner as a stranger. A little more than half came out as "can't tell", which is what the test should say when it can't.
- **The other three can't be settled this way yet.** They move by only 2 to 5 thousandths of an arcsecond a year, too little for these data. Their answer is "can't tell", not "no".

## How far apart are they really?

A cool star's temperature says roughly how bright it is, so its distance can be guessed. I held the hot star at 22,000 to 36,000 K, the usual range for hot subdwarfs, and took all fits that are nearly as good as the best.

| Star | Cool star | Its distance (parsecs) | Gaia's distance | Real gap (Earth to Sun = 1) |
|---|---|---|---|---|
| J1539+0933 | 5,250 to 6,250 K, like the Sun | 1,180 to 1,980 | 870 to 1,260 | 130 to 220 |
| J2002+4959 | 4,200 to 4,850 K | 1,150 to 1,490 | 1,080 to 1,550 | 160 to 210 |
| J1901+5141 | 4,250 to 4,900 K | 690 to 910 | 1,180 to 1,910 | 90 to 120 |
| J0952-1733 | 4,750 to 5,750 K | 1,210 to 2,110 | 1,040 to 1,580 | 130 to 230 |

In three of the four both ways overlap, so the two stars seem to be in the same place. For J1901+5141 they don't. Gaia's distances suffer when a star is a hidden pair, and Gaia's value for this star has already changed a lot between its third and fourth release, so I would not lean on it.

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

- Only J1539+0933 is a known hot subdwarf (type sdB in the Montreal White Dwarf Database, with no companion listed). For the other three, "hot subdwarf" is my reading of colours and ultraviolet light. I found no spectrum of them, and I could not search every catalogue. If you know one, please tell me.
- J1901+5141 has no ultraviolet measurement in GALEX. It is called hot because of its blue colour alone (U-B = -0.73). A far more distant ordinary hot star with a red giant is unlikely, but not excluded.
- J1539+0933's hot star comes out as bright as a typical hot subdwarf (absolute G about 4). For the other three I get about 5.5 to 6.4, which is faint for one. My temperatures and distances are rough, but this needs an explanation.
- The fast star in J1901+5141 need not be the one seen 0.13" away. There could be two cool stars.
- Gaia's own brightness data can't confirm the 2.78 days: for a hidden pair they jump by 5 % with the direction of the pass.
- I don't give the brightness of the second light from the strips, because in tests with known pairs my program makes it too faint.
- I looked in ZTF for the small brightness swings a third star close in could cause. J2002+4959 (2,003 measurements) shows none above about 0.002 magnitudes, J1539+0933 (1,734) none above about 0.002, J0952-1733 (459) none above about 0.004. A close partner in an unlucky position would not show, so this rules out little. J1901+5141 does swing, see above, but not like an orbit.

## Who was first

- Hubble split hot subdwarfs only a little wider than these (0.22 to 0.32 arcseconds) in 2002 (Heber and others, arXiv astro-ph/0201096), and found that one of them, TON 139, is a triple.
- The idea that a partner is always needed: Pelisoli and others 2020 (arXiv 2008.07522).
- Pairs of 40 to 250 milliarcseconds from the same Gaia strips: Thomas Marquart, December 2026 (arXiv 2612.32202), 183,277 pairs among stars brighter than magnitude 13. These four are fainter, so they are outside that search. The credit for showing that the strips can do this is Marquart's.

## How to check it

My search program is not published. The result doesn't depend on trusting it: run any two-star fit on the DR4 epoch images of these four numbers, or look at them with a camera that reaches 0.1" (speckle, adaptive optics or Hubble). A spectrum would settle what the stars are. `pairs.csv` and `together.csv` have the numbers, and `figure.py`, `figure_spin.py` and `figure_together.py` make the pictures from public data (Gaia synthetic photometry, 2MASS, AllWISE, ZTF, TESS).

The search goes on. Three of the four came from the first 100 or so hot stars fainter than magnitude 13, picked because their positions in Gaia looked untidy. J1901+5141 turned up in a different search, among objects taken for possible quasars. So they say nothing yet about how common such pairs are.

## Corrections

- 31 December 2026, 1:21 AM Eastern: the numbers for chance neighbours are recounted. Before, the four had not all been counted the same way (different circles and brightness limits). The old numbers were 40,000, 16,000, 30,000 and 130,000. A chance neighbour stays unlikely for all four.
- 30 December 2026, 11:02 PM Eastern: J1539+0933 added. The first version of this page had let the hot star's temperature run free, which gave 17,000 to 22,500 K, too cool for a hot subdwarf, and so also slightly wrong cool stars and distances. Now it is held at realistic values. The first version also said that the line of J0952-1733 was not settled. That was a fault of my fit, which had started from too few directions. Started from all sides it gives 118°.

*Work done by Claude, an AI model made by Anthropic, at the request of Brandon Lang. Not peer reviewed.*
