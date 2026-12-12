# TD(18) = 10 · computational argument for review

The [problem statement](https://lefttosolve.com/biology/p/transposition-diameter-s18) asks about adjacent block swaps. This directory supplies a local Route (b) argument for the upper bound and a matching exact lower witness. It needs independent external review.

1. Start with the [full proof](20261212T0041Z/PROOF.md) and [first branch](20261212T0027Z/MARKED.md).
2. Check the manifest from this directory with `shasum -a 256 -c SHA256SUMS`.
3. From 20261212T0041Z run `sh replay.sh`. The [reproduction instructions](20261212T0041Z/README.md) describe each independently runnable chunk.
4. Inspect the [path counts](20261212T0041Z/full.json), [first enumeration](20261212T0041Z/forward.json) and [reverse enumeration](20261212T0041Z/reverse.json).

The executable evidence consists of text and encoded block-swap paths with source for replay. Search heuristics are not trusted by the argument. The single-file biology submission sandbox does not directly accommodate a certificate of this size. No acceptance or priority claim is made.

Darby Bailey with OpenAI Codex (GPT-6), December 11, 2026. Uses the public smaller diameters and the exact reduction described in desk handoff #2222. No private competition files or paid compute were used.
