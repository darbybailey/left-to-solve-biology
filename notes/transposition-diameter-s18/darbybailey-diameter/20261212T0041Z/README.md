# Replaying the S₁₈ calculation

This directory and the adjacent 20261212T0027Z directory are required. Use a clean working copy on a 64-bit Unix system with a C++17 compiler (Clang or GCC), Python 3.10+ with assertions enabled, a POSIX shell and standard sort, seq and cmp. No Python packages are required. Set TMPDIR to a local directory with 2 GB free. All code is offline. Review PROOF.md and the earlier MARKED.md first.

## Verification

Run `sh replay.sh` from this directory. For chunked reproduction use the following separately.

* `sh replay.sh marked` runs the earlier two cycle enumerators and checks all marked paths.
* `sh replay.sh base` runs the two lower checkers, small controls and both d ≥ 3 scans, then replays their paths.
* `sh replay.sh forward` regenerates the d=2 representatives, checks every stored binary path and compares SHA-256 manifests and counts.
* `sh replay.sh reverse` constructs the d=2 representatives via a separate backward recursion and stack-based crossing test. It checks the results against the recorded reverse manifest.
* `sh replay.sh upper` combines the last two with a direct byte comparison of the complete sorted word sets. All stages are required for the whole argument.

The scans use ordinary 64-bit integers for counts and at most 19-bit sets for positions. Timing fields in original logs are informational. No timeout, numerical tolerance or approximate objective produces a positive check. A missing or bad path invalidates the associated batch.

## Text and binary certificates

For the marked and d ≥ 3 subcases, certificate.txt in each corresponding directory encodes words in letters A through S, followed by an inversion flag and one three-letter code per swap. The letters in a swap denote zero-based boundaries on the word with 0 prepended, so B=1 and T=19. The checker applies the swap [i,j) ↔ [j,k).

For d=2 the forward scan emits rooted representatives in blocks X=0 through 16. Blocks 0 through 2 have no representatives. Within each remaining block order the uppercase words in ascending byte order. The nth 13-byte record in cert/xX.bin belongs to the nth word, both indexed from zero. Interpret each record as an unsigned little-endian integer. Bit zero inverts the original permutation when set. Remove that bit. Take successive 10-bit fields starting at the low end, until the remaining integer is zero. A field is the 1-based lexicographic index of a triple 1 ≤ i < j < k ≤ 19 among all 969 possibilities. No internal zero field is valid. At most ten fields can be present. All replays check identity by explicit block swaps. forward.json contains a digest for every sorted input sequence and every corresponding certificate. reverse.json records the second enumeration sorted within its own independent partition.

## Discovery and limitations

The search helpers are optional. For d ≥ 3, the preceding prefix program was run at budgets 1,200 and then 120,000 on its unresolved words. The preceding extend program completed the paths using a two-million-call ceiling. For d=2 fast.cpp prefers a move making one bond, then two, then three. extend.cpp completes the paths. restart.cpp changes the order of promising cuts, trying the inverse as well. The last fallback is a bounded beam search. pack.cpp encodes successful paths and independently checks all block rotations before writing each file. The only part of the search that matters to verification is the final verified path for every class.

The discovery scripts can be run from an isolated copy and produce temporary intermediate files. The supplied replay only regenerates classes and checks the actual paths, so success never depends on beam-search tie breaking. All external mathematical inputs and attribution are listed in PROOF.md. This package is supplied for review. The problem-specific brief envisages chunking, while the standard single-file Python submission interface has smaller size and execution limits.
