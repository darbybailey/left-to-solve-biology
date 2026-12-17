# Two extremal problems for NK peak probabilities

Darby Bailey (@darbybailey) with OpenAI Codex · 17 December 2026

Supplementary mathematical note for [Left to Solve](https://lefttosolve.com/biology/p/nk-model-uniform-local-maxima-growth-constant). Both parts are submitted for independent review. The finite arithmetic is local and reproducible. We claim neither external verification nor priority.

| Part | Model | Proposed conclusion | Proof |
|---|---|---|---|
| I | Adjacent K=1, any common atomless law | Sharp lower probability for every ring size, strict growth comparison and characterization of minimizing sequences | Fixed-order inequalities checked by two arithmetic methods, a separate two-edge argument and integral comparison |
| II | Any neighborhoods of size k=K+1 | Block upper bound, equality and characterization of maximizing sequences, including irregular structures | Analytic. The examples are independent controls |

For example the probability that a given string is a peak on a triangle with K=1 ranges from a strict infimum 1/6 to an attained maximum 3^(−3/2). The lower question for larger K remains open here. Part I explains why approximating the K=1 infimum also approximates the maximum-rule model for any fixed K. This does not prove extremality in those larger models. Part II proves the upper inequality directly for every K.

The parts may be read separately. Numbering and local notation restart in Part II. All ten executable sources, with expected output, follow the mathematical text.

# Part I. The lower endpoint

## Theorem

Consider the adjacent NK model with independent table entries of common atomless real law μ. Write p_μ(N,1) for the probability that a fixed genotype is a strict local maximum. Define

    L₀ = 1,   L₁ = 1/2,
    (3m+1)L_m = 2L_{m−1} + ∑_{i=0}^{m−2} L_i L_{m−2−i}     (m ≥ 2).

For every N ≥ 3,

    p_μ(N,1) > L_{N−2}/3 = p_fat(N,1) = inf_ν p_ν(N,1),

where the infimum is over atomless real laws ν. No symmetry or moment hypothesis is needed. At N = 2 all three competing sums are iid and the probability is 1/3. The first sharp infima at N = 3, 4, 5 are 1/6, 2/21, 11/210.

This is the K = 1 part of [Limic and Pemantle, 2004, Conjecture 2, p. 2154](https://doi.org/10.1214/009117904000000081). See [their equation (2.6)](https://arxiv.org/abs/math/0308282) for the comparison model and [Durrett and Limic, 2003](https://doi.org/10.1214/aop/1068646364) for the adjacent model. We do not address K ≥ 2. This extends the earlier three-site and path calculations in [our finite-ring note](https://github.com/darbybailey/left-to-solve-biology/blob/8e562f82895119bba7e0d48408382c30a2c62a7d/notes/nk-model-uniform-local-maxima-growth-constant/darbybailey-2.md).

This supplement is about an extremal question related to the [board problem](https://lefttosolve.com/biology/p/nk-model-uniform-local-maxima-growth-constant). It does not improve its requested Gaussian or uniform enclosures. The maximum-rule recurrence is due to Limic and Pemantle, (6.1). The point of the argument below is the comparison with *every* atomless law. Our earlier note covered the symmetric class with a different comparison rule, the unrestricted three-site cycle and the two-edge open path. We include the two-edge argument again so the present proof stands alone.

For a four-sample comparison let τ denote the probability that the sum of the extreme values is smaller than the sum of the middle values. Section 5 gives the additional estimate

    τ^(5/2) / 17,000,000 ≤ λ − ρ ≤ 4τ/3,

where λ is the peak-probability growth factor and ρ=0.55462052347422981781… is the known maximum-rule rate. In particular minimizing sequences for any fixed cycle of size at least three are exactly the minimizing sequences for growth.

## 1. Old and fresh entries

Place one old independent draw at each vertex of the N-cycle. At each edge place a fresh pair of independent draws. An edge wins when its old endpoints sum to more than its fresh pair. All 3N draws are independent. Indeed a single flip changes the two adjacent tables, and the two possible flips in each table give distinct fresh addresses, each different from the old address. Thus all edges winning is exactly the peak event. Use the same experiment on a path of m edges, with m+1 old and 2m fresh draws, writing P_m(μ) for its win probability. Ties among sums of disjoint pairs occur with probability zero.

For a fixed set of distinct generic draws, count placements on labelled vertices and edges with each fresh pair unordered. These are equiprobable conditionally on the sorted values. Let S count placements where every edge wins. Let B count placements where the largest draw d is old and every edge **not incident with d** wins. We first prove

    S ≥ B     on cycles of length ≥3 and paths of length ≥3.       (1)

This is a deterministic inequality for every such sorted set. The path of length two requires averaging and is treated in the appendix.

The rule of comparing only the larger draw on each side explains B. Under this rule if d is fresh its edge loses. If d is old all its incident edges win automatically. Our B keeps the original sum comparisons everywhere else.

## 2. Exact bookkeeping by a marked edge

Attach an integer score to each edge of each placement. All unlisted scores are zero.

* When every edge wins and d is fresh, assign +2 to its edge.
* When the placement counts in B but does not win, assign −2 to the unique losing edge or −1 to each of two losing edges. All losses are incident with d, so there are at most two.

Write C_e for the total score on edge e over all placements. Then

    2(S−B) = ∑_e C_e.                                            (2)

Every nonzero score at the marked edge e uses d among its four draws. Write its other three draws a < b < c. In a gain the old endpoints are b,c and the fresh pair is a,d. In a loss these roles are reversed. Indeed any pair containing d and either b or c dominates the complementary pair. Both cases require the same inversion

    I = 1{a+d < b+c}.

### Interior edge

Consider three consecutive edges with the middle one marked. On a cycle of length at least four or a path these edges have four distinct old vertices. Let x,y be the two outer vertices in path order. The other two vertices belong to the marked edge. Let U,W be the fresh pairs at the two unmarked edges, incident to x,y respectively. Write

    X(t) = 1{x+t > sum(U)},       Y(t) = 1{y+t > sum(W)}.

Freeze all entries outside these three edges and their four vertices. If d lies outside, C_e receives zero from this choice. Otherwise ten ordered values remain including d. Treat x,y as an ordered selection from the nine lower values. From the other seven choose a < b < c, then choose two of the remaining four to be U, leaving W. These 35·6=210 summands define a local score

    G(x,y) = ∑ I [2X(b)Y(c) + 2X(c)Y(b)
                    − X(a)(1+Y(d)) − Y(a)(1+X(d))].               (3)

Here and below the summation uses the fixed set of remaining values. The two positive terms are the orientations of the gaining edge. In the loss orientation a,d the edge at x must win. If the edge at y also wins the marked edge is the only failure and is charged twice. If the edge at y fails the marked edge is charged once. This gives the first negative term. Reversing the roles gives the second. Swapping U,W proves G(x,y)=G(y,x).

All residual edges outside this block must win. With the outside draws frozen this depends only on x,y and is nondecreasing in each. In a four-cycle the remaining test is x+y greater than a fixed fresh sum. In longer cycles or paths the remaining conditions consist of fixed tests and at most one lower threshold per endpoint. Thus, on pairs with x<y, each of the two orders in which x,y may be assigned to the labelled outer vertices admits an upper set of pairs in the coordinatewise order. The sets may coincide. The first finite inequality is

    ∑_{(x,y)∈A} G(x,y) ≥ 0    for every upper set A of x<y.       (4)

When A is the full set of 36 pairs, we verify the stronger lower bound 86·1{w₀+w₉<w₇+w₈} for the ten ordered values w₀<⋯<w₉. This gives C_e ≥ 0 for every interior edge after summing over the two orders and all outside choices.

### Boundary edge of a path

Read the three edges from a path end toward the interior. Mark the first edge. Its endpoints are followed by x and then y. Again U,W are the fresh pairs of the second and third edges. With the notation of (3), put Z=1{x+y>sum(W)} and

    H(x,y) = ∑ I Z [2X(b) + 2X(c) − 2X(a) − (1+X(d))].           (5)

The third edge must win in every case. If d is at the path end, the second edge must also win and there is a single failure. If d is the next vertex, the second edge decides between a single and a double failure. This accounts for both negative terms.

Now mark the second edge instead. The **same ten values** give (3), with x now the path end and y still the fourth vertex. The outside choices are identical. Only y can interact with a fourth edge. Either some fixed test fails or the allowed y are a suffix J of the lower nine ranks. No fourth edge means the full suffix. The second finite inequality is

    ∑_{y∈J} ∑_{x≠y} [2H(x,y)+G(x,y)] ≥ 0.                         (6)

For the full suffix, we verify the stronger lower bound 264·1{w₀+w₉<w₇+w₈}. The suffix inequality proves C_end + C_next/2 ≥ 0 at each path end. In a three-edge path the two half-charges use the middle edge exactly once. On longer paths all unused interior coefficients are nonnegative and are covered by (4). Thus (2) proves (1) on these paths and all cycles of length at least four.

### Triangle

For a triangle the two outer vertices are the same. There are nine values. Take x=y among the eight values below d, using it just once, so the remaining seven still give 210 summands in (3). No outside conditions remain. On the nine values w₁<⋯<w₉ the last finite inequality is

    ∑_x G(x,x) ≥ 28·1{w₁+w₉ < w₇+w₈}.                           (7)

Each of the three marked edges gives this bound. There are 9!/8=45,360 placements with the stated labelling. Hence (2) gives a conditional excess over B of at least the indicator divided by 1,080. Its expectation is positive. Choose two separated support points of μ and small disjoint intervals around them. One draw near the lower point and eight near the higher point force the displayed inversion if the widths are sufficiently small.

## 3. Exact certificates of (4), (6), (7)

The finite checks depend only on real addition and strict rank order. The first verifier `gaps.cpp` is sufficient. It constructs the three expressions directly. All inputs are exhaustive, with no random choices or precomputed proof tables.

On ten ordered values w₀<⋯<w₉ introduce a bit for each of the 210 quadruples i<j<k<l,

    B_ijkl = 1{w_i+w_l < w_j+w_k}.

For (7) leave out index 0. Every nine-value placement can be extended by a generic smaller unused value. A comparison of two disjoint pairs is constant by coordinatewise dominance, or B, or 1−B. Thus each expression is an integer polynomial of degree at most three. Use B²=B. Drop a factor when another factor of the same monomial implies it.

For the positive literal B_ijkl use the linear form

    (w_j−w_i)−(w_l−w_k),

with coefficients 1 on gaps i through j−1, −1 on gaps k through l−1, and 0 elsewhere. For the negative literal use its negative. Each asserted literal says its form is strictly positive. Componentwise dominance transfers positivity. If two asserted forms sum exactly to a literal's form, that literal is true as well. These two propagation rules suffice. Contradictory branches are discarded. In each remaining node substitute known bits, collect equal monomials, and bound the polynomial below by its constant plus all negative nonconstant coefficients. If this bound is nonnegative the whole branch succeeds. Otherwise split on an undecided bit and check both children. A negative constant would stop the verifier. The branching priority has no mathematical role. The proof allows unrealizable orders to remain whenever they also satisfy the target inequality.

For (4) each column of pairs with larger endpoint y=8,7,…,1 selects a suffix of the smaller endpoints. Its positive lengths strictly decrease in that order, followed by zeros. Indeed if the suffix at y has length k>0, the column at y+1 contains the same smaller endpoints and y, hence at least k+1. The converse is immediate from the suffix rule. Each nonempty subset of lengths 1,…,8 therefore gives one upper set. This accounts for 255 cases. There are nine nonempty suffixes for (6) and one case for (7). Empty cases contribute zero.

Before cancellations, the absolute coefficients from one summand are bounded by 28 for (3) and 30 for (5), since each comparison expands into at most two signed units and I is a single bit. The largest bound needed is 72·210·(28+2·30)=1,330,560 for (6). Allow a further 264 for the strengthened inequalities, including the smaller correction 28 for (7). Substitution and collection cannot increase the absolute coefficient sum. The search priority uses at most a factor 15. Keys are below 211³ and all these values fit signed 32-bit integers. Node counts use 64-bit integers.

### Independent replay of the ten-value inequalities

`cones.py` generates polynomials by assigning the marked old endpoints in order and its unordered fresh pair directly, testing for a gain or a loss and charging the two neighboring edges according to their own comparisons. It does not assume the inversion formulas. It enumerates upper sets independently by fixing a pair in or out and propagating its upset or downset. It uses the equivalent monotonicity implication from B_abcd to B_ABCD if A≤a, B≥b, C≥c, D≤d.

`cones.cpp` checks these polynomials geometrically. Translate w₀ to zero. The closed cone of ordered points is nine-dimensional, pointed, and generated by the nine suffix unit rays. A ray records the defining inequalities tight on it. A quadruple form with the same weak sign on every ray fixes the strict sign for generic placements. Substitution and the same elementary lower bound dispose of whole cones. Otherwise split along a sign-changing form. Retain the old rays on the corresponding side, updating tight sets for rays on the cut. The new rays come from crossing two-dimensional faces. In fact the section w₉=1 is a compact polytope, and its new vertices are intersections of the cut with crossing edges. Two rays are adjacent exactly when no third ray is tight on all their common tight inequalities, since these inequalities define their smallest common face. A two-dimensional face has at least seven common tight constraints. For adjacent rays r,s with values −u,v on the form, both u,v positive, use the primitive integer multiple of vr+us. Its tight constraints are exactly the common ones plus the new cut. Non-cutting tests require no new facets. This proves the child descriptions by induction. Every strict placement remains in at least one child.

All reduced ray coordinates are nonnegative, ordered and bounded by 256 by assertion after each operation, starting from unit rays. Intermediate coordinates are therefore at most 2·512·256, safe in signed 32-bit arithmetic. The program checks its polynomial coefficient bounds. This second replay is for (4) and (6). The nine-value result (7) also has the earlier, separate polynomial certificate in the linked finite-ring note.

The output totals are as follows. A rejected branch is inconsistent before the child is visited. The geometric replay has no such branches.

| Check | Cases | Visited nodes | Lower-bound leaves | Rejected branches | Maximum depth |
|---|---:|---:|---:|---:|---:|
| (4), signed gaps | 255 | 1,601,237 | 800,679 | 134 | 43 |
| (6), signed gaps | 9 | 111,664 | 55,832 | 5 | 35 |
| (7), signed gaps | 1 | 1,739 | 870 | 0 | 20 |
| (4) and (6), cones | 264 | 1,711,796 | 856,030 | 0 | 43 |

The largest primitive coordinate in the geometric run is 33. In the second program the 86 adjustment goes in the column for the smallest pair (0,1), present precisely for the full upper set. Likewise the 264 adjustment goes at the smallest far rank y=0, present precisely for the full suffix.

## 4. From fixed ranks to the infimum

Let M be the largest of all draws in the experiment. Its location is uniform. Conditional on its value and location, all other entries remain independent with common law μ restricted below M and renormalized, denoted μ_M. This follows directly by integrating over the selected maximum and restricting every other variable to the lower interval. It applies to singular atomless laws as well. For almost every M this conditional law is atomless.

Averaging B for a path of length m≥3 gives

    (3m+1) P_m(μ) ≥ E[2 P_{m−1}(μ_M)
                      + ∑_{i=0}^{m−2} P_i(μ_M) P_{m−2−i}(μ_M)].   (8)

Indeed an old maximum at an endpoint leaves one shorter path. At an interior vertex it leaves two independent pieces after deleting the incident comparisons. Each isolated vertex is a path of length zero. A fresh maximum never contributes to B. We have P₀=1, P₁=1/2 and P₂(ν)>2/7=L₂ for every atomless ν by the appendix. Induction in (8), with strictness from the first term, proves P_m(μ)>L_m for every m≥2.

On the N-cycle an old maximum has probability 1/3 and leaves a single path of length N−2. Thus (1) implies

    p_μ(N,1) ≥ E[P_{N−2}(μ_M)]/3 ≥ L_{N−2}/3,

strictly for N≥4 by the path result and for N=3 by (7). At N=2 both flips compare the same old sum with separate fresh sums so the probability is 1/3 directly.

Under the rule comparing the maximum on each side, the recursion for paths is exact, including length two, because the old maximum wins its incident comparisons automatically. Ranks of the remaining draws are uniformly permuted, so the path probabilities are precisely L_m and the cycle probabilities are L_{N−2}/3. This is the fat-tail rule. It is approached by taking independent positive entries exp(RU) with U uniform on [0,1] and R tending to infinity. At fixed size, almost surely every comparison eventually agrees with comparing maxima since all quantiles are distinct. Bounded convergence proves the infimum claim.

## 5. Stability and the growth rate

The comparison rate itself is due to [Limic and Pemantle, Theorem 2.6 and §6](https://doi.org/10.1214/009117904000000081), whose (6.1) is the recurrence for L above. Here we use the finite inequalities to compare every atomless input with that rate. We also give two short rational computations of the comparison constant. The transfer operator for the sum law is the one used by [Durrett and Limic](https://doi.org/10.1214/aop/1068646364).

Let Q be a quantile of μ. Throughout this section the uniforms are independent unless sorted. Define

    τ = Pr[Q(u₁)+Q(u₄) < Q(u₂)+Q(u₃)]    for four sorted uniforms u₁<u₂<u₃<u₄.

Write I for this event. Then τ>0 for every fixed atomless law by the two separated intervals argument, using one low and three high draws. On [0,1]² put

    T(x,y) = Pr[X+Y < Q(x)+Q(y)],       M(x,y) = max(x,y)²,

where X,Y have law μ. Use the same letters for their integral operators on real L²[0,1]. Write λ and ρ for their largest eigenvalues. Our quantitative comparison is

    τ^(5/2) / 17,000,000  ≤  λ − ρ  ≤  4τ/3.                     (9)

Thus the growth infimum ρ is strict for every fixed law. A sequence approaches it precisely when τ tends to zero. Equivalently the sum rule and maximum rule disagree with probability tending to zero on a fresh four-sample comparison. The power and constants in (9) are convenient bounds, with no optimality claim. An expected count of peaks, instead of the probability of a specified peak, has growth factor 2λ.

### Spectral facts

Both kernels are bounded, symmetric and positive almost everywhere. Tested against the unit constant function they give 1/2. They both have squared Hilbert–Schmidt norm 1/3 since the kernel value on two uniforms is uniform, by the probability integral transform. The compact self-adjoint spectral theorem therefore gives a largest eigenvalue between 1/2 and 1/√3. Its square uses at least 1/4 in the sum of squares, leaving at most 1/12 for **all** other eigenvalues together. In particular the top eigenvalue is simple and strictly dominates in absolute value. A unit top eigenfunction may be taken nonnegative by the Rayleigh quotient, and is bounded by 2 by its integral equation.

Integrating out each fresh pair gives P_m=⟨1,T^m 1⟩ and p_μ(N,1)=tr(T^N), N≥2. The latter identity follows by pairing the two Hilbert–Schmidt kernels T and T^(N−1). Analogous identities hold for M with L_m and L_{N−2}/3. Consequently each cycle probability has Nth-root limit the corresponding largest eigenvalue. If φ is the top unit eigenfunction of M, comparison of the leading terms in

    ⟨1,M^m 1⟩ = 3 tr(M^(m+2))

gives |⟨1,φ⟩|²=3ρ². Indeed the rest on each side, divided by ρ^m, is bounded by a constant times (1/(√12 ρ))^m. In the comparison of the two kernels with common uniforms, only one of the three complementary pairings can disagree, and it disagrees exactly on I. Thus ∫|T−M|≤τ/3. Applying the Rayleigh quotient with the bounded top eigenfunction of T proves the upper bound in (9). It also follows by a union bound that each size-N win probability differs from the comparison value by at most Nτ/3.

### A gap that survives in the limit

Finite-size strictness alone would not imply strict growth. To retain a positive gap, restrict every uniform to [0,t] and keep the volume factor. Write μ_t for the law of Q on a uniform in this interval, t>0, and put

    R_m(t)=t^(3m+1) P_m(μ_t),   F_m(t)=t^(3m+1)L_m,   A_m=R_m−F_m.

Take value zero at t=0. These are absolutely continuous functions, since the first two are volumes of fixed measurable events intersected with a cube. A_m≥0, and A₀=A₁=0. For m≥3, slicing the cube at its largest coordinate gives almost everywhere

    R_m' ≥ 2t² R_{m−1} + t⁴ ∑_{i=0}^{m−2} R_i R_{m−2−i}.         (10)

Indeed the order inequality holds for every generic set of draws, so it holds on almost every largest-coordinate slice by Fubini. Each of the two endpoints frees two fresh draws. Each inner vertex frees four. For F the formula is equality by the maximum rule. We will not need a derivative comparison at m=2.

For m=3 there is an extra positive term. Let B(t) be the volume in [0,t]^10 where the ordered ten Q-transformed values w₀<⋯<w₉ satisfy w₀+w₉<w₇+w₈. For three edges, 2(S−B_baseline) is the sum of 2H+G over the full suffix, using reversal of the path. The strengthened (6) bounds this by at least 264 times the indicator. There are 10!/8=453,600 placements. Thus (10) holds for m=3 with the additional right-hand term b B'(t), b=132/453600=11/37800.

Use formal series F(t,z)=∑ F_m(t) z^m and A(t,z)=∑ A_m(t) z^m. Subtract the equalities for F from (10) and discard the products of two nonnegative differences. For every m≥3,

    A_m' ≥ [z^m](a A) + 1{m=3} b B',    a=2zt²+2z²t⁴F(t,z).

Since a has zero constant term, integration and induction on m, starting with A₂≥0, give coefficientwise

    A(1,z) ≥ b z³ ∫₀¹ exp(∫_t^1 a(s,z) ds) dB(t).              (11)

Indeed the expression at an arbitrary upper endpoint, with 1 replaced by that endpoint in both integrals, is the solution of the linear equality with zero initial data and vanishing coefficients through degree two. For 0<z<min(1/λ,1/ρ) the inequality may be summed by nonnegativity. Also A(1,z)≤1/(1−λz) by the operator norm.

For such z the resolvent expansion gives

    F(s,z)=s⟨1,(Id−zs³M)^(−1)1⟩ ≥ 3ρ²s/(1−ρzs³).

All terms of the spectral decomposition are nonnegative, including those of negative eigenvalues. Direct integration, writing v=ρz, now gives

    ∫_t^1 a(s,z) ds ≥ 2 log[(1−v t³)/(1−v)] + (2z/3−2v)(1−t³).

The last summand is at least −1 since v≤1 and ρ<2/3. It follows that

    1/(1−λz) ≥ b z³ W / (4(1−ρz)²),    W=∫₀¹ (1−t³)² dB(t).   (12)

W is positive by the separated intervals event. If λ≤ρ, taking z up to 1/ρ contradicts (12). Thus λ>ρ. Take z=1/(2λ−ρ), which is at least one since 2/√3−1/2<1. Then (12) gives λ−ρ≥b W/16.

### Relating the ten draws to four

If the first four uniforms give I, and the other six are all below their maximum v=u₄, the ten-value inversion holds at the same maximum. Consequently

    W ≥ E[1_I v⁶(1−v³)²].

If at least τ/2 of the total probability lies in I with v≤4/5, discard v⁴<τ/4, of mass τ/4. On the remaining mass at least τ/4 one has v⁶≥(τ/4)^(3/2) and (1−v³)²≥1/5. This gives W≥τ^(5/2)/160.

Otherwise at least τ/2 lies in I with v>4/5. Set r=√τ/5. The event u₃>1−r has probability at most 6r² by choosing two uniforms in the top r. Discard it, leaving mass at least τ/4. Conditional on the first three order statistics and membership in this remaining event, v is uniform on an interval with lower endpoint max(4/5,u₃)≤1−r. This follows from monotonicity of Q in the inversion test. The conditional mean of (1−v)² is at least r²/3, as it is smallest if the interval ends at one. For v≥4/5 one has v³(1+v+v²)≥1. Hence W≥τ²/300. Both cases give W≥τ^(5/2)/300, proving (9).

### Fixed sizes and mixed comparisons

For completeness one can read near-minimality in the opposite direction even at a fixed N≥3. At size three the strengthened (7) gives

    p_μ(3,1)−1/6 ≥ E[1_I u₄^5]/1080 ≥ (τ/2)^(9/4)/1080.

The first inequality places the five extra draws below u₄. The second discards u₄⁴<τ/2. At N≥4 define h=3N−10. Then

    p_μ(N,1)−L_{N−2}/3 ≥ (86 N/453600) (τ/2) (τ/16)^(3N−4) / binom(h,N−4).   (13)

To see this, condition on all values outside a marked three-edge block, and on the sorted values inside. Other choices contribute nonnegative conditional score by (4), including zero if the overall maximum is outside. Suppose all h outside draws lie below the block minimum and the N−4 outside old values exceed all outside fresh values. Every outside edge now wins, including the remaining edge in the four-cycle. Both orders of x,y give the full upper set, with a combined score at least 2·86 times the block inversion indicator among 453,600 placements. Sum over N choices of the mark and use (2). A sufficient event in the block is that four designated uniforms give I and each of the six others falls between u₁ and u₄. The outside event then costs u₁^h/binom(h,N−4). Put δ=τ/16. Discard u₁<δ and u₄−u₁<δ. The two costs are at most 4δ and 4δ³ by choosing the minimum and placing the other three within δ of it. At least τ/2 remains. This proves (13). Thus for *each* N≥3 the optimizing sequences are the same as for the growth rate. For example Q(u)=exp(Ru) approaches the infimum as R tends to infinity because its inversion probability tends to zero.

There is a simultaneous comparison for all subsets of the edges. Each proper subset splits into vertex-disjoint paths. Its all-win probability is a product of path probabilities, each at least its counterpart under the maximum rule. For the full set use the cycle theorem. By expansion this minimizes every polynomial in the win indicators with nonnegative coefficients in the sense of an infimum. In particular for 0≤s≤1 the infimum of the expectation of s to the number of losing edges is given by the maximum rule. Expand the product of the factors s+(1−s)·1{win}. For N≥3 and s<1 the inequality is strict by the full-set coefficient. For s>1, negate the entries and replace s by 1/s, multiplying by s^N. The corresponding limiting comparison is by the smaller draw on each side, realized in the limit by −exp(RU).

The same conclusion, including strictness, holds for Nth-root growth when s is fixed and positive other than one. For 0<s<1 the operator is (1−s)T+sJ, where J is the orthogonal projection onto constants. Its largest eigenvalue r is the unique root above (1−s)λ of

    1 = (s/r) ∑_{m≥0} P_m [(1−s)/r]^m.

Indeed the series decreases strictly from infinity to zero by the nonzero top overlap. Applying the resolvent of (1−s)T to the eigenvector equation proves the identity in both directions. The top eigenvalue dominates in absolute value since the kernel is strictly positive. For example the absolute value of a sign-changing eigenfunction strictly increases its absolute Rayleigh quotient, and two independent top eigenfunctions would have a sign-changing linear combination. Thus r is the trace growth rate. If the comparison root for M is no larger than (1−s)λ, strictness follows at once. Otherwise compare both series there and use the strict term m=2. The sharp limit follows by Hilbert–Schmidt convergence since the kernels are bounded by one and ∫|T−M|≤τ/3.

### Two rational computations

Both calculations give

    0.5546205234742298178103412240022423298968
      < ρ <
    0.5546205234742298178103412240022423298969.

For the first, let H be the integral from 0 to x of a positive top eigenfunction of M. Differentiating its continuous integral equation yields H″=2zxH, where z=1/ρ, H(0)=0, and H′(1)=zH(1). Scale so that H′(0)=1, possible since Mφ at zero is positive. The convergent series H=∑ a_j x^(3j+1) has a₀=1, a_j=2z a_{j−1}/(3j(3j+1)). Hence the boundary residual is

    D(z) = 1 − ∑_{j≥1} z a_{j−1} (1−2/(3j)).

It is strictly decreasing in z>0. Through j=30 the absolute remainder is at most 3a₃₀ for z≤2 by the geometric ratio bound 4/(93·94). For the second calculation tr(M^180)=L₁₇₈/3. The contribution apart from ρ^180 is nonnegative and at most (1/12)^89/3 by the squared spectral bound. Both checks use only rational arithmetic.

### What a near-minimizing sequence looks like

These statements concern sequences of atomless laws. Their quantiles may have jumps. Use the usual left quantile. The following are equivalent.

1. At one fixed N≥3 the adjacent K=1 probability approaches its infimum.
2. The adjacent K=1 peak growth rate approaches ρ.
3. The four-sample inversion probability τ tends to zero.
4. For every 0<a<b<d<1, the quantiles Q of the successive laws satisfy

       (Q(b)−Q(a))/(Q(d)−Q(b)) → 0.

We proved equivalence of the first three above. For any fixed 0<a<b<c<d<1, the inequality Q(b)−Q(a)>Q(d)−Q(c) forces an inversion whenever the four uniforms fall respectively in (0,a), (b,c), (c,(c+d)/2), ((c+d)/2,d). This event has a fixed positive probability. If τ tends to zero, eventually Q(b)−Q(a)≤Q(d)−Q(c). Now place any prescribed number m of mutually disjoint closed intervals strictly inside (b,d) and apply this statement to each interval in place of [c,d]. Summing gives the ratio in item 4 at most 1/m eventually. The converse follows by bounded convergence on four strictly ordered uniforms, using item 4 with a=u₁, b=u₃, d=u₄.

### Transfer to larger neighborhoods

For fixed k≥2, compare two independent sums of k draws by their largest entries. Write ε_k for the probability that this disagrees with the true comparison. The quantile criterion immediately implies ε_k→0. Here is an explicit bound using only τ. Set m=2k. Then

    ε_k ≤ m(m−1)(m−2) √[(k−1) τ / (12(2m−5)(2m−4))].           (14)

Indeed, if the comparison disagrees, let a,b,c be the uniform ranks of the smallest, next-to-largest and largest draws respectively, with ranks here meaning the quantile coordinates in (0,1). Necessarily

    Q(c)−Q(b) < (k−1)(Q(b)−Q(a)).

For fixed a<b let t(a,b) be the measure of c>b satisfying this. Divide this range of **values** above Q(b) into k−1 equal intervals of length Q(b)−Q(a). Two further draws in the same interval give a four-sample inversion with a,b the two lower draws. Endpoints have measure zero. The sum of squared interval masses is at least t²/(k−1). Integrating over 0<a<b<1 gives ∫t²≤(k−1)τ/12, since the two designated uniforms are first and second in that order in 1/12 of inverted samples. On the other hand the joint density of a,b,c in the m-sample is m(m−1)(m−2)(b−a)^(m−3). Apply Cauchy–Schwarz to the resulting integral of (b−a)^(m−3)t and use ∫(b−a)^(2m−6) da db = 1/((2m−5)(2m−4)). This proves (14).

The comparison is uniform in system size in the following sense. Consider any family of n tests, each comparing k old variables to its own independent fresh k-tuple. The old variables are independent, each occurring in at most Δ tests. Tests may repeat the same set of old variables but each uses distinct variables within a set. Denote the probabilities of winning all tests by p and p* for sums and maxima respectively. Then

    |log p − log p*| / n ≤ 2^(1+k(Δ−1)) ε_k.                    (15)

Integrate out the fresh draws. Both types of local factors take values in [0,1], are increasing in the old uniforms and have mean 1/2. Their mean absolute difference on the same old uniforms is at most ε_k by the common fresh coupling. Change one factor at a time. At most h=1+k(Δ−1) factors involve one of its variables. Let Z be the expected product of all other factors, which share none of those variables. The change is at most ε_k Z by ignoring the other overlapping factors. Both the old and new expectations are at least 2^(−h) Z by positive association. For independent coordinates this association follows by conditioning one coordinate at a time, since the covariance of two increasing functions of one variable is nonnegative by the independent-copy identity. Apply the derivative bound for log and sum over replacements.

In adjacent NK with K=k−1, Δ=k. For clarity, the per-site log limits in (15) exist. If P_m is the open probability for m consecutive windows of width k, then P_{a+b}≥P_a P_b by the same association and P_m≥2^(−m). Superadditivity gives a limit of m^(−1) log P_m. For the ring its probability lies between 2^(−k+1) P_{N−k+1} and P_{N−k+1}. Thus every asymptotically minimizing law sequence for K=1 approximates the maximum-rule rate at **every fixed K**, as well as every fixed-size probability. This transfer alone gives no assertion that the maximum rule is itself extremal at K≥2.

## 6. Reproduction and controls

Save the first eight source blocks at the end under the indicated names. Use Python 3.10+ and a C++17 compiler, with assertions enabled. Only the first two commands are required for the finite inequalities. The next three commands give an alternative independent method of checking the ten-value inequalities. The rest are controls and the rational enclosure. Expected output is included beneath each source except the generator, which writes data to standard output.

```sh
g++ -std=c++17 -O3 -Wall -Wextra gaps.cpp -o gaps
./gaps
python3 -I -B cones.py > cases.dat
g++ -std=c++17 -O3 -Wall -Wextra -fsanitize=undefined -fno-sanitize-recover=all cones.cpp -o cones
./cones < cases.dat
g++ -std=c++17 -O3 -Wall -Wextra placement.cpp -o placement
./placement
g++ -std=c++17 -O3 -Wall -Wextra boundary.cpp -o boundary
./boundary
python3 -I -B controls.py
python3 -I -B sharpness.py
python3 -I -B root.py
```

The two full-set corrections in (4) and (6) are best possible for these local scores. With the base vectors (0,2,6,17,28,46,53,55,56,110) and (0,2,9,26,36,46,49,51,52,102), use w_i=1024·base_i+2^i for i=0,…,9. The sums are generic. Direct enumeration in `sharpness.py` gives (92,264) and (86,276) respectively for the full (4),(6) left sides, with the inversion present. Thus replacing either constant by one more fails. The same check uses the opposite perturbation.

`boundary.cpp` checks the placement charges against a direct count on five samples each at three and four edges. These are controls, including deliberately wrong boundary charges. They do not take the place of the exhaustive finite tests.

`placement.cpp` checks the identity independently on twelve sets of twelve distinct numbers with all pair sums distinct. For a four-cycle up to rotation and reversal, there are 3,742,200 placements. For each set the count difference agrees exactly with the marked-edge expression. In the maximum-rule sample the true and baseline counts are both 356,400. The incorrect variant charging each of two failures twice changes the answer on ten of the twelve samples.

A tempting stronger approach would apply (1) also to paths of length two. The seven values 0, 9, 11, 18, 19, 25, 31 have all 21 pair sums distinct. They give 178 wins among 630 placements up to reversal, below the baseline 180. `controls.py` checks this directly. Thus the averaged argument in the appendix is essential to this proof.

## Appendix. The two-edge path under every atomless law

Let μ be an arbitrary atomless probability measure on the real line. With X,Y iid of law μ write

    K(x,y)=Pr(X+Y≤x+y),           m(x)=∫ K(x,y) dμ(y),
    d=4 Var(m(X)).

Then

    d>1/7,             E m(X)²>2/7,

with the sharp limits given by the positive exponential family above. The second quantity is the probability of winning both comparisons on a length-two open path with independent fresh entries. Symmetry, a density and finite moments of μ are unnecessary.

### A. A short-interval packing inequality

For r≥0 put H(r)=Pr(|X−Y|≤r). For a,b≥0,

    Pr(b<X−Y≤b+a) ≤ H(a).

Indeed take n iid points on the line. Count ordered short pairs of distance at most a, including the diagonal. Also count the directed pairs with difference in (b,b+a]. Remove a point of maximal current short degree D, including itself. Its two directed neighbour sets lie individually in intervals of length a. Each has size at most D since its members form a short clique. Thus at most 2D directed pairs disappear, against exactly 2D−1 ordered short pairs. Repeating gives at most n more directed than short pairs. Take expectations, divide by n(n−1) and let n increase. In particular

    H(a+b) ≤ H(b)+2H(a).

Interchanging a,b and using monotonicity now yields

    |H(a)+H(b)−H(a+b)| ≤ min(H(a),H(b)).                        (A1)

### B. Three points on the line

For any threshold r>0 call distances at most r short. Set t=H(r). For three iid points we prove

    Pr(all three distances exceed r) ≤ 1−3t+2t^(3/2),           (A2)

strictly when 0<t<1.

Let q be a nondecreasing quantile function for μ. In uniform quantile coordinates put

    p(x)=measure{y>x : q(y)−q(x)≤r},        b(x)=x+p(x),
    A(x)=2∫_x^1 p(y) dy.

Thus A(x) is the area of the short pairs in the tail [x,1]² and A(0)=t. The interval [x,b(x)] is a short clique up to endpoints. All its links to the remaining tail end in a single short clique there. Indeed the linked quantiles in the tail have values between q(x)+r and q(x)+2r. Therefore their mass is at most √A(b(x)). Counting pairs in the two blocks and between them gives

    A(x) ≤ p(x)²+2p(x)√A(b(x))+A(b(x)),
    A(b(x)) ≥ (√A(x)−p(x))².                                  (A3)

The last step uses √A(x)≥p(x). Consequently

    p(x)²/2 + ∫_x^b(x) p(y)dy ≤ p(x)√A(x).                     (A4)

In a sorted triple, two or more short edges occur exactly when both consecutive edges are short. Three occur exactly when the extreme points are short as well. If K₃ counts the short edges, then

    E[(K₃−1)₊] = Pr(K₃≥2)+Pr(K₃=3)
       = 6∫₀¹ [∫_x^b(x) p(y)dy + p(x)²/2] dx
       ≤ 6∫₀¹ p(x)√A(x)dx = 2t^(3/2).

Here the leftmost quantile is x, the other two are sorted, and A'=−2p almost everywhere. Since E K₃=3t this gives (A2).

For strictness, when t<1 there is a positive-measure set of x with b(x)<1. At almost every such x the quantile is continuous and p(x)>0. Write U for the part of the remaining tail with values at most q(x)+2r. If its complement in that tail has positive measure, it contains a positive measure of short pairs, by a countable cover with intervals of length r. Thus the measure of U is strictly smaller than √A(b(x)). Otherwise U has full measure in the tail, but the cross links fail to fill the rectangle. Indeed a positive mass of tail values exceeds q(x)+r+ε for some ε>0, and continuity at x gives positive mass in the first block within ε of q(x). In either case (A3) and then (A4) are strict on a set of positive measure.

### C. Antisymmetric kernel and the variance

The signed difference X−Y is symmetric and atomless even for an asymmetric law μ. Define

    W(x,y)=sgn(x−y)H(|x−y|)=2 Pr(X−Y≤x−y)−1.

Integrating W against y gives 2m(x)−1 by rearranging the independent summands. Also E m(X)=1/2. Thus, for iid X,Y,Z,

    d=E[W(X,Y)W(X,Z)].

Sort these three points. Let a,b be the ranks H of their consecutive distances and c the rank of their total span. Each of the three points is equally likely to play the shared role, hence

    3d=E[ac−ab+bc],          6d=1−E[(a+b−c)²].

The second equality uses E[a²+b²+c²]=1, since each unsorted distance rank is uniform on [0,1]. By (A1) the square is at most min(a,b)². For 0<t<1 choose r with H(r)=t, possible by continuity. Up to probability-zero ties at rank t, min(a,b)>t says that all three distances exceed r. By (A2),

    E[min(a,b)²] < ∫₀¹ 2t(1−3t+2t^(3/2)) dt = 1/7.

This proves d>1/7 and E m(X)²=(1+d)/4>2/7.

# Part II. The block upper bound and its inverse

Take N independent tables. Each table j reads a prescribed set of k distinct sites including j, with 2≤k≤N. Its entries and all other table entries are independent with common atomless law μ on the real line. Total score is the sum of the N table values. A peak beats all N single-site changes. Write p for the probability of this event at a specified string. Every string has the same p, so the expected number of peaks is 2^N p.

For **every choice of these neighborhoods**, with no regularity constraint on the numbers of tables reading each site,

    p ≤ (k+1)^(−N/k).                                             (1)

The right side is the probability in a union of independent blocks of k sites, when k divides N. This proves the block-model upper bound proposed by [Schmiegelt and Krug, 2014, p. 9 after (10)](https://arxiv.org/pdf/1306.1938#page=9). The inequality is an application of [Finner's generalized Hölder inequality](https://doi.org/10.1214/aop/1176989534). We give the short argument and a quantitative entropy proof below. We do not assert priority for this application.

Call a structure regular if every site belongs to exactly k tables. Say μ is a reflected Gamma law if

    X = a − b Z,     b>0,     Z ~ Gamma(shape 1/k, rate 1).

[Hwang, Schmiegelt, Ferretti and Krug, 2018, (57) and Appendix B](https://arxiv.org/pdf/1708.06556#page=27) give the special Gamma calculation and a variational analysis. See also [Schmiegelt, 2023, §3.2.6, (3.13)](https://kups.ub.uni-koeln.de/64747/1/Dissertation_Schmiegelt_Publikation.pdf#page=28). The following assertions include an inverse statement.

1. At finite N equality in (1) holds precisely for a union of k-site blocks with any law, or for a regular structure with reflected Gamma law. In particular at any cyclic adjacent size N>k the maximizing law is unique up to translation and positive scale.
2. On any sequence of regular structures with fixed k and a proportion bounded away from zero of sites outside k-site blocks, the Nth-root probabilities approach (k+1)^(−1/k) **if and only if** the input laws, after translation and positive rescaling, converge weakly to a reflected Gamma law. The laws and sizes may vary together. This applies in particular to adjacent rings as N increases. No tail bound is assumed.
3. If the proportion outside blocks tends to zero in regular structures then the Nth-root probabilities approach this bound uniformly in the input laws.
4. Section 5 extends the inverse statement to arbitrary structures. Section 6 treats marked scores and mean counts on a common directed allele graph.

The block restriction in the second assertion is essential. For example a union of k-site blocks attains the bound under every law. When k=1 the direct probability is 2^(−N), independently of μ.

## 1. Conditional scores and the finite inequality

Let A_i be the set of tables reading site i. View these as a labelled family of nonempty subsets of the table indices. Each table index lies in exactly k sets, counted with multiplicities. At a given string let the old entries be X_j. A change at site i replaces precisely the entries in A_i. For two different changes in the same table the new addresses are distinct, so all fresh entries are independent of each other and of the old entries.

For r≥1 let F_r be the distribution function of the sum of r iid entries and put

    T_r(x₁,…,x_r) = F_r(x₁+⋯+x_r).

Each sum law is atomless. In particular T_r has the uniform distribution on [0,1] under μ^r. Given the old entries the fresh comparisons are independent, giving

    p = E ∏_i T_{|A_i|}(X_{A_i}).                                (2)

Integrate one old variable at a time, applying ordinary Hölder with k equal exponents to the k factors containing that variable. Replace each of those factors by its conditional L^k norm in the integrated variable. Retain the labels of the sets even if some factor becomes constant. Repetition gives the product of the full L^k norms. Each is (k+1)^(−1/k), proving (1). The same proof works for other product spaces and nonnegative factors. It also gives a conditional-count extension. If Y is the number of single-site changes improving the score, then for every s≥0,

    E s^Y ≤ [∫₀¹ (s+(1−s)u)^k du]^(N/k)
          = [(1+s+⋯+s^k)/(k+1)]^(N/k).

Indeed use s+(1−s)T_r as each factor. In a union of k-site blocks all k factors within a block coincide, so this is exact.

## 2. The entropy deficit and the cost of an overlap

Use natural logarithms. Write D(P||Q) for relative entropy and TV(P,Q)=sup_E |P(E)−Q(E)|. Define probability laws

    dξ_r / dμ^r = (k+1) T_r^k,
    dν / dμ^N = (∏_i T_{|A_i|}) / p.

The laws are well defined since every T_r is positive almost surely. Relative entropies below are finite. The ν density and its marginal densities are bounded by 1/p, and each −log T_r has finite mean under the product measure. Denote marginals by subscripts on ν and write D_A = D(ν_A || μ^{|A|}). A direct calculation gives the deficit

    Δ = −log[p (k+1)^(N/k)]
      = D_all − (1/k)∑_i D_{A_i} + (1/k)∑_i D(ν_{A_i} || ξ_{|A_i|}).       (3)

For an ordering of the table indices, write P_j for all indices preceding j. The chain rule expresses the first difference on the right, multiplied by k, as

    ∑_i ∑_{j∈A_i} I_ν(X_j ; X_{P_j\A_i} | X_{P_j∩A_i}),          (4)

a sum of conditional mutual informations. Indeed the relative entropy contribution of X_j given all preceding variables occurs k times, and each restricted contribution conditions only on its predecessors within one A_i. Their difference is the conditional information displayed. This is the usual proof of the entropy cover inequality.

Suppose two labelled sets A,B meet and A is not contained in B. Order A\B first, then A∩B, then the rest. In (4) the terms from B at the indices of A∩B sum to I_ν(X_{A∩B};X_{A\B}). With several such pairs whose unions are disjoint, concatenate these orders. Earlier groups are disjoint from the current B and can only increase its contribution by the chain rule. Thus

    kΔ ≥ ∑_{(A,B)} [D(ν_A || ξ_{|A|}) + I_ν(X_{A∩B};X_{A\B})].  (5)

For r=|A| write ξ_{r,1} for one marginal of the symmetric law ξ_r, and

    δ_r = TV(ξ_r, ξ_{r,1}^{⊗r}).

If d and i are the two terms of a single bracket of (5), Pinsker's inequality gives TV(ν_A,ξ_r)≤√(d/2) and the distance of ν_A from the product of its two block marginals is at most √(i/2). Total variation contracts under marginalization, and for products the distances add as an upper bound. Consequently ξ_r differs from the product of its corresponding block marginals by at most

    ε = 3√(d/2) + √(i/2) ≤ √(5(d+i)).

By symmetry this works for every split of the same two sizes. On any subset of at least two coordinates one can choose such a split separating two of them. Marginalize to that subset and repeat in each part. Each split incurs at most ε, and r−1 splits produce the product of the singleton marginals. Thus δ_r≤(r−1)ε. We obtain the explicit estimate

    Δ ≥ (1/(5k)) ∑_{(A,B)} δ_{|A|}²/(|A|−1)².                   (6)

## 3. Finite equality

When Δ=0 each ν_{A_i}=ξ_{|A_i|} by (3) and (4). For distinct overlapping sets A,B, take the larger set first in (5). Its symmetric law is a product by (6). If the smaller set is contained in it, the smaller is also a product by marginalization. Otherwise reverse the order and apply (6) again.

If ξ_r is a product, write h_r for the density of its singleton marginal relative to μ. Then

    (k+1)T_r^k=∏_{j=1}^r h_r(X_j),    ess sup h_r=(k+1)^(1/r).    (7)

The essential supremum follows by independence and uniformity of T_r. On a table shared by A and B both singleton laws coincide with the same ν marginal. Equation (7) therefore forces |A|=|B|. Equal labelled sets present no restriction.

It follows that each connected component of the incidence graph between sites and tables has a common site degree r. Every site i is incident to its own table i, so the site and table labels within a component coincide. Counting incidences gives r=k. A component with only one distinct set A_i consequently consists of k sites sharing k tables, precisely a block. Every other component forces ξ_k to be a product.

Conversely blocks attain (1) directly. If ξ_k is a product and all sets have size k, (7) gives

    ∏_i T_k(X_{A_i}) = (k+1)^(−N/k) ∏_j h_k(X_j).

Integration proves equality. We now identify the law.

### The inverse step

Assume ξ_k is a product. In uniform quantile coordinates X=Q(U), the marginal density h_k(Q(u)) is nondecreasing in u by integration of the nondecreasing joint density. Set

    f(u) = [h_k(Q(u))/(k+1)^(1/k)]^(1/k).

Then 0<f≤1 almost everywhere and T_k=∏ f(U_i) almost surely. Hence the sum of k independent copies of −log f(U) has the exponential law of rate one. Taking positive kth roots of the Laplace transform gives (1+t)^(−1/k), the transform of Gamma(1/k,1). Uniqueness follows also by the moments of f(U) on [0,1]. If G denotes this Gamma distribution function, monotonicity forces

    f(u)=exp(−G^(−1)(1−u))    almost everywhere.                 (8)

Write q(s)=Q(1−G(s)) for s>0. In these coordinates the score T_k equals exp(−∑s_i) almost everywhere. As G has strictly positive density on the positive axis, this is ordinary Lebesgue almost everywhere on the positive orthant. Inverting the continuous sum distribution at its own ranks would give an additive functional equation for q. We establish the needed affine conclusion by the strict-order argument of §4, which also applies to limits.

If Q is a reflected Gamma quantile, the sum is ka minus b times a rate-one exponential, so T_k=exp(−∑s_i) and ξ_k is a product. This proves the converse directly.

## 4. Stability of the maximizing law

Fix k. Consider a sequence of input laws with δ_k tending to zero. Work in common uniform coordinates and index the scores T_k by n, writing T_n for short. Here n indexes the sequence and does not denote a sum size. By atomlessness the quantile map and its rank map are inverse almost surely. Thus the densities in §2 can be treated on the uniform cube without changing their distances.

The singleton densities h_n in these coordinates are nondecreasing, bounded by k+1 and integrate to one. Every subsequence has a further subsequence converging almost everywhere to a nondecreasing h. Indeed extract a diagonal subsequence at rational inputs and use monotonicity at continuity points of the limit. Bounded convergence gives L¹ convergence. Since δ_k tends to zero, the densities (k+1)T_n^k converge in L¹ along this subsequence to ∏h(u_i). Thus T_n converges in probability to a positive product with uniform law. The essential supremum and Laplace transform argument of (7)–(8) determines that product uniquely, so the entire sequence satisfies

    T_n → T_* = exp(−∑s_i)   in probability,   s_i=G^(−1)(1−u_i).             (9)

Let q_n(s)=Q_n(1−G(s)). These functions are decreasing, strictly for distinct interior quantiles by atomlessness. Apply a positive affine change to make q_n(1)=0 and q_n(2)=−1. Scores are unchanged.

**Strict sum comparisons.** For any fixed positive vectors x,y of length k with ∑x_i<∑y_i, eventually

    ∑ q_n(x_i) > ∑ q_n(y_i).                                    (10)

Choose one small open box just above x coordinatewise and another just below y, so that every first-box sum is strictly smaller than every second-box sum, with a uniform margin. Both boxes have positive probability. By (9) for every large n there are points in them at which the first score is strictly larger than the second. The distribution function defining the score is nondecreasing in the sum of q_n, and q_n is decreasing. This proves (10) at the specified vectors, without requiring pointwise convergence of the scores.

Apply (10) with two varying coordinates and the same k−2 remaining coordinates. For fixed intervals [a,b] and [c,d] in the positive axis with b−a<d−c, eventually

    q_n(a)−q_n(b) < q_n(c)−q_n(d).

Indeed compare (b,c) against (a,d). In particular on any fixed interval shorter than 1/m the variation is eventually at most 1/m by comparison with each of the m equal subintervals of [1,2]. The total variation there is one by normalization. On any compact subinterval of the positive axis, choose a finite grid of mesh smaller than 1/(2m), also including 1 and 2 in its covered range. Each cell consequently has eventual variation at most 1/m. This gives eventual boundedness on every compact interval and arbitrarily small oscillation on sufficiently fine fixed grids.

Taking a diagonal subsequence on rational points and using these grid estimates yields a further subsequence converging locally uniformly to a continuous decreasing function q. For the limit, interval variations are ordered by length. Equal lengths have equal variations by continuity, comparing to slightly longer intervals in both directions. Additivity of variation now forces q to be affine, with q(s)=1−s by normalization. Every subsequential limit agrees, proving local uniform convergence of the normalized quantiles. In particular their laws converge weakly. The same argument applied to a constant sequence proves the finite inverse statement of §3.

### Converse for arbitrary regular structures

Suppose instead that the laws after positive affine changes converge weakly to a reflected Gamma law. Its interior quantiles are continuous and strictly increasing. The normalized quantiles therefore converge at every interior probability, and the corresponding sum distribution functions converge uniformly to the continuous limiting one. This yields (9).

In uniform coordinates let h_* be the singleton density for the limiting product law ξ_k, so ∏h_*(u_i)=(k+1)T_*^k. Change measure in (2) to the product of these singleton laws on all N table coordinates. Because every coordinate occurs k times and all |A_i|=k,

    p (k+1)^(N/k) = E_* ∏_i [T_n(U_{A_i})/T_*(U_{A_i})].

Jensen's inequality gives

    0 ≤ Δ/N ≤ E_*[log T_* − log T_n]

on one k-coordinate block. Its tilted density is bounded by k+1. Under the original uniform law both negative log scores have the rate-one exponential distribution. Hence these logarithms are uniformly integrable also under the tilted measure. The right side tends to zero by (9), uniformly in N and the regular incidence structure.

### Many disjoint pairs

In a regular structure let m be the number of sites outside k-site block components. Every set A from such a site has an overlapping distinct neighbor B, as otherwise the component is a block. Choose a maximal collection of pairs with disjoint unions. Let D be the union of their table indices. Each nonblock A either meets D or meets a neighbor B that meets D. Each table lies in k sets, each having at most k² neighbors including itself. Thus m≤|D|k³. Every pair uses at most 2k tables, so at least m/(2k⁴) pairs occur. Equation (6) yields

    Δ/N ≥ (m/N) δ_k² / [10 k⁵ (k−1)²].                           (11)

When m/N is bounded below, approaching the upper growth bound implies δ_k→0. Together with the converse this establishes assertion 2, including its finite-size implication. Finally the exact block factors can be removed. On the remaining m sites the probability is at least 2^(−m) by positive association of the coordinatewise nondecreasing factors T_k of mean 1/2. This follows by applying the one-coordinate covariance inequality for monotone functions and then inducting on coordinates. Thus 0≤Δ≤m log 2, proving assertion 3.

## 5. Arbitrary incidence structures

The rate characterization extends to structures with unbounded site degrees. For fixed k≥2 write r_i=|A_i|, let I count sites with r_i≠k, and let m be the number of sites outside isolated k-site block components. There is a constant c_k>0, independent of the structure and the atomless law, such that

    Δ ≥ c_k (I + m δ_k²).                                       (12)

In particular the Nth-root probabilities on a sequence approach the block bound precisely when I/N tends to zero and, on every subsequence where m/N is bounded below by a positive constant, the laws converge after positive affine normalization to the reflected Gamma law. The condition on laws is vacuous if m/N tends to zero.

### High site degrees cannot absorb a positive fraction of low ones

Let L count the sites with r_i<k. Since ∑ r_i=kN,

    ∑_{r_i>k} (r_i−k) = ∑_{r_i<k} (k−r_i) ≤ (k−1)L.

In particular I≤kL. Consider the L tables whose own indices have low site degree. They contribute kL incidences and at most (k−1)L can lead to low sites. Thus at least L/k distinct low indices j have their table j also read in some higher-degree comparison A_i, r_i≥k. For each such j choose one i. The sets A_j and A_i meet at j and r_j<k≤r_i.

Write d_i=D(ν_{A_i} || ξ_{r_i}), so ∑d_i≤kΔ. For each r<k the singleton marginal ξ_{r,1} has distance at least

    η = k² / (2(k−1)(k+1)(2k+1))

from μ in total variation. Indeed let W=(k+1)T_r^k under μ^r, h=E[W|X₁]. Then Var W=k²/(2k+1). The product variance inequality gives Var W≤(r/2) E[(W−W′)²] where W′ replaces X₁ by an independent copy. This follows, for instance, by decomposing variance into increments of successive conditional expectations and applying conditional Jensen to each replacement. Since 0≤W≤k+1 and W is increasing, conditioning on X₁,X₁′ gives

    E[(W−W′)²] ≤ (k+1) E|W−W′| = (k+1) E|h(X₁)−h(X₁′)|
                ≤ 4(k+1) TV(ξ_{r,1},μ).

This proves the claim. Except for at most 2kΔ/η² selected low indices we have d_j≤η²/2. For those remaining, ν on table coordinate j is within η/2 of ξ_{r_j,1} and so has divergence at least η²/2 from μ by Pinsker.

For sites of degree above a fixed threshold H>k, the density of ξ_{r_i} is bounded by k+1, hence

    d_i ≥ ∑_{j∈A_i} D(ν_{ {j} } || μ) − log(k+1).

This uses the entropy chain rule. There are at most (k−1)L/(H−k) such sites. Summing shows that at most

    (2/η²) [kΔ + (k−1)L log(k+1)/(H−k)]

of the remaining selected indices could have chosen i with r_i>H. Fix H large enough that the coefficient of L is at most 1/(2k).

### Unlike bounded degrees have a fixed cost

It remains to bound the number b of selected pairs with r_j<k≤r_i≤H. Each selected site occurs on the low side once at most, and a high site can be chosen at most H times since each selected j belongs to A_i. Each table belongs to k sets, so any pair intersects the union of at most 2Hk(H+1) selected pairs, counting itself. Greedy selection gives at least b/[2Hk(H+1)] pairs with disjoint unions.

For such a pair write A=A_j and B=A_i, with r=|A|<s=|B|. The nonnegative cost

    d_j + d_i + δ_s² + 1{A is not contained in B} δ_r²

has a uniform positive lower bound depending only on k and H. Otherwise pass to a sequence with fixed sizes and fixed intersection size where this sum tends to zero. The laws ξ_s and ξ_r have singleton densities h_s and h_r relative to the common input law, allowed to vary along the sequence. By Pinsker and the common coordinate j their singleton marginals become equal in total variation. Both joint laws approach the products of their own singleton marginals. For B this is immediate. For A it follows either from the last term or, under containment, by marginalization from B and the two small divergences.

All densities and products here are bounded by (k+1)^H. Consequently the second moments of the joint densities and their respective products differ by o(1), since total variation controls L¹. The joint densities all have the same second moment C=(k+1)²/(2k+1)>1. Thus ∫h_r² dμ tends to C^(1/r), and ∫h_s² dμ tends to C^(1/s). But their difference tends to zero by the singleton estimate and boundedness. This is impossible.

Summing the pair costs gives O_k(Δ) by (3), (6) applied with B first, and (6) applied with A first to the noncontained pairs. Hence b=O_k(Δ). Combining with the degree threshold gives L/(2k)≤O_k(Δ), in particular I=O_k(Δ).

### The nonblock contribution and converse

There are at most kI incidences at irregular sites: their total is exactly kI since all remaining degrees are k. At most k²I sites can thus touch a table incident with an irregular site. Outside this exceptional family, every nonblock site touches a distinct overlapping set, also of size k. If all sets touching its tables were identical, the k sets and k tables would form an isolated block. Choose a maximal collection of these pairs with disjoint unions. As in §4 the union of table indices of the chosen pairs, together with the sites at distance one more overlap, covers at most 2k⁴ sites per pair. Hence m≤k²I+2k⁴·(number of pairs). Applying (6) and δ_k≤1 gives (12).

For the converse remove the isolated blocks, which have the exact comparison value. Tilt all remaining uniform coordinates by the fixed singleton density h_* of §4. Its relative entropy against the uniform is D_*=log(k+1)/k−1/(k+1), by integration under the tilted Gamma law. Applying Jensen to the change of measure gives

    Δ ≤ ∑_{i outside blocks} [−E_* log T_{r_i} − 1/(k+1)].

Each expectation of −log T_{r_i} is at most one because the tilt is increasing in each coordinate and the integrand decreasing. This follows by positive association and the untilted exponential rank law. For r_i=k the bracket tends to zero whenever the normalized laws converge to the reflected Gamma law, as in §4. Therefore Δ/N tends to zero if I/N→0 and the stated subsequence condition holds. To see this, pass on any subsequence to one on which m/N has a limit. A zero limit suffices by the uniform estimate, and a positive limit gives normalized convergence. Necessity follows from (12) and the inverse step of §4.

## 6. Positive marks and arbitrary allele graphs

### Strictness with a nontrivial positive mark

Fix 0<s<∞ with s≠1. Define

    Z = (1+s+⋯+s^k)/(k+1),    Δ_s = −log[(E s^Y)/Z^(N/k)].

There is a constant c(k,s)>0 such that Δ_s≥c(k,s)m. Thus equality requires a union of isolated blocks, and approaching the Nth-root bound is equivalent to m/N→0, irrespective of the entry laws.

Here are the details. Replace T_r throughout the deficit proof by V_r=s+(1−s)T_r. The normalized joint density is now W=V_r^k/Z. Its law is independent of r and μ since V_r is uniform between 1 and s. Equation (3) holds with Δ_s and these new densities. In (4)–(6) nothing depends on the specific factors. In §5 use ess sup W in place of k+1 in the density bounds, Var W>0 in the lower bound for the singleton variation, and E W²>1 in the bounded-degree mismatch. A decreasing factor works as well as an increasing one in the absolute-difference identity. This proves (12) with the new δ_k and a constant depending on k,s.

This time δ_k is bounded below uniformly in μ. Otherwise take a sequence along which it tends to zero. The singleton densities lie in a fixed compact subinterval of (0,∞). Under the original product measure, pass to a subsequential limit in distribution of one such density. The product of k independent copies then tends in law to the product of k independent copies of that limit. By the vanishing total variation, the difference of the joint density and the product of the singleton densities tends to zero in L¹. Thus log W is a sum of k iid bounded random variables in distribution.

But log W has a density proportional to exp(x/k) on a nondegenerate interval [a,b]. Its entire Laplace transform is proportional to

    [exp((z+1/k)b)−exp((z+1/k)a)]/(z+1/k),

with a simple zero at z=−1/k+2πi/(b−a). It cannot be the kth power of an entire function for k≥2. This proves the uniform gap. Conversely each nonblock factor lies between min(1,s) and max(1,s), and the blocks factor exactly, giving Δ_s=O_{k,s}(m).

### Mean number of peaks for any common finite allele graph

One may let each site take values in the same finite set of q alleles, with allowed single-site changes given by any fixed directed graph without loops or repeated arcs. Let d(a) count outgoing neighbors of allele a. Keep the table assumptions and write

    G(u) = ∑_a u^{d(a)}.

The expected number of peaks satisfies

    E[# peaks] ≤ [∫₀¹ G(u)^k du]^(N/k).                          (13)

Indeed for a fixed string the fresh addresses for all changes in a given table are distinct. Conditional on the old entries, its peak probability is the product of T_{r_i} raised to the corresponding d(a_i). The old entries have the same product law for every string. Summing over strings inside the integral gives the product of the functions G(T_{r_i}). Apply the repeated Hölder argument of §1. A block partition gives equality, even if the outdegrees vary. No equality classification for irregular allele graphs is needed here.

For the complete graph on q alleles, (13) becomes q^N [1+k(q−1)]^(−N/k). Replacing G(u) by ∑_a (s+(1−s)u)^{d(a)} similarly bounds the sum over all strings of the expected generating function of their improving changes. Distinguish q here from the quantile notation of the lower-end argument.

### Prior context and numerical controls

[Schmiegelt’s dissertation](https://kups.ub.uni-koeln.de/64747/1/Dissertation_Schmiegelt_Publikation.pdf) discusses allele graphs and mean counts in §§3.2.4–3.2.6 and the block question in the concluding discussion on p. 74. The elementary upper inequality in §1 follows from Finner immediately after conditioning. The subsequent sections address equality and stability, including nonuniform incidences. No result here relies on a numerical test of an infinite family.

For an exact control use reflected rate-one exponentials. On a comparison involving r independent variables, write w for the sum of their absolute values. Then T_r=exp(−w)∑_{j=0}^{r−1} w^j/j!. Expand products and integrate each monomial using ∫₀^∞ x^j exp(−cx) dx=j!/c^(j+1). This checks 1,197 labelled incidence structures. The 61 regular nonblock and 1,130 irregular structures all give strict inequalities, and the six blocks give equality. A separate calculation checks the directed degree profiles (0,1,2), (1,1,2) and (2,2,2), each on all 90 labelled structures with k=2 and N=2,3,4. In each profile 86 are strict, and four give equality. These examples use shape 1, so they are distinct from the shape 1/k attaining law.

Run the final two scripts as follows.

```sh
python3 -I -B upper_check.py
python3 -I -B graph_check.py
```

# Reproducible sources and expected outputs

The first eight source files are for Part I and the last two for Part II.

### gaps.cpp

```cpp
// Exact order certificate for K=1 rings and open paths. C++17 with assertions enabled.
// The implications are signed coefficient comparisons and addition on nine positive gaps.
#include <algorithm>
#include <array>
#include <cassert>
#include <cstdint>
#include <iostream>
#include <map>
#include <set>
#include <vector>
#ifdef NDEBUG
#error "Assertions must remain enabled"
#endif
using namespace std;
using Quad=array<int,4>;
using Gaps=array<int,9>;
using Mono=array<int,3>;
using Poly=vector<pair<Mono,int>>;
using State=array<signed char,211>; // -1 false, +1 true, 0 undetermined. 210 is true.
constexpr int unit=210;
vector<Quad> Q;
map<Quad,int> index_of;
vector<int> implication[420];
vector<pair<int,int>> addition[420];
int value(int literal){return (literal&1)?1:-1;}
Gaps coefficients(int literal){
 auto [a,b,c,d]=Q[literal/2];
 Gaps f{};
 for(int k=0;k<9;k++)
  f[k]=value(literal)*((a<=k&&k<b)-(c<=k&&k<d));
 return f;
}
void prepare(){
 for(int a=0;a<10;a++)for(int b=a+1;b<10;b++)
 for(int c=b+1;c<10;c++)for(int d=c+1;d<10;d++){
  index_of[{a,b,c,d}]=Q.size();Q.push_back({a,b,c,d});
 }
 assert(Q.size()==210);
 map<Gaps,int> ids;
 for(int i=0;i<420;i++)ids[coefficients(i)]=i;
 assert(ids.size()==420);
 for(int i=0;i<420;i++)for(int j=0;j<420;j++)if(j!=i){
  Gaps a=coefficients(i),b=coefficients(j),s{};
  bool le=true;
  for(int k=0;k<9;k++){
   s[k]=a[k]+b[k];
   if(a[k]>b[k])le=false;
  }
  if(le)implication[i].push_back(j);
  if(ids.count(s))addition[i].push_back({j,ids.at(s)});
 }
}
bool insert_literal(State& z,int literal){
 int i=literal/2,w=value(literal);
 if(z[i])return z[i]==w;
 z[i]=w;
 for(int j:implication[literal])if(!insert_literal(z,j))return false;
 for(auto [j,k]:addition[literal])
  if(z[j/2]==value(j)&&!insert_literal(z,k))return false;
 return true;
}

// Sparse expansion. A comparison is constant, one bit, or one minus a bit.
using Atom=vector<pair<int,int>>;
Atom win(int i,int j,int k,int l){
 if(i>j)swap(i,j);
 if(k>l)swap(k,l);
 if(i>k&&j>l)return {{unit,1}};
 if(i<k&&j<l)return {};
 if(i>k)return {{index_of.at({k,i,j,l}),1}};
 return {{unit,1},{index_of.at({i,k,l,j}),-1}};
}
Mono simplify(Mono m){
 sort(m.begin(),m.end());
 Mono v{unit,unit,unit};int n=0;
 for(int k=0;k<3;k++){
  int i=m[k];
  if(i==unit||(k&&m[k-1]==i))continue;
  bool needed=true;
  for(int j:m)if(j!=unit&&i!=j){
   const auto& f=implication[2*j+1];
   if(find(f.begin(),f.end(),2*i+1)!=f.end())needed=false;
  }
  if(needed)v[n++]=i;
 }
 return v;
}
map<Mono,array<int,46>> table;
vector<pair<int,int>> pairs;
void construct(){
 for(int x=0;x<9;x++)for(int y=0;y<9;y++)if(x!=y||x>0){
  int col=pairs.size();if(x<y)pairs.push_back({x,y});
  vector<int> free;
  for(int i=(x==y);i<9;i++)if(i!=x&&i!=y)free.push_back(i);
  int trials=0;
  for(int a:free)for(int b:free)if(a<b)for(int c:free)if(b<c){
   int inv=index_of.at({a,b,c,9});
   vector<int> left;
   for(int i:free)if(i!=a&&i!=b&&i!=c)left.push_back(i);
   for(int i:left)for(int j:left)if(i<j){
    vector<int> right;
    for(int k:left)if(k!=i&&k!=j)right.push_back(k);
    auto X=[&](int p){return win(x,p,i,j);};
    auto Y=[&](int p){return win(y,p,right[0],right[1]);};
    bool end=false;
    auto add=[&](const Atom& first,const Atom& second,int weight){
     for(auto [u,f]:first)for(auto [v,g]:second){
      auto& z=table[simplify({inv,u,v})];
      if(x==y){z[45]+=weight*f*g;continue;} // Triangle, ranks 1..9
      if(!end&&x<y)z[col]+=weight*f*g; // Fixed x<y, interior edge
      z[36+y]+=(end?2:1)*weight*f*g; // Fixed far rank y, paired end
     }
    };
    const Atom one{{unit,1}};
    add(X(b),Y(c),2);add(X(c),Y(b),2);
    add(X(a),one,-1);add(X(a),Y(9),-1);
    add(one,Y(a),-1);add(X(9),Y(a),-1);
    if(x==y){trials++;continue;}
    end=true;
    Atom Z=win(x,y,right[0],right[1]);
    add(X(b),Z,2);add(X(c),Z,2);
    add(X(a),Z,-2);add(one,Z,-1);add(X(9),Z,-1);
    trials++;
   }
  }
  assert(trials==210);
 }
 assert(pairs.size()==36);
}
int code(const Mono& x){return x[0]+211*(x[1]+211*x[2]);}
Mono decode(int k){return {k%211,(k/211)%211,k/(211*211)};}
int combined[211*211*211];
bool seen[211*211*211];
long long nodes=0,leaves=0,contradictions=0;
int depth=0;
void prove(const Poly& p,int constant,const State& z,int level){
 ++nodes;depth=max(depth,level);
 vector<int> keys;keys.reserve(p.size());
 for(const auto& [m,w]:p){
  Mono reduced{unit,unit,unit};int n=0;bool zero=false;
  for(int i:m){
   if(z[i]<0){zero=true;break;}
   if(!z[i])reduced[n++]=i;
  }
  if(zero)continue;
  if(!n){constant+=w;continue;}
  int k=code(reduced);
  if(!seen[k]){keys.push_back(k);seen[k]=true;}
  combined[k]+=w;
 }
 Poly q;q.reserve(keys.size());
 int bound=constant;
 array<int,210> priority{};
 for(int k:keys){
  int w=combined[k];combined[k]=0;seen[k]=false;
  if(!w)continue;
  Mono m=decode(k);q.push_back({m,w});
  bound+=min(0,w);
  int degree=1+(m[1]!=unit)+(m[2]!=unit);
  for(int i:m)if(i!=unit)priority[i]+=abs(w)*(4-degree);
 }
 if(bound>=0){++leaves;return;}
 if(q.empty()){
  cerr<<"Negative constant "<<constant<<" on a remaining branch"<<endl;
  exit(2);
 }
 int pivot=-1,best=0;
 for(int i=0;i<210;i++){
  int weight=priority[i]*(Q[i][3]==9?5:1);
  if(weight>best){pivot=i;best=weight;}
 }
 assert(pivot>=0&&!z[pivot]);
 for(int b:{0,1}){
  State child=z;
  if(insert_literal(child,2*pivot+b))prove(q,constant,child,level+1);
  else ++contradictions;
 }
}
int main(){
 prepare();construct();
 // Every upper set on pairs x<y is given by distinct positive column lengths,
 // decreasing from column y=8 leftwards, followed by zeros.
 set<uint64_t> different;
 for(int mask=1;mask<256;mask++){
  vector<int> cols;
  int y=9;
  for(int k=8;k>0;k--)if((mask>>(k-1))&1){
   --y;assert(k<=y);
   for(int x=y-k;x<y;x++)cols.push_back(y*(y-1)/2+x);
  }
  // The construction uses lexicographic pairs. Convert to their indices.
  array<bool,36> in{};
  uint64_t characteristic=0;
  for(int j=0;j<36;j++){
   auto [x,u]=pairs[j];
   if(find(cols.begin(),cols.end(),u*(u-1)/2+x)!=cols.end()){
    in[j]=true;characteristic|=uint64_t(1)<<j;
   }
  }
  assert(different.insert(characteristic).second);
  for(int i=0;i<36;i++)if(in[i])for(int j=0;j<36;j++)
   if(pairs[j].first>=pairs[i].first&&pairs[j].second>=pairs[i].second)assert(in[j]);
  Poly p;
  for(const auto& [m,v]:table){
   int coeff=0;
   for(int j=0;j<36;j++)if(in[j])coeff+=v[j];
   if(coeff)p.push_back({m,coeff});
  }
  // Quantitative gain on an interior edge with no outside restrictions.
  if(mask==255)p.push_back({Mono{index_of.at({0,7,8,9}),unit,unit},-86});
  State start{};start[unit]=1;
  prove(p,0,start,0);
  if(mask%32==0)cout<<"checked "<<mask<<" upper sets at "<<nodes<<" nodes"<<endl;
 }
 assert(different.size()==255&&nodes+contradictions==2*(leaves+contradictions)-255);
 cout<<"interior 255 sets, nodes "<<nodes<<" polynomial leaves "<<leaves
     <<" rejected branches "<<contradictions<<" depth "<<depth<<endl;
 for(int i=0;i<9;i++){
  Poly p;
  for(const auto& [m,v]:table){
   int coeff=0;
   for(int j=i;j<9;j++)coeff+=v[36+j];
   if(coeff)p.push_back({m,coeff});
  }
  // At a path of three edges with the full suffix, force a quantitative gap.
  if(i==0)p.push_back({Mono{index_of.at({0,7,8,9}),unit,unit},-264});
  State start{};start[unit]=1;
  prove(p,0,start,0);
  cout<<"checked paired end y >= "<<i<<" at "<<nodes<<" nodes"<<endl;
 }
 assert(nodes+contradictions==2*(leaves+contradictions)-264);
 cout<<"10 ranks, nodes "<<nodes<<" polynomial leaves "<<leaves
     <<" rejected branches "<<contradictions<<" depth "<<depth<<endl;
 Poly p;
 for(const auto& [m,v]:table)if(v[45])p.push_back({m,v[45]});
 p.push_back({Mono{index_of.at({1,7,8,9}),unit,unit},-28});
 State start{};start[unit]=1;
 prove(p,0,start,0);
 assert(nodes+contradictions==2*(leaves+contradictions)-265);
 cout<<"PASS 265 cases including triangle, nodes "<<nodes<<" polynomial leaves "<<leaves
     <<" rejected branches "<<contradictions<<" depth "<<depth<<endl;
}
```

```text
checked 32 upper sets at 239282 nodes
checked 64 upper sets at 425872 nodes
checked 96 upper sets at 598258 nodes
checked 128 upper sets at 804075 nodes
checked 160 upper sets at 949781 nodes
checked 192 upper sets at 1136894 nodes
checked 224 upper sets at 1340307 nodes
interior 255 sets, nodes 1601237 polynomial leaves 800679 rejected branches 134 depth 43
checked paired end y >= 0 at 1621124 nodes
checked paired end y >= 1 at 1633741 nodes
checked paired end y >= 2 at 1644196 nodes
checked paired end y >= 3 at 1654866 nodes
checked paired end y >= 4 at 1667055 nodes
checked paired end y >= 5 at 1685116 nodes
checked paired end y >= 6 at 1698875 nodes
checked paired end y >= 7 at 1708028 nodes
checked paired end y >= 8 at 1712901 nodes
10 ranks, nodes 1712901 polynomial leaves 856513 rejected branches 139 depth 43
PASS 265 cases including triangle, nodes 1714640 polynomial leaves 857383 rejected branches 139 depth 43
```

### cones.py

```python
"""Generate local score polynomials by direct role assignment, without inversion formulas.
Run through cones.cpp. The first 36 columns are interior-edge scores at fixed x<y.
Column 36+y gives the paired end score at far rank y, summed over x != y.
"""
from collections import Counter
from functools import lru_cache
from itertools import combinations, permutations, product
import sys

ranks = tuple(range(10))
quads = list(combinations(ranks, 4))
pairs = list(combinations(ranks[:-1], 2))
constant = (((), 1),)
forced = [frozenset(i for i, (a,b,c,d) in enumerate(quads)
                    if A <= a and B >= b and C >= c and D <= d)
          for A,B,C,D in quads]

@lru_cache(None)
def win(i, j, fresh):
    a,b = sorted([i,j])
    c,d = fresh
    if a > c and b > d:
        return constant
    if a < c and b < d:
        return ()
    if a > c:
        return (((quads.index((c,a,b,d)),),1),)
    return constant + (((quads.index((a,c,d,b)),),-1),)

def lose(i, j, fresh):
    return win(*fresh, tuple(sorted([i,j])))

def add(p, weight, *terms):
    for row in product(*terms):
        monomial = set()
        coeff = weight
        for factors, sign in row:
            monomial.update(factors)
            coeff *= sign
        # Remove factors implied true by one of the other factors.
        key = tuple(sorted(j for j in monomial if len(monomial & forced[j]) == 1))
        p[key] += coeff

def scores(x,y):
    pool = set(ranks)-{x,y}
    centre = Counter()
    end = Counter()
    # The ordered vertices i,j and unordered fresh pair f occupy the marked edge.
    # The other two edges receive the fresh pairs u,v, respectively.
    for i,j in permutations(sorted(pool),2):
        for f in combinations(sorted(pool-{i,j}),2):
            if 9 not in (i,j,*f):
                continue
            test = win(i,j,f) if 9 in f else lose(i,j,f)
            if not test:
                continue
            rest = pool - {i,j,*f}
            for u in combinations(sorted(rest),2):
                v = tuple(sorted(rest-set(u)))
                left,right = win(x,i,u),win(y,j,v)
                near,far = win(x,j,u),win(x,y,v)
                if 9 in f:
                    add(centre,2,test,left,right)
                    add(end,2,test,near,far)
                elif 9 == i:
                    add(centre,-1,test,right)
                    add(centre,-1,test,right,left)
                    add(end,-2,test,near,far)
                else:
                    assert 9 == j
                    add(centre,-1,test,left)
                    add(centre,-1,test,left,right)
                    add(end,-1,test,far)
                    add(end,-1,test,far,near)
    return centre,end

def upper_sets():
    # Enumerate by inclusion of each pair or exclusion of its entire downset.
    def recurse(in_set, out_set):
        if len(in_set)+len(out_set) == 36:
            if in_set:
                yield tuple(sorted(in_set))
            return
        k = min(set(range(36))-in_set-out_set)
        x,y = pairs[k]
        above = {i for i,(a,b) in enumerate(pairs) if a >= x and b >= y}
        below = {i for i,(a,b) in enumerate(pairs) if a <= x and b <= y}
        assert not above & out_set and not below & in_set
        yield from recurse(in_set | above,out_set)
        yield from recurse(in_set,out_set | below)
    cases = list(recurse(set(),set()))
    assert len(set(cases)) == len(cases) == 255
    return cases

def generate():
    cols = [Counter() for _ in range(45)]
    for x,y in permutations(range(9),2):
        p,q = scores(x,y)
        if x<y:
            cols[pairs.index((x,y))] = p
        else:
            assert p == cols[pairs.index((y,x))]
        cols[36+y].update(p)
        cols[36+y].update({k:2*v for k,v in q.items()})
    # The pair of smallest endpoint ranks enters only the full upper set.
    cols[pairs.index((0,1))][(quads.index((0,7,8,9)),)] -= 86
    # The far-right rank y=0 enters only the full suffix.
    cols[36][(quads.index((0,7,8,9)),)] -= 264
    print(len(quads))
    for q in quads:
        print(*q)
    terms = sorted(set().union(*(set(z) for z in cols)))
    terms = [k for k in terms if any(c[k] for c in cols)]
    assert all(0<len(k)<=3 for k in terms)
    print(len(terms))
    for k in terms:
        print(len(k),*k,*[c[k] for c in cols])
    cases = upper_sets()+[tuple(range(36+i,45)) for i in range(9)]
    print(len(cases))
    for row in cases:
        print(len(row),*row)
    print('generated',len(terms),'monomials,',len(cases),'tests',file=sys.stderr)

if __name__ == '__main__':
    generate()
```

### cones.cpp

```cpp
// Geometric certificate for K=1 open paths and rings. Input from cones.py.
// Closed chamber cones from ordered positions w_0=0, ..., w_9, dimension nine.
// A ray stores the set of inequalities at equality on it. Merge two rays only
// when their smallest common face contains no third ray.
#ifdef NDEBUG
#error Assertions must remain enabled.
#endif
#include <bitset>
#include <array>
#include <vector>
#include <cassert>
#include <iostream>
#include <numeric>
#include <algorithm>
using namespace std;
using Mark=bitset<220>;
using Test=array<int,4>;
using X=array<int,10>;
struct Ray {X x;Mark m;};
using Cone=vector<Ray>;
using Trials=vector<Test>;
int eval(const X&x,Test q){return x[q[1]]+x[q[2]]-x[q[0]]-x[q[3]];}
int huge=0;
pair<Cone,Cone> branch(Cone const&C,Test t,int id){
 Cone A,B;
 for(const auto& r:C){
  int u=eval(r.x,t);
  if(u<0)A.push_back(r);
  else if(u>0)B.push_back(r);
  else{Ray s=r;s.m.set(id);A.push_back(s);B.push_back(s);}
 }
 for(auto& r:C)if(int u=-eval(r.x,t);u>0)
 for(auto& s:C)if(int v=eval(s.x,t);v>0){
  Mark common=r.m&s.m;
  if(common.count()<7)continue;
  bool edge=true;
  for(auto& l:C)if(&l!=&s && &l!=&r && (l.m&common)==common){edge=false;break;}
  if(!edge)continue;
  Ray w{{},common};w.m.set(id);
  int g=0;
  for(int i=0;i<10;i++){
   w.x[i]=v*r.x[i]+u*s.x[i];g=gcd(g,w.x[i]);
  }
  assert(g>0);
  for(int& z:w.x)z/=g;
  huge=max(huge,w.x[9]);assert(w.x[9]<=256);
  A.push_back(w);B.push_back(w);
 }
 assert(A.size()>=9&&B.size()>=9);
 return {A,B};
}
Cone init(){
 Cone A;
 for(int i=1;i<=9;i++){
  Ray r{};
  for(int j=1;j<=9;j++){
   r.x[j]=j>=i;
   if(j!=i)r.m.set(j-1);
  }
  A.push_back(r);
 }
 return A;
}
Trials T;
#include <cstdlib>
using E=array<int,3>;
using P=vector<pair<E,int>>;
using W=array<int,45>;
struct Term{E key;W weight;};
vector<Term> terms;
vector<vector<int>> cases;
E to_key(int m){return E{m%211,(m/211)%211,m/(211*211)};}
int idx(E a){return a[0]+211*(a[1]+211*a[2]);}
constexpr int maxK=211*211*211;
int sums[maxK]; bool active[maxK];
void load(){
 int n;cin>>n;assert(cin&&n==210);
 for(int i=0;i<n;i++){
  Test q;for(auto& x:q){cin>>x;assert(cin&&0<=x&&x<=9);}
  assert(q[0]<q[1]&&q[1]<q[2]&&q[2]<q[3]);
  T.push_back(q);
 }
 cin>>n;assert(cin&&n==12595);
 for(int i=0;i<n;i++){
  Term t;t.key.fill(210);int k;cin>>k;assert(cin&&k>=1&&k<=3);
  for(int j=0;j<k;j++){cin>>t.key[j];assert(cin&&0<=t.key[j]&&t.key[j]<210);}
  for(auto& x:t.weight){cin>>x;assert(cin&&-100000<=x&&x<=100000);}
  terms.push_back(t);
 }
 cin>>n;assert(cin&&n==264);
 for(int i=0;i<n;i++){
  vector<int> v;int k;cin>>k;assert(cin&&k>=1&&k<=36);
  for(int j=0;j<k;j++){int m;cin>>m;assert(cin&&0<=m&&m<45);v.push_back(m);}
  cases.push_back(v);
 }
}
long long calls=0,pruned=0,deep=0;
void search(P const& p,int c,Cone const& C,int depth){
 calls++;
 deep=max(deep,(long long)depth);
 array<int,211> value{};value[210]=1;
 vector<int> keys;keys.reserve(p.size());
 auto sign=[&](int q)->int{
  if(value[q])return value[q];
  bool plus=false,minus=false;
  for(auto& r:C){
   int x=eval(r.x,T[q]);plus|=x>0;minus|=x<0;
   if(plus&&minus)break;
  }
  assert(plus||minus);
  return value[q]=plus?(minus?2:1):-1;
 };
 for(auto&[u,w]:p){
  E v{210,210,210};int len=0;bool skip=false;
  for(auto i:u){
   int a=sign(i);
   if(a<0){skip=true;break;}
   if(a==2)v[len++]=i;
  }
  if(skip)continue;
  if(!len){c+=w;continue;}
  int z=idx(v);
  if(!active[z])keys.push_back(z);
  active[z]=true;sums[z]+=w;
 }
 int lb=c;
 P child;child.reserve(keys.size());
 array<int,211> occ{};
 for(int z:keys){
  int w=sums[z];active[z]=false;sums[z]=0;
  if(!w)continue;
  E u=to_key(z);
  child.push_back({u,w});
  lb+=min(w,0);
  int d=1+(u[1]<210)+(u[2]<210);
  for(int i:u)if(i<210){
   occ[i]+=abs(w)*(4-d);
  }
 }
 if(lb>=0){pruned++;return;}
 if(child.empty()){
  cout<<"NEGATIVE "<<lb<<" on ";
  X y{};
  for(auto&r:C)for(int i=0;i<10;i++)y[i]+=r.x[i];
  for(int i:y)cout<<i<<" ";
  cout<<endl;exit(42);
 }
 long long best=0;int sel=-1;
 for(int i=0;i<210;i++)if(occ[i]){
  long long z=occ[i];
  if(T[i][3]==9)z*=5;
  if(z>best){best=z;sel=i;}
 }
 assert(sel>=0);
 auto [lo,hi]=branch(C,T[sel],sel+9);
 search(child,c,lo,depth+1);search(child,c,hi,depth+1);
}
int main(){
 load();
 int finished=0,worst=0;
 for(auto const& list:cases){
  P p;int norm=0;
  for(auto const& t:terms){
   int s=0;for(int j:list)s+=t.weight[j];
   if(s)p.push_back({t.key,s});
   norm+=abs(s);assert(norm<1000000);
  }
  worst=max(worst,norm);
  search(p,0,init(),0);
  finished++;
  if(finished%32==0||finished==255||finished==264)
   cout<<"checked "<<finished<<" calls "<<calls<<" leaves "<<pruned<<" depth "<<deep
       <<" max ray "<<huge<<" max norm "<<worst<<endl;
 }
 assert(calls==2*pruned-264);
 cout<<"PASS 255 interior upper sets + 9 paired end suffixes"<<endl;
}
```

```text
checked 32 calls 268630 leaves 134331 depth 43 max ray 25 max norm 28986
checked 64 calls 469374 leaves 234719 depth 43 max ray 25 max norm 28986
checked 96 calls 654910 leaves 327503 depth 43 max ray 25 max norm 28986
checked 128 calls 798868 leaves 399498 depth 43 max ray 33 max norm 28986
checked 160 calls 1006354 leaves 503257 depth 43 max ray 33 max norm 28986
checked 192 calls 1176688 leaves 588440 depth 43 max ray 33 max norm 28986
checked 224 calls 1362880 leaves 681552 depth 43 max ray 33 max norm 28986
checked 255 calls 1600167 leaves 800211 depth 43 max ray 33 max norm 28986
checked 256 calls 1620050 leaves 810153 depth 43 max ray 33 max norm 113168
checked 264 calls 1711796 leaves 856030 depth 43 max ray 33 max norm 113168
PASS 255 interior upper sets + 9 paired end suffixes
```

### placement.cpp

```cpp
// Independent check of the exchange formula against all labelled role placements.
// C++17. All sum comparisons use exact integers on generic distinct values.
#include <algorithm>
#include <array>
#include <cassert>
#include <iostream>
#include <numeric>
#include <random>
#include <set>
#include <vector>
using namespace std;
using Placement=array<int,12>;
using Nine=array<int,9>;
bool generic(Placement const& x){
 set<int> sums;
 for(int i=0;i<12;i++)for(int j=0;j<i;j++)sums.insert(x[i]+x[j]);
 return sums.size()==66;
}
long long assigned(array<int,4> const& edges,array<int,4> const& fresh){
 long long choices=1;
 for(int i=0;i<4;i++){
  int k=0;
  for(int j:fresh)k+=edges[i]>j;
  choices*=max(0,k-i);
 }
 return choices;
}
struct Total{long long count=0,wins=0,base=0;};
void match(vector<int> const& left,array<int,4> fresh,array<int,4>const& e,
           array<int,4>const& b,bool hasMax,Total& out){
 if(left.empty()){
  out.count+=24;out.wins+=assigned(e,fresh);
  if(hasMax)out.base+=assigned(b,fresh);
  return;
 }
 for(int i=1;i<(int)left.size();i++){
  fresh[4-left.size()/2]=left[0]+left[i];
  vector<int> rest;
  for(int j=1;j<(int)left.size();j++)if(j!=i)rest.push_back(left[j]);
  match(rest,fresh,e,b,hasMax,out);
 }
}
Total complete(Placement X){
 Total out;
 for(int k=0;k<4096;k++)if(__builtin_popcount(k)==4){
  vector<int> a,b;
  for(int i=0;i<12;i++)((k>>i)&1?a:b).push_back(X[i]);
  do{
   if(a[1]>a[3])continue;
   array<int,4> e{},base{};
   for(int i=0;i<4;i++){
    int j=(i+1)%4;
    e[i]=a[i]+a[j];
    base[i]=a[i]==X[11]||a[j]==X[11]?e[i]+100000000:e[i];
   }
   sort(e.begin(),e.end());sort(base.begin(),base.end());
   match(b,{},e,base,(k>>11)&1,out);
  }while(next_permutation(a.begin()+1,a.end()));
 }
 assert(out.count==3742200);
 return out;
}
pair<long long,long long> correction(Placement X){
 long long result=0,uncorrected=0;
 int d=X[11];
 for(int I=0;I<11;I++)for(int J=I+1;J<11;J++){
  vector<int> w;
  for(int i=0;i<11;i++)if(i!=I&&i!=J)w.push_back(X[i]);
  for(int x:w)for(int y:w)if(x<y&&x+y>X[I]+X[J]){
   vector<int> f;
   for(int a:w)if(a!=x&&a!=y)f.push_back(a);
   for(int a:f)for(int b:f)if(a<b)for(int c:f)if(b<c&&a+d<b+c){
    vector<int> h;
    for(int v:f)if(v!=a&&v!=b&&v!=c)h.push_back(v);
    for(int i=0;i<4;i++)for(int j=i+1;j<4;j++){
     int U=h[i]+h[j],W=accumulate(h.begin(),h.end(),0)-U;
     int gain=(x+b>U&&y+c>W)+(x+c>U&&y+b>W);
     int loss=(x+a>U)*(1+(y+d>W))+(y+a>W)*(1+(x+d>U));
     result+=2*gain-loss;
     uncorrected+=2*(gain-(x+a>U)-(y+a>W));
    }
   }
  }
 }
 return {result,uncorrected};
}
int main(){
 mt19937 rng(71823);
 int controls=0;
 for(int k=0;k<12;k++){
  Placement X{};
  do{
   for(int i=0;i<12;i++){
    if(k<2)X[i]=(k?-1:1)*(1<<i);
    else X[i]=int(rng()%1000000);
   }
   sort(X.begin(),X.end());
  }while(!generic(X));
  auto z=complete(X);auto [plus,bad]=correction(X);
  assert(plus==2*(z.wins-z.base)&&plus>=0);
  if(k==0)assert(z.wins==356400&&z.base==356400);
  if(bad!=plus)++controls;
  cout<<k<<" wins "<<z.wins<<" baseline "<<z.base<<" double difference "<<plus<<" wrong "<<bad<<endl;
 }
 assert(controls>0);
 cout<<"PASS direct counts on 12 generic placements of 12 distinct values. Double-loss control rejected "<<controls<<" times"<<endl;
}
```

```text
0 wins 356400 baseline 356400 double difference 0 wrong 0
1 wins 409860 baseline 356400 double difference 106920 wrong 73320
2 wins 407795 baseline 363042 double difference 89506 wrong 78024
3 wins 373144 baseline 362964 double difference 20360 wrong 20360
4 wins 386983 baseline 362520 double difference 48926 wrong 44162
5 wins 400606 baseline 363090 double difference 75032 wrong 65678
6 wins 389171 baseline 363378 double difference 51586 wrong 47986
7 wins 394728 baseline 363774 double difference 61908 wrong 52010
8 wins 408571 baseline 362208 double difference 92726 wrong 79794
9 wins 392046 baseline 362550 double difference 58992 wrong 50676
10 wins 384288 baseline 363582 double difference 41412 wrong 40680
11 wins 412584 baseline 363264 double difference 98640 wrong 71860
PASS direct counts on 12 generic placements of 12 distinct values. Double-loss control rejected 10 times
```

### boundary.cpp

```cpp
// Direct finite checks for the boundary grouping in FOUR.md.
// Label vertices in order, identify a path with its reversal, fresh pairs unordered.
// Exhaustive matching counts and local edge expansions are separate algorithms.
#include <algorithm>
#include <cassert>
#include <iostream>
#include <numeric>
#include <random>
#include <set>
#include <vector>
#ifdef NDEBUG
#error Assertions must remain enabled.
#endif
using namespace std;
using V=vector<int>;
using Z=long long;

struct Direct { Z total=0,wins=0,base=0; };
Z assign(V const& scores,V const& fresh) {
 Z ans=1;
 for(size_t k=0;k<scores.size();++k){
  int less=0;
  for(int u:fresh)less+=u<scores[k];
  if(less<=int(k))return 0;
  ans*=less-int(k);
 }
 return ans;
}
void matching(V& free,V& pairs,V const& truth,V const& base,Direct& result){
 if(free.empty()){
  result.total+=pairs.size()==3?6:24;
  result.wins+=assign(truth,pairs);
  if(!base.empty())result.base+=assign(base,pairs);
  return;
 }
 int a=free.back();free.pop_back();
 for(size_t i=0;i<free.size();++i){
  swap(free[i],free.back());int b=free.back();free.pop_back();
  pairs.push_back(a+b);
  matching(free,pairs,truth,base,result);
  pairs.pop_back();
  free.push_back(b);swap(free[i],free.back());
 }
 free.push_back(a);
}
Direct direct(V const& all){
 Direct result;
 int n=all.size(),m=(n-1)/3;
 for(int mask=0;mask<(1<<n);mask++)if(__builtin_popcount(mask)==m+1){
  V v,f,p;
  for(int i=0;i<n;++i)(mask&(1<<i)?v:f).push_back(all[i]);
  do{
   if(v.front()>v.back())continue;
   V e,b;
   for(int i=0;i<m;i++){
    int s=v[i]+v[i+1];
    e.push_back(s);
    if(mask&(1<<(n-1)))
     b.push_back(max(v[i],v[i+1])==all.back()?100000000:s);
   }
   sort(e.begin(),e.end());sort(b.begin(),b.end());
   matching(f,p,e,b,result);
  }while(next_permutation(v.begin(),v.end()));
 }
 return result;
}

struct Local {Z G=0,H=0,wrong=0;};
Local local(V const& w,int minY){
 Local r;
 int d=w.back();
 for(int x:w)for(int y:w)if(x!=d&&y!=d&&x!=y&&y>minY){
  V s;
  for(int z:w)if(z!=d&&z!=x&&z!=y)s.push_back(z);
  assert(s.size()==7);
  for(int a:s)for(int b:s)if(a<b)for(int c:s)if(b<c&&a+d<b+c){
   V h;
   for(int z:s)if(z!=a&&z!=b&&z!=c)h.push_back(z);
   int sum=accumulate(h.begin(),h.end(),0);
   for(int i=0;i<4;i++)for(int j=0;j<i;j++){
    int u=h[i]+h[j],v=sum-u;
    r.G+=2*((x+b>u&&y+c>v)+(x+c>u&&y+b>v))-
       (x+a>u)*(1+(y+d>v))-(y+a>v)*(1+(x+d>u));
    r.H+=(x+y>v)*(2*((x+b>u)+(x+c>u)-(x+a>u))-1-(x+d>u));
    r.wrong+=(x+y>v)*(2*((x+b>u)+(x+c>u)-(x+a>u))-2);
   }
  }
 }
 return r;
}
Local outside(V const& all){
 if(all.size()==10)return local(all,-100000000);
 Local result;
 for(int z:all)for(int a:all)for(int b:all)
 if(z!=all.back()&&a<b&&b!=all.back()&&z!=a&&z!=b){
  V inside;
  for(int v:all)if(v!=z&&v!=a&&v!=b)inside.push_back(v);
  Local k=local(inside,a+b-z);
  assert(k.G>=0&&k.G+2*k.H>=0);
  result.G+=k.G;result.H+=k.H;result.wrong+=k.wrong;
 }
 return result;
}
int main(){
 mt19937 rng(143057);
 for(int m:{3,4}){
  int controls=0;Z total=m==3?226800:194594400;
  for(int test=0;test<5;test++){
   V v(3*m+1);set<int> sums;
   do{
    sums.clear();
    for(size_t i=0;i<v.size();++i){
     v[i]=test<2?(test?-1:1)*(1<<i):int(rng()%1000000);
     for(size_t j=0;j<i;++j)sums.insert(v[i]+v[j]);
    }
   }while(sums.size()!=v.size()*(v.size()-1)/2);
   sort(v.begin(),v.end());
   Direct d=direct(v); Local k=outside(v);
   assert(d.total==total);
   assert(k.G>=0&&k.G+2*k.H>=0);
   // Two end scores H and (m-2) equal interior scores G before reversal.
   assert(4*(d.wins-d.base)==2*k.H+(m-2)*k.G);
   if(k.wrong!=k.H)++controls;
   if(!test)assert(d.wins==d.base&&d.wins==(m==3?total*11/70:total*159/1820));
   cout<<"length "<<m<<" trial "<<test<<" of "<<d.total<<" wins "<<d.wins
       <<" baseline "<<d.base<<" end "<<k.H<<" middle "<<k.G<<" wrong end "<<k.wrong<<endl;
  }
  assert(controls>0);
  cout<<"PASS length "<<m<<" control rejections "<<controls<<endl;
 }
}
```

```text
length 3 trial 0 of 226800 wins 35640 baseline 35640 end 0 middle 0 wrong end 0
length 3 trial 1 of 226800 wins 37260 baseline 35640 end 1280 middle 3920 wrong end -400
length 3 trial 2 of 226800 wins 38092 baseline 35882 end 1662 middle 5516 wrong end 978
length 3 trial 3 of 226800 wins 37692 baseline 35688 end 1440 middle 5136 wrong end 1008
length 3 trial 4 of 226800 wins 36194 baseline 35916 end 172 middle 768 wrong end 172
PASS length 3 control rejections 3
length 4 trial 0 of 194594400 wins 17000280 baseline 17000280 end 0 middle 0 wrong end 0
length 4 trial 1 of 194594400 wins 18390240 baseline 17214120 end 508640 middle 1843600 wrong end -107360
length 4 trial 2 of 194594400 wins 18346101 baseline 17407480 end 382306 middle 1494936 wrong end 273830
length 4 trial 3 of 194594400 wins 18208508 baseline 17380648 end 336527 middle 1319193 wrong end 271982
length 4 trial 4 of 194594400 wins 18607422 baseline 17438658 end 493189 middle 1844339 wrong end 243910
PASS length 4 control rejections 4
```

### controls.py

```python
"""An exact failure of the conditional two-edge path bound and a max-order control."""
from itertools import combinations, permutations

def placements(values):
    assert len(set(sum(p) for p in combinations(values,2))) == 21
    d=max(values)
    total=baseline=win=0
    for x,y,z,a,b,c,e in permutations(values):
        if x>z or a>b or c>e:
            continue
        total+=1
        u=x+y>a+b
        v=y+z>c+e
        win+=u and v
        baseline+=d in (x,y,z) and (u or d in (x,y)) and (v or d in (y,z))
    return win,baseline,total

for values,expected in [([0,9,11,18,19,25,31],178),([1<<i for i in range(7)],180)]:
    result=placements(values)
    print(values,'wins, baseline, total',result)
    assert result==(expected,180,630)
```

```text
[0, 9, 11, 18, 19, 25, 31] wins, baseline, total (178, 180, 630)
[1, 2, 4, 8, 16, 32, 64] wins, baseline, total (180, 180, 630)
```

### sharpness.py

```python
"""Direct controls for both best full-set constants."""
from itertools import combinations
def scores(V):
    assert len(V)==10 and len(set(sum(p) for p in combinations(V,2)))==45
    assert list(V)==sorted(V)
    d=V[-1]
    assert V[0]+d<V[7]+V[8]
    g=h=0
    for x in V[:-1]:
        for y in V[:-1]:
            if x==y:continue
            W=set(V)-{d,x,y}
            for a,b,c in combinations(sorted(W),3):
                if a+d>b+c:continue
                rest=W-{a,b,c}
                for U in combinations(rest,2):
                    l=sum(U)
                    r=sum(rest)-l
                    X=lambda v:x+v>l
                    Y=lambda v:y+v>r
                    g+=2*X(b)*Y(c)+2*X(c)*Y(b)-X(a)*(1+Y(d))-Y(a)*(1+X(d))
                    h+=(x+y>r)*(2*X(b)+2*X(c)-2*X(a)-1-X(d))
    assert g%2==0
    return g//2,2*h+g
if __name__=='__main__':
    for base in [[0,2,6,17,28,46,53,55,56,110],[0,2,9,26,36,46,49,51,52,102]]:
        for sign in [1,-1]:
            V=[1024*v+sign*2**i for i,v in enumerate(base)]
            result=scores(V)
            assert result==((92,264) if base[2]==6 else (86,276))
            print(V,result)
```

```text
[1, 2050, 6148, 17416, 28688, 47136, 54336, 56448, 57600, 113152] (92, 264)
[-1, 2046, 6140, 17400, 28656, 47072, 54208, 56192, 57088, 112128] (92, 264)
[1, 2050, 9220, 26632, 36880, 47136, 50240, 52352, 53504, 104960] (86, 276)
[-1, 2046, 9212, 26616, 36848, 47072, 50112, 52096, 52992, 103936] (86, 276)
```

### root.py

```python
"""Two independent rational enclosures of the comparison growth constant."""
from fractions import Fraction as F
D=10**40
def det(x,n=30):
    z=1/x
    assert 1<=z<=2
    a,b=F(1),F(1)
    for j in range(1,n+1):
        b-=z*a*(1-F(2,3*j))
        a*=2*z/F(3*j*(3*j+1))
    return b-3*a,b
lo,hi=D//2,3*D//5
while lo+1<hi:
    mid=(lo+hi)//2
    a,b=det(F(mid,D))
    assert a>0 or b<0
    if a>0:hi=mid
    else:lo=mid
assert det(F(lo,D))[1]<0<det(F(hi,D))[0]
print('determinant',lo,hi,'scale',D)
L=[F(1),F(1,2)]
for i in range(2,181):
    L.append((2*L[-1]+sum(L[j]*L[i-2-j] for j in range(i-1)))/(3*i+1))
assert L[2:4]==[F(2,7),F(11,70)]
# All eigenvalues except the largest have square at most 1/12.
# Tr(M^180) = L[178]/3. Bound the residual by (1/12)^89 / 3.
assert F(lo,D)**180 < (L[178]-F(1,12)**89)/3 < L[178]/3 < F(hi,D)**180
print('trace 180 agrees. Infima at N=2..10:', *(a/3 for a in L[:9]))
assert F(1,16*300)*F(11,37800)>F(1,17000000)
```

```text
determinant 5546205234742298178103412240022423298968 5546205234742298178103412240022423298969 scale 10000000000000000000000000000000000000000
trace 180 agrees. Infima at N=2..10: 1/3 1/6 2/21 11/210 53/1820 47/2912 8669/968240 317311/63903840 21998741/7987980000
```

### upper_check.py

```python
"""Independent exact checks of UPPER.md on reflected exponential inputs.
The product law in this test is reflected Gamma with shape 1, rather than 1/k.
It provides a strict test on every nonblock case sampled, including regular ones.
"""
from fractions import Fraction as F
from itertools import combinations, product
from functools import lru_cache
from collections import Counter
from math import comb, factorial, prod

@lru_cache(None)
def window(n,A):
    terms=[]
    for exps in product(range(len(A)),repeat=len(A)):
        if sum(exps)>=len(A):
            continue
        deg=[0]*n
        for j,d in zip(A,exps):
            deg[j]=d
        terms.append(tuple(deg))
    assert len(terms)==comb(2*len(A)-1,len(A))
    return tuple(terms)

def integrate(n,parts):
    # In the exponential generating-function basis y^d/d!, multiplication
    # uses only binomial coefficients. Integration against e^(-c y)
    # gives exactly c^(-1-d).
    zero=(0,)*n
    p={zero:1}
    rate=[1]*n
    for A in parts:
        for i in A:
            rate[i]+=1
        q=Counter()
        for a,coeff in p.items():
            for b in window(n,A):
                power=tuple(i+j for i,j in zip(a,b))
                q[power]+=coeff*prod(comb(i+j,i) for i,j in zip(a,b))
        p=dict(q)
    return sum(F(c,prod(t**(1+d) for t,d in zip(rate,v)))for v,c in p.items())

@lru_cache(None)
def check(n,k,parts):
    def blocked():
        return all(len(a)==k and parts.count(a)==k for a in parts)
    block=blocked()
    regular=all(len(a)==k for a in parts)
    truth=integrate(n,parts)
    upper=F(1,(k+1)**n)
    assert truth**k<=upper
    assert (truth**k==upper)==block
    if n<=4:
        sub={mask:integrate(n,[p for j,p in enumerate(parts) if mask>>j&1])
             for mask in range(1<<n)}
        for marker in (F(1,2),F(2)):
            mark=sum(q*marker**(n-bin(m).count('1'))*(1-marker)**bin(m).count('1')
                     for m,q in sub.items())
            bound=(sum(marker**j for j in range(k+1))/(k+1))**n
            assert mark**k<=bound
            assert (mark**k==bound)==block
    return 'block' if block else 'regular nonblock' if regular else 'irregular',truth

def test(n,k):
    choices=[[a for a in combinations(range(n),k)if j in a] for j in range(n)]
    count=Counter()
    for tables in product(*choices):
        parts=tuple(sorted(tuple(j for j,v in enumerate(tables)if i in v) for i in range(n)))
        label,truth=check(n,k,parts)
        count[label]+=1
    assert sum(count.values())==comb(n-1,k-1)**n
    assert count['block']==(factorial(n)//(factorial(n//k)*factorial(k)**(n//k))if n%k==0 else 0)
    print('N',n,'k',k,dict(sorted(count.items())))
    return count

if __name__=='__main__':
    counts=Counter()
    for n in range(2,5):
        for k in range(2,n+1):
            counts.update(test(n,k))
    counts.update(test(5,2))
    # A regular triangle under reflected exponential entries is strictly below the block bound.
    status,p=check(3,2,((0,1),(0,2),(1,2)))
    assert status=='regular nonblock' and p**2<F(1,27)
    print('triangle',p,'square',p*p,'below',F(1,27))
    print('PASS',sum(counts.values()),'labelled structures',dict(sorted(counts.items())))
```

```text
N 2 k 2 {'block': 1}
N 3 k 2 {'irregular': 6, 'regular nonblock': 2}
N 3 k 3 {'block': 1}
N 4 k 2 {'block': 3, 'irregular': 72, 'regular nonblock': 6}
N 4 k 3 {'irregular': 72, 'regular nonblock': 9}
N 4 k 4 {'block': 1}
N 5 k 2 {'irregular': 980, 'regular nonblock': 44}
triangle 140/729 square 19600/531441 below 1/27
PASS 1197 labelled structures {'block': 6, 'irregular': 1130, 'regular nonblock': 61}
```

### graph_check.py

```python
"""Finite checks under reflected exponentials. Slow direct sum by allele assignments."""
from itertools import combinations,product
from fractions import Fraction as F
from collections import Counter
from math import comb,factorial,prod
from functools import lru_cache

@lru_cache(None)
def score(windows,n):
    # Conditional score for r positions is exp(-w) sum_{j<r} w^j/j!.
    terms={(0,)*n:F(1)}
    rates=[1]*n
    for A in windows:
        if len(A)==0:raise ValueError
        for i in A:rates[i]+=1
        row=Counter()
        for v in product(range(len(A)),repeat=len(A)):
            if sum(v)>=len(A):continue
            for old,w in terms.items():
                new=list(old)
                for j,i in enumerate(A):new[i]+=v[j]
                row[tuple(new)]+=w/prod(factorial(j) for j in v)
        terms=row
    return sum(w*prod(F(factorial(j),r**(j+1)) for j,r in zip(X,rates))for X,w in terms.items())

def check(tables,degrees):
    n=len(tables)
    k=len(tables[0])
    rows=[tuple(i for i,t in enumerate(tables) if j in t) for j in range(n)]
    blocks=all(len(a)==k and rows.count(a)==k for a in rows)
    rhs=sum(F(1,1+sum(x))for x in product(degrees,repeat=k))
    lhs=sum(score(tuple(sorted(A for A,d in zip(rows,x) for _ in range(d))),n)
            for x in product(degrees,repeat=n))
    assert (lhs**k==rhs**n)==blocks
    assert lhs**k<=rhs**n
    return int(blocks)
for degrees in [(0,1,2),(1,1,2),(2,2,2)]:
    counts=Counter()
    for n in (2,3,4):
        opts=[[a for a in combinations(range(n),2) if i in a]for i in range(n)]
        for t in product(*opts):
            counts[check(t,degrees)]+=1
    print('degrees',degrees,'strict',counts[0],'equality',counts[1])
    assert counts=={0:86,1:4}
```

```text
degrees (0, 1, 2) strict 86 equality 4
degrees (1, 1, 2) strict 86 equality 4
degrees (2, 2, 2) strict 86 equality 4
```
