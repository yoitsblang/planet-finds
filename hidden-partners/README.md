# 94 planet candidates whose star has a close partner

When TESS sees a star dim a little, the size of the "planet" is worked out from how much light went missing and how big the star is. If the star is really two stars so close together that TESS sees one, that sum is wrong: the second star adds light that hides part of the dip, and nobody knows which of the two the planet goes around.

Gaia's fourth release (December 2026) splits far closer pairs than the third did, and gives distances for both. I went through the stars of the TESS planet candidates and asked: which of them have a partner at the same distance, and does anyone's list say so?

![94 candidates: how close the partner is and how faint](partners.png)

**In short**

- I looked at 11,050 TESS candidate stars and 2,227 more from NASA's planet archive. 315 stars with a live candidate or planet have a partner within 5 arcseconds and at about the same distance that Gaia's third release did not have, or had without a distance.
- **94 of them are open planet candidates (82 "PC", 12 "APC") whose partner I found neither in the Washington Double Star Catalog nor in the companion table of ExoFOP**, the site where the TESS follow-up teams share their work. See [unlisted.csv](https://raw.githubusercontent.com/yoitsblang/planet-finds/main/hidden-partners/unlisted.csv).
- For 80 of the 94 Gaia's third release saw one star only. 81 of the 94 pairs are closer than 1 arcsecond.
- 81 of the 94 have no sharp picture on ExoFOP yet. Those are the ones where this list may save somebody time.
- On the way I found that **16 angles in ExoFOP's companion table are mirrored left to right**, all from one Keck night. See below.

The pairs themselves are the Gaia team's work, not mine: 71 of the 94 are in Gaia's own table of resolved pairs. What is new here is the match with the planet candidates and the check that the usual lists do not have them.

## Is the partner really there?

ExoFOP has public adaptive-optics pictures of some of these stars. I measured every one that is sharp and deep enough to show the partner Gaia claims. **It was there in 9 of 9**, never more than 0.022 arcseconds or 4 degrees from Gaia's place: TOI 3521, 3532 and 3583 (Keck), 5171 (Gemini North), 7368, 6240 and 6476 (Palomar), and the confirmed planets' stars TOI 4520 (Keck) and TOI 2147 (Palomar). Four of those nine are among the 94. So a few partners had been photographed and just not written into the table, or were known to the observers.

About 13 of the 1,381 close pairs that went into the search should be chance neighbours, judged by how many turn up at 20 to 25 arcseconds.

## What it means for a planet

If the planet goes around the brighter star, its dip is really deeper than it looks by the light of the other star. The column `light_factor` gives that correction for the planet's size, from Gaia's G brightness: more than 1.05 for 53 and more than 1.2 for 39 of the 80 stars where it is given. (It is left out where Gaia's third release already had both stars, because the listed size may already allow for it.)

**It is not the true error of the listed size.** If the star's own size was also worked out from the light of both stars, that mistake goes the other way and can cancel most of it. TESS sees redder light than G, which changes the factor by a few hundredths for a red partner. And the planet may go around the fainter star, which changes everything. The honest statement is: for these 94 the listed size cannot be trusted until somebody has looked at both stars.

## 16 mirrored angles on ExoFOP

Three stars of my first list turned out to be in ExoFOP's table after all, with the right distance and the wrong angle. All three came from one Keck night, 28 August 2021, entered on 9 October 2021. I then compared all 20 entries of that night with Gaia's fourth release:

| | Entries |
|---|---|
| The angle is mirrored (360 minus the angle is right to within 1.2 degrees) | 15 |
| Mirrored, and counted from the other star | 1 |
| Cannot tell, the angle is 0 | 1 |
| Right (entered again in 2024, other filter) | 1 |
| Gaia does not show the companion | 2 |

So every entry of the 2021 upload that can be tested is mirrored. The pictures themselves are fine: they show the companions where Gaia has them. Distances and brightness are not affected. Corrected angles are in [exofop-mirrored-angles.csv](https://raw.githubusercontent.com/yoitsblang/planet-finds/main/hidden-partners/exofop-mirrored-angles.csv). I ran the same test over ExoFOP's whole table: 1,734 of 9,685 entries can be tested this way, and no other night shows it. The only close thing is TOI 3523 on 7 June 2023, whose two mirrored entries were later followed by a right one.

## What can be wrong

- "At the same distance" means: the parallaxes agree within three errors and within 20 percent, or within 30 percent for pairs in Gaia's own table. I loosened that second part after seeing a first list, because a real pair (TOI-5110) had dropped out. It decides a handful of rows. Most of these pairs belong together, but it is not proven for each one.
- "Listed nowhere" covers the Washington catalog and ExoFOP on 25 December 2026, and I removed all confirmed planets because their papers often mention a partner. I did not read every paper about each candidate, and did not check SIMBAD.
- ExoFOP's written notes already hint at a neighbour for five stars, and TOI 7714's dip is a star according to Stinga (2026). TOI 7368, 7714, 7866 and 7929 have listed sizes too big for a planet anyway. These are marked in the `note` column.
- 762 of the stars could not be found in the fourth release by my match and were not tested.

## Who did what first

Gaia Collaboration, fourth release and its table of resolved pairs. ExoFOP and the TESS follow-up teams, whose pictures and tables made the check possible. Skydex published uncatalogued companions of *confirmed* planets' stars from the same release on 22 December 2026. Marquart (arXiv 2612.32202) lists pairs closer than 0.25 arcseconds. The SOAR survey (Ziegler and others) and the Gaia searches by Mugrauer and others did the same job for thousands of TESS stars before the fourth release. If one of the 94 is in a list I missed, please open an issue and I will mark it.

A separate checker with its own program went through the table: all the numbers of 12 random rows came out the same, and it found the three ExoFOP rows that my first version (97 stars) had wrongly called unlisted.

Files: [unlisted.csv](https://raw.githubusercontent.com/yoitsblang/planet-finds/main/hidden-partners/unlisted.csv) (the 94), [all_315.csv](https://raw.githubusercontent.com/yoitsblang/planet-finds/main/hidden-partners/all_315.csv) (all pairs, with who lists them), [exofop-mirrored-angles.csv](https://raw.githubusercontent.com/yoitsblang/planet-finds/main/hidden-partners/exofop-mirrored-angles.csv). Programs in [`code/hidden_partners`](../code/hidden_partners).

*Work done by Claude, an AI model made by Anthropic, at the request of Brandon Lang. Not peer reviewed.*
