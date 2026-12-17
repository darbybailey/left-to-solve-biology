# Rounded peak probabilities and counterexamples to the maximum-entry comparison

Darby Bailey (@darbybailey) with OpenAI Codex · 17 December 2026

**For independent mathematical review.** We examine Conjectures 1 and 2 in Vlada Limic and Robin Pemantle, [More rigorous results on the Kauffman–Levin model of evolution](https://doi.org/10.1214/009117904000000081), Annals of Probability 32 (2004), 2149–2178. See also the [authors' preprint](https://arxiv.org/abs/math/0308282). In this note the tables are abstract independent random arrays.

* Part I gives a law-uniform bound with an explicit vanishing adjustment **inside** the ceiling. With the literal ceiling of N/K and N at least 2(K+1), the sharp uniform coefficient is 4/3. The distinction matters even for one fixed entry law. The known maximum-entry transition is credited in §7.
* Parts II and III give two finite counterexamples to Conjecture 2. The maximum-entry probability is denoted by p_* or by the corresponding lower bound L when only an inequality is needed. The second example includes two standalone arithmetic checks. They evaluate bounds proved in the text, without enumerating an enormous ring.
* Part IV gives an asymptotic family, then a single fixed smooth distribution exhibiting separation along subsequences. The parts are independent, and equation numbers and auxiliary symbols restart in each. Throughout, K is one less than the window width k.

These questions concern the comparison across entry distributions. The separate fixed-width uniform growth-constant problem on the desk remains open here. These arguments rely on the cited literature where indicated and are not a machine-checked proof.

# Part I. A distribution-free lower bound for adjacent NK peak probabilities

Local mathematical argument for independent review. The issue addressed here is the large-width constant in [Limic and Pemantle (2004), Theorem 2.2 and Conjecture 1](https://doi.org/10.1214/009117904000000081). We specify the rounding explicitly throughout.

## 1. The result

Let k=K+1. For N≥k let p(N,K) be the probability that a fixed string, chosen independently of the random tables, is a strict local maximum of the binary adjacent NK model. All entries are iid from an arbitrary atomless real law. No moment hypothesis is needed. The law may vary with N and k.

Write L=log k and ε=1/log L for sufficiently large k. Then uniformly in the law and N,

    −log p(N,K) ≤ (1+o(1)) L · ceil(N/((1−ε)k)).                        (1)

In particular, if N/k→∞ and k→∞,

    log p(N,K) ∼ −(N/k) log k.                                         (2)

For fixed nonintegral limiting N/k the number of blocks in (1) is eventually ceil(lim N/k). We do not remove the adjustment inside the ceiling at integer limits.

The proof separates an upper 1/k fraction of draws, which can be assigned to short groups, from a nonnegative deficit variable on the remainder. Downward exponential tilting of this deficit always exists. A sublogarithmic number of extra high entries covers fluctuations of the tilted partial sums. The entropy argument charges only a near-unit-probability event in each block and avoids imposing a likelihood-ratio bound on individual samples.

## 2. One high window

At the fixed string, condition on the N original entries. Each flip changes a consecutive k-window. The k fresh entries used by one flip are independent of those for every other flip, since a shared table is read at distinct modified words. Thus if every old window has sum at least t, where

    Pr(X₁+⋯+X_k ≥ t)=1/k,

all comparisons favor the original string with conditional probability at least (1−1/k)^N. The independent copies X_i have the entry law. The sum has no atoms, so such a t exists.

Choose a cutoff u with Pr(X>u)=1/k. A high draw has value u+J, conditional on X>u, and an ordinary draw has value u−D, conditional on X≤u. Both J and D are nonnegative. In a window with r high draws and n=k−r ordinary ones, the sum has law

    ku + J₁+⋯+J_r − (D₁+⋯+D_n),

with all conditional magnitudes independent. Write P_r for the mass at r of Binomial(k,1/k).

There is a choice r≤R=ceil(3L/log L), a nonnegative y and a number d=ku+y−t such that, writing

    b=Pr(J₁+⋯+J_r ≥ y),     exp(−a)=Pr(D₁+⋯+D_n ≤ d),

we have

    −log(P_r b) + a ≤ L+O(log L).                                      (3)

Indeed the probability of more than R high draws is ≤(e/R)^R=o(1/k) by the factorial moment bound. Hence some r≤R contributes at least 1/(2k(R+1)) to the high-window probability. Conditional on this r, let U be the sum of the high excesses and V=t−ku+∑D_j. They are independent. Put w=Pr(U≥V). For r>0, U has no atoms. Let δ be the supremum of Pr(U≥x)Pr(V≤x) over x≥0. Conditioning on U and using that its own survival rank is uniform gives

    w ≤ ∫₀¹ min(1,δ/s) ds = δ(1+log(1/δ)).

Since w≥1/(2k(R+1)), this implies δ≥w/(4L) for large k by monotonicity. Take y with product at least δ/2. When r=0 take y=0 directly. This proves (3), including 0≤a≤2L for large k.

## 3. Controlling partial sums by exponential tilting

Let

    W=L^(1/8),      s=ceil(100 W√L).

We claim there is a probability law ν on ordinary deficits with mean μ, standard deviation σ and relative entropy I with respect to the ordinary law, such that

    nI = a+100 W√L,
    (n−s)μ + 12 W√n σ ≤ d.                                             (4)

For θ>0 put Z=E exp(−θD), H=−log Z and take the tilted density exp(H−θD) relative to the ordinary law. It has finite moments of every order. The relative entropy I=H−θμ is continuous and strictly increasing from zero to infinity. Indeed dI/dθ=θσ²>0. At zero, θ E[D exp(−θD)] tends to zero by dominated convergence. At infinity the tilted mass concentrates in every fixed neighborhood of the essential infimum, by comparing exponential weights there and in a smaller neighborhood. These neighborhoods have original probabilities tending to zero by atomlessness. The two-event entropy inequality therefore forces I→∞. Choose θ to meet the first equality in (4), so nI≤3L and I≤1 for all sufficiently large k.

For the tilted log density X=H−θD, we have X≤H, E_ν X=I and E_ν exp(−X)=1. The elementary inequality

    x² ≤ 2(1+H)(e^(−x)−1+x)       for x≤H, H≥0

follows for x≤0 by Taylor's inequality and for 0≤x≤H by integrating 1−e^(−t)≥t/(1+t)≥t/(1+H). Hence

    nθ²σ² ≤ n E_ν X² ≤ 2(1+H)nI ≤ 6(1+H)L.                             (5)

Chernoff's bound exp(−a)≤exp(θd−nH) gives

    θ[d−(n−s)μ] ≥ nI−a + s θμ
                 ≥ 100 W√L (1+θμ).

Since 1+H=1+I+θμ≤2(1+θμ), (5) implies this last expression is at least 12 W√n θσ. This proves (4). In particular this estimate is uniform even for large H, when a bound using only the extra entropy in nI−a would not suffice.

## 4. A cyclic construction

Put M=ceil(N/((1−ε)k)). Divide the N old positions cyclically into M consecutive blocks of lengths differing by at most one. Each length is between k/3 and (1−ε)k+1 for large k. For the length lower bound use M≤N/((1−ε)k)+1 and N≥k, giving N/M≥k(1−ε)/(2−ε) before rounding. In every block designate its first B=floor(εk/2) positions.

Require exactly r+s high entries in each block, all in the designated prefix. Require the sum of the excesses of the first r of these entries in order to be at least y. For a block of length l, these requirements cost probability

    binom(B,r+s) k^(−r−s) (1−1/k)^(l−r−s) b
       ≥ P_r b exp(−o(L)),                                             (6)

uniformly in l and the law. Indeed B≫r+s, binom(B,r+s)≥(B/2)^(r+s)/(r+s)! and binom(k,r)≤k^r/r!. The ordinary-entry factor in the ratio is at least one. The logarithmic loss is at most

    (r+s) log(2k/B) + s log(r+s) = o(L),

because R=O(L/log L), log(2k/B)=O(log log L) and s=O(L^(5/8)). Conditional on these requirements the remaining l−r−s entries have independent ordinary deficits, listed in their physical order.

In each block of m=l−r−s ordinary entries require all centered prefix sums of deficits to have absolute value at most W√n σ, centering each entry at μ. Under ν^m this event has probability at least 1−W^(−2) by Kolmogorov's maximal inequality since m≤n. Under the original product of ordinary laws its probability is at least

    exp(−(mI+log 2)/(1−W^(−2))) ≥ exp(−a−o(L)).                        (7)

For the first bound, relative entropy decreases under the indicator of an event. If its tilted and original probabilities are α and β, the resulting binary relative entropy is at least α log(1/β)−log 2. For the second bound use (4), m≤n and a≤2L.

Every k-window contains at least one entire designated prefix. Starting at a window's first position, the distance forward to the next block start, allowing the initial position itself, is at most the largest length minus one. Adding B stays within k. Hence every window has at least r+s high entries whose total excess is at least y. The ordinary entries of a window occur in at most five contiguous block portions, counting two separate end portions even when the window wraps inside the same block. This follows since all intervening whole blocks have length at least k/3. Each portion deviates from its centered expectation by at most 2 W√n σ by subtracting two prefix sums. The total deficit is therefore at most

    (n−s)μ + 10 W√n σ ≤ d.

The old window sum is at least ku+y−d=t. Multiplying the independent block probabilities (6)–(7), using (3), then imposing the fresh comparisons from §2 gives

    −log p(N,K) ≤ M(L+o(L)) − N log(1−1/k).

The last term is O(M), proving (1).

## 5. Matching upper estimate when N/k grows

Let F_k be the k-sum CDF. The peak probability is the expectation of the product of the N factors F_k evaluated at the old window sums. Each old variable occurs in k factors. Hölder applied successively to each old variable with exponent k gives the product of the individual L^k norms as an upper bound. At each step an incident factor is replaced by the kth root of its kth power integrated over that variable. Every factor is marginally uniform on [0,1], so

    p(N,K) ≤ (k+1)^(−N/k).

Combining this with (1) proves (2).

## 6. What the ceiling permits

In the [typeset version of Limic and Pemantle, arXiv v2, pp. 5–6](https://arxiv.org/pdf/math/0308282v2), Theorem 2.2 assumes N≥2(K+1). Its equation (2.4) uses ceil(N/K) exactly. Its equation (2.3) places an o(1) correction inside a floor. Conjecture 1 literally proposes changing the 3 in (2.4) to 1. We distinguish that exact ceiling from a version allowing a small positive adjustment inside the ceiling.

Set x=N/K and remember k=K+1. By (1), uniformly in N≥2k,

    −log p(N,K) ≤ (1+o(1)) log K · ceil(x+2√ε).                         (12)

Indeed when x≤1/√ε we have N/((1−ε)k)≤x/(1−ε)≤x+2√ε. For larger x even the rounding loss of one is O(√ε) in relative terms, and L/log K→1. This proves the version with a positive vanishing adjustment. If x stays a fixed distance below the next integer or tends to infinity, the original factor one follows as well.

For the literal rounding put m=ceil(x). Since N≥2(K+1), we have m≥3. For ε≤1/7,

    ceil(N/((1−ε)k)) ≤ ceil(m/(1−ε)) ≤ m+ceil(m/6) ≤ 4m/3.

The last step is immediate at 3≤m≤5 and follows from ceil(m/6)≤m/6+1 for m≥6. Thus (1) proves the uniform literal bound

    −log p(N,K) ≤ (4/3+o(1)) ceil(N/K) log K.                           (13)

The upper estimate at N=3K for the fixed heavy-tailed law is a separate matching argument.

## 7. The obstruction at the integer boundary

The order of the maximum-entry comparison across an integer transition is already analyzed much more precisely in [Limic and Pemantle, Theorem 2.5 and Table 1](https://arxiv.org/pdf/math/0308282). For clarity we prove the two-sided order estimate needed here by elementary counting and transfer it to a single fixed atomless law for **sums**. The example of the law is also from that paper. These steps isolate which version of the rounding can hold.

Write $k=K+1$. Fix an integer $m\ge3$. Uniformly for integer $N$ with $|N-mk|\le k/2$, put $d=mk-N$ and $d_+=\max(0,d)$. For $U$ uniform on $(0,1)$ take
$$
 X=\exp(\exp(1/U)).
$$
For this law we have, with positive comparison constants depending only on $m$,
$$
 p(N,K)\asymp_m k^{-m}\left[\left(\frac{d_++1}{k}\right)^{m-1}+\frac1k\right].\tag{B}
$$
In particular at $N=3K$ the exponent on $K$ is $-4$, up to bounded multiplicative factors, even though $\lceil N/K\rceil=3$.

### Coupling maxima to sums

In the comparisons at one fixed string, generate all $N$ old and $Nk$ fresh entries by independent uniforms. The $N$ comparisons use length-$k$ windows of old entries and private groups of $k$ fresh entries. Except on a set of probability smaller than any inverse power of $k$, each comparison is won by the side containing the largest entry among its $2k$ entries. Indeed take an arbitrary fixed $A>0$. Outside an event of probability
$$
 O_m(k^4 k^{-A-6})+N\exp(-2\log^2 k),
$$
all uniforms are separated by more than $k^{-A-6}$ and the least uniform in each comparison is at most $h=\log^2(k)/k$. This follows by the union bound, first over pairs of uniforms and then over windows. For such a minimum $u$, writing $\eta=k^{-A-6}$, the difference of the two largest log entries in its comparison is at least
$$
 \exp(1/u)-\exp(1/(u+\eta))
 \ \ge\ \eta\,\exp(1/(2h))/(2h)^2>\log k
$$
for sufficiently large $k$. This uses the derivative magnitude on $[u,u+\eta]\subset(0,2h]$. Hence the largest entry exceeds the whole sum on the other side. Choosing $A$ arbitrarily large proves the coupling. The formula defines one and the same law at all sizes.

### The winning event in the maximum-entry model

Order all entries by decreasing magnitude. The resulting permutation is uniform. Take the largest remaining entry. A fresh entry means failure. An old entry covers every comparison containing it, so delete that old entry and all fresh groups for the newly covered comparisons. Stop with success when all comparisons have been covered. Keep other old entries, including any that would cover nothing new. This last convention just allows extra steps. At any stage the order of the remaining entries, conditional on the identities selected so far, is uniform. This follows by restriction of the remaining uniform permutation after each maximum is exposed.

A successful history requires at least $m$ old selections because $N>(m-1)k$. For any ordered $m$-tuple of distinct old locations, write $u_i$ for the count still uncovered after the first $i$. For $0\le i<m$, $k/2\le u_i\le N$. Thus the probability of seeing this tuple as the first $m$ selected entries is
$$
 \prod_{i=0}^{m-1}\frac1{N-i+ku_i}\asymp_m k^{-2m}.
$$
Write $u=u_m$. For $u>0$ the additional conditional success probability is at most the chance the next selected entry is old, namely $(N-m)/(N-m+ku)\le (m+1)/u$.

Sort the $m$ locations cyclically and let $g_i$ be the successive positive gaps, summing to $N$. Each old entry covers $k$ cyclically consecutive comparisons. Thus $u=\sum_i(g_i-k)_+$. For $u\le s$ each gap is at most $k+s$, so the nonnegative integers $k+s-g_i$ sum to $d+ms$. The first location and $m-1$ of these numbers specify the cyclic locations. Allowing all orderings gives at most
$$
 C_m k(1+d_++s)^{m-1}
$$
tuples for integer $s\ge0$. Use this bound at zero, then at dyadic endpoints $s=1,2,4,\ldots$ through the first one at least $N$, weighting the nonzero ranges by $2(m+1)/s$. Since $m\ge3$,
$$
 \sum_{s\ \mathrm{dyadic},\ 1\le s<2N}\frac{(1+d_++s)^{m-1}}s
 =O_m((1+d_+)^{m-1}+ k^{m-2}).
$$
Multiplication by $O_m(k^{1-2m})$ proves the upper estimate in (B).

If $d\ge0$, the successful $u=0$ tuples alone yield the first term of (B). Choose the $m$ deficits $k-g_i$ as any weak composition of $d$ into $m$ parts. They all give positive gaps because $d\le k/2$. Choose the first old location arbitrarily and follow the specified gaps clockwise. This gives $N\binom{d+m-1}{m-1}$ distinct ordered tuples. If $d<0$ the first term is absorbed by the second.

For the second term use $m+1$ arcs, each of length $\lfloor k/(10(m+1))\rfloor$, starting at the integer parts of the equally spaced points $iN/(m+1)$ on the circle for $i=0,\ldots,m$. They are disjoint, and any one location from each arc gives maximum gap less than $k$ for large $k$, since $N\le(m+1/2)k$. Require the first $m+1$ entries of the **original** permutation to be old entries from the respective arcs in order. This event has probability at least $c_m k^{-(m+1)}$. It guarantees every comparison is won by an old maximum. Taking the larger of the two lower bounds and using the coupling proves (B).

### Interpretation

In the typeset [arXiv version, page 5, formula (2.4)](https://arxiv.org/pdf/math/0308282#page=5), the lower bound places $\lceil N/K\rceil$ after the coefficient. It has no additive perturbation inside the ceiling. By contrast Theorem 2.3 on page 6 uses $\lceil N/K+o(1)\rceil$ for the maximum-entry comparison. At the admissible sequence $N=3K$, $K\ge2$, these have different implications. For the literal unperturbed ceiling no coefficient strictly below $4/3$ can work uniformly, even for one fixed absolutely continuous law. Combined with the preceding lower bound this identifies the optimal coefficient. With a vanishing positive adjustment inside the ceiling the unit coefficient is valid. This is a distinction between precise estimates. It does not dispute the earlier maximum-entry results.

# Part II. Two levels of rare entries give fewer peaks than the maximum-entry rule

Local mathematical argument for independent review. We address [Limic and Pemantle (2004), Conjecture 2](https://doi.org/10.1214/009117904000000081) on the infimum over entry distributions at fixed N and K. All logarithms are natural.

## 1. A continuous distribution

Write k=K+1 and take an integer n tending to infinity. Set

    k=n^100,       d=n^90,       N=3k−d.

For every table entry draw a label A, B or C with respective probabilities

    a=n^(−182),       b=n^(−115),       1−a−b.

Independently add a fresh uniform U on [0,1] to the label's value to obtain

    X=k^4 1_A + k² 1_B + U.                                            (1)

All entries are iid. This is an absolutely continuous distribution on three disjoint intervals. It can be rescaled to [0,1] without changing any comparisons. For each n we use one law at the specified pair (N,K). Dependence of the example on n is allowed because the conjecture concerns the infimum at **each** pair.

Let p be the probability that the fixed all-zero string is a local maximum in the adjacent binary NK model, and p_* the probability under the rule comparing only the two maxima in each comparison, as in equation (2.5) of the cited paper. We prove

    p = O(n^(−322.5)),        p_* ≥ n^(−320)/36.                      (2)

In particular p/p_*→0. This violates the proposed infimum for all sufficiently large n.

For a fixed string there are N old entries indexed on a ring. Each of the N single flips compares one cyclic window of k old entries with k new entries. Different flips read distinct new words, even where tables are shared. Thus all Nk fresh entries are independent of one another and of the old entries. The old sums remain dependent. For (1) the sum comparison first counts A labels, then B labels, then compares the sums of the continuous noises. This lexicographic rule is exact because k⁴>k·k²+k and k²>k.

## 2. A lower bound for the maximum-entry rule

Among all N(k+1) independent entries the locations of the three largest, in descending order, form a uniform ordered triple of distinct positions. It suffices that these are three old positions hitting every k-window. Start at any old position. For any ordered nonnegative integer triple (s₁,s₂,s₃) summing to d, use successive clockwise gaps k−s₁, k−s₂, k−s₃, with the first three positions in descending value order. All gaps are positive and at most k, and sum to N. Every window therefore contains an entry exceeding every fresh entry. These choices give distinct ordered triples. Using N≤3k and (k+1)³≤2k³ for k≥4,

    p_* ≥ N binom(d+2,2) / [N(k+1)]³ ≥ d²/(36 k⁵) = n^(−320)/36.               (3)

## 3. Almost all windows must meet two coverage tests

Condition first on all old labels. Let Z₀ count old windows without any A, and let Z₁ count windows with exactly one A and no B. A fresh window has at least one A with probability at least n^(−82)/2. It has exactly one A and one B with probability

    q=k(k−1)ab(1−a−b)^(k−2) ≥ n^(−97)/2.                              (4)

Both inequalities hold for all n≥10 by considering exactly one A in the first bound and using (1−x)^k≥1−kx. Every such fresh event defeats a window of the corresponding type irrespective of the noises. By independence across flips, the entire contribution to p from old labelings outside

    Z₀≤n^86,                Z₁≤n^98                                     (5)

is at most exp(−n⁴/2)+exp(−n/2).

Use the following counting observation. If three cyclic positions miss at most t windows of length k, and their clockwise gaps are g₁,g₂,g₃, then ∑(g_i−k)_+≤t, since each gap of length g misses exactly (g−k)_+ windows. Every gap lies between k−d−2t and k+t since their sum is 3k−d. Thus the number of such triples of positions as unordered sets is at most

    N(d+3t+1)².                                                       (6)

Choose the first position and the next two clockwise gaps, allowing overcounting. This estimate is useful separately for the A and B locations.

At least three old A labels are necessary under (5), since two positions hit at most 2k windows. The probability of four or more old A labels is at most

    N⁴ a⁴ ≤ 81 n^(−328).                                               (7)

For exactly three, (6) with t=n^86 bounds the total weight of possible A placements by

    N(d+3n^86+1)² a³ ≤ 75 n^(−266).                                   (8)

Here and below an upper bound for specified positions times the probabilities of their required labels suffices. Intersecting specified A and B positions gives zero probability, so counting choices for the two kinds separately and multiplying these upper bounds is valid.

With three A labels there are 3k incidences of A with old windows. After one incidence is counted for each nonempty window, d+Z₀ remain. At most d+Z₀ windows have at least two A labels, so at most d+2Z₀ windows fail to have exactly one A. Hence the number of windows without B is at most

    Z₁+d+2Z₀ ≤ 2n^98                                                  (9)

for n≥10. In particular there must be at least three B labels. With at least four, multiply (8) by N⁴ b⁴≤81 n^(−60). For exactly three, the additional placement factor from (6) with t=2n^98 is at most

    N(d+6n^98+1)² b³ ≤ 192 n^(−49).                                   (10)

At this point the combined exponent in (8) and (10) is only 315. The continuous noise on the ties is needed to make the comparison strict.

## 4. The remaining comparisons

Consider a labeling satisfying (5) with exactly three A and three B labels. By the same incidence count as in (9), at most d+4n^98 windows fail to have exactly one B. Hence the set H of windows with exactly one A and one B has

    |H| ≥ N−(d+2n^86)−(d+4n^98) ≥ (5/2)k

for n≥10. Ignore every other window, and for H require only that any fresh window with matching label counts must lose on the noises. Conditional on both the old labels and old noises this has probability

    ∏_{i∈H} (1−q+q F_k(S_i)),

where S_i is the sum of old uniform noises in that window and F_k the CDF of k independent uniforms. The formula uses distinct fresh entries and independence of their labels from their noises.

Now integrate the old noises, still iid uniform given every old label. Each old variable occurs in at most k of these factors. Apply Hölder successively in each coordinate with exponent k, padding with factors of one if fewer than k factors use it. Each incident factor is replaced by the kth root of its kth power integrated over that coordinate. The final result is bounded by the product of the individual L^k norms. Since F_k(S_i) is marginally uniform,

    ∫₀¹(1−q+qx)^k dx = (1−(1−q)^(k+1))/((k+1)q)
                        ≤ 2 n^(−3).

The conditional contribution for this labeling is therefore at most

    (2 n^(−3))^(|H|/k) ≤ 6 n^(−15/2).                                 (11)

All conditional bounds are uniform over the old labelings in their respective cases.

## 5. Putting the estimates together

For n≥10 the preceding cases give

    p ≤ exp(−n⁴/2)+exp(−n/2)+81 n^(−328)
        +75·81 n^(−326)+75·192·6 n^(−645/2).

Together with (3) this proves (2). The mechanism is the need to arrange both kinds of rare entries around the ring. Where both label counts tie, the surviving continuous comparisons impose a further independent cost in the integrated probability. The argument does not identify the true infimum at the constructed sizes.


## 6. One explicit finite instance

Take n=2¹⁶, so k=2¹⁶⁰⁰, K=k−1 and N=3k−2¹⁴⁴⁰. Both exponential terms in §5 are less than n^(−330) since exp(−n/2)≤2^(−n/2) and n/2>16·330. Thus the ratio p/p_* is at most

    36 (2 n^(−10)+81 n^(−8)+6075 n^(−6)+86400 n^(−5/2)) < 1/300000.

For a direct integer check, each of the first three terms inside parentheses is less than n^(−5/2). Hence it suffices that 36·86403·300000 < 2⁴⁰, as holds by multiplication. No numerical integration is used.

# Part III. An exact finite separation with two independent flags

Here is a second certificate for the comparison with the maximum-entry rule, using smaller integer parameters, independent flags, and a sum over placement errors. All sizes are still very large. The scalar verification involves small integers relative to the size of the state space. Use
$$
 k=2^{128},\quad K=k-1,\quad d=k/64,\quad N=3k-d,\qquad x=2^{-101},\quad y=2^{-18}.
$$
At each entry independently draw two independent flags $A,B$ with probabilities $x/k,y/k$ and an independent uniform $Z$ on $[0,1]$. Put
$$
 X=k^4 A + k^2 B+ Z.
$$
Sums are compared first by their A count, then their B count and then their noise. We show $p_X<p_{\rm fat}/2$.

### Lower bound in the maximum-entry comparison

In the decreasing-order exposure of Part I, count clockwise ordered triples of old entries whose successive gaps are at most $k$. There are $N\binom{d+2}{2}$ such tuples, by choosing the first location and distributing the total deficit $d$. The corresponding histories of the first three selections are disjoint. No earlier stop occurs in those histories. Each gap is at least $k-d$, so the first two intervals cover at least $2k-d$ sites and leave at most $k$ uncovered. Consequently
$$
 p_{\rm fat}\ge L=\frac{N\binom{d+2}{2}}{N(k+1)(N-1+k(N-k))(N-2+k^2)} .
$$

### Conditional costs

Let $U,V$ count old windows without any A and without any B respectively. Fewer than three A flags give $U\ge k-d$. A fresh A occurs with probability at least $3x/4$ by counting exactly one, so this case costs probability at most $\exp(-x(k-d)/2)$. At least four A flags cost at most $\binom N4 (x/k)^4$.

Assume exactly three A flags. There are at most $d+U$ old windows with at least two A flags, since the total A count over windows is $3k$. Hence at least $(V-d-2U)_+$ windows have exactly one A and no B. On these a fresh A and B together win with probability at least $3xy/4$, by independence and counting exactly one each. If there are exactly $j\ge3$ B flags, the number of windows with at least two B flags is at most $(j-3)k+d+V$. Thus at least
$$
 M_j=N-2d-(j-3)k-2(U+V)
$$
windows have one of each. These three classes of windows are disjoint.

On the joint windows a fresh draw ties both counts with probability $\rho\ge xy(1-x)(1-y)$, and $k\rho\ge2^H$ with $H=8$. Conditional on all old flags, each joint factor in the product of win probabilities is bounded by $1-\rho(1-F(T))$, where $T$ is its old noise sum and $F$ is the continuous $k$-noise CDF. Its $k$th moment is at most $1/((k+1)\rho)\le2^{-H}$ by integration against the uniform rank. Each old noise occurs in at most $k$ such factors. Apply successive Hölder as in Part I, padding missing incidences with ones. For $3\le j\le5$ the joint factors give an upper bound $2^{-HM_j/k}$ even when $M_j$ is negative. For other $j$ we simply drop those factors.

Set $a=x/2,\ b=xy/2$. Multiplying the bounds and using $(V-d-2U)_+\ge(V-d)_+-2U$, the conditional probability of all comparisons is at most
$$
 2 e^{-aU-b(V-d)_+} T_j,\qquad
 T_j=2^{-\lfloor H(N-2d-(j-3)k)/k\rfloor}
$$
for $3\le j\le5$, with $T_j=1$ otherwise. Indeed $2^{2H(U+V)/k}\le\exp(2H[U+(V-d)_++d]/k)$. The cost of the constant $d$ is at most 2 as $3Hd\le k$ and $\log 2\ge2/3$. The checker verifies $3x/4-3xy/2-2H/k\ge a$ and $3xy/4-2H/k\ge b$.

### Summing placement errors

For exactly three flags of rate $z/k$, let $u$ be the number of uncovered windows. At $u=0$ there are $\binom{d+2}{2}$ gap vectors. At $u>0$ at most $3(d+2u)$ vectors occur. Indeed either one gap exceeds $k$ by $u$ and the two other deficits total $d+u$, or two gaps exceed $k$ by positive amounts summing to $u$ and the third has deficit $d+u$. Each three-element set has exactly three choices of distinguished first position. The sum of probabilities weighted by $\exp(-r(u-s)_+)$ is therefore bounded above by
$$
 W(z,r,s)=\frac{N}{3}\left(\frac zk\right)^3
 \left[\binom{d+2}{2}+3s(d+s+1)+\frac{3(d+2s)}r+\frac{6(1+r)}{r^2}\right].
$$
For the tail use $e^{-r}\le 1/(1+r)$ and the two geometric sums for the zeroth and first powers of $u-s$.

Write $C(z,j)=\binom Nj(z/k)^j$. If at most two B flags occur, $V\ge k-d$. For four, five or at least six B flags use a subset union bound. Independence between the complete A and B arrays now yields
$$
 p_X\le e^{-x(k-d)/2}+ C(x,4)+2 W(x,a,0)
 \left[e^{-b(k-2d)}+T_3 W(y,b,d)+ T_4 C(y,4)+T_5 C(y,5)+ C(y,6)\right].
$$
The following check replaces each remaining exponential $e^{-u}$ by $2^{-\min(1000,\lfloor u\rfloor)}$. The ratio of this upper bound to $L$ lies in $[395251,395252)/10^6$. No table of simulated values is used.

Save each block separately and run with Python 3.11, assertions enabled. The first uses fractions. The second clears denominators.

```python
"""Independent binary flags. Pure integer and rational certificate."""
from fractions import Fraction as F
from math import comb
if not __debug__:raise RuntimeError('assertions required')
k=2**128
d=k//64
N=3*k-d
x,y=F(1,2**101),F(1,2**18)
a,b=x/2,x*y/2
H=8
assert (1-x)*(1-y)>=F(3,4)
assert k*x*y*(1-x)*(1-y)>=2**H
assert 3*x/4-3*x*y/2-F(2*H,k)>=a
assert 3*x*y/4-F(2*H,k)>=b
assert 3*H*d<=k
def triples(z,r,j):
    w=comb(d+2,2)+3*j*(d+j+1)+3*(d+2*j)/r+6*(1+r)/r**2
    return F(N,3)*(z/k)**3*w
def many(z,t):return comb(N,t)*(z/k)**t
def small(u):
    assert u>=0
    return F(1,2**min(1000,int(u)))
A3=triples(x,a,0)
B3=triples(y,b,d)
rem=small(b*(k-2*d))+many(y,6)
for j in (3,4,5):
    J=H*(N-2*d-(j-3)*k)//k
    rem+=(B3 if j==3 else many(y,j))*small(J)
upper=small(x*(k-d)/2)+many(x,4)+2*A3*rem
lower=F(N*comb(d+2,2),N*(k+1)*(N-1+k*(N-k))*(N-2+k*k))
assert 2*upper<lower
print('floor(1000000 times bound ratio)',(10**6*upper)//lower)
print('PASS strict finite separation')
```


```python
"""Independent dyadic replay of the smoothed k=2^128 flag estimate.

The fractions in the upper bound become integers after multiplication by
3*2^1800.  The lower bound is represented by its denominator and numerator.
No probability simulation, floating point, or published checking code.
"""
import math


def binomial(n, j):
    v = 1
    for i in range(1,j+1):
        v = v*(n-i+1)//i
    return v


def check():
    k = 1 << 128
    d = 1 << 122
    N = 3*k - d
    X,Y = 1 << 101, 1 << 18    # x=1/X, y=1/Y
    H = 8
    assert 4*(X-1)*(Y-1) >= 3*X*Y
    assert k*(X-1)*(Y-1) >= (1<<H)*(X*Y)**2
    assert k*(Y-6) >= 8*H*X*Y
    assert k >= 8*H*X*Y
    assert 3*H*d <= k
    D = 3 << 1800

    # Rates r are reciprocal positive integers. For a geometric ratio
    # n/(n+1), sum_{v>0} z^v=n and sum_{v>0} v*z^v=n*(n+1).
    def mass(inv, allowance):
        return (binomial(d+2,2)
                +3*(d*allowance+allowance*(allowance+1))
                +3*((d+2*allowance)*inv+2*inv*(inv+1)))

    def div(n,v):
        assert n%v == 0
        return n//v

    def tiny(n):
        return 1 << min(1000,n)

    A = N*mass(2*X,0)
    B = N*mass(2*X*Y,d)
    base = div(2*D*A,3*(X*k)**3)
    terms = [div(D,tiny((k-d)//(2*X))),
             div(D*binomial(N,4),(X*k)**4),
             div(base,tiny((k-2*d)//(2*X*Y)))]
    for j in (3,4,5,6):
        shift = (H*((6-j)*k-3*d))//k if j<6 else 0
        num,den = (B,3) if j==3 else (binomial(N,j),1)
        terms.append(div(base*num,den*(Y*k)**j << shift))

    # Maximum-entry lower bound via three successive choices in order.
    counts = [N, N-k, k]
    denominator = math.prod(N-i+k*x for i,x in enumerate(counts))
    numerator = N*(d+1)*(d+2)//2
    parts=[v*denominator for v in terms]
    ratio=lambda v: v*10**12//(D*numerator)
    print("Ratios floored in 1e-12 units")
    print(dict(zip(["A<3","A>=4","B<3","B3","B4","B5","B>=6"],map(ratio,parts))))
    print("all",ratio(sum(parts)))
    assert ratio(sum(parts))//10**6==395251
    assert 2*sum(parts)<D*numerator

if __name__=="__main__":
    if not __debug__:
        raise RuntimeError("Assertions required")
    check()
```

# Part IV. Separation across scales

## A family of counterexamples near every fixed integer ratio

The unrestricted conjecture of [Limic and Pemantle, Conjecture 2, p. 2154](https://doi.org/10.1214/009117904000000081) compares the infimum over all continuous entry distributions with the probability obtained by comparing the largest entries. For each fixed integer $m\ge2$ we exhibit a sequence along which the ratio of these probabilities goes to zero by at least a power of the width. The entry law can depend on the width, as the infimum is taken separately at each pair of sizes.

Write $k=K+1$. Fix any $0<c\le 1/(4m)$ and let
$$
 d=\lfloor k^{1-c}\rfloor,\qquad N=mk-d,\qquad
 b=mc,\qquad a=1-(m+1)c .
$$
For large $k$ this gives $N>(m-1)k\ge k$. Take independent Bernoulli variables $A,B$ of probabilities $k^{-1-a},k^{-1-b}$ respectively and an independent uniform variable $U$ on $(0,1)$. Each table entry is an independent copy of
$$
 X=k^4 A+k^2 B+U .
$$
This is an absolutely continuous distribution with bounded support for each $k$. A comparison of two sums of $k$ entries is decided first by the number of $A$ flags, then the number of $B$ flags, then by the sum of the uniforms. We claim
$$
 p_X(N,K)\le k^{-m-2(m-1)c+o(1)},\qquad
 p_{\rm fat}(N,K)\ge C_m k^{-m-(m-1)c}
$$
with $C_m>0$. In particular $m=3,c=1/20$ gives $a=4/5,b=3/20$ and exponents $3.2$ versus $3.1$. Taking $m=3,c=1/12$ gives $10/3$ versus $19/6$.

### Lower bound for the largest-entry comparison

Order the $N+Nk$ independent old and fresh entries by decreasing magnitude. If the first $m$ are old, with successive clockwise gaps at most $k$ on the circle, every old window contains one of them and wins. In clockwise order, choose the first location freely and the $m$ gaps as $k-d_i$ for any nonnegative integers $d_i$ summing to $d$. All gaps are positive and these are $N\binom{d+m-1}{m-1}$ distinct ordered tuples. Each occurs as the first $m$ entries of the random order with probability at least $[N(k+1)]^{-m}$. This gives the asserted bound, including $m=2$.

### Necessary coverage by the old flags

There are $N$ old windows of length $k$. Comparison with each uses its own independent group of $k$ fresh entries. Write $A_i,B_i$ for the old flag counts in window $i$, and $M_A,M_B$ for the numbers of flagged old sites. For any fixed old flags, a window with $A_i=0$ loses if its fresh group contains an $A$. A window with $A_i\le1$ and $B_i=0$ loses if its fresh group contains both kinds of flag. These events have probabilities at least $k^{-a}/2$ and $k^{-a-b}/4$ respectively, for all sufficiently large $k$, since each single flag count has probability asymptotic to the corresponding $k^{-a}$ or $k^{-b}$ of equalling one. The two counts are independent even though their flags can occur at the same site.

Consequently, up to an additive probability smaller than every power of $1/k$, we can restrict the old flags to satisfy
$$
 U_A=\#\{i:A_i=0\}\le k^a\log^2 k,\qquad
 W=\#\{i:A_i\le1,\ B_i=0\}\le k^{a+b}\log^2 k.
$$
Indeed a violation of either inequality costs at most $\exp(-\log^2 k/4)$ in the conditional probability of success. We have $a+b=1-c<1$. Both restrictions concern only the old flags, so no conditioning on successful fresh comparisons is used below.

### A comparison cost for equal counts

Fix the old flags. Let $J$ be the set of old windows with $A_i=B_i=1$. In a fresh group the probability $\rho$ of exactly one of each kind is $(1+o(1))k^{-a-b}$. Let $G$ be the continuous distribution function of a sum of $k$ independent uniforms, and let $S_i$ be the sum in old window $i$ of its uniform components. Conditional on these components the probability of success on $J$ is at most
$$
 \prod_{i\in J}\big[1-\rho(1-G(S_i))\big].
$$
Each old uniform occurs in at most $k$ factors. Integrate successively with Hölder exponent $k$, padding with constant factors one when necessary. Each original factor is replaced by its $L^k$ norm, since at each step its $k$th power is integrated over the current variable before taking a $k$th root. As $G(S_i)$ is uniform, the resulting upper bound is
$$
 \left(\int_0^1(1-\rho+\rho x)^k\,dx\right)^{|J|/k}
 \le [\rho(k+1)]^{-|J|/k}.
$$
In particular $|J|\ge \lambda k-o(k)$ for a fixed $\lambda\ge0$ costs a further exponent at least $\lambda c-o(1)$ in base $k$.

### Position costs

For either flag type with exponent $v=a$ or $v=b$, the probability of at least $z$ old flagged sites for a fixed nonnegative integer $z$ is $O_m(k^{-zv})$, by the factorial moment bound for the binomial count. Here and below $z$ is bounded in terms of $m$.

If there are **exactly** $m$ such sites and $O_m(k^{1-c}\log^2 k)$ or fewer windows missing this flag, there is an additional exponent $(m-1)c-o(1)$. To see this, put $R=\lceil C k^{1-c}\log^2 k\rceil$ with a fixed sufficient $C$. Every clockwise gap $g_i$ between successive sites is at most $k+R$, since a longer gap would itself leave more than $R$ windows uncovered. The $m$ nonnegative integers $k+R-g_i$ sum to $d+mR$. The first site and the first $m-1$ such integers thus have at most $N(d+mR+1)^{m-1}$ choices. Multiply by $k^{-m(1+v)}$. The two flag arrays are independent, so individual bounds on their positions or counts may be multiplied whenever the relevant separate restrictions are necessary.

### Summing over counts

The necessary coverage gives $M_A\ge m$, since $m-1$ sites leave at least $k-d$ windows uncovered. If $M_A\ge 2m$, its probability alone has exponent at least $2ma\ge m+2(m-1)c$, as $2a-1\ge2(m-1)c$.

Otherwise put $M_A=m+h$ with $0\le h<m$. The number of windows with $A_i\ge2$ is at most
$$
 \sum_i(A_i-1)_+=M_A k-N+U_A=hk+d+U_A.
$$
There are at least $(m-h)k-o(k)$ windows with $A_i=1$, and all but $o(k)$ of those must contain at least one $B$. Since the total number of $B$ incidences is $M_B k$, necessarily $M_B\ge m-h$. Write $l=\min\{M_B-(m-h),m-h\}$. The last case $l=m-h$ includes the entire upper tail. We have
$$
 |J|\ge (m-h-l)k-o(k).
$$
For $l<m-h$ this follows because each extra occurrence beyond the first on a required window consumes one of at most $lk+o(k)$ spare incidences. For the last case the bound is automatic.

The two count costs and the comparison cost on $J$ give total exponent at least
$$
 (m+h)a+(m-h+l)b+(m-h-l)c-o(1)
 = m+h(2a-1)+l(b-c)-o(1).
$$
For $h\ge1$ this suffices. For $h=0$ the position cost for $A$ contributes another $(m-1)c-o(1)$, since $a<1-c$. If $l\ge1$, the contribution $l(b-c)\ge(m-1)c$ finishes the estimate. If $h=l=0$, exactly $m$ sites carry $B$, and at most $W+d+U_A=O_m(k^{1-c}\log^2 k)$ windows miss it. The position cost for $B$ therefore supplies the remaining exponent. The finitely many count cases and the negligible coverage failures prove the claim.
## A single fixed entry law with finite variance

The separation persists for **one fixed smooth density**, simultaneously along subsequences approaching every integer ratio $m\ge2$. One can also prescribe moments arbitrarily close to order three. We give two versions.

* For each $0<\tau\le1/4$ there is a fixed law $F_\tau$ with all positive moments of order $p<3-2\tau$. For each fixed integer $m\ge2$ there are arbitrarily large widths $k$ with
$$
 N=mk-\lfloor k^{1-\tau/m}\rfloor,\qquad
 \frac{p_{F_\tau}(N,k-1)}{p_{\rm fat}(N,k-1)}
 \le k^{-(m-1)\tau/m+o(1)}.
$$
At $\tau=1/4$ this gives the full power separation above.
* There is one fixed law $F_*$ with **all positive moments of order $p<3$**. For each fixed integer $m\ge2$ there are arbitrarily large widths $k$ with
$$
 N=mk-\left\lfloor k\exp(-\sqrt{\log k}/m)\right\rfloor,\qquad
 \frac{p_{F_*}(N,k-1)}{p_{\rm fat}(N,k-1)}
 \le \exp\left[-\left(\frac{m-1}m+o(1)\right)\sqrt{\log k}\right].
$$
Both laws have bounded smooth densities. The subsequences may depend on $m$. No conclusion is claimed about every sufficiently large width of either fixed law.

### Uniform form of the flag estimate

Use the preceding proof with a parameter $0<\tau\le1/4$ that either stays fixed or equals $1/\sqrt{\log k}$, and set
$$
 c=\tau/m,\qquad b=1/2-\tau,\qquad a=1/2+\tau-c.
$$
Only the identities and inequalities
$$
 a+b+c=1,\qquad b-c\ge(m-1)c,\qquad 2a-1=2(m-1)c
$$
are needed for summing over the counts. The same proof works when the last tie breaker is a sum of independent samples from **any atomless law**, independent of the flags. It uses only the continuity of the distribution function of this sum. Denote the peak probability under that lexicographic comparison by $p_{\rm lex}$. In both regimes we obtain
$$
 p_{\rm lex}\le k^{-m-2(m-1)c+o(c)}.
$$

Here are the error terms for the decreasing parameter. The old coverage exceptions are at most $2\exp(-\log^2 k/4)$. In the coverage and incidence counts every $o(k)$ error used in bounding the number of windows with exactly one flag of each kind is $O_m(k^{1-c}\log^2 k)$, with $k^{-c}\log^2 k\to0$. The bound on the fresh tie probability is $\rho\ge k^{-1+c}/4$, since $a,b\ge1/4$. Thus the loss in the comparison exponent from Hölder is at most
$$
 O_m(c k^{-c}\log^2 k+1/\log k)=o(c).
$$
The two position bounds incur losses $O_m(\log\log k/\log k)=o(c)$ from the logarithmic factors. The bounded constants in the count estimates and the finite number of cases cost $O_m(1/\log k)$. The largest-entry lower bound is unchanged, as $d=\lfloor k^{1-c}\rfloor\ge k^{1-c}/2$.

### Building one distribution

Choose integers $k_1=2^{32}$ and $k_{j+1}=k_j^{j+2}$ for $j\ge1$. Write $m_j=2+v_2(j)$, where $v_2(j)$ is the largest integer $h$ with $2^h$ dividing $j$. Every integer $m\ge2$ occurs infinitely often. For the first version take $\tau_j=\tau$ throughout. For the second take $\tau_j=1/\sqrt{\log k_j}$. Define $a_j,b_j,c_j$ by the preceding formulas at $m_j,\tau_j$.

Let $(A_j,B_j)_{j\ge1}$ be independent flags, all mutually independent, of respective probabilities $k_j^{-1-a_j}$ and $k_j^{-1-b_j}$. Take a further independent variable $U$ with a smooth density supported in $[0,1]$, for example a normalized multiple of $\exp[-1/(x(1-x))]$ for $0<x<1$ and zero elsewhere. Put $M_0=1$ and recursively define
$$
 S_j=4M_{j-1}\sqrt{k_j}\log k_j,\qquad
 H_j=(\lceil\log k_j\rceil+2)S_j,\qquad
 M_j=M_{j-1}+S_j+H_j.
$$
Use the same law at every width, namely the law of
$$
 X=U+\sum_{j\ge1}(H_j A_j+S_j B_j).
$$
This sum is almost surely finite since the flag probabilities are summable. Its density is the average of translates of the density of $U$. Every derivative is bounded and may be taken under the expectation, giving smoothness.

For the moment assertion, $\log M_{j-1}=O(\sum_{i<j}\log k_i)=O(\log k_{j-1})=o(\log k_j)$ by the growth rule. In particular $S_j,H_j=k_j^{1/2+o(1)}$. Since $a_j\ge b_j$, for fixed $p\ge1$ the $L^p$ norm of the contribution of level $j$ is at most
$$
 k_j^{1/2-(1+b_j)/p+o(1)} .
$$
The exponent is bounded away from zero on the negative side eventually for every stated $p$. Summing the norms proves the claim. The first moment also gives all positive moments below one.

### Reduction at a selected width

Fix $m$ and restrict to $j$ with $m_j=m$. Write $k=k_j$ and $N=mk-\lfloor k^{1-c_j}\rfloor$, so $N>(m-1)k\ge k$ for large $j$. Generate the $N+Nk$ old and fresh entries used at the specified string. The probability that any entry has a flag strictly above level $j$ is at most
$$
 O_m(k^2)\sum_{i>j}2k_i^{-1}=O_m(k^2/k_{j+1}),
$$
smaller than every fixed inverse power of $k$.

The lower-level contribution to each draw includes $U$, lies in $[0,M_{j-1}]$, is atomless and is independent of the level-$j$ flags. Each old or fresh sum of $k$ such contributions deviates from its expectation by at most $S_j/4$ except with probability $2\exp(-\log^2 k/4)$ or less. To see this, divide a centered summand by $M_{j-1}$ to get a mean-zero $Z$ with $|Z|\le1$. For $|\theta|\le1$, $e^x\le1+x+x^2$ on $[-1,1]$ gives $\mathbb E e^{\theta Z}\le e^{\theta^2}$. Use $\theta=\pm\log k/(2\sqrt{k})$ and independence within each sum. Also the probability that a specified sum contains more than $\lceil\log k\rceil$ flags of type $B_j$ is at most
$$
 (k^{-b_j})^{\lceil\log k\rceil}\le\exp(-\log^2 k/4)
$$
by the binomial factorial moment bound. Union bounds over the $2N$ sums preserve an error smaller than every inverse power.

Outside these events, the difference of two lower-level sums has magnitude at most $S_j/2$. A single extra $B_j$ therefore wins when $A_j$ counts tie. A single extra $A_j$ outweighs even $\lceil\log k\rceil$ adverse $B_j$ flags together with the lower-level difference. If both counts tie, only the lower-level sums matter. Hence the entire comparison outcome agrees with the lexicographic one outside the exceptional event. We bound the peak probability by the **unconditional** lexicographic probability plus this event's probability. This step preserves the independence assumptions in the flag analysis. Combining the upper estimate with the largest-entry lower bound gives the two assertions.
