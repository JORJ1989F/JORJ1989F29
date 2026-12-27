# Loose Threads Beta: design record

Produced by Jack Orville Rose Jr. Version 0.9 Beta.

A new plush street brawler. It takes its genre (a 3D walk-and-fight brawler of the 1990s) from the videos that were
shared, and nothing else: the name, town, toys, enemies, story, stages, art, music and code are new.

## Look

Sewn toys in a sewn town. Felt, linen, painted wood and brass buttons. Each place has its own hour and colour.
Menus are linen cards with red stitching, in the style of a late-1990s console game.

## Stages (42)

| No | Place | Stage | Stretches | Boss |
| --- | --- | --- | --- | --- |
| 1 | Spool Tower | The lobby | 4 |  |
| 2 | Spool Tower | The service lift | 4 |  |
| 3 | Spool Tower | The top office | 4 | Captain Buttress |
| 4 | Button Market | Market Street | 4 |  |
| 5 | Button Market | The covered row | 4 |  |
| 6 | Button Market | The delivery yard | 4 | Big Haul |
| 7 | Lantern Park | The iron gate | 4 |  |
| 8 | Lantern Park | The bandstand | 4 |  |
| 9 | Lantern Park | The duck pond | 4 | Old Hollow |
| 10 | The Undertrack | Platform two | 4 |  |
| 11 | The Undertrack | The night train | 4 |  |
| 12 | The Undertrack | The end of the line | 4 | The Conductor |
| 13 | Ribbon Docks | The quay | 4 |  |
| 14 | Ribbon Docks | The cargo deck | 4 |  |
| 15 | Ribbon Docks | The crane bridge | 4 | Dockmaster Plate |
| 16 | Thimble Rig | The landing deck | 4 |  |
| 17 | Thimble Rig | The windmills | 4 |  |
| 18 | Thimble Rig | The pump room | 4 | Sleet and Squall |
| 19 | The Mothworks | The thread lab | 4 |  |
| 20 | The Mothworks | The unpicking floor | 4 |  |
| 21 | The Mothworks | The cocoon roof | 4 | Dr. Mothwell |
| 22 | Crumble Bakehouse | The shop floor | 4 |  |
| 23 | Crumble Bakehouse | The oven row | 4 |  |
| 24 | Crumble Bakehouse | The great cake | 4 | Baker Proof |
| 25 | Chimney Rooftops | The washing lines | 4 |  |
| 26 | Chimney Rooftops | The chimney walk | 4 |  |
| 27 | Chimney Rooftops | The water towers | 4 | Sootwell the Sweep |
| 28 | Frostbutton Station | The snowy yard | 4 |  |
| 29 | Frostbutton Station | The sidings | 4 |  |
| 30 | Frostbutton Station | The clock platform | 4 | Stationmaster Icicle |
| 31 | Patchwork Funfair | The ticket gate | 4 |  |
| 32 | Patchwork Funfair | The stalls | 4 |  |
| 33 | Patchwork Funfair | The big top | 4 | Ringmaster Rumple |
| 34 | The Hush Library | The reading room | 4 |  |
| 35 | The Hush Library | The tall stacks | 4 |  |
| 36 | The Hush Library | The round window | 4 | The Head Librarian |
| 37 | Glasshouse Gardens | The flower beds | 4 |  |
| 38 | Glasshouse Gardens | The palm house | 4 |  |
| 39 | Glasshouse Gardens | The fountain | 4 | Gardener Thistle |
| 40 | Selvedge Palace | The long hall | 4 |  |
| 41 | Selvedge Palace | The button vault | 4 |  |
| 42 | Selvedge Palace | The button throne | 4 | Countess Selvedge |

## Light plan

