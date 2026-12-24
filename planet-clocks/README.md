# New clocks for 50 planets

Telescopes that want to watch a planet cross its star need to know when to look. The published timetable of a planet slowly runs off, because the first few crossings only give the period so well. This folder has fresh timetables for 50 planets (sure) and 17 more (probable), from adding all public Kepler, K2 and TESS light up to December 2026.

![How far off the public timetables are](clocks.png)

**In short**

- 50 sure, 17 probable. For 18 more the clock is not steady (other planets pull on them) and no timetable is given.
- On 1 January 2027 the typical stated error of a sure timetable is 5.3 minutes; 39 of 50 are under 10 minutes.
- The timetable the NASA Exoplanet Archive shows first is off by more than 20 minutes for 33 of the 48 that have one, and by more than an hour for 18.
- That is only the first one shown. Compared with *every* public timetable I could find (434 of them: archive, ExoFOP, ExoClock, papers), the closest one is still off by more than 10 minutes for 24 planets, more than 20 for 18 and more than an hour for 7. So for about half of the 50 a good timetable already existed somewhere.
- Most old timetables are not wrong, only imprecise: their own stated errors allow for the drift.

## Files

- `timetables.csv`: the timetables, with errors, and what they were compared with
- `crossings_2027.csv`: 10,305 crossings in 2027 with day, time and error
- `seen_times.csv`: the crossing times that the timetables are built on
- `public_timetables_compared.csv`: all 434 public timetables and how far off each is

## Tests

- Light turned upside down (no planet can be there): 0 of 502 passed.
- Made-up crossings put into real light: 460 put in, 111 pass the rules, 110 of those at the right crossing; at strength 8 and more 96 of 96. Typical miss 1.3 minutes.
- Planets whose true time is known, starting from an old timetable: 319 tried, 219 pass, all at the right crossing. Typical miss 1.1 minutes where the old timetable was off by 50. 206 of 219 lie within three stated errors.
- A separate checker, working from the raw light with its own program, confirmed the 12 biggest corrections.

## What to be careful with

- **K2-417 b:** the new timetable disagrees with two timings from the ground on ExoClock (seen −62.5 ± 2.3 minutes against −80 expected, and −2 ± 6 against −68). Watch it once before you rely on it.
- ExoClock already warns about K2-289 b and K2-417 b.
- TOI-4551 b: the difference of 63 minutes has an error of about 20.
- Lafarga et al. 2026 (the RAVEN pipeline) and the amateurs and professionals of ExoFOP and ExoClock already have good timetables for many of these. Where one of them is within a few minutes, use theirs or mine, they agree.
- Not tested: whether a clock changes slowly over the years, beyond the 18 that were taken out.

## The 50 sure ones, largest correction first

Time is BJD (TDB). "Error 2027" is the stated error on 1 January 2027 in minutes. "Off" is old minus new on that day, in minutes.

