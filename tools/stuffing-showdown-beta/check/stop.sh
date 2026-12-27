#!/bin/bash
# stop.sh pattern : end my own capture programs
for p in $(ps -eo pid,args | grep -E "$1" | grep -vE "grep|stop.sh|bash -c|eval" | awk '{print $1}'); do kill $p 2>/dev/null; done; sleep 1.5
for p in $(ps -eo pid,args | grep -E "$1" | grep -vE "grep|stop.sh|bash -c|eval" | awk '{print $1}'); do kill -9 $p 2>/dev/null; done
