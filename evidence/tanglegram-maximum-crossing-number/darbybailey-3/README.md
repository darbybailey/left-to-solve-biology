# Twelve non-dyadic tanglegrams

The main certificate gives γ(896) ≥ 199346. The interval is for the exact minimum of this particular matching. The other eleven explicit witnesses are included in the same run. The unrestricted maxima remain open.

| Leaves | Minimum crossings |
|---:|---:|
| 80 | 1498 |
| 96 | 2182 |
| 112 | 2986 |
| 160 | 6183 |
| 192 | 8958 |
| 224 | 12226 |
| 320 | 25148 |
| 384 | 36330 |
| 448 | 49522 |
| 640 | 101458 |
| 768 | 146342 |
| 896 | 199346 |

Each leaf label is a cell of an a by b rectangle where b is a power of two. One top tree groups rows and the other groups columns. One axis uses mixtures of lower trees whose preferred layouts conflict. On the seven-label axis, a set of twelve lower trees costs exactly 82 for every layout of the common top. The other axis uses digital permutations with Walsh or complementary sign columns selected jointly over the rows. All witnesses are provided as literal labelled trees, so verification is independent of these choices.

Run python3 -I run.py. At each size it emits both Newick trees and the identity matching. For every unordered pair of matched leaves record its lowest common ancestor on either tree and its initial agreement sign. Flipping the child order at one of these ancestors reverses that sign. Thus signed agreements minus disagreements equal a bilinear sum of two sets of spins. Sum coefficients with the same ancestor pair, discard zero couplings, and decompose the bipartite graph into connected components. Enumerate the smaller shore of each component up to simultaneous negation by a Gray code, updating the other shore's signed sums. Its signs can be optimized independently, giving a sum of absolute values. The maximum over all components adds. The minimum is half the difference of the pair count and this maximum. As a check the program constructs attaining layouts and counts their inversions directly. All arithmetic is integral. No randomness, external data or solver is needed.

This batch builds on the Cartesian construction in PR 184, NickPlaysCrypto's digital construction in desk 384, woud420's shifted Walsh panels in desk 1370 and 1420, and our smaller rectangle constructions in PR 256. The 64 and 1024 replications, the 2048 submission for review and the 8192 result in PR 260 are separate. See also Czabarka, Liu and Székely (2024), https://doi.org/10.37236/12194. No absolute priority is asserted.
