#!/bin/bash
# release.sh "what changed": save on the work branch, then put the same files on main (only this game's own folders)
set -e
W=/home/claude/jorj1989f29; M=/home/claude/f29main; P="games/stuffing-showdown-beta tools/stuffing-showdown-beta"
MSG="$1

Co-Authored-By: Claude Opus 5.6 <noreply@anthropic.com>"
python3 /home/claude/work/complete.py; mkdir -p $W/tools/stuffing-showdown-beta/check; for f in capd.mjs flow.mjs all.sh g.py pairs.py names.mjs complete.py status.json stop.sh release.sh prev.sh; do cp /home/claude/work/$f $W/tools/stuffing-showdown-beta/check/ 2>/dev/null || true; done
if [ -n "$DATA" ]; then n=$(grep -o "ssbeta-[0-9]*" $W/games/stuffing-showdown-beta/sw.js | head -1 | cut -d- -f2); sed -i "s/'ssbeta-$n'/'ssbeta-$((n+1))'/" $W/games/stuffing-showdown-beta/sw.js; fi
cd $W; git add $P; git commit -qm "Stuffing Showdown Beta: $MSG" || true; git push -q origin stuffing-showdown-beta-work; git log --oneline | head -1
[ -n "$BRANCHONLY" ] && exit 0
git fetch -q origin main
if [ ! -d $M ]; then git worktree add -q --no-checkout --detach $M origin/main; cd $M; git sparse-checkout set --no-cone '/README.md' '/index.html' '/games/stuffing-showdown-beta/' '/tools/stuffing-showdown-beta/'; fi
cd $M; git checkout -q --detach origin/main
git ls-files -- $P | head -1 | grep -q . && git rm -rq -- $P; git checkout -q stuffing-showdown-beta-work -- $P
[ -f /home/claude/work/front.py ] && python3 /home/claude/work/front.py
git add -A README.md index.html $P; git commit -qm "Stuffing Showdown Beta: $MSG"; git show --stat --format=%s HEAD | grep -v "stuffing-showdown-beta" | head; git push -q origin HEAD:main; git log --oneline | head -1
