# Plush toy maker for Post Beta

Builds each person in Post as a stuffed animal in Blender, renders every frame of their original picture set, and packs new sheets with the same layout, size and timing. Produced by Jack Orville Rose Jr.

1. `python3 -m venv venv && venv/bin/pip install bpy pillow`
2. `python3 cast_specs.py` writes one spec per character.
3. Export the original frame lists from `games/post-beta/cast/frames.js` into `orig/<name>.json`.
4. `./runall.sh` renders and packs them all; `python3 integrate.py ../../games/post-beta <name>` puts a finished set into the game.
