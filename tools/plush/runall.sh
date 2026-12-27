#!/bin/bash
# renders every plush set not yet done, one after another
cd /home/claude/work/plush
for f in $(cat order.txt); do
  [ -f out/$f/_face.png ] && continue
  ../venv/bin/python make_sheet.py specs/$f.json orig/$f.json out/$f > out/$f.log 2>&1
  python3 pack.py out/$f orig/$f.json newcast/sheets newcast/faces $f > newcast/$f.entry.json 2>> out/$f.log
done
echo ALLDONE > out/ALLDONE
