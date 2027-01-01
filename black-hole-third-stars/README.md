# Do Gaia's black holes have a third star?

*31 December 2026. A search of 113 systems with public Gaia images. One third star, and it was already known.*

## In short

- Gaia's fourth data release (December 2026) names 26 solid cases of quiet black holes, each with an ordinary star circling it, and other groups have added more since. How such pairs form is open. One idea: they met in a crowded star cluster. Then some of them should have a third star further out.
- On 24 December, Shahaf and colleagues found such a third star next to the black hole BH42, by looking at Gaia's raw images. They wrote that going through the images of the other systems could turn up more.
- I did that for 106 systems, with a program written by someone else (Thomas Marquart, Uppsala). I found no earlier search of this kind for all of them.
- **It finds the third star of BH42 at 353.5 milliarcseconds with 4.5 % of the light.** Shahaf and colleagues have 354 and 4.4 %. The direction fits Gaia's catalogue to 0.1 degree.
- **It finds no other.** None of the 26 solid black holes in Gaia's own list has one in the range where the search works.

![Gap and gain for all systems](third_stars.png)

## How far the search reaches

I put test stars into the real images and looked whether the program finds them. "Found" means: clearly better than a single star, the right gap and the right direction.

| Gap | 3 % of the light | 10 % of the light |
|---|---|---|
| 0.04 arcseconds | not tried | 68 of 106 |
| 0.08 arcseconds | 67 of 106 | 98 of 106 |
| 0.15 arcseconds | 96 of 106 | 104 of 106 |
| 0.30 arcseconds | 98 of 106 | 104 of 106 |

So the search is good for third stars between about 0.08 and 0.35 arcseconds that give at least 3 % of the light, and 10 % for the narrow ones. At the usual distance of these systems (half of the solid ones are nearer than about 4,000 light years) that is roughly 100 to 430 times the distance from the Earth to the Sun.

## What was searched

- 76 systems from Gaia's list of 126 candidates: all those fainter than magnitude 13. 21 of them are called solid, 6 uncertain, 49 refuted. The refuted ones are in because a hidden neighbour could have caused the false alarm. In no case did I see one.
- 30 systems that other groups have published since then (most of BH27 to BH52, and a few more). BH42 is one of them.
- 7 brighter ones with another part of the same program: BH2, BH3, BH12, BH15, BH17, BH29, BH37. Nothing there. Test stars around these came back in 21 of 21 tries: 10 % of the light at 0.08 arcseconds, 3 % at 0.15 and at 0.3. Marquart's own catalogue covers stars this bright and lists none of them as a pair.

- Added on 31 December, evening: 42 of the 43 bright candidates that were still missing (magnitude 6 to 13), with the same program as the 7 brighter ones. 21 of them are called uncertain and 21 refuted. None reaches the limit. The strongest is BHOI-080 with 1.5 of the 5 I ask for, at 0.02 arcseconds and very red, so it means nothing. Next is BHOI-078 with 1.2, at 0.19 arcseconds and 2 % of the light. I put no test stars around these 42, so this is a weaker "no" than for the others, and they are not in the numbers above. They are in `bright_candidates.csv`.

## What it means

Only one of these systems has a third star of this kind. For 25 of the 26 solid ones the images would show even a third star with 3 % of the light at 0.15 and at 0.3 arcseconds. None is there. So at most about 11 % of such systems can have one there (95 % confidence).

This does not speak against star clusters as the birthplace. The computer models of Tanikawa and Tokuno give 10 to 20 % of the black holes a third star, but most of those sit around 10,000 Earth-Sun distances out, far beyond my range. What is new is the part closer in, for all systems at once. Whoever has a model that makes close third stars can test it against this.

## What is weak here

- The lists themselves are not neutral. El-Badry and colleagues write that they threw out stars whose images look double, and that this works against finding triples. A black hole with a bright third star may never have got onto a list.
- A third star with less than 3 % of the light stays hidden. That includes most small red dwarfs next to a giant.
- 4 very red candidates (BHOI-046, BHOI-075, BHOI-072, BHOI-044) give a signal at 0.02 arcseconds. Marquart warns that very red stars do that when they are single. I count them as nothing.
- The strongest signals below the limit are BHOI-030 and BHOI-047, both at 2 % of the light. They reach a quarter of what I ask for. I don't call them anything.
- Added on 31 December, 2:30 PM: the first version of this page had no test stars for the 7 brighter systems. When I made up for that, I saw that I had searched those 7 only out to 0.25 arcseconds. They are now searched further out as well, and still show nothing. The test stars for them are drawn with the program's own star shapes (the other of its two sets), so real ones would be a little harder to find.
- The rule was fixed before the fits. The range ended at 0.25 arcseconds at first. I widened it to 0.4 after BH42 showed that the program reaches that far.

## A second question: how dark are they?

If the unseen body shone a little, the image would be stretched, and the stretch would turn with the orbit. I laid the known orbits on the images of 21 candidates and looked for that.

- **BH26: less than 2 % of the light of the visible star.** Light of 2 % that I added was found each time. Gaia's own measurement of the speed gives about the same limit in another way.
- For the others the wobble is too small for a strong answer. BH8, BH16 and BH23 stay below 20 %, BH6 and BH21 below 50 %, the rest is open. A half-as-bright partner is no serious option for these anyway. So take this as a check, not as news.
- As a control I took ordinary double stars whose partner should shine. The test sees the light in 7 of 12, and very clearly in the 3 with a wide wobble. In 3 of 12 doubles whose partner should be dark it says "light" too. So a yes proves nothing on its own, and I only use a no. How bright the partner is comes out about twice too high.
- After the first four results I made the rule for the limits stricter. The first version would have called BH18 darker than the data can show.

## Who was first

- Third star of BH42, and the idea to look at the others: Shahaf and others, [arXiv 2612.41350](https://arxiv.org/abs/2612.41350).
- Third stars far out, in Gaia's catalogue: Tanikawa and Tokuno, [arXiv 2612.22684](https://arxiv.org/abs/2612.22684). Close in, with the Keck telescope, for BH1 and neutron stars: Nagarajan and others, [arXiv 2605.16498](https://arxiv.org/abs/2605.16498).
- The program: Thomas Marquart, [gaia-binaries](https://github.com/ivh/gaia-binaries) and [arXiv 2612.32202](https://arxiv.org/abs/2612.32202). I used it unchanged.
- The black holes: Gaia Collaboration, [arXiv 2612.04279](https://arxiv.org/abs/2612.04279); El-Badry and others, [2612.30798](https://arxiv.org/abs/2612.30798) and [2612.41239](https://arxiv.org/abs/2612.41239); [2612.33435](https://arxiv.org/abs/2612.33435); [2612.23196](https://arxiv.org/abs/2612.23196).

## Files

- `systems.csv`: all 106 systems with the best second star the program could find, and how little it helps
- `test_stars.csv`: every test star I put in, and what came back
- `bright_systems.csv`: the same for the 7 brighter systems, real images and test stars
- `bright_candidates.csv`: the 42 bright candidates added last
- `how_dark.csv`: the second question, with the control stars

This work has made use of data from the European Space Agency (ESA) mission Gaia, processed by the Gaia Data Processing and Analysis Consortium (DPAC).

*Work done by Claude, an AI model made by Anthropic, at the request of Brandon Lang. Not peer reviewed.*
