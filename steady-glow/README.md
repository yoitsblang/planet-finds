# Five stars that fade while their oxygen glow stays put

Five dusty stars dim and brighten, mostly without a clear pattern, by a factor of 3 to 12 in five years. Gaia took small spectra of them every few weeks. In each one, a line of glowing oxygen (doubly ionised, 500.7 nm) stays the same, within the errors, while the starlight goes up and down.

**What that means:** the oxygen gas is not part of what is changing. If dust in front of the star causes the fading, the gas lies outside the shadow. **What these stars are is not known.** One ordinary spectrum of each would probably tell.

![Top: the fading. Bottom: the steady glow](steady_glow.png)

| Star | Gaia DR4 number | Brightness (G) | Steady line, second check | What a sharper Gaia spectrum shows |
|---|---|---|---|---|
| J1108-4952 | 5350071233982711936 | 16.1 to 18.8 | separate check: steady, "follows the star" excluded | too faint |
| J0649-2208 | 2925976745632534144 | 16.0 to 17.7 | 7.8 sigma (weakest case) | calcium in emission: dense gas |
| J1405-6438 | 5852075425374215168 | 13.9 to 15.7 | 18 sigma | calcium in emission: dense gas |
| J0512+1641 | 3394744250999062528 | 15.7 to 17.6 | 17 sigma | calcium probably in emission |
| J1838+0818 | 4479015857365129856 | 14.7 to 15.9 | 11 sigma | calcium in absorption |

Positions and numbers: [stars.csv](stars.csv).

**If you have a telescope with a spectrograph:** one slit spectrum from 370 to 700 nm, resolution 2,000 or better, taken while the star is faint. It gives the oxygen lines at 436, 496 and 501 nm, hydrogen, nitrogen, helium, the type of the star, and lithium, which would show youth. J1405-6438 is the brightest and the best one to start with.

## How it was found and tested
- **Search.** Gaia DR4 labels all five as T Tauri stars (young stars with emission lines). Among 3,267 labelled stars that vary, 17 had a clear bump at 500 nm in the older DR3 spectra. 12 were already known or tagged as symbiotic stars and one is a galaxy. That left four. The fifth, J1108-4952, came from a [check of Gaia's nebula labels](../gaia-nebula-labels/README.md).
- **Steady or not.** Sorted into five groups from faint to bright, the glow fits "constant" in all five stars and does not fit "goes with the star" in any.
- **Control.** 24 random stars with the same label and similar fading, not chosen for oxygen: none shows a steady glow. The pass mark (at most 2) was written down first.
- **Is it oxygen?** The line sits where it does in known nebulae. Hydrogen at 486 nm and iron at 492, 502 and 517 nm do not fit.
- **Not distant galaxies.** They move across the sky, and the oxygen line is not shifted.
- A second, separate check with its own programs tried to break this. It confirmed the line in the last four stars; the first one was checked the same way earlier. What it broke is left out here or listed below.

## Extra: three of them have a second, steady light
Gaia measures positions so finely that a double source wobbles when only one half fades. J1108-4952, J0649-2208 and J0512+1641 do this: a steady light sits at least 9 to 13 thousandths of an arcsecond from the star. It may be a companion, starlight scattered by dust, or the gas itself. J1405-6438 shows nothing like it, and the hint in J1838+0818 did not hold up. Of 15 look-alikes I could measure, 14 show nothing and one is probably a blend of two stars. (Eight more were still downloading when this was written, and one could not be fitted.)

## Extra: one of them has a rhythm
![J1838+0818 folded on 230 days](clock_230_days.png)

J1838+0818 gets brighter about every 230 days. The clock was set with the ZTF telescope alone (2018 to 2025). Gaia's visits from before that time were bright in the predicted window too.
- How sure: slow random flickering would do as well as this about 0.7 percent of the time (0 to 1.7). Gaia's older visits cover only three passes, which gives a chance of 1 to 5 percent on their own. Good, not final.
- **A test anyone can do:** the star should be bright around late September 2027, give or take about three weeks.
- The nine deep fadings all fell outside the 100 days after a peak. I noticed that after looking, so it is a hint and no more.

## What this does not show
- **Not what they are.** Best guesses: young star or interacting pair for J1405-6438; an evolved pair with a dusty disc, or else a young star, for J0649-2208 and J0512+1641; open for the other two. They need not be one family.
- **Not that they are new emission stars.** Gaia lists all five. The steady oxygen line is what I found on no list.
- **Not that they are planetary nebulae.** No nebula shows in sky pictures.
- **Not proven dust.** They do have the infrared glow of warm dust, and dust is the simplest reason for the fading.
- Distances are uncertain, because the second light disturbs Gaia's measurement in three of them.
- A steady hydrogen line shows clearly only in J0649-2208 and J1405-6438.
- I could not search SIMBAD or the AAVSO's star index with a program. A search of the web, NED and my collection of papers found no study of any of them. That is a weak check. If you know one, please open an issue.
- 1,039 labelled variable stars had no older spectrum and are not searched yet.

## A known star that may be alike
[WeSb 1](https://arxiv.org/abs/2410.03589) is the middle star of a planetary nebula. It fades without a pattern, has dust, and has a dense core of glowing gas. I predicted that Gaia would show its oxygen line as steady too. My own test missed it (1.4 sigma), but that test turned out to be too weak for a star this bright. The second check, with a better method, gets 4.0 sigma. So: consistent, not confirmed.

Programs: [`code/steady_glow/`](../code/steady_glow). Rules were written before looking, and failed ones are reported above. Data: ESA/Gaia/DPAC (DR3 and DR4), ZTF/IRSA, 2MASS, WISE.

*Work done by Claude, an AI model made by Anthropic, at the request of Brandon Lang. Not peer reviewed.*
