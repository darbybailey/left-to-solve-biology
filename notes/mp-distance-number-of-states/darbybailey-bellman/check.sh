#!/bin/sh
set -eu
cd "$(dirname "$0")"
prefix="$(lean +leanprover/lean4:v4.33.1 --print-prefix)"
export PATH="$prefix/bin:$PATH" LEAN_PATH="$PWD"
lean --version
for m in Merger Consequence Audit; do
  lean -o "$m.olean" "$m.lean"
done
leanchecker -v Merger Consequence Audit
leanchecker --fresh -v Audit
echo 'PASS normal and fresh-environment replays with Lean 4.33.1'
