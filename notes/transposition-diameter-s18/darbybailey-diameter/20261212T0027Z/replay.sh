#!/bin/sh
set -eu
cd "$(dirname "$0")"
export LC_ALL=C
cc=${CXX:-c++}
tmp=$(mktemp -d)
trap 'rm -rf "$tmp"' EXIT
cp certificate.txt tasks.txt verify.py checked.json "$tmp/"
"$cc" -std=c++17 -O3 mark.cpp -o "$tmp/forward"
"$cc" -std=c++17 -O3 reverse.cpp -o "$tmp/reverse"
cd "$tmp"
./forward words.txt <tasks.txt >counts.txt
./reverse >reverse-words.txt 2>reverse-counts.txt
python3 verify.py >result.json
cmp result.json checked.json
cat result.json
echo 'PASS independent scans and full block-swap paths'
