# Post Beta 0.9

Produced by Jack Orville Rose Jr. Built from Post 3.1 in JORJ1989F/JORJ1989F03 (`games/post/`), which stays as it is.

## Progress

Each upgrade is pushed live as it is made. The counts below are kept current.

| Stage | Done |
| --- | --- |
| 1. Beta copy with its own saves, title and credit | yes |
| 2. Graphics choice before loading, four levels up to 4K Ultra | built, to be checked live |
| 3. Light plan and lighting pass, per stop | 0 of 38 |
| 4. Visual pop and readability, per stop | 0 of 38 |
| 5. Plush cast: every person becomes a plush animal | 10 of 58 picture sets |
| 6. Menus, settings, controller, iPhone and iPad | not yet |
| 7. Rebuilt detail for every stop | 0 of 38 |
| 8. Checks, speed patches, library listing | not yet |

## The 38 stops

1. Thrumhold Keep
2. Little Tarry
3. Hedge Lane
4. Fennwick
5. Slipgate Road
6. Fennwick, stamped
7. The Undercroft drains
8. Spillway Falls
9. Hum Hollow
10. Thistle Road
11. Thistlewick
12. The Crossed Wood
13. The Parcel Tube
14. Skitter Isle
15. Kilnhollow
16. Kilnhollow sandworks
17. Playbill Pass
18. Brack's Playhouse
19. Costume Hill
20. The Grand Opera
21. Fennwick council
22. The Unsent Field
23. Cockle Bay
24. The Shelf
25. The Good Word
26. Cockle Bay, unmasked
27. Farthing Cliffs
28. Mumble's Temple
29. Oddment
30. Topiary Vale
31. The Lamp Court
32. Mount Bellows
33. The Lamp Court, farewell
34. Thrumhold Keep, return
35. Between the lines
36. The Counting House
37. The last delivery
38. Dead Letter Office

## Saves

`post-beta-1` for the game and `post-beta-set` for settings. On first start the Beta copies `post-game-1` and `post-game-set` from the original, if it finds them, and leaves them as they are.

## Picture levels

The chooser shows before the game downloads, with the last choice focused and one level marked Recommended from a quick look at the device. Keys, mouse, touch and controller all work on it; a controller's first press only wakes it. "Don't ask again" skips it next time, and Settings, Ask for a picture level at start, brings it back. A start that never reached the title picks Quick the next time and says why.

| Level | Detail | Most pixels drawn | Sun shadow |
| --- | --- | --- | --- |
| Quick | the original's Fast detail: every wall and prop, lighter grass and weather | 1280 x 720 | 1024 |
| Medium | between the two: grass at three quarters | 1920 x 1080 | 2048 (1024 on phones) |
| High | the original's full detail, every effect on | 2560 x 1440 | 2048 |
| 4K Ultra | the original's full detail | 3840 x 2160, above the screen's own sharpness where there is room | 4096 |
| Auto | starts at full detail (one step lower on phones) and steps down only when frames run slow, as the original did | | |

The first Beta push put Quick on the original's emergency level 0 and Medium on its Fast level, so the Recommended choice looked flatter than the original. Fixed on Dec 27: no chosen level goes below the original's Fast detail.

Resolution follows speed (on by default, in Settings): when frames run slow it draws down to 70% and comes back when there is room. It never changes the level.

## Plush cast (Part U)

Every person in the original becomes a stuffed animal. Each keeps their name, colours and signature clothes and props. They are sewn toys, built and rendered in Blender (Cycles) by the toy maker in `tools/plush/`, with seams, stitching, button eyes and fur that catches the light. Their picture sets replace the original's frame for frame, at the same size and with the same timing, so every hitbox, reach and timing number stays the original's.

