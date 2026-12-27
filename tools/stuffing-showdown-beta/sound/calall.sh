cd /home/claude/work/snd; rm -f cal.done
node cal.mjs themes all > cal1.log 2>&1 && node cal.mjs levels > cal2.log 2>&1 && node cal.mjs rooms > cal3.log 2>&1 && node cal.mjs beds > cal4.log 2>&1; echo done > cal.done
