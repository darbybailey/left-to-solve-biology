#!/bin/sh
# Optional full path discovery for the last two branches, starting from generated word files.
# Use a fresh copy with large/x{0..16}.txt and d{3..9}.txt from the forward scans.
set -eu
export LC_ALL=C
cc=${CXX:-c++}
prev=../20261212T0027Z
for f in prefix extend beam;do "$cc" -std=c++17 -O3 "$prev/$f.cpp" -o "$f";done
for f in fast restart pack;do "$cc" -std=c++17 -O3 "$f.cpp" -o "$f";done
mkdir -p cert batch
cat d[3456789].txt | ./prefix 1200 >s1
awk 'NF==1' s1|./prefix 120000 >s2
test "$(awk 'NF==1{n++} END{print n+0}' s2)" -eq 0
awk 'NF>1' s1 s2|sort|./extend 2000000 >certificate.regenerated
cmp certificate.regenerated certificate.txt
sh batch.sh $(seq 3 16)
sh close.sh $(seq 3 16)
for x in $(seq 3 16); do
 f=batch/x$x
 ./beam 64 <"$f.last" >"$f.b1"
 awk 'NF==1' "$f.b1"| ./beam 1400 >"$f.b2"
 awk 'NF==1' "$f.b2" | python3 lift.py >"$f.lift"
 awk 'NF>1' "$f.b1" "$f.b2" "$f.lift" >"$f.fixed"
 sort large/x$x.txt >"$f.ordered"
 sort "$f.done" "$f.solved" "$f.fixed" | ./pack "$f.ordered" "$f.regenerated"
 cmp "$f.regenerated" "cert/x$x.bin"
done
