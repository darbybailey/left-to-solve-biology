#!/bin/sh
# Run from this pass. No network, role claims, PRs, search heuristics or installed libraries.
set -eu
export LC_ALL=C
cd "$(dirname "$0")"
base="$PWD"
prev="$base/../20261212T0027Z"
parts=${1:-all}
case "$parts" in
 all|marked) sh "$prev/replay.sh";;
 base|upper|forward|reverse|paths) ;;
 *) echo "usage: sh replay.sh [all|marked|base|upper|forward|reverse|paths]";exit 2;;
esac
if [ "$parts" = marked ]; then exit 0;fi
tmp=$(mktemp -d)
trap 'rm -rf "$tmp"' EXIT
cd "$tmp"
cc=${CXX:-c++}
build() { "$cc" -O3 -std=c++17 "$base/$1.cpp" -o "$2"; }
if [ "$parts" = all ] || [ "$parts" = base ];then
 cp "$base"/lower.json "$base"/lower.py "$base"/verify.py "$base"/certificate.txt "$base"/small.py .
 build lower lower
 ./lower <"$base"/lower.txt >lower.log
 cmp lower.log "$base"/lower.log
 python3 lower.py >lower-check.log
 cmp lower-check.log "$base"/lower-check.log
 build path path
 build large large-run
 build alt alt
 python3 small.py >small.log
 cmp small.log "$base"/small.log
 for d in 3 4 5 6 7 8 9;do
  ./path 19 "$d" -1 "d$d.txt" >>counts.txt
  ./alt "$d" >"a$d.txt" 2>>alt.n
 done
 python3 verify.py >checked.json
 cmp checked.json "$base"/checked.json
 echo "PASS lower bound, small controls and d >= 3"
fi
if [ "$parts" = base ];then exit 0;fi
mkdir large backscan
cp "$base"/readproof.py "$base"/summary.py .
ln -s "$base/cert" cert
if [ "$parts" != reverse ];then
 build large large-run
 for x in $(seq 0 16);do
  ./large-run 19 2 "$x" "large/x$x.txt" >>large/total
  if [ "$x" -ge 3 ];then python3 readproof.py "$x" >>decoded.jsonl;fi
 done
fi
if [ "$parts" != forward ] && [ "$parts" != paths ];then
 build back back
 for x in $(seq 1 17);do
  ./back "$x" >"backscan/x$x.txt" 2>>backscan/left
 done
fi
if [ "$parts" != reverse ];then
 python3 summary.py forward >forward.json
 cmp forward.json "$base"/forward.json
 echo 'PASS forward paths and hashes'
fi
if [ "$parts" != forward ] && [ "$parts" != paths ];then
 python3 summary.py reverse >reverse.json
 cmp reverse.json "$base"/reverse.json
 echo 'PASS reverse counts and hashes'
fi
if [ "$parts" = all ] || [ "$parts" = upper ];then
 sort large/x*.txt >large.sorted
 sort backscan/x*.txt >back.sorted
 cmp large.sorted back.sorted
 echo 'PASS complete rooted word lists match'
fi