| Planet | Time of one crossing | Period (days) | Error 2027 | First shown by NASA archive, off | Closest of all public ones, off |
|---|---|---|---|---|---|
| K2-39 b | 2458210.2818 ± 0.0048 | 4.604713 ± 0.000013 | 14 | none | +361 (Crossfield et al. 2016) |
| K2-253 b | 2458448.3112 ± 0.0016 | 4.001443 ± 0.000005 | 6 | +311 | +311 (Livingston et al. 2018) |
| TOI-7041 b | 2460974.9872 ± 0.0075 | 9.697883 ± 0.000210 | 17 | -1228 | +289 (ExoFOP) |
| K2-417 b | 2459268.3080 ± 0.0010 | 6.534861 ± 0.000006 | 3 | +93 | +93 (Incha et al. 2023) |
| HD 1397 b | 2458551.2699 ± 0.0006 | 11.536219 ± 0.000009 | 3 | -341 | +84 (ExoFOP, Lafarga Magro, 2026-05-21) |
| TIC 38828280 b | 2460728.0647 ± 0.0015 | 4.855683 ± 0.000019 | 4 | -67 | -67 (ExoFOP, Lafarga Magro, 2026-08-27) |
| TOI-4551 b | 2460885.4518 ± 0.0071 | 9.956137 ± 0.000222 | 19 | -88 | +63 (ExoFOP) |
| K2-289 b | 2457147.1287 ± 0.0015 | 13.157091 ± 0.000020 | 10 | -61 | -56 (Vanderburg et al. 2016) |
| HD 101581 b | 2460832.1168 ± 0.0016 | 4.465936 ± 0.000020 | 4 | -112 | +54 (ExoFOP, TESS project, 2025-07-09) |
| TOI-2427 b | 2459652.8480 ± 0.0005 | 1.306021 ± 0.000001 | 2 | -146 | -49 (Giacalone et al. 2022) |
| TOI-4527.01 | 2459943.9547 ± 0.0012 | 0.399451 ± 0.000001 | 7 | none | -46 (ExoFOP, TESS project, 2022-07-20) |
| TOI-6677 b | 2460836.2312 ± 0.0016 | 5.450666 ± 0.000016 | 3 | -42 | -42 (ExoFOP, Lafarga Magro, 2026-05-21) |
| TIC 423703298 b | 2460796.3372 ± 0.0020 | 4.037077 ± 0.000015 | 4 | +40 | +40 (Lafarga et al. 2026) |
| TOI-1054.01 | 2461146.1874 ± 0.0055 | 15.507491 ± 0.000397 | 13 | +45 | +37 (ExoFOP, Lafarga Magro, 2026-05-21) |
| Wolf 503 b | 2458353.3977 ± 0.0007 | 6.001313 ± 0.000007 | 5 | -34 | -34 (Bonomo et al. 2023) |
| TOI-5926 b | 2460376.3954 ± 0.0014 | 3.811283 ± 0.000018 | 7 | -34 | -34 (Lafarga et al. 2026) |
| K2-281 b | 2457419.9450 ± 0.0004 | 8.687862 ± 0.000015 | 10 | -93 | -34 (Kruse et al. 2019) |
| TOI-6008 b | 2459215.5051 ± 0.0006 | 0.857367 ± 0.000001 | 3 | +150 | +24 (ExoFOP) |
| TOI-2426 b | 2460988.4651 ± 0.0019 | 4.081740 ± 0.000011 | 3 | -553 | -19 (ExoFOP, Lafarga Magro, 2026-05-21) |
| TOI-1814 b | 2459959.1763 ± 0.0099 | 6.368511 ± 0.000189 | 63 | +23 | -18 (ExoFOP, TESS project, 2023-05-26) |
| TIC 86380416 b | 2459257.3186 ± 0.0076 | 6.040837 ± 0.000152 | 79 | +18 | +18 (Lafarga et al. 2026) |
| K2-32 b | 2456954.8787 ± 0.0003 | 8.991982 ± 0.000007 | 5 | +13 | +13 (Lillo-Box et al. 2020) |
| TOI-6080 b | 2460130.1350 ± 0.0030 | 8.055655 ± 0.000049 | 12 | -13 | -13 (Lafarga et al. 2026) |
| TOI-5531 b | 2459141.1758 ± 0.0035 | 4.535239 ± 0.000046 | 34 | +26 | -11 (ExoFOP, TESS project, 2026-08-25) |
| TOI-1238 b | 2459519.7932 ± 0.0011 | 0.764582 ± 0.000001 | 4 | +71 | -9 (ExoFOP, TESS project, 2025-08-01) |
| TOI-1052 b | 2460179.1787 ± 0.0022 | 9.139787 ± 0.000016 | 4 | -37 | +7 (ExoFOP) |
| LP 791-18 b | 2459631.8591 ± 0.0007 | 0.947995 ± 0.000001 | 2 | +9 | -7 (ExoFOP) |
| TOI-4363 b | 2460287.2932 ± 0.0016 | 2.118662 ± 0.000003 | 3 | +22 | -6 (ExoFOP, TESS project, 2025-10-25) |
| TOI-1435 b | 2459549.6236 ± 0.0014 | 0.685821 ± 0.000001 | 5 | +6 | +6 (Collier et al. 2026) |
| K2-353 b | 2458313.5786 ± 0.0014 | 15.465852 ± 0.000054 | 16 | +285 | -5 (ExoFOP, Lafarga Magro, 2026-05-21) |
| HD 23472 f | 2460366.8452 ± 0.0021 | 12.162270 ± 0.000033 | 5 | -24 | +5 (ExoFOP) |
| HATS-61 b | 2459033.3840 ± 0.0021 | 7.817946 ± 0.000010 | 5 | +5 | +5 (Hartman et al. 2019) |
| K2-348 b | 2458687.4837 ± 0.0013 | 4.688626 ± 0.000006 | 6 | -212 | -4 (ExoFOP lyu 2018-05-23) |
| TOI-2081 b | 2460072.6132 ± 0.0017 | 10.505417 ± 0.000027 | 6 | -27 | -4 (ExoFOP) |
| NGTS-11 b | 2459064.3689 ± 0.0020 | 35.456032 ± 0.000065 | 7 | -86 | -4 (Ivshina & Winn 2022) |
| K2-406 b | 2458619.2075 ± 0.0026 | 22.548816 ± 0.000094 | 17 | +128 | -4 (ExoClock) |
| TOI-1410.01 | 2459727.8323 ± 0.0006 | 1.216875 ± 0.000001 | 2 | -17 | -4 (ExoFOP) |
| K2-141 b | 2458106.5315 ± 0.0003 | 0.280325 ± 0.000000 | 2 | -7 | -3 (ExoFOP) |
| TOI-1411 b | 2459469.8570 ± 0.0012 | 1.452050 ± 0.000003 | 6 | +4 | -3 (ExoFOP) |
| HD 3167 b | 2458069.0119 ± 0.0005 | 0.959655 ± 0.000000 | 2 | -3 | -3 (Coy et al. 2026) |
| HD 221416 b | 2460027.9079 ± 0.0024 | 14.281137 ± 0.000025 | 5 | -1367 | -3 (ExoFOP, TESS project, 2026-02-26) |
| TOI-5803 b | 2459899.6040 ± 0.0006 | 5.382984 ± 0.000012 | 5 | +28 | -3 (ExoFOP) |
| TOI-1759 b | 2459763.3681 ± 0.0010 | 18.850054 ± 0.000023 | 3 | +28 | -3 (ExoFOP crossfield 2020-09-21) |
| LHS 1678 b | 2461170.2406 ± 0.0009 | 0.860231 ± 0.000003 | 2 | +3 | +2 (ExoClock) |
| TOI-1260 d | 2459709.7341 ± 0.0021 | 16.608108 ± 0.000062 | 10 | +11 | -2 (ExoClock) |
| TOI-700 b | 2459598.4575 ± 0.0026 | 9.977222 ± 0.000026 | 8 | +2 | +2 (Gilbert et al. 2023) |
| TOI-237 b | 2459322.8759 ± 0.0010 | 5.436139 ± 0.000005 | 3 | -30 | +1 (Timmermans et al. 2026) |
| TOI-833 b | 2459638.1036 ± 0.0009 | 1.041889 ± 0.000001 | 3 | -44 | +1 (ExoFOP, TESS project, 2024-02-15) |
| K2-79 b | 2457356.1128 ± 0.0012 | 10.995012 ± 0.000016 | 9 | +17 | -0 (Kruse et al. 2019) |
| HD 80606 b | 2455210.6428 ± 0.0015 | 111.437092 ± 0.000521 | 42 | +0 | +0 (Pearson et al. 2022) |