| Stages | Place | Hour | Lamps | Main light | Landmark |
| --- | --- | --- | --- | --- | --- |
| 1 to 3 | Spool Tower | Early evening through tall windows | Warm lamps on the walls | Low amber sun, cool bounce | the lift and the clock window |
| 4 to 6 | Button Market | Late morning | Street lamps and awnings | High warm sun, blue sky fill | the clock tower and delivery lorry |
| 7 to 9 | Lantern Park | Moonlit night | Lanterns on lines, lamp posts, fireflies | Blue moon, orange pools | bandstand, duck pond, button moon |
| 10 to 12 | The Undertrack | Underground | Strip lights and carriage windows | Green-white tubes | the standing train and tunnel mouth |
| 13 to 15 | Ribbon Docks | Sunset | Quay lamps and lantern lines | Low orange sun, violet shade | the cranes |
| 16 to 18 | Thimble Rig | Overcast sea day | Deck lamps and beacon | Flat cool light | windmills and the pump house |
| 19 to 21 | The Mothworks | Night laboratory | Glowing vats and the cocoon | Violet ambient, teal and pink accents | the giant cocoon |
| 22 to 24 | Crumble Bakehouse | Early morning baking | Ovens and hanging lamps | Warm low sun | the three-tier cake |
| 25 to 27 | Chimney Rooftops | Sunset | Roof lamps | Orange sun, violet shade | water towers and a button sun |
| 28 to 30 | Frostbutton Station | Snowy day | Station lamps | Pale winter sun | the clock platform |
| 31 to 33 | Patchwork Funfair | Night | Stall bulbs and strings | Violet moon | the big top and two wheels |
| 34 to 36 | The Hush Library | Evening indoors | Reading lamps | Warm lamp light | the round window |
| 37 to 39 | Glasshouse Gardens | Bright noon | Garden lamps | High sun | the fountain |
| 40 to 42 | Selvedge Palace | Night court | Candles and coloured lamps | Pink and violet | the button throne |

Within a place the three stages move the sun: the second lights from the other side, the third from behind.

## Toys you can play

| Name | Animal | Health | Speed | Power | Jump |
| --- | --- | --- | --- | --- | --- |
| Pip Tallow | fox | 100 | 4.2 | 1 | 7.4 |
| Juno Hopgood | bunny | 85 | 4.8 | 0.9 | 8.4 |
| Bruno Bask | bear | 130 | 3.6 | 1.3 | 6.6 |
| Tilda Stripe | badger | 110 | 4 | 1.12 | 7 |

## The gang

| Name | Animal | Health | Speed | Score | Attacks |
| --- | --- | --- | --- | --- | --- |
| Snip | mouse | 30 | 2.6 | 300 | foe |
| Scruff | dog | 44 | 2.3 | 450 | foe, foeKick |
| Prowl | cat | 38 | 3.3 | 600 | foe, foeDive |
| Chuck | monkey | 36 | 2.4 | 550 | foeToss, foe |
| Brick | walrus | 92 | 1.7 | 900 | foe, foeKick |
| Gnaw | beaver | 58 | 2.2 | 700 | foe, foeKick |
| Hopper | frog | 40 | 2.8 | 600 | foeDive |
| Night Wing | bat | 34 | 3.4 | 650 | foeDive, foe |

## Bosses

| Name | Animal | Health | Speed | Score | Attacks |
| --- | --- | --- | --- | --- | --- |
| Captain Buttress | goat | 280 | 2.4 | 5000 | foe, charge, foeKick |
| Big Haul | walrus | 340 | 1.9 | 6000 | foe, foeToss, slam |
| Old Hollow | owl | 320 | 2.9 | 7000 | foe, foeDive, charge |
| The Conductor | tortoise | 380 | 2.1 | 8000 | foe, spin, foeKick |
| Dockmaster Plate | armadillo | 400 | 2.7 | 9000 | foe, spin, charge, foeKick |
| Sleet | penguin | 260 | 3.2 | 6000 | foe, foeDive, charge |
| Squall | penguin | 260 | 2.9 | 6000 | foe, foeToss, slam |
| Dr. Mothwell | moth | 620 | 3 | 20000 | foe, foeToss, foeDive, slam, spin |

