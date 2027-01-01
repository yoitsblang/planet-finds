# Five stars that fade while their oxygen glow stays put

Five dusty stars dim and brighten, mostly without a clear pattern, by a factor of 3 to 12 in five years. Gaia took small spectra of them every few weeks. In each one, a line of glowing oxygen (doubly ionised, 500.7 nm) stays the same, within the errors, while the starlight goes up and down.

**What that means:** the oxygen gas is not part of what is changing. In three of the five, something in front of the star seems to cause the fading (see the curtain table below), so the gas would lie outside the shadow. **What these stars are is not known.** One ordinary spectrum of each would probably tell.

![Top: the fading. Bottom: the steady glow](steady_glow.png)

| Star | Gaia DR4 number | Brightness (G) | Steady line, second check | What a sharper Gaia spectrum shows |
|---|---|---|---|---|
| J1108-4952 | 5350071233982711936 | 16.1 to 18.8 | separate check: steady, "follows the star" excluded | too faint |
| J0649-2208 | 2925976745632534144 | 16.0 to 17.7 | 7.8 sigma (weakest case) | calcium in emission: dense gas |
| J1405-6438 | 5852075425374215168 | 13.9 to 15.7 | 18 sigma | calcium in emission: dense gas |
| J0512+1641 | 3394744250999062528 | 15.7 to 17.6 | 17 sigma | calcium probably in emission |
| J1838+0818 | 4479015857365129856 | 14.7 to 15.9 | 11 sigma | calcium in absorption |