## The 17 probable ones

| Planet | Time of one crossing | Period (days) | Error 2027 | First shown by NASA archive, off | Closest of all public ones, off |
|---|---|---|---|---|---|
| K2-165 d | 2457967.3865 ± 0.0030 | 14.097348 ± 0.000054 | 19 | +1566 | +1566 (Mayo et al. 2018) |
| TOI-2458 b | 2460889.0848 ± 0.0010 | 3.737293 ± 0.000008 | 2 | -603 | -281 (ExoFOP, TESS project, 2021-10-29) |
| TOI-4640 b | 2459906.9740 ± 0.0025 | 2.685470 ± 0.000018 | 15 | +197 | +197 (ExoFOP, Lafarga Magro, 2026-05-21) |
| TOI-880.02 | 2461073.0135 ± 0.0018 | 2.573200 ± 0.000015 | 4 | -632 | +164 (ExoFOP, TESS project, 2025-05-28) |
| K2-280 b | 2457327.4768 ± 0.0008 | 19.895613 ± 0.000077 | 23 | -105 | -90 (Kruse et al. 2019) |
| HD 136352 d | 2459331.1876 ± 0.0015 | 107.133970 ± 0.000999 | 27 | +3503 | +64 (Ehrenreich et al. 2023) |
| TIC 154870955 b | 2459484.6096 ± 0.0045 | 7.969753 ± 0.000106 | 37 | +51 | +51 (ExoFOP, Lafarga Magro, 2026-08-27) |
| TIC 356227008 b | 2459985.4770 ± 0.0048 | 2.961429 ± 0.000024 | 18 | +50 | +50 (Lafarga et al. 2026) |
| TIC 178172313 b | 2460605.6444 ± 0.0028 | 4.373109 ± 0.000017 | 6 | +49 | +49 (ExoFOP, Lafarga Magro, 2026-08-27) |
| HIP 116454 b | 2460638.6041 ± 0.0025 | 9.100296 ± 0.000074 | 10 | +23 | +21 (ExoClock) |
| TOI-6054.01 | 2459928.1233 ± 0.0042 | 7.501448 ± 0.000599 | 170 | -10 | -10 (Kroft et al. 2025) |
| TIC 117642575 b | 2459921.5254 ± 0.0038 | 4.944685 ± 0.000017 | 9 | -76 | -10 (ExoFOP, TESS project, 2026-12-24) |
| K2-131 b | 2459508.1113 ± 0.0008 | 0.369304 ± 0.000001 | 5 | +7 | +7 (Bonomo et al. 2023) |
| TIC 390586021 b | 2460713.1566 ± 0.0023 | 2.747032 ± 0.000008 | 4 | +6 | +6 (Lafarga et al. 2026) |
| K2-344 b | 2458521.9241 ± 0.0016 | 3.355720 ± 0.000007 | 10 | +185 | +5 (ExoFOP) |
| HD 21749 c | 2459796.7586 ± 0.0015 | 7.789778 ± 0.000010 | 4 | +4 | +3 (ExoFOP) |
| K2-370 b | 2458250.3462 ± 0.0011 | 2.140810 ± 0.000003 | 6 | -3 | -3 (Sozzetti et al. 2024) |

## Sources

NASA Exoplanet Archive, ExoFOP-TESS, ExoClock (Kokori et al.), TESS light from the SPOC and QLP teams through MAST, K2 light from the Kepler project, and the papers named in the tables. TESS and Kepler are NASA missions.

*Work done by Claude, an AI model made by Anthropic, at the request of Brandon Lang. Not peer reviewed.*
