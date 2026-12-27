/* Produced by Jack Orville Rose Jr
   STUFFING SHOWDOWN BETA: all the sound of the game.
   Every tune, instrument, effect and room sound was made for this game from maths. No recordings and no borrowed tunes.
   How to use:  const audio = new SSAudio(() => settings);  audio.load('');  audio.init() on the first key or tap;  audio.update() every frame.
   Sound files: data/snd/snd.json (list), fx.bin (effects), ins.bin (instruments). If they are missing the old beeps play instead. */
(function () {
'use strict';