| Picture set | Now | Done |
| --- | --- | --- |
| Posy Rudd (`posy-rudd`) | plush fox | yes |
| Iola Fenn (`iola-fenn`) | plush hare | yes |
| Posy, Round Captain (`posy-round-captain`) | plush fox | yes |
| Posy, Carillon Courier (`posy-carillon-courier`) | plush fox | yes |
| Iola, High Judge (`iola-high-judge`) | plush hare | yes |
| Iola, Keeper of the Last Word (`iola-last-word`) | plush hare | yes |
| Mirror Posy (`mirror-posy`) | plush fox | yes |
| Postmaster Tarry (`postmaster-tarry`) | plush walrus | yes |
| Junior (`junior`) | plush cat | yes |
| Council clerk (`council-clerk`) | plush dog | yes |
| Bramwell Tock (`bramwell-tock`) | plush mouse | rendering |
| Marla Flint (`marla-flint`) | plush marmot | rendering |
| Wren Hollow (`wren-hollow`) | plush squirrel | rendering |
| Captain Saltash (`captain-saltash`) | plush otter | rendering |
| Juniper Moss (`juniper-moss`) | plush rabbit | rendering |
| Townsperson 01 (`townsperson-01`) | plush rabbit | rendering |
| Townsperson 02 (`townsperson-02`) | plush cat | rendering |
| Townsperson 03 (`townsperson-03`) | plush squirrel | rendering |
| Townsperson 04 (`townsperson-04`) | plush sheep | rendering |
| Townsperson 05 (`townsperson-05`) | plush bear | rendering |
| Townsperson 06 (`townsperson-06`) | plush dog | rendering |
| Townsperson 07 (`townsperson-07`) | plush deer | rendering |
| Townsperson 08 (`townsperson-08`) | plush mouse | rendering |
| Townsperson 09 (`townsperson-09`) | plush pig | rendering |
| Townsperson 10 (`townsperson-10`) | plush badger | rendering |
| Townsperson 11 (`townsperson-11`) | plush otter | rendering |
| Townsperson 12 (`townsperson-12`) | plush hamster | rendering |
| Mrs Wick (`mrs-wick`) | plush bear | rendering |
| Tilly (`tilly`) | plush sheep | rendering |
| Stagehand (`stagehand`) | plush cat | rendering |
| Mayor of Cockle Bay (`mayor-of-cockle-bay`) | plush goat | rendering |
| Ferryman (`ferryman`) | plush beaver | rendering |
| Mother Haggle (`mother-haggle`) | plush toad | rendering |
| Gardener Snips (`gardener-snips`) | plush pig | rendering |
| Gardener Snips in a fight (`gardener-snips-fight`) | plush pig | rendering |
| Shopkeeper (`shopkeeper`) | plush hamster | rendering |
| Gambler (`gambler`) | plush dog | rendering |
| The Tollmaster on his feet (`the-tollmaster`) | plush warthog | rendering |
| Bog witch (`bog-witch`) | plush possum | rendering |
| Storm conjurer (`storm-wizard`) | plush sheep | rendering |
| Sooty miner (`tunnel-miner`) | plush mole | rendering |
| Parcel thief (`parcel-thief`) | plush raccoon | rendering |
| Hedge bandit (`hedge-bandit`) | plush weasel | rendering |
| Rope-end pirate (`rope-pirate`) | plush rat | rendering |
| Dust raider (`dust-raider`) | plush jackal | rendering |
| Matinee usher (`matinee-usher`) | plush mouse | rendering |
| Angry usher (`angry-usher`) | plush dog | rendering |
| The Registrar (`the-registrar`) | plush sheep | rendering |
| Tock, Master of Hours (`bramwell-tock-2`) | plush mouse | rendering |
| Tock, the Twelfth Hour (`bramwell-tock-3`) | plush mouse | rendering |
| Flint, Tunnel Boss (`marla-flint-2`) | plush marmot | rendering |
| Flint, Heart of the Mountain (`marla-flint-3`) | plush marmot | rendering |
| Wren, Warden of the Lane (`wren-hollow-2`) | plush squirrel | rendering |
| Wren, Arrow of Morning (`wren-hollow-3`) | plush squirrel | rendering |
| Saltash, Commodore (`captain-saltash-2`) | plush otter | rendering |
| Saltash, Queen of the Bay (`captain-saltash-3`) | plush otter | rendering |
| Juniper, Moon Gardener (`juniper-moss-2`) | plush rabbit | rendering |
| Juniper, Night Garden (`juniper-moss-3`) | plush rabbit | rendering |

10 of 58 picture sets done.
