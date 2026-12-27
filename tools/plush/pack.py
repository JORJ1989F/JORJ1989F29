# Crops rendered frames, packs them on sheets like the originals, and writes the new frames entry.
# python3 pack.py <render-dir> <orig-frames.json> <sheets-out-dir> <faces-out-dir> <name>  -> prints the JSON entry
# Produced by Jack Orville Rose Jr.
import sys, os, json
from PIL import Image
rd, origf, sheets, faces, name = sys.argv[1:6]
orig = json.load(open(origf)); fr = json.load(open(os.path.join(rd, '_frames.json')))

def crop(p, fx, fy):
    im = Image.open(p).convert('RGBA'); bb = im.getchannel('A').point(lambda a: 255 if a > 6 else 0).getbbox()
    x0, y0, x1, y1 = max(0, bb[0] - 2), max(0, bb[1] - 2), min(im.width, bb[2] + 2), min(im.height, bb[3] + 2)
    return im.crop((x0, y0, x1, y1)), fx - x0, fy - y0

def pack(items, maxw=1900):
    # shelf packing, tallest first, the way the original sheets were laid out
    order = sorted(range(len(items)), key=lambda i: -items[i][0].height)
    x = y = 2; shelf = 0; pos = {}; W = 0
    for i in order:
        im = items[i][0]
        if x + im.width + 2 > maxw: x = 2; y += shelf + 3; shelf = 0
        pos[i] = (x, y); x += im.width + 3; shelf = max(shelf, im.height); W = max(W, x)
    H = y + shelf + 2; sheet = Image.new('RGBA', (W, H), (0, 0, 0, 0))
    for i, (px, py) in pos.items(): sheet.alpha_composite(items[i][0], (px, py))
    return sheet, pos

entry = {}
for part, file in (('anims', name), ('more', name + '.b')):
    keys = [k for k in fr if k.startswith(part + '|')]
    if not keys: continue
    items, idx = [], []
    for k in keys:
        for j, (p, fx, fy, sq) in enumerate(fr[k]):
            im, ox, oy = crop(p, fx, fy); items.append((im, ox, oy, sq)); idx.append((k.split('|')[1], j))
    sheet, pos = pack(items)
    sheet.save(os.path.join(sheets, file + '.webp'), 'WEBP', quality=86, method=6)
    src = orig['anims'] if part == 'anims' else orig['more']['anims']
    anims = {}
    for n, (kind, j) in enumerate(idx):
        im, ox, oy, sq = items[n]; px, py = pos[n]
        anims.setdefault(kind, {'t': src[kind]['t'], 'f': [None] * len(src[kind]['f'])})['f'][j] = [px, py, im.width, im.height, round(ox, 1), round(oy, 1), sq]
    block = {'size': [sheet.width, sheet.height], 'anims': {k: anims[k] for k in src if k in anims}}
    if part == 'anims': entry.update(block)
    else: entry['more'] = block
# keep any other fields the original had
for k, v in orig.items():
    if k not in ('size', 'anims', 'more'): entry[k] = v
face = Image.open(os.path.join(rd, '_face.png')).convert('RGBA'); face.save(os.path.join(faces, name + '.webp'), 'WEBP', quality=88, method=6)
print(json.dumps(entry, separators=(',', ':')))
