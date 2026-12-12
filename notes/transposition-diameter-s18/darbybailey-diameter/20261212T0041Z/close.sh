#!/bin/sh
set -eu
export LC_ALL=C
for x in "$@";do
 f=batch/x$x
 ./restart 500 <"$f.hard" >"$f.r1"
 awk 'NF==1' "$f.r1" | ./restart 3000 >"$f.r2"
 awk 'NF==1' "$f.r2" | ./restart 20000 >"$f.r3"
 awk 'NF==1' "$f.r3" >"$f.last"
 awk 'NF>1' "$f.r1" "$f.r2" "$f.r3" >"$f.solved"
 wc -l "$f.last" "$f.solved"
done
