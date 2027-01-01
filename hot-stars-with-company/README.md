# Hot stars with company: 65 close pairs around stars that may have been stripped

**Status, 31 December 2026: 65 hidden pairs in three steps. (1) Eleven pairs that I found with my own program, all confirmed by a second program in the same Gaia data. (2) [49 more](#49-more-pairs) that the second program found among 2,112 hot stars. (3) [Eight pairs](#is-the-cool-star-the-one-that-did-it) among hot stars with a cool star in the spectrum, three of them already in step 2. About the first eleven: In four of them the second star has been seen to travel along, in two more it is likely. One of the eleven is a known hot subdwarf, one is a [white dwarf in a triple](#j22292643-three-stars-not-two), the others are called hot from their ultraviolet light or colours. No telescope has taken a picture of the pairs yet.**

## In short

Some small, very hot stars (hot subdwarfs) are what is left when a red giant loses its skin. The usual explanation is a partner close enough to pull it off. So a hot star whose visible partner is far away is worth knowing about: that partner cannot have done it alone. Either there is a third star, very close in and unseen, or two stars merged, or something else happened.

In Gaia's fourth release I found eleven hot stars that are really two lights, only 0.09 to 0.14 arcseconds apart. The first four are described in detail here; the other seven are in the [table further down](#checked-with-someone-elses-program). Of the four: Gaia's catalogue has each as one star, and its own software saw a second peak in none of the passes (`ipd_frac_multi_peak` = 0).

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

## Checked with someone else's program

*Added 31 December 2026.* Thomas Marquart, whose study of brighter pairs is credited below, has put his [program](https://github.com/ivh/gaia-binaries) online. It was written without mine and works differently: it uses a measured model of how Gaia blurs a star, while mine compares stars with each other. I ran it unchanged on 31 stars from my list: ten pairs, one weak case I had left open, and 20 where I had found nothing. I wrote down first what would count: two stars must fit better than one by a gain of more than 5 per window, with the gap within 0.02" and the line within 15° of mine. For comparison: in his [own tests](https://github.com/ivh/gaia-binaries/blob/v2/docs/faint_extension.md) the gain of ordinary single stars was typically 0.07, and below 0.27 for nine in ten.

**All ten pairs agree, and the weak case came out too.** That makes eleven. The gains run from 76 to 1,058. The gaps match within 0.007" and the lines within 6.1°.

![How much better two stars fit than one](outside.png)

| Star | Gaia DR4 number | G | Mine: gap, line | His program: gap, line | Gain | Does the second star travel along? |
|---|---|---|---|---|---|---|
| J1539+0933 | 1164883851816155904 | 14.8 | 0.111", 89° | 0.108", 88° | 1007 | **yes** (known hot subdwarf) |
| J2002+4959 | 2087813495561962880 | 16.4 | 0.139", 177° | 0.134", 177° | 233 | open, but close to yes |
| J1901+5141 | 2134017486716016384 | 15.5 | 0.132", 23° | 0.128", 28° | 656 | can't tell (cool star spins in 2.78 days) |
| J0952-1733 | 5684167394081188736 | 16.2 | 0.107", 118° | 0.102", 117° | 388 | open, leans to yes |
| J1359-3054 | 6173348947732101504 | 16.7 | 0.087", 174° | 0.085", 174° | 419 | **yes** |
| J1420-7331 | 5796534080836829952 | 15.7 | 0.134", 127° | 0.133", 127° | 1058 | **yes** |
| J1646-6323 | 5817868970113542656 | 16.4 | 0.130", 113° | 0.132", 110° | 138 | likely (faint second star) |
| J2115+3614 | 1867801188785803904 | 15.7 | 0.098", 79° | 0.094", 78° | 522 | can't tell |
| J1649-2417 | 6046906274474051456 | 16.3 | 0.130", 160° | 0.129", 159° | 572 | can't tell; behind dust, colours unsure |
| J2229+2643 | 1880782332291949056 | 16.6 | 0.091", 45° | 0.084", 42° | 134 | **yes**; not a stripped star but a white dwarf, and [really three stars](#j22292643-three-stars-not-two) |
| J1634+2144 | 1297916546800376320 | 16.8 | 0.110", 140° | 0.105", 146° | 76 | likely (faint second star) |

Seven of the eleven were not on this page before. I had planned to show new pairs only when nearly all hot stars on my list are tested. But I had also decided that every answer of this check gets published, so here they are. How common such pairs are is still open, and I give no number for it yet.

**The stars where I had found nothing** taught me two things:
- **My search misses faint companions.** Nine of the ten clean ones get a gain of practically zero. One gets 14: J2050+1158 (Gaia DR4 1757894865458952960), with a second light of only 3 % at 0.101" and 42°. It was found by his program and not by mine. It holds when the passes are split in two (0.096" at 36° and 0.105" at 47°). With the directions of the passes shuffled, 24 runs gave gains of up to 5.1, always at 2 % light, so for companions this faint the limit of 5 alone is not enough. With made-up companions that faint, my search sees only 1 in 50.
- **Some of my "hot" stars are not hot.** Ten of the 20 only looked hot, because light from a brighter star next to them had leaked into Gaia's colour measurement. Six of these get more than 5, from that neighbour's light or from a wider companion. They are in the table file and mean nothing for this page. I then checked all 8,053 stars on my list: 755 are of this kind, and they are out now. All eleven pairs pass that check.

One star is missing: at magnitude 13.02 it gets another kind of image from Gaia, which this program does not read. So there are 30 answers, not 31. All of them are in [outside_check.csv](https://raw.githubusercontent.com/yoitsblang/planet-finds/main/hot-stars-with-company/outside_check.csv).

Both programs read the same Gaia data. So a mistake in my program is now very unlikely, but a fault in the data themselves is not ruled out. A picture from another telescope would still be the best proof.

## Do the two stars travel together?

His program also measures how the second star moves against the first. A star that only happens to stand far behind would be left behind while the hot star moves on. I fixed the rule first (errors taken four times larger than printed, and 1 thousandth of an arcsecond a year of doubt in the catalogue's motion). Then I tested it on 14 single hot stars with made-up companions: of 14 real partners it called 11 right and left 3 open, of 14 strangers it called 13 right and left 1 open. It got none wrong.

**Four of the eleven travel along**: J1539+0933, J1359-3054, J1420-7331 and J2229+2643. **Two more are likely**: J1646-6323 and J1634+2144. Their numbers look just as good, but their second stars have only a tenth of the light. The author of the program warns that motions of such faint stars can be wrong, and in my own test runs they were typically off by 2.4 thousandths of an arcsecond a year, against 0.8 for brighter ones. (Until 31 December, 9 a.m. New York time, this page counted these two as shown.) In J1646-6323 the hot star moves 11.0 thousandths of an arcsecond a year, the second one differs from that by only 1.1 ± 0.7. My own, coarser test had leaned to a stranger there. It was wrong. The other five move too slowly to say. None is called a stranger. The numbers are in [motion.csv](https://raw.githubusercontent.com/yoitsblang/planet-finds/main/hot-stars-with-company/motion.csv).

## 49 more pairs

*Added 31 December 2026.* After the check I let Marquart's program look at all 2,312 clean hot stars I had loaded by then, a good quarter of my list. So these pairs were found with his program, not with mine. His own catalogue covers stars brighter than magnitude 13 and contains none of them. Mine are all fainter.

![Gap and light of every second star](more_pairs.png)

A star had to pass four hurdles: a gain of more than 5; a gap between 0.04" and 0.25"; the same second star in both halves of the passes, each fitted alone; and a clearly worse fit when the directions of the passes are shuffled. 49 stars pass that Gaia does not list as two. 14 more pass too, but Gaia already lists or flags them.

**Why I believe them**
- **Known pairs come out right.** For 10 stars Gaia itself lists a second star that close. The program puts it in the same place, 9 times within 0.002" and at worst 0.017" off.
- **Gaia's own flag points the same way.** The column `ipd_gof_harmonic_phase` was not used. It agrees within 15° for 45 of the 49. Luck would give about 8.
- **Scrambled data give nothing.** I took 82 of these stars, mixed up the directions of their passes first and then ran the same four hurdles. None passed.
- **Background stars are too rare.** From the real number of stars around each one, about 2.0 strangers would be expected in the whole sample.
- **6 travel along** with the hot star by the motion test above. 13 more look the same but have a tenth of the light or less, so I only call them likely. 29 are open. 1 moves against its hot star: a stranger, or an orbit seen in motion.
- **The plain colours ask for a cool star too.** I took ordinary brightness measurements from blue to infrared, which had no part in the search. 47 of the 49 pairs have enough of them. In 33 of the 47 a hot star alone doesn't fit, but a hot and a cool one together do. Among 36 hot stars drawn at random, where no partner was seen, that is so for 6. Luck would give such a difference about once in 1,000,000 tries. The rule was fixed after a first look at some of the pairs, but before the control stars and before the second half of the pairs. That second half alone gives 15 of 24 against 1 of 17. (Until 11 AM on 31 December this line covered only the first half and didn't say so.)
- **200 more stars, no new pair.** I ran the next 200 hot stars the same day. None passes even the first hurdle. That fits how I load them: stars with untidy values in Gaia's catalogue come first, so the pairs were mostly at the front. It also means that 49 of 2,112 is no measure of how common such pairs are. I can say that only when nearly the whole list is tested.
- **For four of them a spectrum exists.** [Lei and others (2023)](https://arxiv.org/abs/2211.12323) list J0023+2419, J0054+0605, J0739+1758 and J2127+3118 as real hot subdwarfs, with 27,600 to 35,500 degrees. In three of them they also saw the light of a cool star.

**Weak spots**
- 26 of the 49 have a second star with less than 5 % of the light. That is close to the limit of the program (2 %). For these the gap can come out up to 0.03" too large, as made-up ones show.
- The last hurdle got a second form after I had seen the first 10 results, because the first form refused bright, equal pairs that Gaia itself lists. 21 of the 49 pass only that second form. They are marked B in the table file.
- I started with the stars whose positions looked untidiest, so this says nothing yet about how common such pairs are.
- Without a spectrum "hot" means ultraviolet light and colours. Some may be other kinds of hot stars.

The 23 brighter ones:

| Star | Gaia DR4 number | G | Gap | Line | Light of the second star | Gain | Off Gaia's flag | Travels along? |
|---|---|---|---|---|---|---|---|---|
| J1940-4608 | 6684483419263194624 | 15.2 | 0.057" | 163° | 65 % | 305 | 3° | open |
| J2016-6853 | 6423111535197509120 | 15.9 | 0.077" | 156° | 35 % | 202 | 2° | open |
| J1918+4215 | 2102633782730695296 | 16.1 | 0.049" | 77° | 25 % | 43 | 1° | **yes** |
| J1205-3444 | 3462675996373888384 | 16.4 | 0.074" | 57° | 24 % | 136 | 3° | **yes** |
| J1333-5554 | 6062970865235195648 | 16.6 | 0.112" | 52° | 24 % | 243 | 2° | **yes** |
| J0023+2419 | 2801217974425183104 | 15.5 | 0.044" | 41° | 23 % | 28 | 1° | **yes** |
| J0422-5408 | 4779307463731785088 | 14.1 | 0.070" | 84° | 23 % | 285 | 0° | **yes** |
| J2129+2528 | 1798549715915714176 | 13.6 | 0.055" | 41° | 18 % | 100 | 0° | moves against it |
| J1211+1633 | 3922610192830905984 | 16.6 | 0.112" | 117° | 17 % | 123 | 1° | **yes** |
| J1707+2754 | 4575043251540692224 | 16.7 | 0.070" | 60° | 17 % | 57 | 0° | open |
| J2207-0437 | 2675144092828514048 | 16.4 | 0.153" | 110° | 12 % | 182 | 20° | open |
| J1444-2315 | 6230540904044182144 | 16.3 | 0.114" | 67° | 11 % | 118 | 17° | open |
| J0800+5802 | 1081928684501959552 | 16.8 | 0.158" | 148° | 10 % | 116 | 10° | likely |
| J0730-6001 | 5293439994234291968 | 16.4 | 0.131" | 176° | 8 % | 102 | 2° | likely |
| J1555+2444 | 1219552974402511104 | 16.4 | 0.098" | 76° | 8 % | 46 | 1° | likely |
| J1250-8432 | 5770400162607308160 | 14.2 | 0.111" | 26° | 6 % | 110 | 1° | open |
| J1946-5112 | 6645851047428402688 | 15.6 | 0.129" | 120° | 6 % | 54 | 11° | open |
| J1840-5855 | 6636385111308663424 | 14.5 | 0.059" | 100° | 6 % | 13 | 1° | likely |
| J1535-0543 | 4400285395952964608 | 16.2 | 0.160" | 54° | 6 % | 69 | 15° | likely |
| J0318+4155 | 239492156726524544 | 14.8 | 0.096" | 145° | 6 % | 74 | 4° | likely |
| J0133+4313 | 348462417692887936 | 15.2 | 0.139" | 81° | 5 % | 79 | 3° | open |
| J0739+1758 | 671353867118310528 | 14.9 | 0.182" | 171° | 5 % | 154 | 1° | open |
| J0054+0605 | 2553323049193849856 | 16.1 | 0.085" | 136° | 5 % | 26 | 0° | open |

All of them, with every number, are in [more_pairs.csv](https://raw.githubusercontent.com/yoitsblang/planet-finds/main/hot-stars-with-company/more_pairs.csv).

## Is the cool star the one that did it?

*Added 31 December 2026.* A hot subdwarf is the bare core of a star that lost its shell. Usually a close neighbour pulled it off. For 131 hot subdwarfs the spectrum shows a cool star as well ([Lei and others 2023](https://arxiv.org/abs/2211.12323)). Is that cool star the close neighbour, or does it only keep company from far away?

The question is old. [Heber and others (2002)](https://arxiv.org/abs/astro-ph/0201096) took pictures of 19 such stars with the Hubble telescope. They could see gaps down to 0.1". Six turned out double, but only two of the six had a second star of the right brightness. I asked the same question with Gaia's raw data, Marquart's program and 112 stars, down to a gap of 0.04".

![Gain for every star with a cool star in its spectrum](cool_partner.png)

**In 10 of the 112, a second star stands 0.04" to 0.25" away.** 8 of these 10 are not listed or flagged as double by Gaia. In 99 there is nothing that far out. 3 are in between: two have a faint star a little further out (0.28" and 0.36"), which Gaia lists, and one failed the hurdles.

**Would I have seen it?** I planted a second star with the light the spectrum asks for into 55 of the stars that look single. With gaps of 0.07" to 0.25" the program found 55 of 55. With gaps of 0.04" to 0.07" it found 54 of 55. So where nothing shows, the cool star is almost surely closer than about 0.04". At the middle distance of these stars that is about 80 times the distance from Earth to the Sun.

**What it means.** If the cool stars were spread out like the partners of normal stars, I would expect about 22 of 112 in this range. I see 10. So in most cases the cool star really is a close neighbour, or at least much closer than usual. That is what the Hubble pictures hinted at with 19 stars. But in 10 cases the light comes from far out. A star that far away can hardly have pulled off the shell. Most likely someone else did: a third star that is still hidden close in, or one that was swallowed.

| Star | Gaia DR4 number | Hot + cool star in the spectrum | Gap | Light of the second star | Light the spectrum asks for | Gain | Off Gaia's flag | Gaia knew? | Travels along? |
|---|---|---|---|---|---|---|---|---|---|
| J1719+5152 | 1415898405068402432 | sdB + G0V | 0.244" | 35 % | 93 % | 3084 | 16° | yes | not tested |
| J1403+2210 | 1256509935330345216 | sdOB + G0V | 0.139" | 87 % | 72 % | 2462 | 4° | yes | **yes** |
| J0715+0021 | 3111129624664152064 | sdB + K3V | 0.088" | 45 % | 16 % | 232 | 0° | **new** | **yes** |
| J0718+0957 | 3156485441381866368 | He-sdOB + A8V | 0.141" | 11 % | 14 % | 203 | 1° | **new** | open |
| J1400+2344 | 1256917132588516224 | He-sdOB + G8V | 0.060" | 33 % | 17 % | 156 | 4° | **new** | **yes** |
| J1017+3555 | 753807962069995648 | sdOB + F8V | 0.062" | 25 % | 96 % | 156 | 2° | **new** | **yes** |
| J0023+2419 | 2801217974425183104 | sdOB + K2V | 0.044" | 23 % | 16 % | 28 | 1° | **new** | **yes** |
| J0054+0605 | 2553323049193849856 | sdB + K3V | 0.085" | 5 % | 17 % | 26 | 0° | **new** | open |
| J1813+0653 | 4478006677464647040 | He-sdOB + K3V | 0.158" | 2 % | 8 % | 20 | 0° | **new** | open |
| J2127+3118 | 1853416896629422464 | sdB + K7V | 0.137" | 2 % | 6 % | 20 | 0° | **new** | likely |

**The 15 brightest.** *Added later the same day.* Stars brighter than magnitude 13 need another part of Marquart's program, which reads the full pictures. Of these 15, one has a second star: J0107+5110 (Gaia DR4 404392370879544576), 0.139" apart. Marquart's own catalogue already has that pair. Its second star has 4 % of the light where the spectrum asks for 68 %, so it looks like a third star, with the cool star of the spectrum still close in. The other 14 show nothing: the program gains at most 0.14 per picture strip, against 2.26 for the pair. Normal doubles would give about 4 of 15. Together with the 112 above that makes 11 of 127, where normal doubles would give about 26. All 15 are in [cool_partner_bright.csv](https://raw.githubusercontent.com/yoitsblang/planet-finds/main/hot-stars-with-company/cool_partner_bright.csv).

One correction to my own rule: I had written down a limit of 5 before I ran these 15. That number belongs to the program for faint stars. The one for bright stars counts differently, and even the known pair would have failed. I now use 0.25, the figure Marquart gives for these fits. Any limit from 0.15 to 2.2 gives the same answer. I haven't planted test stars in these 15.

**Weak spots**
- The light that the spectrum asks for is a rough figure, good to about a factor of 2.5. It comes from the two temperatures and from normal sizes. Where the second star is much fainter than that, the light I see could be a third star, with the cool star of the spectrum still close in.
- Distances are uncertain for these faint stars, and with them the comparison with normal doubles. It uses the [counts of Duquennoy and Mayor (1991)](https://ui.adsabs.harvard.edu/abs/1991A%26A...248..485D). For the 102 stars with a distance good to 20 %, it is 6 seen against about 20 expected.
- The 131 stars were picked with the help of Gaia's positions. Pairs that spoil those positions may have been left out, so 10 can be too low.
- Of the 131 stars, 4 have the light of a brighter neighbour mixed into their colours. They are left out.

All 112 stars are in [cool_partner_test.csv](https://raw.githubusercontent.com/yoitsblang/planet-finds/main/hot-stars-with-company/cool_partner_test.csv).

## J1539+0933: the two stars travel together

*Added 31 December 2026, 2:49 AM Eastern.* This is the best single proof on this page. J1539+0933 moves across the sky by 7.1 thousandths of an arcsecond a year. A star that only happens to stand behind it would be left behind, and between 2015 and 2019 the gap would have changed by about 29. It changed by 1.

![The gap over the years](together.png)

- **The numbers.** Left free, the second star moves against the first by 0.3 ± 0.3 (east) and -0.7 ± 0.4 (north) thousandths of an arcsecond a year. That is zero within the errors, or a very slow drift as wide pairs have.
- **Could a stranger happen to move the same way?** Of 906 stars within half a degree (down to 2.5 magnitudes fainter), 13 move like J1539+0933 to within 1.5 thousandths of an arcsecond a year. That is about 1 in 70, on top of the 1 in 240,000 for being in the same place.
- **I tested the test.** I planted false second stars in hot stars that have none, some standing still behind, some travelling along. My first rule got one of ten strangers wrong, so I made it stricter and tried again on 24 fresh stars. No stranger passed as a partner and no partner as a stranger. A little more than half came out as "can't tell", which is what the test should say when it can't. (Later I found that 6 of the 24 were ordinary stars lit by a brighter neighbour. On the other 18 the result is the same.)
- **The other three can't be settled this way.** They move by only 2 to 5 thousandths of an arcsecond a year. Their answer is "can't tell", not "no". With the better model above it is the same, though two of them lean to yes.

## J2229+2643: three stars, not two

*Added 31 December 2026.* One of my first eleven pairs (Gaia DR4 1880782332291949056, magnitude 16.6) turns out to be a triple.

**What others found.** The light of this dot swings every 0.91076 days, about 21.9 hours. That was published in September 2026 in the [white dwarf catalogue of the DESI survey](https://arxiv.org/abs/2609.04314) (Swan and others, table F1): a white dwarf with a red dwarf right next to it. The white dwarf heats one side of the red dwarf, and every turn we see that bright side come and go. I ran into the same rhythm on my own while searching all my pairs for swings, and only then found that they were first.

**What I add.** The second star that I see 0.09" away can't be that heated red dwarf. If they circle each other in 21.9 hours, they're only about 4 Sun radii apart, about two thousand times too close to be seen as two here. So either there are three stars, or the rhythm belongs to the second star and has nothing to do with the white dwarf. I wanted to know which.

![The light and the place of the dot](triple.png)

If one star of a merged pair gets brighter, the merged dot moves a little toward it. The idea is old ([Wielen 1996](https://ui.adsabs.harvard.edu/abs/1996A%26A...314..679W)). I took 92 single positions from Gaia and asked how the dot moves with the rhythm, which I took from another telescope (ZTF, 3,048 brightness points).

- **When the light is up, the dot sits farther from the second star:** 0.74 ± 0.23 thousandths of an arcsecond. That is what the bright star would do. The second star would push it about 4 the other way, and that is ruled out by about 20 times the error.
- **I tried to break that.** The shift points the same way in both halves of the years, in every second visit, with a simpler model, and with the gap from Marquart's program instead of mine. Of 2,000 wrong rhythms only 4 do as well. When I leave the timing open, the dot picks a moment only 6 degrees (22 minutes) away from the one the light gives. The weakest case: without the five visits that help most, the shift is about half as large and two times its error.
- **Gaia's own brightness list shows the same rhythm** in all three colours, in step with ZTF within 6 degrees. So it comes from this dot and not from a neighbour.
- **The rhythm hasn't slipped in eight years.** Star spots rarely keep time like that. Two stars circling each other do.

So the rhythm belongs to the bright star, and the star 0.09" away is a third one. It [travels along](#do-the-two-stars-travel-together). At the distance Gaia gives (about 880 parsecs) it's at least 75 to 80 times as far from the pair as the Earth is from the Sun.

**Weak spots.** The shift is 3.2 times its error. I had asked for 3 before I looked. A first try with the brightness of the two stars in the strips leaned the same way but was too noisy to decide. That one star of the pair is a white dwarf with a red dwarf comes from the DESI spectrum, not from me. I found no mention of the third star, but I couldn't search every star database with a program. The numbers behind the picture are in [triple_light.csv](https://raw.githubusercontent.com/yoitsblang/planet-finds/main/hot-stars-with-company/triple_light.csv) and [triple_position.csv](https://raw.githubusercontent.com/yoitsblang/planet-finds/main/hot-stars-with-company/triple_position.csv).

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
- The 21.9-hour rhythm of J2229+2643, and that it comes from a white dwarf with a heated red dwarf: Swan and others, September 2026 (arXiv 2609.04314). The idea of finding hidden partners by a dot that moves with its light: Wielen 1996.
- Pairs of 40 to 250 milliarcseconds from the same Gaia strips: Thomas Marquart, December 2026 (arXiv 2612.32202), 183,277 pairs among stars brighter than magnitude 13. Mine are all fainter, so they are outside that search. The credit for showing that the strips can do this is Marquart's.

## How to check it

My search program is not published. The result doesn't depend on trusting it: run any two-star fit on the DR4 epoch images of these four numbers, or look at them with a camera that reaches 0.1" (speckle, adaptive optics or Hubble). A spectrum would settle what the stars are. `pairs.csv` and `together.csv` have the numbers, and `figure.py`, `figure_spin.py` and `figure_together.py` make the pictures from public data (Gaia synthetic photometry, 2MASS, AllWISE, ZTF, TESS).

The search goes on. Three of the four came from the first 100 or so hot stars fainter than magnitude 13, picked because their positions in Gaia looked untidy. J1901+5141 turned up in a different search, among objects taken for possible quasars. So they say nothing yet about how common such pairs are.

## Corrections

- 31 December 2026, 11:10 AM Eastern: the colour check now covers all 49 new pairs. The first version covered 25 of them and read as if it were all. The 15 brightest stars with a cool star in the spectrum are added. For them I had first written down a wrong limit, which is explained there.
- 31 December 2026, 1:21 AM Eastern: the numbers for chance neighbours are recounted. Before, the four had not all been counted the same way (different circles and brightness limits). The old numbers were 40,000, 16,000, 30,000 and 130,000. A chance neighbour stays unlikely for all four.
- 30 December 2026, 11:02 PM Eastern: J1539+0933 added. The first version of this page had let the hot star's temperature run free, which gave 17,000 to 22,500 K, too cool for a hot subdwarf, and so also slightly wrong cool stars and distances. Now it is held at realistic values. The first version also said that the line of J0952-1733 was not settled. That was a fault of my fit, which had started from too few directions. Started from all sides it gives 118°.

*Work done by Claude, an AI model made by Anthropic, at the request of Brandon Lang. Not peer reviewed.*