## Moves (times in seconds)

| Move | Length | Hits from | to | Reach | Damage |
| --- | --- | --- | --- | --- | --- |
| jab1 | 0.28 | 0.07 | 0.16 | 1.15 | 6 |
| jab2 | 0.3 | 0.08 | 0.17 | 1.15 | 7 |
| jab3 | 0.46 | 0.14 | 0.26 | 1.3 | 12 |
| kick | 0.52 | 0.18 | 0.3 | 1.45 | 13 |
| air | 0.6 | 0.08 | 0.5 | 1.3 | 14 |
| special | 0.7 | 0.12 | 0.55 | 1.7 | 16 |
| knee | 0.32 | 0.08 | 0.18 | 1.1 | 9 |
| swing | 0.48 | 0.16 | 0.3 | 1.9 | 18 |
| shoot | 0.34 | 0.1 | 0.12 | 0 | 12 |
| throw | 0.4 | 0.14 | 0.16 | 0 | 16 |
| foe | 0.8 | 0.42 | 0.54 | 1.15 | 8 |
| foeKick | 1 | 0.52 | 0.66 | 1.4 | 12 |
| foeDive | 0.95 | 0.35 | 0.75 | 1.2 | 12 |
| foeToss | 0.95 | 0.48 | 0.52 | 0 | 10 |
| charge | 1.7 | 0.65 | 1.55 | 1.3 | 18 |
| slam | 1.25 | 0.68 | 0.82 | 3 | 18 |
| spin | 2 | 0.55 | 1.75 | 1.6 | 14 |

## Weapons

| Name | Uses | Damage |
| --- | --- | --- |
| Broom | 14 | 16 |
| Frying pan | 12 | 24 |
| Foam bat | 18 | 18 |
| Yarn ball | 3 | 18 |
| Button blaster | 10 | 13 |

## Difficulty

| Name | Enemy health | Enemy damage | Attackers at once | Continues |
| --- | --- | --- | --- | --- |
| Gentle | 0.75 | 0.6 | 1 | 5 |
| Standard | 1 | 1 | 2 | 3 |
| Tough | 1.25 | 1.3 | 3 | 3 |

The fight runs at 60 steps a second, apart from the drawing.

## Controls

| Action | Keys, player 1 | Keys, player 2 | Controller | Touch |
| --- | --- | --- | --- | --- |
| Walk | W A S D | Arrows | Stick | Round pad |
| Punch / use | J | Numpad 1 | X or Square | Punch |
| Kick / throw | K | Numpad 2 | B or Circle | Kick |
| Jump | Space | Numpad 0 | A or Cross | Jump |
| Grab / drop | L | Numpad 3 | Y or Triangle | Grab |
| Spin attack | I | Numpad 5 | RB or R1 | Spin |
| Pause | Esc | Numpad Enter | Start or Options | Pause |

Keys and controller buttons can be changed in Settings, Controls.

## Saves

Saved in this browser when a stage is cleared, under names beginning `loosethreads-beta-`. A save code carries
progress to another device.

## Screens

Graphics chooser, loading hoop, title, main menu, difficulty, toy select, stage select, how to play, settings
(four pages), button remap, controller test, sound test, save code, credits, story panels, HUD, pause, stage clear,
game over, turn-your-phone notice. Title, loading pages and story panels follow the sewing-table style of Plush Valley Beta.

## Settings (64)

Graphics 23, Sound 23, Controls 11, Access 7. Proof: a script set every setting to every choice with a stage
running, with no error. It checked that each value is kept, not that each one changes the picture or sound in a way a person would notice.

### Graphics

