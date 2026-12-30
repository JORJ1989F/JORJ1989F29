# Loose Threads Beta

A plush street brawler: four toys, seven places, twenty-one stages, eight bosses. One or two players.

Produced by Jack Orville Rose Jr.

Play: https://jorj1989f.github.io/JORJ1989F29/games/loose-threads-beta/

The design record is `games/loose-threads-beta/REMASTER.md`, the check list is `COMPLETENESS.md` beside it, and
the licences are in `LICENSES.txt`.

## Post Beta and Farm Beta

Post, the storybook role-playing adventure, and Farm, built on Post's engine, remastered as Betas with a cast of plush animals. They are also kept in JORJ1989A/stage_post, and each upgrade lands in both places. Produced by Jack Orville Rose Jr.

- Play Post Beta: https://jorj1989f.github.io/JORJ1989F29/games/post-beta/
- Play Farm Beta: https://jorj1989f.github.io/JORJ1989F29/games/farm-beta/ (it uses Post Beta's plush cast and music from `games/post-beta/`)
- The two bring their own copy of the library's shared scripts in `games/shared-post/`, so Loose Threads Beta's `games/shared/` is left as it is.
- Their design records are `games/post-beta/REMASTER.md` and `games/farm-beta/REMASTER.md`. The originals are unchanged in JORJ1989F03.

## Stuffing Showdown Beta

Plush toys fight over the Golden Whisk in 109 kitchens. A Beta of Stuffing Showdown that is live while it is being built. Produced by Jack Orville Rose Jr.

- Play: https://jorj1989f.github.io/JORJ1989F29/games/stuffing-showdown-beta/
- What is done and what is not: `games/stuffing-showdown-beta/COMPLETENESS.md`. Build tools: `tools/stuffing-showdown-beta/`. The first game is unchanged in JORJ1989F05.

## Pew!-Pew! Remastered Beta

Battle robots in 3D, marked as a Beta. The game is unchanged and stays in JORJ1989F04. Produced by Jack Orville Rose Jr.

- Play: https://jorj1989f.github.io/JORJ1989F04/games/pew-pew-4k/

## The play box, 4K and the F10 menu

Every game page here loads `games/shared/screen.js` first. It starts the game in a box half as wide and half as high as the screen, sets the picture to 4K detail (full screen is 3840 x 2160, the box is its share of that), and lowers the detail by itself if a game runs slow. Phones and tablets fill the screen and keep the game's own detail.

**Big picture** (fills the window) and **Full screen** are buttons under the box, in the top right corner when there is no box, and Alt+Enter works everywhere. A game with its own box tells `screen.js` about it through `window.Box` (`set()` with either `third` or `mode`).

Press F10, or the button under the box, for the options menu (`games/shared/options.js`): more than 200 settings that work in every game. They cover game speed (slow motion to 8x, pause, frame by frame), shaders and filters (2x to 12x upscaling, SuperEagle, 2xSaI, xBR, CRT screens, palettes, art styles; `games/shared/shaders.js`), world mods for 3D games, sound, key and controller remapping, turbo, on-screen readouts, pictures, video recording and presets. Everything starts as the game was made.

Save states are in the same menu: they keep the game's saved progress in slots in your browser, and can be exported to a file and imported again, for one game or for all of them. Loading one restarts the game from that progress.

Adding a game: put `<script src="../shared/screen.js" data-game="folder-name"></script>` straight after `<head>`.
