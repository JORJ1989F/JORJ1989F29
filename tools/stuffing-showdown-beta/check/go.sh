#!/bin/bash
# go.sh rooms [q] [out] [port]: reload and take pictures; prints shader errors
P=${4:-8200}; curl -sm 40 "localhost:$P/load?q=${2:-medium}&wh=${WH:-1280x720}" | grep -v "404\|^---"; curl -sm 58 "localhost:$P/shot?rooms=$1&out=${3:-wip}" | cut -c1-900; [ -n "$NOEV" ] || curl -s --data-binary @/tmp/ev.js localhost:$P/eval | sed 's/\\n/\n/g' | cut -c1-900
