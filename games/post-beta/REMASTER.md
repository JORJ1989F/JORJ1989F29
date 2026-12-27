# Post Beta 0.9

Produced by Jack Orville Rose Jr. Built from Post 3.1 in JORJ1989F/JORJ1989F03 (`games/post/`), which stays as it is.

## Progress

Each upgrade is pushed live as it is made. The counts below are kept current.

| Stage | Done |
| --- | --- |
| 1. Beta copy with its own saves, title and credit | yes |
| 2. Graphics choice before loading: Quick, Medium, High, 4K Ultra, Auto | yes |
| 3. Original cast by default, with a whistle that swaps in the plush cast and a felt world | yes |
| 4. Plush picture sets | 32 made, no more planned |
| 5. Lighting | shared light setup done Dec 27; per-level tuning stopped there at Jack's request ("lighting is good enough") |
| 6. Menus | dropped on Dec 27 at Jack's request |

## The cast whistle

The game opens with the original cast. The whistle beside the Bag (or the H key, or Settings, Cast) swaps everyone who has a plush set for their plush counterpart, and the world turns to felt with them: soft fabric grain and weave on every surface, quieter shine, a velvet edge where surfaces turn away, and patchwork squares with running stitches on the ground. Blow it again and the originals and the usual world come back. The choice is kept with the settings (`post-beta-set`, `plush`). People without a plush set stay as they are in both. The cast page in the bag follows the whistle too.

Files: the originals are in `cast/sheets` and `cast/faces` as in Post. The plush sets are in `cast/plush/` with their frames in `cast/plush/frames.js` (`CAST_PLUSH`). `js/whistle.js` does the swap, and the felt look is the `uPlush` part of `js/look.js`.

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

Each plush set is a stuffed-animal counterpart of a person in the original, shown when the whistle is blown. Each keeps their name, colours and signature clothes and props. They are sewn toys, built and rendered in Blender (Cycles) by the toy maker in `tools/plush/`, with seams, stitching, button eyes and fur that catches the light. Their picture sets replace the original's frame for frame, at the same size and with the same timing, so every hitbox, reach and timing number stays the original's.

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
| Bramwell Tock (`bramwell-tock`) | plush mouse | yes |
| Marla Flint (`marla-flint`) | plush marmot | yes |
| Wren Hollow (`wren-hollow`) | plush squirrel | yes |
| Captain Saltash (`captain-saltash`) | plush otter | yes |
| Juniper Moss (`juniper-moss`) | plush rabbit | yes |
| Townsperson 01 (`townsperson-01`) | plush rabbit | yes |
| Townsperson 02 (`townsperson-02`) | plush cat | yes |
| Townsperson 03 (`townsperson-03`) | plush squirrel | yes |
| Townsperson 04 (`townsperson-04`) | plush sheep | yes |
| Townsperson 05 (`townsperson-05`) | plush bear | yes |
| Townsperson 06 (`townsperson-06`) | plush dog | yes |
| Townsperson 07 (`townsperson-07`) | plush deer | yes |
| Townsperson 08 (`townsperson-08`) | plush mouse | yes |
| Townsperson 09 (`townsperson-09`) | plush pig | yes |
| Townsperson 10 (`townsperson-10`) | plush badger | yes |
| Townsperson 11 (`townsperson-11`) | plush otter | yes |
| Townsperson 12 (`townsperson-12`) | plush hamster | yes |
| Mrs Wick (`mrs-wick`) | plush bear | yes |
| Tilly (`tilly`) | plush sheep | yes |
| Stagehand (`stagehand`) | plush cat | yes |
| Mayor of Cockle Bay (`mayor-of-cockle-bay`) | plush goat | yes |
| Ferryman (`ferryman`) | plush beaver | yes |
| Mother Haggle (`mother-haggle`) | plush toad | not made |
| Gardener Snips (`gardener-snips`) | plush pig | not made |
| Gardener Snips in a fight (`gardener-snips-fight`) | plush pig | not made |
| Shopkeeper (`shopkeeper`) | plush hamster | not made |
| Gambler (`gambler`) | plush dog | not made |
| The Tollmaster on his feet (`the-tollmaster`) | plush warthog | not made |
| Bog witch (`bog-witch`) | plush possum | not made |
| Storm conjurer (`storm-wizard`) | plush sheep | not made |
| Sooty miner (`tunnel-miner`) | plush mole | not made |
| Parcel thief (`parcel-thief`) | plush raccoon | not made |
| Hedge bandit (`hedge-bandit`) | plush weasel | not made |
| Rope-end pirate (`rope-pirate`) | plush rat | not made |
| Dust raider (`dust-raider`) | plush jackal | not made |
| Matinee usher (`matinee-usher`) | plush mouse | not made |
| Angry usher (`angry-usher`) | plush dog | not made |
| The Registrar (`the-registrar`) | plush sheep | not made |
| Tock, Master of Hours (`bramwell-tock-2`) | plush mouse | not made |
| Tock, the Twelfth Hour (`bramwell-tock-3`) | plush mouse | not made |
| Flint, Tunnel Boss (`marla-flint-2`) | plush marmot | not made |
| Flint, Heart of the Mountain (`marla-flint-3`) | plush marmot | not made |
| Wren, Warden of the Lane (`wren-hollow-2`) | plush squirrel | not made |
| Wren, Arrow of Morning (`wren-hollow-3`) | plush squirrel | not made |
| Saltash, Commodore (`captain-saltash-2`) | plush otter | not made |
| Saltash, Queen of the Bay (`captain-saltash-3`) | plush otter | not made |
| Juniper, Moon Gardener (`juniper-moss-2`) | plush rabbit | not made |
| Juniper, Night Garden (`juniper-moss-3`) | plush rabbit | not made |

32 of 58 picture sets made. The other 26 people have no plush counterpart and look the same either way.

## Lighting (Dec 27)

Shared changes, in every level:

- **Bounce:** shadows now pick up a little colour from the ground they sit on (grass, sand, stone).
- **Smooth exposure:** each place can set its own exposure, and the picture eases between places instead of jumping.
- **Sun direction:** each place can turn its sun and set how low it hangs. The hooks are in `js/lightplan.js`; no level uses them yet, because the per-level pass stopped here.
- **Brightness:** Settings, Brightness now has five steps (Darkest to Brightest). An older three-step choice moves to the matching step.
- **Flashes and lightning:** a new setting, Soft, dims hit flashes and turns lightning into one gentle glow.

Farm Beta's lighting is unchanged.
