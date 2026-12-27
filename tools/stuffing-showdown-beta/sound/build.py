# Produced by Jack Orville Rose Jr. Joins the pieces into js/audio.js
import glob,json
t=json.load(open('/home/claude/work/snd/trims.json')); S='/home/claude/work/snd/src/'
j=lambda o:json.dumps(o,separators=(',',':'))
tr="// measured loudness fixes in dB, so every tune and room is equally loud: tunes [calm, fight, danger, last seconds], rooms, room sounds\nconst REVL = 2.4, TRIM = "+j(t['TRIM'])+", RTRIM = "+j(t['RTRIM'])+",\n  BTRIM = "+j(t['BTRIM'])+";\n"
src=[open(f).read() for f in sorted(glob.glob(S+'*.js'))]
out=''.join(src[:-1])+tr+src[-1]
open('/home/claude/jorj1989f29/games/stuffing-showdown-beta/js/audio.js','w').write(out); print(len(out))