| Setting | Choices | Default | What it does |
| --- | --- | --- | --- |
| Quality preset | Quick, Medium, High, 4K Ultra, Auto, Custom | Auto | Sets the picture options below together. |
| Resolution | 720p, 1080p, 1440p, 4K, Screen | Screen | How many pixels the 3D picture is drawn with, up to 3840 x 2160. |
| Automatic resolution | Off, On | On | Drops a little when frames are slow, and comes back when there is room. |
| Frame rate limit | 30, 60, None | None | Caps drawing. The game runs at the same speed. |
| Show frame rate | Off, On | Off | A small counter in the corner. |
| Smooth edges | Off, 2x, 4x | 4x | Anti-aliasing. |
| Texture detail | Small, Full | Full | Needs a reload. |
| Texture sharpness at angles | 1x, 4x, 8x | 8x | Keeps floors crisp into the distance. |
| Fur depth | 4, 8, 12, 16 | 12 | Layers of pile on every toy. |
| View distance | Near, Middle, Far | Far | How soon the haze closes in. |
| Plants and litter | Few, Some, All | All | Grass, scraps and small things. Takes effect at the next stage. |
| Shadows | Off, Low, High | High | Shadow map size. |
| Shadow softness | Crisp, Soft, Softer | Soft | How shadows blur away from what casts them. |
| Contact shading | Off, On | On | Darkens corners and under feet. |
| Glow | Off, Low, High | Low | Light spilling from lamps. |
| Depth of focus | Off, On | On | Softens the far distance. Never the fight. |
| Stuffing and sparks | Few, Some, Lots | Lots | How much flies about when a hit lands. |
| Lamp light | Off, On | On | Lamps light what is near them. |
| Brightness | -3, -2, -1, 0, +1, +2, +3 | 0 | Neutral is 0. |
| Contrast | -3, -2, -1, 0, +1, +2, +3 | 0 | Neutral is 0. |
| Color strength | -3, -2, -1, 0, +1, +2, +3 | 0 | Neutral is 0. |
| Darkened corners | Off, On | On | A gentle frame round the picture. |
| Cloth grain | Off, On | On | A fine weave over the picture. |

### Sound

| Setting | Choices | Default | What it does |
| --- | --- | --- | --- |
| Master volume | 0, 10, 20, 30, 40, 50, 60, 70, 80, 90, 100 | 80 | Everything. |
| Music | 0, 10, 20, 30, 40, 50, 60, 70, 80, 90, 100 | 70 | The tunes. |
| Effects | 0, 10, 20, 30, 40, 50, 60, 70, 80, 90, 100 | 80 | Thumps, swishes and breaks. |
| Background | 0, 10, 20, 30, 40, 50, 60, 70, 80, 90, 100 | 60 | Each place’s own air. |
| Voices | 0, 10, 20, 30, 40, 50, 60, 70, 80, 90, 100 | 70 | The mumbling in story scenes. |
| Menu sounds | 0, 10, 20, 30, 40, 50, 60, 70, 80, 90, 100 | 70 | Clicks and chimes. |
| Footsteps | 0, 10, 20, 30, 40, 50, 60, 70, 80, 90, 100 | 60 | They change with the floor. |
| Warnings | 0, 10, 20, 30, 40, 50, 60, 70, 80, 90, 100 | 90 | The sound before a foe strikes. |
| Mute all | Off, On | Off | Silence. |
| Mute when in background | Off, On | On | Quiet when you switch away. |
| Arrangement | Toy band, Music box | Toy band | Two ways of playing the same tunes. |
| Music follows the fight | Off, On | On | Adds drums and drive when foes are on you. |
| Music while paused | Off, On | On | Or silence until you return. |
| Speakers | Stereo, Mono | Stereo | One channel if you hear on one side. |
| Left and right balance | L3, L2, L1, Center, R1, R2, R3 | Center | Leans the sound. |
| Stereo width | Narrow, Normal, Wide | Normal | How far apart left and right sit. |
| Night mode | Off, On | Off | Evens out loud and quiet. |
| Bass | -3, -2, -1, 0, +1, +2, +3 | 0 | Low end. |
| Treble | -3, -2, -1, 0, +1, +2, +3 | 0 | High end. |
| Story text | Typed, All at once | Typed | Subtitles are always shown. |
| Sound captions | Off, On | Off | Names important sounds on screen. |
| Warning marks | Off, On | On | A mark over a foe about to strike. |
| Low health alarm | Off, On | On | A heartbeat when you are nearly out. |