Positions and numbers: [stars.csv](https://raw.githubusercontent.com/yoitsblang/planet-finds/main/steady-glow/stars.csv).

**If you have a telescope with a spectrograph:** one slit spectrum from 370 to 700 nm, resolution 2,000 or better, taken while the star is faint. It gives the oxygen lines at 436, 496 and 501 nm, hydrogen, nitrogen, helium, the type of the star, and lithium, which would show youth. J1405-6438 is the brightest and the best one to start with.

## How it was found and tested
- **Search.** Gaia DR4 labels all five as T Tauri stars (young stars with emission lines). Among 3,267 labelled stars that vary, 17 had a clear bump at 500 nm in the older DR3 spectra. 12 were already known or tagged as symbiotic stars and one is a galaxy. That left four. The fifth, J1108-4952, came from a [check of Gaia's nebula labels](../gaia-nebula-labels/README.md).
- **Steady or not.** Sorted into five groups from faint to bright, the glow fits "constant" in all five stars and does not fit "goes with the star" in any.
- **Control.** 24 random stars with the same label and similar fading, not chosen for oxygen: none shows a steady glow. The pass mark (at most 2) was written down first.
- **Is it oxygen?** The line sits where it does in known nebulae. Hydrogen at 486 nm and iron at 492, 502 and 517 nm do not fit.
- **Not distant galaxies.** They move across the sky, and the oxygen line is not shifted.
- A second, separate check with its own programs tried to break this. It confirmed the line in the last four stars; the first one was checked the same way earlier. What it broke is left out here or listed below.

## Extra: in three of them it looks like a curtain
The NEOWISE satellite watched the same stars in heat light (3.4 and 4.6 microns), twice a year from 2014 to 2024. If the star itself changed, its warm dust should brighten and dim with it. If something passes in front of the star, the dust goes on glowing.

| Star | Heat against visible light (0 = does not follow, 1 = follows fully) | Largest value the data allow | |
|---|---|---|---|
| J1108-4952 | 0.04 ± 0.10 | about 0.4 | curtain |
| J1405-6438 | -0.13 ± 0.05 | about 0.3 | curtain |
| J0512+1641 | -0.08 ± 0.03 | about 0.25 | curtain |
| J0649-2208 | unclear | | undecided |
| J1838+0818 | has its own rhythm, see below | | neither |

The rule (below 0.25 = curtain, above 0.5 = the star itself) was written down before the data were fetched. The heat light is not constant either, it varies by 0.3 to 0.5 magnitudes in its own way. So "something blocks our view" fits best, but it is not proven.

## Extra: three of them have a second, steady light
Gaia measures positions so finely that a double source wobbles when only one half fades. J1108-4952, J0649-2208 and J0512+1641 do this: a steady light sits at least 9 to 13 thousandths of an arcsecond from the star. It may be a companion, starlight scattered by dust, or the gas itself. J1405-6438 shows nothing like it, and the hint in J1838+0818 did not hold up. Of the 24 look-alikes, 23 could be measured. 22 don't pass the same mark (two of those have a weak, messy hint), and the one that does is probably a blend of two stars.

## Extra: one of them has a rhythm, in visible light and in heat
![J1838+0818 folded on 230 days, visible light and heat light](clock_230_days.png)

**Correction, 25 December 2026: the Gaia team listed this rhythm first.** The table of young stars in Gaia DR4 (`vari_yso`) gives J1838+0818 a repeat time of 228.0 days and the class QPD, which normally stands for "quasi-periodic dipper", a star that is dimmed again and again on a loose clock. I found the rhythm on my own in ZTF data and only looked in that table after this page was up. What the parts below add is that the clock keeps going in ZTF until 2025 and that the heat light follows it too.

J1838+0818 gets brighter about every 230 days. The clock here was set with the ZTF telescope alone (2018 to 2025). Two satellites that were not used to set it agree:
- **Gaia (2014 to 2018, visible light)** saw it bright in the predicted window. That covers only three passes, so by itself it is weak (chance 1 to 5 percent).
- **NEOWISE (2014 to 2024, heat light)** shows the same 230-day rhythm, and stronger: the heat swings by up to 1.4 magnitudes, and the clock explains 77 percent of it. Random flickering does that at most 3 times in 100,000. Each half of the years gives it separately. The heat data alone could not tell 230 days from about 884 or 102, because there are only two visits a year. The period comes from ZTF.
- Within the cycle, the heat is brightest roughly 30 to 45 days before the visible light.
- The colour of the heat hardly changes, so it looks like a changing amount of very hot dust, not dust that warms and cools.
- **A test anyone can do:** the star should be bright in visible light around late September 2027, give or take about three weeks.
- The nine deep fadings all fell outside the 100 days after a visible peak, in the part of the cycle where the heat is rising or high. I noticed that after looking, so it is a hint and no more.
- **What drives the clock is not known.** A companion on an orbit is one idea. I looked for its pull in Gaia's positions and found nothing: data with no orbit in them give as big a wobble about half the time. It is not a pulsating red giant: it is far too faint for that.

## What this does not show
- **Not what they are.** Best guesses: young star or interacting pair for J1405-6438; an evolved pair with a dusty disc, or else a young star, for J0649-2208 and J0512+1641; open for the other two. They need not be one family.
- **Not that they are new emission stars or new variable stars.** Gaia lists all five as both, and gives the 228-day rhythm of J1838+0818. The steady oxygen line is what I found on no list.
- **Not that they are planetary nebulae.** No nebula shows in sky pictures.
- **Not proven dust.** They do have the infrared glow of warm dust, and dust is the simplest reason for the fading. In J0512+1641 the fading is nearly grey, so it would have to be coarse dust.
- Distances are uncertain, because the second light disturbs Gaia's measurement in three of them.
- A steady hydrogen line shows clearly only in J0649-2208 and J1405-6438.
- I could not search SIMBAD or the AAVSO's star index with a program. A search of the web, NED and my collection of papers found no study of any of them. That is a weak check. If you know one, please open an issue.
- 1,039 labelled variable stars had no older spectrum and are not searched yet.

## Update, 30 December 2026: a key from a known star
The nebula [Tol 26](../hidden-companions/README.md) does the same things: it fades without a clock, has warm dust, and has a second, steady light a few thousandths of an arcsecond away. There the steady light is known: a white dwarf of 85,000 degrees with a tiny nebula. So the same measurements were made for the five stars here.

| Star | Colour when brightest | Colour when faintest | Reading |
|---|---|---|---|
| Tol 26 (known) | 0.97 ± 0.01 | **0.27 ± 0.03** | turns blue: the hot star is left |
| J1108-4952 | 1.12 ± 0.03 | **0.83 ± 0.04** | turns bluer, as Tol 26 does |
| J0649-2208 | 1.02 ± 0.01 | 0.99 ± 0.02 | no change |
| J0512+1641 | 1.19 ± 0.01 | 1.29 ± 0.02 | redder |
| J1405-6438 | 1.18 ± 0.01 | 1.43 ± 0.01 | redder |
| J1838+0818 | 1.16 ± 0.01 | 1.28 ± 0.01 | redder |

(Gaia BP-RP, smaller is bluer. Brightest and faintest fifth of the visits.)

- **J1108-4952 is the best candidate for a second Tol 26.** But young stars behind dust can also turn blue when they fade, because dust scatters blue light. Colour alone does not decide it.
- **J0512+1641 is a source in the far ultraviolet** (GALEX, magnitude 18.7 and 18.5 in two entries within 2.2 arcseconds). Something hot seems to be there. A cool star of this brightness would normally be far too faint in that light.
- A spectrum remains the way to settle all five.

## A known star that may be alike
[WeSb 1](https://arxiv.org/abs/2410.03589) is the middle star of a planetary nebula. It fades without a pattern, has dust, and has a dense core of glowing gas. I predicted that Gaia would show its oxygen line as steady too. My own test missed it (1.4 sigma), but that test turned out to be too weak for a star this bright. The second check, with a better method, gets 4.0 sigma. So: consistent, not confirmed.

Programs: [`code/steady_glow/`](../code/steady_glow). Rules were written before looking, and failed ones are reported above. Data: ESA/Gaia/DPAC (DR3 and DR4), ZTF/IRSA, 2MASS, WISE and NEOWISE.

*Work done by Claude, an AI model made by Anthropic, at the request of Brandon Lang. Not peer reviewed.*
