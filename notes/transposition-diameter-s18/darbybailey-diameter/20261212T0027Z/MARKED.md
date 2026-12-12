# A necessary condition for a distance-eleven word in S₁₈

**Result for review.** If the cover G below contains any cycle of length three, the permutation sorts in at most ten adjacent block transpositions. This is an exhaustive subcase of [the S₁₈ question](https://lefttosolve.com/biology/p/transposition-diameter-s18). The case without a 3-cycle remains. No diameter or priority claim is made.

## Conventions and dependencies

Use [Eriksson et al., Sorting a bridge hand](https://www.math.chalmers.se/~wastlund/Sorting.pdf) for TD(14) = 8 and TD(17) ≤ TD(14) + 2. Use [Silva, Kowada, Rocco and Walter, version 3, October 3, 2026](https://arxiv.org/abs/2609.17493v3) for TD(16) = 9. These smaller bounds are external inputs. The two enumeration programs and path checker use exact integer operations. There is no proof-kernel claim.

Prepend zero to a word p, regarded as a bijection from positions to labels. Use positions modulo 19, S(i) = i+1, F = p⁻¹ S p, G = S⁻¹ F. Compose right to left. A cover G gives exactly one such word when SG is a single cycle. Label that cycle from position zero with 0,1,…,18. Both S and F are even permutations. A backward-unit arc i → i−1 in G is impossible because F would fix i.

Cut immediately after three vertices x,y,z in clockwise order. With T = (x y z), the current successor becomes ST and the cover on the same vertices becomes T⁻¹G. This is one allowed block swap, choosing the least cut first in the anchored order. A fixed point of G is a bond. Contracting a bond preserves distance. Deleting the redundant vertex projects every swap to one swap or a trivial step, and a sorting path on the shorter circle lifts by keeping the block together. Changing the anchor is allowed. Diameter is monotone by the same projection.

An initial bond suffices by TD(17). Any clockwise triple i,G(i),G²(i) of distinct vertices permits a cut fixing at least two vertices, sufficient by TD(16). Thus every surviving distinct consecutive triple has negative circular orientation. Equivalently its three position ranks have odd inversion parity. This use of a sign is an exact order test.

## Two cuts that give four bonds

Four bonds in two moves suffice by TD(14).

* If G has cycles (a c) and (b d) with a,b,c,d clockwise, cut (a b c). The new cover fixes c and has (a b d), in clockwise order in the new circle. A second cut fixes those three and preserves c.
* Take any G three-cycle. Write its vertices a,b,c clockwise. It must act as (a c b), with all three open gaps nonempty by the backward-unit test. If G sends a vertex x in one gap to y in the next clockwise gap, choose z in the third. Cutting (x y z) fixes x and reverses the circular order of a,b,c without changing their G-cycle. Cutting (a c b) then fixes these three and preserves x.

Apply these tests to the original and inverse word. Inversion preserves distance by reversing a factorization and inverting each adjacent block swap. Since G(p⁻¹) = p G(p)⁻¹ p⁻¹, distinct consecutive G triples in forward order must have **positive** orientation among their labels in p. The two tests use the corresponding circular orders.

## Exhaustive generation

Mark one G three-cycle. Rotation of positions followed by label normalization preserves distance. Reflection R(i) = −i paired with G ↦ R G⁻¹ R also preserves distance. It gives F′ = (SR) F⁻¹ (SR)⁻¹, and S = (SR) S⁻¹ (SR)⁻¹. Reversing both cyclic orders preserves swaps, as does simultaneous relabelling. The marked cycle is reflected. These operations permute three gap sizes by cyclic shifts and reversal, generating all six permutations. Therefore a hard word would give a hard representative with positive gap sizes a ≤ b ≤ c, a+b+c = 16, and marked cycle (0, a+b+2, a+1). Multiple possible markings are harmless.

The forward scan builds cycles on the remaining 16 vertices, starting each at the least unused vertex. It tries every allowed extension and closure, including the two triples across the closure. A two-cycle triggers no distinct-triple test. It excludes fixed points, backward-unit arcs, next-gap arcs, positive consecutive triples and odd covers. Only a complete cover with SG a single cycle is labelled. The inverse orientation test and both two-cut tests then act on the entire word. The fourth input column in tasks.txt is a cross-check of a completed count, never a search cutoff.

The independent scan builds H = G⁻¹, starting each cycle at the largest unused vertex. It generates all gap sizes internally, uses the opposite unit and gap restrictions and calculates orientation by inversion parity. It counts cycles for parity and follows F⁻¹ = H S⁻¹ to recover labels in descending order. It tests chords by endpoint separation and gaps by cyclic intervals. The two lists agree word for word after sorting. Each scan shares the mathematical lemmas above.

| Stage across 21 sorted mark positions | Count |
|---|---:|
| Even complement passing initial local constraints | 298,201,621 |
| Single target cycle | 124,437,770 |
| Also passes inverse orientation | 2,893,916 |
| Also passes chord and all-gap tests in both directions | 162,980 |
| Classes needing explicit paths | 39,136 |

The totals before deduplication describe marked representatives. They do not count distinct labelled permutations across every choice of mark.

## Certificate and replay

From this directory run `sh replay.sh` with Python 3.10+ and Clang or GCC supporting C++17. This compiles both scans in a temporary directory, checks per-gap counts and raw word equality, and replays certificate.txt. No package downloads or network calls are needed. The optional `sh discover.sh` repeats path discovery. Different standard-library tie breaking may give different valid paths. Discovery is untrusted.

Each row starts with a word using A=0 through S=18. A flag 1 means invert the permutation before the path, flag 0 uses it as written. Each later token encodes three cuts i,j,k with A=0 and T=19. On a zero-prepended array, exchange slices [i,j) and [j,k). These are the contract's 1-based boundaries for the 18-letter permutation. Python reconstructs every image under inversion, anchor change and simultaneous reversal, verifies the least representative and consumes the entire raw set. It checks every boundary and the final identity.

The checker finds 37 orbits of size 19, 1,245 of size 38 and 37,854 of size 76. Their union has 2,924,917 labelled words. Eight paths have length eight, 3,471 length nine and 35,657 length ten. These lengths are upper witnesses. They sum to 387,873 swaps. Hence all survivors have distance at most ten, proving the stated subcase subject to the cited inputs.

Prepared for independent review by Darby Bailey with OpenAI Codex (GPT-6). The official board question requires either a genuine distance-eleven witness or exhaustive coverage of all S₁₈. This package has neither and is a partial handoff.
