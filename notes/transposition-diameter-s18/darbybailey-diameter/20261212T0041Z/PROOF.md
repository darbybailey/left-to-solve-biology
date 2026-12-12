# A computational route to TD(18) = 10

**Status.** Local computer-assisted argument for independent review. The enumeration is over representatives after proved reductions. No appeal to sampling, asymptotics or the quality of a search heuristic is required. Acceptance is a separate decision by the biology maintainers.

## Statement and inputs

For adjacent block swaps t(i,j,k), 1 ≤ i < j < k ≤ 19, every permutation of 18 symbols sorts in at most ten swaps. The matching lower bound also follows from TD(19) = 11. Indeed, delete the last label 19, lift any sorting path on the remaining word by attaching 19 to its left neighbour (possibly the anchor) and move the singleton to the end in at most one additional swap. Thus TD(19) ≤ TD(18)+1.

A separate finite lower check is also supplied. For the word in lower.json there is one odd cycle in G. Multiplication by a three-cycle can raise the number of odd cycles by at most two. On the affected vertices it joins three cycles, rearranges two into two, or takes one to one or three. The parity of the number of odd cycles on this support is fixed. The identity has nineteen odd cycles, so reaching it in nine steps would require an increase of two at every step. lower.cpp keeps the original labels and stores G on labels, while lower.py tries literal block swaps and recomputes G from positions. Memoization is by the full state, with depth determined by odd count. Each expands 2,126 states and tries all 969 legal cuts, for 2,060,094 transitions and 6,578 admissible edges. Neither reaches the identity in nine. The ten supplied swaps reach it by direct replay.

