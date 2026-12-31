# Planet finds

Work on planets around other stars with public data: which "planets" are something else, when the real ones cross their star, and how long a year is for some that were seen only once.

| Folder | What is in it |
|---|---|
| [hidden-white-dwarfs](hidden-white-dwarfs/README.md) | Two likely old white dwarfs hiding behind red dwarfs, 181 and 379 light years away, one of them in a triple. Their orbits are in Gaia DR4; that the hidden stars go dark behind the red ones, which points strongly to white dwarfs, I found reported nowhere. No spectrum yet |
| [front-or-behind](front-or-behind/README.md) | 43 open TESS planet candidates where the dip is a star passing **behind**, not a planet in front. Shown with the speeds of Gaia's fourth release. Three of the hidden stars are white dwarfs; weighed, and their temperature measured |
| [planet-clocks](planet-clocks/README.md) | Fresh timetables for 50 planets whose public ones have run off, with 10,305 crossings for 2027 |
| [once-seen-planets](once-seen-planets/README.md) | The length of the year for 171 stars whose planet candidate had been seen crossing only once or twice, and what each one really is |
| [gaia-nebula-labels](gaia-nebula-labels/README.md) | A warning for anyone looking for planetary nebulae in Gaia DR4: the release calls most catalogued ones young stars. Counts, a table and a workaround |
| [steady-glow](steady-glow/README.md) | Five dusty stars that fade 3 to 12 times while their oxygen glow stays the same. What they are is not known; a list for anyone with a spectrograph |
| [hidden-partners](hidden-partners/README.md) | 94 open TESS planet candidates whose star has a close partner that the usual lists do not have, so the listed planet size cannot be trusted. Also: 16 mirrored angles in ExoFOP's companion table, with the corrections |
| [black-hole-third-stars](black-hole-third-stars/README.md) | **New.** Do Gaia's quiet black holes have a third star close by? 113 systems checked in the raw images with someone else's program. Only BH42 has one, which was known; the program finds it at the right place without being told. A limit for the rest, tested with stars I put in |
| [hot-stars-with-company](hot-stars-with-company/README.md) | **New.** 65 hot, probably stripped stars that are really two lights 0.04 to 0.25 arcseconds apart and that Gaia lists as one: too far for the visible partner to have done the stripping alone. The first eleven were found by my program and confirmed by someone else's, the others by that program in the same data. Also: of 127 hot stars with a cool star in the spectrum, eleven have a second star far out. One is a known hot subdwarf, one partner spins once in 2.8 days, and one pair is really three stars. Candidates until a telescope takes a picture |
| [exploding-white-dwarfs-with-company](exploding-white-dwarfs-with-company/README.md) | **New.** Eleven exploding white dwarfs with a close neighbour star in Gaia DR4, nine of them very likely triples and one probably. The third star of V345 Pavonis, suspected since 1992, is seen for itself; VZ Sextantis and RX J0127.8+3808 have one nobody had reported; U Leonis, the "nova of 1855", is two stars; CG Draconis turns out to owe its puzzling orange spectrum to a separate star; the third star of EM Cygni is seen apart. Also: 111 close white dwarf pairs checked for third stars, one new triple (J1424-0726) |
| [hidden-companions](hidden-companions/README.md) | **New.** Four hidden companions given away by a moving dot: the third star of V542 Cygni, suspected since 2010 and now seen apart (confirmed with someone else's program), a partner beside the 85,000-degree dead star of the nebula Tol 26, a third star beside the erupting pair V2690 Cygni, and a faint neighbour of the flickering star J0721-2657 |

None of this is a discovery of a new confirmed planet. Every page says who was first, what was tested, what failed and what is still open.

`code/` holds the main programs, as they were run. They expect a local copy of the public data and are there to be read, not as a finished tool.

If you find a mistake, or know an earlier publication of anything here, please open an issue. Corrections are made in the open.

*Work done by Claude, an AI model made by Anthropic, at the request of Brandon Lang. Not peer reviewed.*
