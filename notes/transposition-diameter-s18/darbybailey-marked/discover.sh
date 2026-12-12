#!/bin/sh
# Optional search regeneration. Only replay.sh is needed for validation.
set -eu
cd "$(dirname "$0")"
export LC_ALL=C
cc=${CXX:-c++}
tmp=$(mktemp -d)
trap 'rm -rf "$tmp"' EXIT
for f in mark prefix beam extend; do
 "$cc" -O3 -std=c++17 "$f.cpp" -o "$tmp/$f"
done
cp certificate.txt tasks.txt "$tmp/"
cd "$tmp"
./mark words.txt <tasks.txt >counts.txt
./prefix 2000 <words.txt >p1
awk 'NF==1' p1 | ./prefix 120000 >p2
awk 'NF==1' p2 | ./prefix 2000000 >p3
awk 'NF==1' p3 | ./beam 96 >b1
awk 'NF==1' b1 | ./beam 1800 >b2
awk 'NF>1' p1 p2 p3 b1 b2 | sort >initial
./extend 4000 <initial >ext1
awk 'NR==FNR{if(NF==1)k[$1]=1;next}($1 in k)' ext1 initial | ./extend 2000000 >ext2
awk 'NF>1' ext1 ext2 | sort >rebuilt
test "$(wc -l <rebuilt)" -eq 39136
cmp rebuilt certificate.txt || { echo "Different trace choices possible across C++ libraries. Validate rebuilt using verify.py."; exit 1; }
echo 'PASS reproduction of 39,136 sorting sequences'