Inputs are TD(14) = 8 and TD(17) ≤ 10 from [Eriksson et al.](https://www.sciencedirect.com/science/article/pii/S0012365X01001509) and their recurrence, and TD(16) = 9 and TD(19) = 11 from [Silva et al., 2026, version 3](https://arxiv.org/abs/2609.17493v3). These are explicit literature dependencies. This calculation does not independently rerun the 16-symbol study. Its conclusion lists 18 as open. We make no claim of publication priority.

## Reduction

Read ../20261212T0027Z/MARKED.md for the cut identity, contraction argument, crossing and gap lemmas, reversal, inversion and the separately certified three-cycle case. Here is a summary of the shared logic. Prepend zero. S is cyclic increment modulo N=19, p sends a position to its label, F=p⁻¹Sp is the target successor on positions and G=S⁻¹F. A cut at three clockwise vertices T replaces G by T⁻¹G on those same vertices. Drop any initial bond, any move making two bonds or any two moves making four bonds by the cited bounds. In particular there are no fixed points, backward unit arcs, clockwise consecutive triples of distinct vertices of G, or crossing G transpositions. Apply the same filters to the inverse word. The previous marked calculation covers all three-cycles.

The residual question is finite. Can a G with no three-cycle survive both order tests and still take eleven swaps? We construct a single cycle F directly, forcing realizability throughout, then supply actual sorting paths. An order test uses the parity of a triple of ranks. Cyclically rotating a triple is even, so this sign is independent of the cut chosen as origin.

## Rooting and exact inequalities

Use residues in {0,…,18}. On an arc x → y = G(x), define r(x) = (x−y) mod N and s(x) = (p(y)−p(x)) mod N. Since G(p⁻¹) = p G(p)⁻¹ p⁻¹, inversion interchanges the two lists as multisets. Fixed points and backward-unit arcs being impossible in either word, all values are at least 2. The negative orientation of G triples in position order and positive orientation in label order say exactly

    r(x)+r(y) ≤ N,    s(x)+s(y) ≤ N.

Equality occurs for a two-cycle. For instance y lies r(x) steps before x, and the next vertex a further r(y) steps before y. Their order is negative precisely when the two steps total less than a full turn for three distinct positions. The label argument has opposite direction. Thus their common minimum d over both lists is in 2,…,9 and every value is at most N−d.

Invert if necessary and change the anchor to obtain r(0)=d. Then G(0)=N−d and F(0)=N+1−d. We take the union over all eight values, allowing ties. In particular d=2 means a descending adjacent pair on the circle, since F(x)=x−1 in this case. Each direction of this equivalence holds in both the word and its inverse. Ties and different gap markings cannot discard a hard instance.

## Forward enumeration

The program grows the cycle F from zero. At a recursion node, p(x)=t is the latest label. The unused potential values y of G(x) are in one mask, equivalent by y ↦ y+1 to unused next vertices of F, with the closure to zero reserved for the final step. Choose every y in this mask with d ≤ r(x) ≤ N−d, enforcing the prescribed first edge. Write a=G⁻¹(x), z=G(y) when known.

* If a is known, test r(a)+r(x) ≤ N. If y has not yet been visited then p(y)>t, so the label orientation at a,x,y already holds.
* If y was visited, z is known. Now p(y)<t. If a were still unassigned, its eventual label would exceed t, giving negative order at a,x,y. Thus a is required and p(y) ≤ p(a) is necessary. At x,y,z positive label order requires p(y)<p(z)≤t, with equality on the right for z=x. Test the corresponding position inequality and s(x) ≥ d. The equality z=a would make a three-cycle and is excluded.
* If u=F(x)=y+1 already has a G predecessor, the label given to u now determines that incoming s value. Demand that it be at least d. At the final return to zero the temporary label N gives the correct positive residue.

These tests are necessary, so no eligible path is skipped. Direct assertions at a leaf check the complete restrictions, followed by both crossing tests. For d=2 only, the second G image is split by X=G(18). Its possible values are 0,…,16, as 17 was used by G(0) and 18 is a forbidden fixed point. That yields 17 disjoint searches.

## Reverse enumeration

The independent program starts from the prescribed arc and assigns F predecessors in descending label order, beginning with the predecessor of zero. The last predecessor must be the position fixed to label 1. If the new F arc is v → x, then G(v)=x−1. Check each newly completed pair of adjacent G arcs by signed orientation in the two orders. In such a triple the origins of both assigned arcs already have labels. The only potentially unknown rank is the terminal vertex, and all unknown labels lie between 1 and the least assigned label greater than 1. Doubling the known ranks permits the sentinel 3. Reject a closing three-cycle. At completion test inverse step lengths and check chords via a stack in each rank order. This traversal does not use forward counts or the forward extension rules. The split for d=2 is by the label-18 position, independent of X. Positions 0 and 18 already have labels 0 and 1.

## Orbit coverage

For a word q equal to p or p⁻¹, the images are given by q'(i) = ε(q(a+εi)−q(a)) mod N for ε=±1 and every anchor a. These operations form a closed family because inverse swaps the position and label offsets and sign reversal commutes with inversion. More explicitly the inverse image uses q⁻¹ with anchor q(a) and the same sign. Products of normalized shifts with possible reversal are again of the same form. These are the distance-preserving actions proved in ../20261212T0027Z/MARKED.md. They preserve both orientation inequalities, chord crossing, cycle lengths and the minimum d. For reflection the position and label orders reverse together and the G-arcs reverse up to relabelling. For example with p'=R p R, R(i)=−i, one has G'=S⁻¹R G⁻¹ R S with S⁻¹R a reflection, so G-arcs reverse and position coordinates reflect. Applying the same identity to the inverse word covers the label test since (R p R)⁻¹ = R p⁻¹ R. 

For d≥3 the Python replay consumes every rooted word under the full action. For d=2 retain the least word among images satisfying p(18)=1. This selects a unique rooted word per orbit even for periodic words. The forward enumeration tests images on both words, both signs and all possible roots. The reverse enumeration instead locates every descending adjacent pair and computes its two normalized strings. We compare their resulting complete sorted lists byte for byte.

## Evidence and scope

| Disjoint case | Rooted words after filters | Distance classes checked | Individual swaps |
|---|---:|---:|---:|
| Marked three-cycle | 162,980 | 39,136 | 387,873 |
| No three-cycle, d ≥ 3 | 378,101 | 62,781 | 605,955 |
| No three-cycle, d = 2 | 97,811,820 | 5,349,494 | 52,440,786 |
| **Total** | **98,352,901** | **5,451,411** | **53,434,614** |

These rows count actual supplied sorting paths by orbit representative. Their lengths are upper bounds. The length distribution is 8 moves on 1,509 classes, 9 moves on 1,076,478 classes, 10 moves on 4,373,424 classes. The independent forward and backward d=2 traversals both found 217,613,041 anchored words before the chord exclusion and 97,811,820 afterwards. The 17 pairs of shard counts agree after index reversal. To see why, conjugate F⁻¹ by the reflection B(i) = 18−i. This preserves F(0)=18 and gives X=17−v for v the original vertex of label 18. The two canonical word lists coincide when completely sorted. Their within-shard representative counts need not agree, since canonicalization need not commute with that reflection.

The d≥3 survivors number 268,390 at d=3, 109,622 at d=4 and 89 at d=5. No larger d survives. For smaller circles N=5,…,10 direct permutation enumeration agrees with the rooted forward scan. These are controls. General correctness still requires the reductions and complete search at N=19.

The independent replay programs use actual slices of the original labelled words. Heuristic searches are used only to supply paths, never to infer that a path does not exist. None of the counts assumes uniform orbit size. Neither a formal proof kernel nor the official full-problem sandbox has approved this package. See README.md for replay commands and exact indexing.

## Consequences of the upper bound

These implications depend on the full upper calculation and the literature inputs. Iterating the Eriksson recurrence gives

    TD(18+3k) ≤ 10+2k = 2(18+3k)/3 − 2   for every integer k ≥ 0.

On these sizes the older bound floor((2n−2)/3) is 2n/3−1. At k=1 this gives TD(21) ≤ 12. The Elias–Hartman odd-size lower bound gives TD(21) ≥ floor(22/2)+1 = 12, hence equality. See the historical summary and the toric-invariance clarification in [Silva et al., pp. 1–2 and Proposition 5.2](https://arxiv.org/pdf/2609.17493v3). This corollary uses the recurrence. There was no exhaustive sweep of S₂₁, and it is not another biology ID.
