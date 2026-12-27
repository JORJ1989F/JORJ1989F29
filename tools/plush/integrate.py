# Puts finished plush picture sets into the game: sheets, portraits and their frames entries.
# python3 integrate.py <game-dir> name [name ...]   Produced by Jack Orville Rose Jr.
import sys, os, json, shutil, re
game, names = sys.argv[1], sys.argv[2:]
fp = os.path.join(game, 'cast', 'frames.js'); src = open(fp).read(); done = []
for n in names:
    e = os.path.join('newcast', n + '.entry.json')
    if not os.path.exists(e) or os.path.getsize(e) < 100: print('not ready', n); continue
    entry = open(e).read().strip()
    for f in (n + '.webp', n + '.b.webp'):
        p = os.path.join('newcast', 'sheets', f)
        if os.path.exists(p): shutil.copy(p, os.path.join(game, 'cast', 'sheets', f))
    shutil.copy(os.path.join('newcast', 'faces', n + '.webp'), os.path.join(game, 'cast', 'faces', n + '.webp'))
    pat = re.compile(r'^"' + re.escape(n) + r'": \{.*?\},?$', re.M)
    m = pat.search(src); assert m, n
    comma = ',' if m.group(0).endswith(',') else ''
    src = src[:m.start()] + '"' + n + '": ' + entry + comma + src[m.end():]; done.append(n)
open(fp, 'w').write(src); print('in the game:', len(done), ' '.join(done))