### Controls

| Setting | Choices | Default | What it does |
| --- | --- | --- | --- |
| Stick dead zone | 10%, 18%, 26%, 35% | 18% | Ignores small stick wobble. |
| Stick response | Gentle, Even, Quick | Even | Top speed is the same. |
| Move with | Left stick, Right stick | Left stick | Which stick walks. |
| Invert up and down | Off, On | Off | For the stick. |
| Rumble | Off, Light, Full | Full | On pads that allow it. |
| Button prompts | Auto, Letters, Shapes, Keys | Auto | Which symbols to show. |
| Touch button size | Small, Medium, Large | Medium | Phones and tablets. |
| Touch button strength | Faint, Medium, Solid | Medium | How see-through they are. |
| Touch button height | Low, Middle, High | Low | Where your thumbs rest. |
| Left-handed touch | Off, On | Off | Swaps stick and buttons. |
| Ask graphics at start | Off, On | On | Brings the sample cards back at each launch. |

### Access

| Setting | Choices | Default | What it does |
| --- | --- | --- | --- |
| Color vision | Normal, Red-weak, Green-weak, Blue-weak | Normal | Shifts colors that are hard to tell apart. |
| High visibility | Off, On | Off | A bright ring under you and a red one under every foe. |
| Screen shake | Off, On | On | The camera jolts on heavy hits. |
| Soften flashes | Off, On | Off | Removes hit flashes and screen flashes. |
| Reduced motion | Off, On | Off | Calmer camera and menus. |
| Larger text | Off, On | Off | Bigger menus and labels. |
| Health and score | Hidden, Small, Large | Small | The top of the screen during a fight. |

## Sound

Twelve tunes of 48 bars each and 32 effects, all made in code. Text is shown for every story line; there are no recorded voices.
Measured over 15 seconds each: title -15.9, market -15.4, boss -16.2 LUFS (target -16). Nobody has listened to it.

## Update: busier streets (26 December 2026)

Asked for: more going on in every place, and props that can be destroyed or used as weapons.

- About a dozen breakable things in every stretch, of eleven kinds. Eight can be lifted and then swung or thrown.
- Fizz kegs burst and set off their neighbours. Benches leave a plank behind and lamp posts leave a post.
- Each place has a street hazard with a warning first (it does not hurt players on Gentle).
- Moving scenery and onlookers in all seven places.
- On-screen button reminders, and a label when something can be lifted or picked up.

## Update, 26 December 2026: twice the levels

- 21 stages became 42: a second part with seven new places of three stages each, so the first 21 keep their numbers and saved games still work.
- New places: Crumble Bakehouse, Chimney Rooftops, Frostbutton Station, Patchwork Funfair, The Hush Library, Glasshouse Gardens, Selvedge Palace.
- Each has its own scenery, light, moving background, hazard, props, music, stitched sign, short story scene and boss.
- Seven new bosses, the last being Countess Selvedge, and a new final ending. The first ending now leads into part two.
- The enemies in the new stages are the same eight kinds as before, in new mixes.

## Update, 26 December 2026: comic effects and sixteen baddies
- Word bursts, speed lines and dizzy stars in fights (src/comic.js). Options, Graphics, Comic effects turns them off.
- Eight new foes: Waddle (belly slide), Butter (head butt), Rollo (rolling tuck), Sly (hit and back off), Hoot (three-spool volley), Lambkin (pounce), Shellby (shell spin), Dusty (swooper). Each swaps in for every other one of an older foe from stages 2 to 9 on.
