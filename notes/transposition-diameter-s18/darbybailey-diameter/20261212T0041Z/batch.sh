#!/bin/sh
set -eu
export LC_ALL=C
mkdir -p batch
for x in "$@"; do
 f=batch/x$x
 ./fast <large/x$x.txt >"$f.p"
 awk 'NF==1' "$f.p" >"$f.hard"
 awk 'NF>1' "$f.p" | ./extend 4000 >"$f.ext"
 awk 'NR==FNR{if(NF==1)k[$1]=1;next}($1 in k)' "$f.ext" "$f.p" | ./extend 2000000 >"$f.extra"
 awk 'NF==1' "$f.extra" >>"$f.hard"
 awk 'NF>1' "$f.ext" "$f.extra" >"$f.done"
 wc -l "$f.done" "$f.hard"
done
