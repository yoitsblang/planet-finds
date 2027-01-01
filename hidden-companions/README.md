# Four hidden companions, given away by a moving dot

When two stars are so close that they look like one dot, and only one of them changes its brightness, the dot shifts a little towards the brighter one. The Gaia satellite measures places so finely that this can be seen. The first two finds are below. The clearest one, [V542 Cygni](#v542-cygni-a-suspected-third-star-now-seen), and a [new fourth one](#j0721-2657-a-flickering-star-with-a-faint-neighbour) are further down. Both have been checked with someone else's program.

![The dot moves as the star fades](gaps.png)

| | **Tol 26** | **V2690 Cygni** |
|---|---|---|
| What it was known as | a small planetary nebula (PN G298.0+34.8) with a white dwarf of about 85,000 degrees in the middle | listed as a dwarf nova, a pair of stars that erupts again and again |
| Gaia DR4 number | 3472245625888705664 | 2071989534691997184 |
| Gap between the two lights in the sky, at least | 4.1 ± 0.3 thousandths of an arcsecond (mas) | 3.6 ± 0.2 mas |
| That is, at the measured distance | about 5.6 times the distance from the Earth to the Sun | about 2 times |
| Direction, from the changing light to the steady one | position angle 81 degrees (east) | 353 degrees (north) |
| Change of the gap per year | 0.8 ± 0.2 mas | 1.2 ± 0.1 mas |
| Misfit for one star / fixed gap / moving gap | 1,055 / 129 / 89 (81 visits) | 1,667 / 485 / 119 (92 visits) |
| Parallax from the same fit | 0.73 ± 0.05 mas | 1.81 ± 0.03 mas |

Measured places along the gap: [gaps.csv](https://raw.githubusercontent.com/yoitsblang/planet-finds/main/hidden-companions/gaps.csv).

## Tol 26: a hot dead star and a companion behind dust
A [study of 2018](https://arxiv.org/abs/1807.11707) found the very hot white dwarf and wrote that it remained to be investigated whether it has a low-luminosity companion. An earlier Hubble programme had noted that the visible light looks like a K dwarf and that there is warm dust.

What Gaia adds:
- **Two lights, not one.** The light that comes and goes is orange. When it fades by more than two magnitudes, the dot turns blue and stops at a floor of about magnitude 17. The blue floor is about as bright as the white dwarf should be, judged by its ultraviolet light (GALEX: 15.5 in the far, 16.1 in the near ultraviolet).
- **They stand apart**, and the gap changes slowly. In 1,000 tries with mixed-up dates it never changed as clearly by chance. That is what a wide orbit of many years would look like. It is not yet an orbit.
- **The fading has no clock.** 573 measurements of the ZTF telescope from 2018 to 2025 show the same irregular fading down to the same floor. Dust drifting in front of the companion would do that.

So Tol 26 seems to be a sister of EGB 6, the best known nebula of this kind, whose companion Hubble could split. Here the gap is about forty times smaller. I also measured Hubble's own pictures of Tol 26 (2014): they have no other stars to line up on and cannot show so small a gap either way.

## V2690 Cygni: a third star
The erupting star is itself a close pair (period 0.49 days in the variable star index). In quiet times the dot sits north of where it sits in eruptions, always along the same line. So there seems to be a **third star**, at least twice the Earth-Sun distance away. Bright times came both before and after three quiet years, so a slow drift of the whole system cannot imitate the shift. What kind of star the third one is, the colours do not tell.

Known triples with an erupting pair are mostly wide ones, seen as two dots. I found no earlier report of a third star here.

## V542 Cygni: a suspected third star, now seen
V542 Cygni (Gaia DR4 2235768113813831936) is an erupting pair with a period of 4.4 hours. In 2010 [Thorstensen, Peters and Skinner](https://arxiv.org/abs/1009.1265) saw the light of a cool star in its spectrum that does not move with the pair. They concluded that this seems to be a triple system. In their pictures, with a blur of about 1 arcsecond, the third star could not be seen apart. I found no later picture that splits them.

My search did not know about that paper. It says:
- **The dot moves** by about 0.1 arcseconds between eruption and rest, always along one line. So there is a second, steady light to the north-west.
- **The strips of light are wider along that line.** This is a separate test: it uses only the shape of the image, not where it is. Two points fit perfectly, one does not (misfit 0.97 against 2.21 per measurement, 67 quiet visits). The gap is **0.121 arcseconds** (random error below 0.001; faults of the blur model may be ten times that), position angle 295 degrees from the pair to the third star. The moving dot alone gives 296 degrees.
- **The two lights can be measured one by one.** One stays at magnitude 17.4, within 3 percent. The other flickers between 18.0 and 18.9 even in its quiet years. That is what a normal star next to an erupting pair should do.

![The two lights of V542 Cygni](v542_cyg.png)

Values: [v542_cyg.csv](https://raw.githubusercontent.com/yoitsblang/planet-finds/main/hidden-companions/v542_cyg.csv). Six ordinary stars went through the same two-point fit. The gain was 18 to 30 times smaller, and none split into a steady and a changing light. Made-up flickering companions put into ordinary stars at this distance came back at 121 instead of 120 thousandths, in the right direction within 3 degrees, with the real star steady within 3 to 4 percent. Below about 60 thousandths the method fails.

Does the third star belong to the pair, or does it only stand behind it? It very likely belongs: by chance only about one star in 100,000 has a neighbour this bright this close (my own estimate from the number of stars there). The first and the second half of the data also give the same gap within 5 thousandths of an arcsecond, but the pair moves so slowly across the sky that this alone proves little. At the poorly known distance (parallax 0.8 ± 0.2 mas) the gap would be very roughly 160 times the Earth-Sun distance.

**Checked with someone else's program (31 December 2026).** Thomas Marquart's public [program for close pairs](https://github.com/ivh/gaia-binaries) ([study](https://arxiv.org/abs/2612.32202)), run unchanged, finds the same two lights: a gap of 0.122 arcseconds, line at 115 degrees (mine: 0.121 and 295, which is the same line; his fit does not say which end is which). Two stars fit better than one by a gain of 308 per window. Before running it I had fixed that more than 5 would count, with the gap within 0.02 arcseconds and the line within 15 degrees. It uses the same Gaia data, so it checks my program, not the data.

*(This section was improved an hour after it first went up: the sky background is now fitted too. The first version had the gap at 0.130.)*

## J0721-2657: a flickering star with a faint neighbour
*Added 31 December 2026.* Gaia DR4 5613012499103493760 (07 21 50.2 -26 57 39) flickers without a clock between magnitude 16 and 18. I found no entry for it in the variable star index. Next to it, only 0.09 arcseconds away, sits a steady light about ten times fainter. Three results agree:

| | Gap | Direction or line | Light of the neighbour, compared with the star |
|---|---|---|---|
| The dot moves when the star fades (strength 49) | - | 41 degrees | 0.08 |
| My fit to the shape of the light | 0.090" | 40 degrees | - |
| Marquart's program, unchanged (gain 49, limit fixed before: 5) | 0.095" | 43 degrees | 0.11 |

- **What is it?** I don't know. It gets redder when it fades (green minus red goes from 0.8 to 1.2 in the ZTF survey). An erupting pair or a very young star would both fit. A spectrum would tell.
- **Do the two belong together?** Not shown. An unrelated star this close is expected once in about 8,000 cases here. But I searched 944 stars, so finding one such stranger by luck is not out of the question. The motion of the neighbour can't be read yet, because the flicker disturbs it.

## A weaker candidate
**Gaia DR4 4468500398715041408** (18 01 31.5 +02 24 06, magnitude 16.3 to 17.9, listed as a possible dwarf nova) has the same sign with a strength of 29. The gap is 3.7 ± 0.4 mas, position angle 74 degrees, and it does not change. One star fits with a misfit of 123 for 49 measurements, two with a fixed gap 50 for 47. It turns redder when it fades, so the steady light seems to be a redder star. Nothing else is known to me about it.

## How it was tested
- **Chance.** 944 stars went through the same search twice, the second time with mixed-up scan directions. Real: 16 hits. Mixed up: 1, and a weak one (strength 17). Tol 26, V2690 Cygni, J0721-2657 and V542 Cygni have strengths of 72, 54, 49 and 36.
- **Planted shifts.** Shifts of 1 mas put into 126 other stars were found again in 88 percent of them, with an error of about 0.1 mas.
- **Known cases.** For about 10 of 12 stars on Gaia's official list of such movers, the program gave the official shift. None of the first three stars here is on that list.
- **The camera's own errors.** A shift that depends on brightness or colour in the camera would point along the scan every time, not along one line in the sky. That was fitted at the same time.
- **Other hits, not claimed:** known neighbours, a nova with a [growing cloud](https://github.com/yoitsblang/missed-explosions/tree/main/nova_debris), the dusty star J1108-4952 (see [steady-glow](../steady-glow/README.md)), and cases that did not hold up.

## What this does not show
- **The gaps are lower limits.** If the steady star gives only part of the light at the faintest moment, the true gap is larger.
- **In Tol 26 the steady light is not only the white dwarf.** The small nebula shines too, and light scattered by dust may play a part.
- **No orbits and no masses.** The five years cover only a piece of the path.
- **Not checked by a second instrument.** For Tol 26 and V2690 Cygni that takes an interferometer. V542 Cygni is easy: Hubble or a large telescope with adaptive optics should split it in one picture.
- I could not search SIMBAD with a program. If you know an earlier report, please open an issue.

*Data: ESA/Gaia/DPAC (Gaia DR4), ZTF through the SNAD service, GALEX and Hubble (programme 13469) through MAST, VSX. 30 December 2026.*
