#!/bin/bash
# all.sh out q rooms(space list) : splits over two takers in groups of 3
cd /home/claude/work; o=$1; q=$2; shift 2; run(){ P=$1; shift; curl -sm 55 "localhost:$P/load?q=$q" | grep -v "404\|^---"; while [ $# -gt 0 ]; do g=$1; [ -n "$2" ] && g=$g,$2; [ -n "$3" ] && g=$g,$3; curl -sm 170 "localhost:$P/shot?rooms=$g&out=$o&clean=1&n=200" | cut -c1-500; shift; shift; shift; done; }
A=(); B=(); i=0; for r in "$@"; do if [ $((i%2)) = 0 ]; then A+=($r); else B+=($r); fi; i=$((i+1)); done
run 8200 "${A[@]}" & run 8201 "${B[@]}" & wait; echo ALLDONE
