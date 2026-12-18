# The finite adaptive OR value $M(21,59)=58$

Darby Bailey with OpenAI Codex · 18 December 2026 UTC · Mathematical supplement for independent review

Exactly 21 of 59 labels are marked. Even fully adaptive noiseless OR queries need **58 tests** in the worst case, by the computer-assisted argument below. This resolves the remaining finite case in the range $16n\le45d$ of [desk candidate 13160](https://github.com/darbybailey/left-to-solve-biology/blob/caa65c535856412710f18577b0e56eea0a6e3eda/notes/group-testing-hu-hwang-wang-cutoff/darbybailey-4.md) subject to review of both arguments. The finite calculation is self-contained. The ratio consequences are separate and use the stated outside inputs.

This concerns a subrange of the [board problem](https://lefttosolve.com/biology/p/group-testing-hu-hwang-wang-cutoff). For the different question of refutation at $n=3d$, see the strategy of [PR 933](https://github.com/lefttosolve-bio/left-to-solve-biology/pull/933) at $(9,27)$ and the formal statement work in [937](https://github.com/lefttosolve-bio/left-to-solve-biology/pull/937) and [1157](https://github.com/lefttosolve-bio/left-to-solve-biology/pull/1157). This note offers no Lean solution or claim of priority. Background on pairs and hard paths includes [SpicyTrading 277](https://github.com/lefttosolve-bio/left-to-solve-biology/pull/277), [TheBeems 365](https://github.com/lefttosolve-bio/left-to-solve-biology/pull/365) and [Leu 2008](https://doi.org/10.1017/S1446181108000175).

Write $V(d,n,E)$ for the least worst-case depth on all $d$-subsets of $n$ labels meeting every pool in $E$. A query answers yes precisely when it meets the marked set. Write $M(d,n)=V(d,n,\varnothing)$. A restriction to fewer inputs, including shrinking a required positive pool, cannot increase the necessary depth.

## The two finite exclusions

Use a string for the widths of positive pools, in any order. In a forest placement each edge represents one distinct label shared by its two endpoint pools. Each remaining slot is private. All other labels are unused. The certificates exclude the following depths for **every** such placement.

| Marks | Labels | Widths | Depth excluded | Forests on ordered pools | Orbits |
|---:|---:|:---|---:|---:|---:|
| 20 | 56 | 223333 | 48 | 2,322 | 88 |
| 20 | 58 | 333333 | 49 | 2,776 | 17 |

These two finite claims suffice for the endpoint. The rest of the argument explains why and how to check them.

## Inputs

Let $g=n-d$ and let $B(g,b)$ be the lower bound used here on $M(b,b+g)$. The ordinary recurrence uses the thirteen finite inputs rebuilt below supplemented by 21 new targets. The checks in produce.py cover every numerical rank inequality below. The case split below has no analytic prerequisites.

* For $t\le d$ pools of size at least two, rank gives $V\ge t+B(g,d-t)$. A cycle in the bipartite graph on pools and labels permits using $t-1$ in place of $t$, provided $t-1\le d$. Indeed, choose a pair inside each pool, following the cycle where present. Requiring at most one zero in each component of the selected pair graph suffices. Contracting those components gives the bound with the graph rank, which is at most $t-1$ in the cycle case.
* A positive pair with a private endpoint permits deleting that endpoint and the pair and reducing $n,d,H$ by one each for a depth upper goal $H$. This is the private pair lemma, used only for a feasible reduced family. For an isolated pair the implication reverses too. Test one endpoint. A hit deletes a mark and leaves the other endpoint free. A miss fixes the other endpoint marked and leaves the tested endpoint as a known zero, a restriction of the same reduced problem.
* At $(d,n)=(20,57)$ the earlier universal width certificates give at least 51 tests for 2233 and 50 for 23333, with arbitrary overlaps.

## Why six pools suffice

Suppose a tree at $(21,59)$ has depth at most 57. A singleton miss needs $B(37,21)\ge57$ further tests. On any larger first query, impose a positive pair within it, take the hit and contract the isolated pair. This gives a tree of depth at most 55 at $(20,58)$. Empty tests may be deleted.

Follow hits and restrict each query of width at least three to a positive triple on that branch. At $t\le5$ retained triples, put $b=d-t$. Before any miss, $g=38$ and the budget is $H=55-t=t+2b+15$. The following rank checks govern the next query.

1. The bound $t+B(g,b)\ge H$ forces a test. Meeting any one component of the incidence graph in two distinct labels would create a cycle on a hit. The same lower bound after the test exceeds its remaining budget.
2. If a queried label lies in $r\ge2$ pools, fix it marked on a hit. The remaining depth is at least $t-r+B(g,b+r-1)\ge H$. This excludes that test too.

Thus each new hit preserves a forest with one distinct label per edge. All restrictions here are feasible by assigning a mark per surviving requirement and filling arbitrarily. When $t<4$ a query of width one or two can miss, leaving every pool of width at least two. The bound $t+B(36,b)\ge H$ excludes that miss. Hence four triple hits can be imposed. At $t=4,5$ a singleton miss leaves widths dominating 2233 or 23333 respectively at $(20,57)$, excluded by the width certificates. If both remaining queries have width at least three, six triple hits give the 58-label row of the table.

### The first pair at step five or six

Take its miss. The pair removes two labels, touching at most one private slot in each of at most two distinct components. At this point $g=36$, $b=16$ or 15, and $H=t+2b+14$. Contract every isolated positive pair. Each contraction decreases $t,d,n,H$ by one, preserving $b,g$ and the budget formula.

For each remaining step down through $b=15$, the same two rank checks hold at $g=36$ and this new $H$. In particular tested labels have at most one incidence each and belong to distinct components. A test of width $q\le2$ can miss. Any pool made singleton was a linked pair whose private endpoint was tested, so its forced mark belongs to at least two pools. A linked pair stays linked on prior hits. If two marks are forced they are distinct and satisfy disjoint groups of pools, since their tested endpoints were in distinct components. With $\ell$ forced marks removing $r$ pools we therefore have $r\ge2\ell$, with $r=0$ if $\ell=0$. Every remaining pool retains width at least two. The miss needs
$$
 t-r+B(36-q,b+r-\ell)\ \ge\ H,
$$
including the case $\ell=2$. Thus a hit of width at least three can be imposed and restricted to a triple. This decreases $b$ by one and preserves the budget formula.

After the one or two forced triple hits, restore any initially contracted isolated pairs, using the reverse implication above. There are enough free labels for the restored pairs to be disjoint from all other pools. The resulting upper goal has 20 marks, 56 labels, six positive pools and height 48. At most two pools are pairs and the others are triples. Shrink further triples to pairs as needed to obtain 223333. Deleting incidences preserves the forest convention. This contradicts the 56-label row. The cases exhaust all possible tests. Conversely testing 58 single labels determines the last bit, proving the matching upper bound.

## How the finite exclusions are certified

The generated domain.txt uses bit $i(i-1)/2+j$ for the edge on zero-based vertices $i>j$. The producer enumerates all edge sets with at most five edges, checks acyclicity and vertex degree limits, and partitions the resulting forests by all width-preserving permutations. The C++ generator reconstructs each representative, runs the recurrence and records two lists of lower bounds. Each text row begins with $n,d,h$ and asserts depth strictly greater than $h$.

* In width.txt the remaining entries are sorted widths. These rows apply for arbitrary overlaps. The generator uses the private endpoint and width rules and the strengthened hit count. For a query on previously private or free labels touching distinct nonpair pools, let $u$ be its resulting miss widths. Separating all other repeated occurrences, using spare labels and preserving the tested labels, cannot increase the number of hits. Thus the disjoint old volume minus the disjoint miss volume for $u$ is a lower bound on the hit volume when there is enough room. A generic hit obstruction on a query of size $q$ covers every larger query by restriction to a $q$-subset. The separate checker verifies these rows in postorder with the separate rule checker.
* In exact.txt the remaining entries are sorted nonzero incidence masks, one per participating label. Pad with zero masks to $n$ labels. Bit $i$ means membership in pool $i$. All rows retain the entire multiset of incidences. The generator removes singleton marks and redundant supersets, tries eligible private pair contractions, and may keep an attached pair intact when contraction gives no proof. The rank and profile tests can also be applied after fixing a touched label marked on a hit. Successful query recurrences are recorded in postorder. Elementary reductions, rank tests, profile lookups and volume contradictions need no extra exact rows.

For each exact state, the generator counts admissible marked sets by inclusion and exclusion. For a subset $S$ of query labels and $U$ the indices of pools avoiding $S$, the number of inputs marking all of $S$ is
$$
 A(S)=\sum_{J\subseteq U}(-1)^{|J|}\binom{n-|\bigcup_{i\in J}E_i|-|S|}{d-|S|}.
$$
The miss count of $Q$ is $\sum_{S\subseteq Q}(-1)^{|S|} A(S)$. Subtract from $A(\varnothing)$ to get the hit count. Counts above the available number of leaves exclude that depth. Subset transforms evaluate the sums. Intermediate pool sums are signed counts bounded by the unrestricted binomial coefficient. The final query sum has at most 128 terms bounded by the parent volume, at most $2^{49}$. The replay also checks for undefined arithmetic behavior.

Enumerate queries by adding labels successively. Labels with equal incidence are interchangeable. Consecutive isolated pools of equal width are interchangeable as blocks, so their tested counts may be required to be nonincreasing. At a rank-tight state a test meeting a component twice is excluded by the cycle argument. An excluded hit rules out all supersets of that query. An excluded miss only disposes of that query. Every query must have an excluded child. A state with at most one input cannot be rejected by query enumeration. Permutations of pools or labels preserve depth, and memo keys compare the complete sorted incidence list, pool count, marks and budget. Search limits and cached failures only stop inconclusively.

## Justification of the starting bounds

Let $x=M(d,n-1)$ and $y=M(d-1,n-1)$ for $1\le d<n-1$. A singleton query leaves worst-case depth at least $\max(x,y)$, and any larger nonempty query admits a hit with an imposed positive pair, costing at least $1+y$ further tests by the lemma below. Fixing one zero also gives the bound $x$ directly. Thus the ordinary table uses
$$
 M(d,n)\ge\max\left\{\lceil\log_2 {n\choose d}\rceil,\ x,\ 1+\min(\max(x,y),1+y)\right\}.
$$
The cases of no marks and no zeros have value zero. With exactly one zero, only singletons can distinguish inputs, giving depth $d$. Further finite bounds are inserted only where separately certified.

The finite seed verifier uses counts of labels by incidence type, also for labels in no pool. A query selects a number from each type. A miss deletes these labels. A hit adds one bit of incidence specifying the selected labels. Inclusion and exclusion gives exact counts. Constant queries may be discarded. If $q$ free labels are available, querying those minimizes hit count among $q$-subsets. Indeed exchange one queried occupied label and a free label. In the only discriminating case the marks on these labels differ, and moving the mark to the occupied label preserves all requirements. Thus a hit count already too large for an all-free query rules out all equally large and larger queries. If a label meets every requirement it may be fixed marked. Two such labels permit imposing their positive pair instead.

The first twelve entries of bounds.py are independently checked from mask280.py search hints by vector280packed.py, which recomputes coverage from scratch for each proposed state. Its subset sums on incidence multiplicities use one byte per cell and a grand total below 256. The verifier accepts a state only by a valid lower bound or by excluding every informative query, using only previously proved states. The thirteenth entry, $(15,53)$, is established by the separate direct recursion vector25.py. The 21 further empty-profile inputs and two nonempty singleton-miss profiles are built and checked together in profiles.py.

## Symmetric restriction

Suppose $U$ consists of $m$ labels and the other requirements involve only labels outside $U$. Impose the additional condition that $U$ contains at least $k$ marks, where $1\le k<m$ and $k\le d$. Let $F$ be the resulting family. Define $G$ by deleting one label of $U$, reducing $d$ and $k$ by one, and keeping all outside requirements. If $G$ is feasible, then $V(F)\ge 1+V(G)$.

Fix a tree for $F$ of height $H$. Every $G$-input can be lifted by inserting a marked label anywhere in $U$ and permuting the other $m-1$ labels of $U$. The outside labels are unchanged. Simulate the tree until the first query touching $U$. Choose a lift with a touched label marked, answer this query positively without paying for a test, and continue using this lift. Every earlier answer agrees. At a leaf project the output to $G$.

An untouched path ending before depth $H$ already costs at most $H-1$, and any lift suffices for projection. At depth $H-1$, suppose the entire path and the last query avoid $U$. For every consistent input of $G$, all its labels in $U$ must be marked. Otherwise two lifts would differ and have the same full transcript. If an outside unmarked label had occurred in no previous negative answer, exchange it with a marked label of the reduced block in $G$. The reduced block still has $m-2\ge k-1$ marks. All earlier answers and outside requirements are preserved. This contradicts the preceding conclusion. Hence the input of $G$ is determined by the complement of the previous negatives and the last query is unnecessary. Height zero cannot arise for $F$. Either a lift can be changed by permuting $U$, or all of $U$ is marked and one of its marks can be moved outside because $d<n$ and $m>k$.

Iterate $k$ times. The bound is $k+V(G_k)$, where $G_k$ has exactly $d-k$ marks among $n-k$ labels, no remaining block condition, and the same outside requirements. In the special case $k=m-1$ there is equality. Test $m-1$ labels of $U$ individually, stopping at the first miss. Either all tested labels are marked or the one missed label is the only possible unmarked member of $U$. In both cases remove $m-1$ known marks, leaving one representative that may be known unmarked. A strategy for $G_k$ works on this subfamily.

As one consequence, if every original pool touching $U$ contains at least $m-k+1$ members of $U$, then requiring at least $k$ marks there satisfies all those pools. Keeping the disjoint requirements gives a valid subfamily and hence the same lower bound whenever feasible.

## The rank bound

Suppose $F$ is given by $t$ positive pools of size at least two. Choose a pair from each pool. Form a multigraph on all $n$ labels with these pairs as edges. Let its components, including isolated vertices, be $U_i$, and put
$$
r=\sum_i (|U_i|-1)=n-\#\{U_i\}.
$$
If $r\le d$, then
$$
\boxed{V(F)\ge r+M(d-r,n-r).}
$$
Indeed, restrict to at most one unmarked label per component. This meets every pool, since its selected pair lies within one component. The restriction is feasible by marking all but one in each component and adding any further $d-r$ marks. Apply the equality case above one component at a time. This gives the exact depth of the restricted family.

For fixed $d,n$ the right side is nonincreasing in $r$. To see this, $M(b,a)\ge1+M(b-1,a-1)$ for $1\le b<a$. On any first nonempty query, fix a queried label as marked and supply a free positive answer. Thus when $t\le d$ the rank bound implies
$$
V(F)\ge t+M(d-t,n-t).
$$

## Acyclicity obstruction

Consider the bipartite incidence graph between pool indices and labels. A cycle alternates between distinct pools and distinct labels. In each pool on the cycle choose the pair consisting of its two neighboring cycle labels. The chosen multigraph has a cycle, possibly two parallel edges, so $r\le t-1$. Conversely any cycle of selected edges gives a cycle of the incidence graph. In particular, for $1\le t\le d+1$, whenever the incidence graph has a cycle,
$$
V(F)\ge t-1+M(d-t+1,n-t+1).
$$
A remaining budget smaller than this forces every feasible history with these parameters to have an acyclic incidence graph. In particular a new positive query cannot meet two labels in the same existing incidence component when its resulting budget and pool count satisfy this inequality.

## Private endpoint lemma

Suppose x is absent from all exterior positive pools E. The label y may occur arbitrarily in E. For 1 ≤ d < n, assuming the right-hand family is feasible,

    V(d,n,E plus positive {x,y}) ≥ 1 + V(d−1,n−1,E on labels except x).

Let F and G be the two respective families. Lift a G-input by marking x. Swapping the labels of x and y is also an admissible lift because it can only increase the bit at y. In a height H tree for F, simulate up to the first query touching either label. Choose the permutation placing the inserted mark on a touched label. Skip that query with answer yes, use the chosen lift in subsequent queries, then invert the permutation and delete x. Subsequent tests are implementable on G by renaming and evaluating any known positive query for free.

A path ending with no touch by depth H−1 already works with the default lift. Suppose the last query at depth H also avoids both. At its parent at most two F-inputs remain. Any consistent G-input with y unmarked has both lifts and therefore determines the G-input uniquely. If two distinct G-inputs with y marked remained, take a label outside x,y unmarked in the first and marked in the second. No earlier negative query contained that label. In the first default lift move the mark from x to this label. The pair remains positive through y and all exterior pools remain satisfied. This yields a third F-input consistent with the prefix, impossible. Hence the last test may be omitted. Height zero is impossible since either both lifts differ or x can be exchanged with an outside zero. This proves the bound.

## Certificate rules

For a sorted list e of k widths let g=n−d. A witness row [g,d,e,h] asserts required depth strictly greater than h. In all nontrivial rows k≤d<n and all widths are at least two. Base cases use the rank inequality k+B(g,d−k) with the copied finite anchors, and the ceiling log of a volume floor when the widths sum to at most n.

The volume floor is the count for disjoint pools. To separate one occurrence of a repeated label x, replace that occurrence by a free label z. Fix the other bits and the sum on x,z. Only the one-mark case matters. Orienting that mark toward x originally satisfies at least as many conditions as either orientation after separation. If both new orientations satisfy every condition, each affected pool is hit elsewhere when its designated bit is zero, so both old orientations work too. Iterate to disjointness. The search uses inclusion and exclusion, the checker multiplies the nonempty-subset polynomials of disjoint blocks and counts free completions.

Induction uses the following rules. When some requirements disappear, a profile with smaller widths and at least as many pools can be used by shrinking the surviving pools and adding arbitrary extra requirements. All invoked profiles have at most d active requirements after adjusting d, so can be satisfied by marking one label per requirement and filling arbitrarily.

1. If the sum of widths is less than n, fix an unused label zero for free.
2. Choose a smallest pool. If it has a private label, restrict to a pair there containing that label and apply the lemma. Delete that pool and decrement n,d,h by one. Otherwise fix a shared label marked and delete all incident pools, decrementing n,d alone. Removing the smallest and one largest width gives a conservative remaining profile.
3. Alternatively check every possible next test. The state has at least two inputs by the rank bound. At least one response per test must leave a lower bound of at least h. If a tested label belongs to at least two pools, fix it marked and use the profile dropping the two largest widths. If a tested label lies in a pair, fix it marked and drop the pair. If a test meets an existing pool twice, impose that pair positive in place of the pool.
4. Remaining singleton tests can be answered by marking the label and deleting its incident pool if present, or deleting the label as a zero and shrinking its incident pool if present. Remaining tests of size q from two through five can be answered positively by adding a pool of size q. Alternatively certify every miss profile obtained by shrinking up to q nonpair pools by one each and deleting q zeros. Every remaining test of size six or larger allows imposing a positive six-subset.

Unsuccessful cases yield no upper bound. All proofs can be checked in postorder without trusting search heuristics.

### Why the stronger hit count works

For the remaining tests in rule 4, each queried label belongs to at most one pool, each pool is touched at most once, and pairs are untouched. With $I$ the touched indices, the sufficient space condition is $\sum_i e_i+q-|I|\le n$. Separate repeated occurrences using **only labels outside the query**, preserving every contact with the query. The orientation argument above then applies separately on the hit branch. At disjointness the hit count is exactly the disjoint total minus the disjoint miss count. Subtracting two unrelated lower bounds would not justify this step.

### Independent replay of the final search

The checker reconstructs forests from all $7^5$ Prüfer words on seven vertices and deletes the extra vertex. Every forest lifts by connecting one vertex in each component to that extra vertex. The final edge in the decoding always touches the largest label 6, which is reserved for deletion. The resulting 2,932 forest masks before degree filtering are reduced again by width-preserving permutations. Both domain lists must match.

For each exact row, audit.cpp uses explicit sets of labels, counts by alternating directly over unions of violated pools with wide accumulators, and reconstructs possible tests without a query-size cutoff. It recomputes bounds at each reduction, including during a chain of private pair contractions. A collision in its hash table still requires equality of the entire key. For a row of budget $h$, an accepted hit or miss obstruction requires depth at least $h$ on that child. The alternative easy checks use the same proved rules. Facts are inserted only after checking their own queries. Removing the exact facts must prevent the proof from passing. The successful local check visited 6,318,318 query nodes, including 4,446,873 direct child counts. Independent implementations here are local checks. The combinatorial argument and code still call for nonauthor review.

## Another finite family

Apply the same checker to the unrestricted nine-mark state at 28 labels and budget 25. Use only the ordinary recurrence and the replayed $5n\le14d$ bounds through $d=20$. The script nine.py reuses both C++ sources, changes the root and search limits, clears the numerical table and regenerates the proof in a temporary directory. This calculation has 310 profile records and 104,884 exact records, with 7,231,581 queries visited by the direct verifier. The exact records have SHA-256 digest 6c983528e148777abd689f840b67adf1c41f1646d309b50f3058a57858d379d5.

This proves $M(9,28)\ge26$. The ordinary recurrence in order gives lower bounds $26,28,28,30$ at $(9,29),(10,29),(10,30),(11,31)$ respectively. Thus **$M(10,29)=28$ and $M(11,31)=30$** by singleton testing. For $(9,28),(9,29),(10,30)$, [earlier note 13107](https://github.com/darbybailey/left-to-solve-biology/blob/07d085f0c6c76a8cf59e12e810d51779b929a25c/notes/group-testing-hu-hwang-wang-cutoff/darbybailey-2.md) using PR 933 gives the matching upper bound $\lceil(n+3d)/2\rceil-2$ for $n\ge3d,d\ge9$. It gives 26, 26 and 28 respectively. This upper input is external to this replay.

## Conditional strict cutoff at 31/11

**Claim.** For integers $1\le d<n$ with $11n<31d$, deterministic adaptive OR testing of exactly $d$ marked labels requires $M(d,n)=n-1$ tests in the worst case. This includes $27n<76d$.

**Dependencies.** Assume the [17 December note, submission #13160](https://github.com/darbybailey/left-to-solve-biology/blob/caa65c535856412710f18577b0e56eea0a6e3eda/notes/group-testing-hu-hwang-wang-cutoff/darbybailey-4.md), including its stated mathematical and computational inputs. Specifically use its theorem (1), the transfer and stopping arguments in §§3–7, (11), the result for $16n\le45d$ except $(21,59)$, and the $2.85$ threshold at $d\ge76$. Use the finite certificate above to fill $(21,59)$. The additional calculations below are conditional on these inputs. This includes the inputs credited there to [Wu and Peng](https://doi.org/10.5281/zenodo.25121706), also discussed in [PR 370](https://github.com/lefttosolve-bio/left-to-solve-biology/pull/370). Outside results and the analytic part of that submission are assumed. This appendix checks the extra arithmetic only.

Use the notation of #13160. Put $g=n-d$, $p=391/2000$, $a=-\log_2 p$, $b=-\log_2(1-p)$, $k=(1-b)/(a-1)$, and $\beta=1-k$. Given a bound
$$
 M(d,d+g)\ge\min\{d+g-1,2d+\beta g-E\},
$$
it suffices that $d-kg+2-E>0$, by integrality and the singleton upper bound.

## Two uniform losses

For $d\ge\lfloor kg\rfloor$ the preceding bound holds with either constant loss in its indicated range.

| Range | Loss $E$ |
|:--|:--|
| $1\le g\le69$ | $.525-\log_2(.0456)$ |
| $1\le g\le98$ | $1.525+\tfrac12\log_2(442)$ |

At the base $d_0=\lfloor kg\rfloor$, $g\ge6$, §6 starts with potential at least $2d_0+\beta g-.525$. The loss per completed step is at most its cost in tests. The small-zero stop loses at most three units, covered in both rows. At the mode stop the remaining lower bound is the price at $U$ plus $\log_2(\pi_* Q)$, using the mode mass $\pi_*$ and joint factor $Q$ of §7. The price at $U$ is at least the minimum potential. Write $m_0=d_0+g$. At most $m_0$ labels remain.

* Through $g=69$, $m_0\le103$. The variance after the auxiliary Bernoulli variable satisfies $4V\le m_0+1\le104$. For $V\le5$ the earlier mode estimate gives $\pi_*>1/8$. Every Fourier cell $21\le B\le104$ of Appendix A gives $\pi_*>.076$ by the exact check below. There are at most 34 isolated triples, so $Q\ge3/5$ by (8a) and its joint calculation. Hence $\pi_*Q>.0456$.
* Through $g=98$, $m_0\le147$. The elementary estimate of §3 gives $\pi_*\ge1/\sqrt{442}$. Through 48 isolated triples the joint comparison of §7 gives $Q\ge3/5$. At 49 isolated triples all 147 labels are occupied, so there is no pending pair. The single-block bound (5) gives $Q\ge1/2$. Thus $\pi_*Q\ge1/(2\sqrt{442})$.

For $g\le5$ the base counting check of §6 has smaller loss than either row. The transfer of §6 works separately for each constant loss. A singleton miss reduces $g$ by one and decreases the linear term by $\beta<1$. A larger test permits a positive pair followed by contraction, reducing $d$ by one and decreasing that term by two. The cap falls by one on either step, and the unique-zero case is immediate. This proves both rows.

## Remaining integers

Only $d<76$ with $45d<16n$ need checking since $31/11<2.85$. The exact replay in ratios.py enumerates all eleven new points and rounds each positive gap down in millionths. For $g=49$ use (11) with its odd parity intercept. For $g=78,89$ use (11) with $.525$ and $.038$. At $g>98$ use (1), since all these points have $d>kg$ and $g\le2d$. The two remaining points use the respective uniform losses above.

| $d$ | $n$ | Gap in millionths, rounded down from a lower bound |
|---:|---:|---:|
| 27 | 76 | 1,068 |
| 38 | 107 | 72,765 |
| 43 | 121 | 251,372 |
| 49 | 138 | 680,046 |
| 54 | 152 | 445,593 |
| 59 | 166 | 223,888 |
| 60 | 169 | 197,589 |
| 65 | 183 | 582,113 |
| 70 | 197 | 970,829 |
| 71 | 200 | 946,609 |
| 75 | 211 | 1,363,165 |

For the strict $76/27$ corollary only $(43,121),(59,166),(70,197),(75,211)$ are extra. These follow directly from (11) and (1) without the two refinements. Equality at $31/11$ is outside the claim.


## Four more equality cases

Use the assumptions and notation of the strict cutoff argument. At $31d=11n$ the cases $d=33,44,55,66$ all satisfy $M(d,n)=n-1$. The two additional losses below are constant across their indicated ranges, so the identical base and transfer arguments of that note apply.

* Through $g=60$ the starting size is at most 90. Repeat the refined mode estimate of §7 of #13160 with size 90 in place of 87. Its variance and last-query savings and the six special cases are unchanged. For each $3t+2b_2\le90$ with $b_2\le4$, take $4V\le91-\mathbf 1_{b_2\ge3}-2.16t-1.6b_2$. Use the same joint factors as in Appendix A through $t=29$, adding only $(30,0)$ with factor $3/5$ by the §7 comparison through 48 triples. Including the factor $1.029$ when $b_2\ge3$, all 147 products exceed $.0600$, with the minimum at $(6,4)$. The alternative $.0674$ branch in the six special cases suffices as well. Thus take $E=.525-\log_2(.0600)$.
* Through $g=100$ the starting size is at most 150. For $t\le48$ use the same joint factor $3/5$. At $t\ge49$ at most one pending pair remains, since $3\cdot49+4>150$. Apply (8) and (9) of #13160 with pending loss $b_2\delta\le.149$, obtaining the uniform loss $E=1.674+\tfrac12\log_2(451)$.

The resulting lower bounds on $10^6(d-kg+2-E)$ are 27052 for $(33,93)$ and 269084 for $(55,155)$. Directly applying (11) to $(44,124)$ gives 238404 and applying (1) to $(66,186)$ gives 557043. All four bounds are strictly positive.


The remaining equality cases below $d=76$ are $(11,31)$, proved above, and $(22,62)$, **left open here**.

## Five additional ratios

In fact $M(d,n)=n-1$ throughout $28n<79d$ **apart from the unresolved point $(22,62)$**, under the stated dependencies. For $d\ge76$ this follows as before. For $d<76$ and $31d<11n$ the additional pairs are $(39,110),(50,141),(61,172),(67,189),(72,203)$. Apply (11) to the second and (1) to the last three. For the first extend the uniform small-population argument to $g\le71$. Now $m_0\le106$ and the Fourier estimates through $B=107$ exceed $.075$. There are at most 35 isolated triples. Thus one may use $.525-\log_2(.045)$ and the positive gap exceeds $.040687$. The scripts use integer counts and rational bounds. In particular ratios.py bounds logarithms on $[1,2]$ with 18 odd powers in $2\operatorname{atanh}((x-1)/(x+1))$ and a geometric bound on the tail. The earlier analytic comparison routines are reproduced in local.py.

## Reproduction from this note

Save this raw Markdown as darbybailey-5.md. In an empty working directory, put that file beside the following short script and run the script with Python 3.11 or newer. Inspect the extracted sources. Then execute **python3 -I -B run.py** from that directory, with GNU g++ supporting C++17 and the undefined-behavior sanitizer. Keep assertions enabled. All computation uses local resources. There is no dependency on a prior run directory.

~~~python
import pathlib, re
text=pathlib.Path("darbybailey-5.md").read_text(encoding="utf-8")
files=re.findall(r"^### ([a-z0-9_]+\.(?:py|cpp))\n\n~~~(?:python|cpp)\n(.*?)^~~~$",text,re.M|re.S)
assert len(files)==len(dict(files))==20
for name,code in files:
    with open(name,"x",encoding="utf-8") as f:
        f.write(code)
~~~

Expected output includes 88 of 88 and 17 of 17 orbits, 8,903 width facts and 72,880 exact facts. The deterministic files produced here had SHA-256 digests

* width.txt 4ee42a007d79759e33bebfae5944d557bb702d9877a248021ff70cd32a45be75
* exact.txt 6f64135100878f21977ba5ad62472509e4228aa1affe54385ffa1df2cf8c9bf1

The verification checks mathematical coverage independent of these two hashes.

## Source files

### mask280.py

~~~python
"""Lower bounds for adaptive OR queries via exact integer leaf counts."""
from math import comb
from itertools import product
from functools import lru_cache
if not __debug__:raise RuntimeError("Enable assertions")
from collections import Counter,defaultdict
from itertools import permutations
stats=Counter()
@lru_cache(None)
def C(n,d):
 return comb(n,d) if n>=d>=0 else 0
@lru_cache(100000)
def IE(E):
 p={0:1}
 for e in E:
  q=Counter(p)
  for x,c in p.items():q[x|e]-=c
  p={x:c for x,c in q.items() if c}
 return tuple(p.items())
def volume(n,d,E,q=0):
 return sum(c*C(n-(x|q).bit_count(),d) for x,c in IE(E))
@lru_cache(30000)
def cells(E):
 masks=defaultdict(int)
 for i in range(max(E,default=0).bit_length()):
  tag=tuple(j for j,e in enumerate(E) if 1<<i&e)
  if tag:masks[tag]|=1<<i
 return tuple(masks.items())
@lru_cache(50000)
def canonical(E):
 if len(E)==0:return ()
 keep=tuple(x for x in E if all(x&y!=y or x==y for y in E))
 blocks=defaultdict(list)
 for i,x in enumerate(keep):
  tag=(x.bit_count(),tuple(sorted((y.bit_count(),(y&x).bit_count()) for y in keep if x&y)))
  blocks[tag].append(i)
 parts=[blocks[k] for k in sorted(blocks)]
 # Canonicalization is optional. Retain an arbitrary ordering for large ties.
 if len(keep)>7 or max(map(len,parts),default=0)>4:parts=[[z] for part in parts for z in part]
 best=None
 ce=cells(keep)
 for perm in product(*[permutations(v)for v in parts]):
  order=sum(perm,())
  inv={x:i for i,x in enumerate(order)}
  code=tuple(sorted((sum(1<<inv[x]for x in tag),mask.bit_count())for tag,mask in ce))
  if best is None or code<best:best=code
 result=[0]*len(keep);i=0
 for tag,q in best:
  for j in range(len(keep)):
   if tag>>j&1:result[j]|=((1<<q)-1)<<i
  i+=q
 assert i==sum(v.bit_count() for k,v in ce)
 return tuple(result)
solves={}

def clean(n,d,h,E):
 if 0 in E:return None
 return (n,d,h,canonical(tuple(sorted(set(E)))))
def rank_block(n,d,h,E):
 # A free bound uses one selected pair per pool. A cycle of selected
 # edges improves the rank cap by one, hence saves one contraction.
 if not E or any(x.bit_count()<2 for x in E):return False
 t=len(E)
 if t<=d and L[n-t,d-t]+t>h:return True
 if t>d+1 or L[n-t+1,d-t+1]+t-1<=h:return False
 groups=[]
 for x in E:
  z=x
  keep=[]
  for y in groups:
   if (x&y).bit_count()>1:return True
   if x&y:z|=y
   else:keep.append(y)
  groups=keep+[z]
 return False

def weaken(n,d,h,E):
 if rank_block(n,d,h,E):return "rank"
 # Fix common marks and contract private surviving pairs.
 if len(E)>1:
  for tag,mask in cells(E):
   if len(tag)<2:continue
   F=[x for i,x in enumerate(E)if i not in tag]
   q=0
   for x in F:
    if x.bit_count()<2 or x&q:break
    q|=x
   else:
    if d>=len(F)+1 and L[n-len(F)-1,d-len(F)-1]>h-len(F):return 'common'
 return None
def arange(mask):
 a=[0]
 while mask:
  x=mask&-mask;a.append(a[-1]|x);mask-=x
 return a
@lru_cache(1200)
def patterns(E,maxq):
 # A full isolated pool forces a constant answer.
 single={}
 spec=[]
 for tag,mask in cells(E):
  equal=-1
  sizes=arange(mask)
  if len(tag)==1 and E[tag[0]]==mask:
   width=mask.bit_count()
   equal=single.get(width,-1)
   single[width]=len(spec)
   sizes.pop()
  spec.append((sizes,equal))
 vals=[0]*len(spec)
 out=[]
 def rec(i,mask,budget):
  if i==len(spec):
   out.append(mask)
   return
  sizes,equal=spec[i]
  for j in range(min(len(sizes),budget+1,vals[equal]+1 if equal>=0 else len(sizes))):
   vals[i]=j
   rec(i+1,mask|sizes[j],budget-j)
 rec(0,0,maxq)
 out.sort(key=int.bit_count)
 return out
def capvalue(n,d,h,E,q=0):
 return volume(n,d,E,q)>1<<h
seen=0
@lru_cache(180000)
def search(n,d,h,E,depth):
 global seen
 seen+=1
 node=n,d,h,E
 assert n>=d>=0 and all(0<x<1<<n for x in E)
 if node in solves:return True
 if not E and L[n,d]>h:return True
 if capvalue(n,d,h,E):return True
 if h<=0 or n<=d or d<1 or volume(n,d,E)<=1:return False
 w=weaken(n,d,h,E)
 if w:
  stats[w]+=1;solves[node]=w;return True
 # Forced labels and isolated pair contraction.
 for i,x in enumerate(E):
  if x.bit_count()==1 or (x.bit_count()==2 and all(not (x&y) for y in E if y!=x)):
   f=tuple(y for y in E if x.bit_count()==2 and x!=y or x.bit_count()==1 and not(y&x))
   if search(n-1,d-1,h-(x.bit_count()==2),canonical(f),depth):
    solves[node]=(n-1,d-1,h-(x.bit_count()==2),canonical(f));stats['norm']+=1;return True
   return False
 # Requiring a specified pair in an isolated larger pool to be
 # positive lets us erase that pool by a pair contraction.
 for x in E:
  if x.bit_count()>=3 and all(not(x&z)for z in E if z!=x):
   F=canonical(tuple(z for z in E if x!=z))
   child=n-1,d-1,h-1,F
   if child in solves or search(*child,0):
    solves[node]=child;stats['lift']+=1;return True
 if depth<=0 or len(E)>10:return False
 C0=volume(n,d,E);cap=1<<(h-1)
 r=max(E,default=0).bit_length()
 free=((1<<n)-1)^((1<<r)-1)
 f=arange(free)
 actions=[];skip=[]
 guard=set()
 # Among q-element queries, a query of q free labels has maximal
 # miss count, by exchanging any selected active label with a free one.
 maxq=n
 if C0>cap:
  for i,Q in enumerate(f):
   if volume(n,d,E,Q)<C0-cap:
    maxq=i-1
    break
 for q0 in patterns(E,min(maxq,r)):
  if any(q0&x==x for x in E):continue
  for ext in f:
   q=q0|ext
   if q.bit_count()>maxq:break
   if not q:continue
   if any(q&a==a for a in skip):break
   left=volume(n,d,E,q)
   if left>cap:continue
   if C0-left>cap:break
   if left==C0 or left==0:continue
   neg=clean(n-q.bit_count(),d,h-1,tuple(x&~q for x in E))
   pos=clean(n,d,h-1,E+(q,))
   state=(neg,pos)
   if state in guard:continue
   guard.add(state)
   ok=False
   for y,cut in [(1,0),(0,0),(0,depth-1),(1,depth-1)]:
    problem=state[y]
    if problem and search(*problem,cut):
     actions.append(problem)
     if y:skip.append(q)
     ok=True;break
   if not ok:
    stats['failed']+=1
    return False
 solves[node]=actions;stats['nontrivial']+=1
 return True

L={}
D,N=20,56
special={(6, 24): (19, 10), (9, 32): (27, 9), (10, 36): (30, 5), (11, 36): (32, 10), (11, 39): (33, 7), (12, 39): (35, 12), (12, 42): (36, 11), (12, 43): (36, 6), (13, 46): (39, 8), (14, 46): (41, 11), (15, 49): (44, 12), (17, 53): (49, 13)}
def ordinary(n,d):
    h=(comb(n,d)-1).bit_length()
    if d==n-1:return d
    if 0<d<n-1:
        x=L[n-1,d];y=L[n-1,d-1]
        h=max(h,x,1+min(max(x,y),1+y))
    return h
proofs={}
used=set()
def keep(node,bucket):
    if node in used or node not in solves:return
    x=solves[node]
    if isinstance(x,tuple):keep(x,bucket)
    if isinstance(x,list):
        for child in x:keep(child,bucket)
    used.add(node)
    bucket.append(node)
for n in range(1,N+1):
    for d in range(min(D,n)+1):
        L[n,d]=ordinary(n,d)
        if 2<=d<n and L[n,d]<n-1:
            goal,budget=special.get((d,n),(0,4))
            root=(n,d,L[n,d],())
            if search(*root,budget):
                a=[]
                keep(root,a)
                proofs[n,d]=a
                L[n,d]+=1
            if goal:
                print('anchor',d,n,L[n,d],'visited',seen,'stored',len(used),flush=True)
                assert L[n,d]>=goal
print('retained',len(used),'states out of',seen,'visited')
targets=[(d,n)for d in range(1,21)for n in range(d+1,14*d//5+1)]
assert all(L[n,d]==n-1 for d,n in targets),[(d,n,L[n,d])for d,n in targets if L[n,d]!=n-1]
assert L[27,9]==25 and L[25,9]==24
print('PASS',len(targets),'pairs 1<=d<=20, d<n, 5*n<=14*d, including M(9,25)=24')
~~~

### vector280packed.py

~~~python
"""Independent finite OR replay using exact counts on incidence vectors."""
from itertools import product
from math import comb
from functools import lru_cache
if not __debug__:raise RuntimeError('Assertions required')

L={}
@lru_cache(None)
def directions(k):
    full=(1<<(8<<k))-1
    masks=[full//(1+(1<<(8<<j))) for j in range(k)]
    pos=int.from_bytes(bytes(255*((k-i.bit_count())%2==0)for i in range(1<<k)),'little')
    return masks,pos,full^pos
@lru_cache(None)
def line(d):
    return tuple(comb(i,d)for i in range(256))
@lru_cache(30000)
def ways(d,A):
    # All populations fit in one byte. Each shift adds disjoint
    # multiplicities, so the packed subset transform has no carries.
    if d==0:return int(len(A)==1)
    k=len(A).bit_length()-1
    assert len(A)==1<<k and sum(A)<256
    y=int.from_bytes(bytes(A),'little')
    masks,pos,neg=directions(k)
    for j,M in enumerate(masks):y+=(y&M)<<(8<<j)
    f=line(d).__getitem__
    return (sum(map(f,(y&pos).to_bytes(len(A),'little')))-
            sum(map(f,(y&neg).to_bytes(len(A),'little'))))
def shortcut(d,A,h):
    n=sum(A);k=len(A).bit_length()-1
    if not k:return L[n,d]>h
    if n<=d:return False
    if A[-1] and L[n-1,d-1]+(A[-1]>1)>h:return True
    return (d>=k and all(v==0 for i,v in enumerate(A) if i.bit_count()>1)
        and all(A[1<<i]>=2 for i in range(k)) and L[n-k,d-k]+k>h)
def drop(A,b):
    # Remove one position carrying mask b, drop covered clauses.
    B=list(A);B[b]-=1
    for j in reversed(range(b.bit_length())):
        if b>>j&1:
            B=[x+B[i|(1<<j)] for i,x in enumerate(B) if not i>>j&1]
    assert sum(B)==sum(A)-1 and min(B)>=0
    return tuple(B)
# Each improvement is replayed in dependency order.
# Each hint supplies a state only. All test coverage is rediscovered.
from itertools import permutations
from collections import defaultdict,Counter
@lru_cache(50000)
def index(A):
    # Remove redundant (weaker) positive constraints using label types.
    row=[(i,a)for i,a in enumerate(A) if a]
    k=len(A).bit_length()-1
    support={j:frozenset(i for i,a in row if i>>j&1)for j in range(k)}
    keys=[j for j in support if not any(support[b]<support[j] or (b<j and support[b]==support[j])for b in support)]
    merged=Counter()
    keep=sum(1<<j for j in keys)
    for i,a in row:merged[i&keep]+=a
    row=list(merged.items())
    parts=defaultdict(list)
    for j in keys:
        sector=tuple(sorted((sum((i>>b)&1 for b in keys),a)for i,a in row if i>>j&1))
        parts[sector].append(j)
    # Permute exactly tied sectors. Only equal final profiles share proofs.
    labels=[]
    # Equal-width isolated pools have identical singleton sectors.
    def reorder(sector):
        return [tuple(parts[sector])] if len(sector)==1 and sector[0][0]==1 else permutations(parts[sector])
    for blocks in product(*(reorder(k)for k in sorted(parts))):
        order=sum(blocks,())
        H=Counter()
        for i,a in row:
            H[sum(1<<j for j,b in enumerate(order)if i>>b&1)]+=a
        labels.append(tuple(sorted(H.items())))
    return min(labels)
def encode(n,pools):
    v=[0]*(1<<len(pools))
    for p in range(n):
        v[sum(1<<j for j,e in enumerate(pools)if e>>p&1)]+=1
    return tuple(v)
checked=set()
tries=Counter()
def known(d,A,h):
    return (d,h,index(A)) in checked or (len(A)==1 and L[sum(A),d]>h)
def rank_test(d,A,h):
 n=sum(A)
 t=len(A).bit_length()-1
 if not t or any(sum(v for b,v in enumerate(A)if b>>j&1)<2 for j in range(t)):return False
 if t<=d and L[n-t,d-t]+t>h:return True
 if t>d+1 or L[n-t+1,d-t+1]+t-1<=h:return False
 # Traverse the actual incidence graph checking its excess.
 visited=[False]*t
 adjacency=[[] for _ in range(t)]
 for b,v in enumerate(A):
  if not b:continue
  for _ in range(v):
   adj=[i for i in range(t)if b>>i&1]
   for i in adj:adjacency[i].append(len(adjacency))
   adjacency.append(adj)
   visited.append(False)
 def dfs(i,p):
  if visited[i]:return True
  visited[i]=True
  return any(dfs(j,i) for j in adjacency[i] if j!=p)
 return any(not visited[i] and dfs(i,None) for i in range(t))

def prove_hint(d,A,h):
    total=ways(d,A)
    if total>1<<h or shortcut(d,A,h):return 'simple'
    if rank_test(d,A,h):return 'rank'
    assert total>=2 and h>=1 and 0<d<sum(A)
    for i,a in enumerate(A):
        if not i or not a:continue
        R=drop(A,i)
        if ways(d-1,R)==0:continue
        if ways(d-1,R)>1<<h or shortcut(d-1,R,h) or known(d-1,R,h):return 'fix'
        if i.bit_count()==1 and a>=2 and all(not v or not (j&i) for j,v in enumerate(A)if j!=i):
            if known(d-1,R,h-1) or ways(d-1,R)>1<<(h-1):return 'pair'
    window=1<<(h-1)
    winners=[]
    widths=[i for i in range(1,len(A)) if A[i]]
    full=len(A)-1
    # By a simultaneous permutation of isolated pools with equal widths,
    # one may require nondecreasing queried sizes across such pools.
    same=defaultdict(list)
    for j,i in enumerate(widths):
        if i.bit_count()==1 and all(i==b or not(i&b) for b in widths):same[A[i]].append(j)
    order=[(u,v)for row in same.values()for u,v in zip(row,row[1:])]
    # A query of q unexposed labels gives the maximal miss count
    # among all q-sets, whenever q such labels are available.
    bound=sum(A)
    if total>window:
        for j in range(1,A[0]+1):
            if total-ways(d,(A[0]-j,)+A[1:])>window:
                bound=j-1
                break
    prior=dict((v,u)for u,v in order)
    def rows(row,budget):
        i=len(row)
        if i==len(widths):
            yield row
            return
        least=row[prior[i]] if i in prior else 0
        for value in range(least,1+min(budget,A[widths[i]])):
            yield from rows(row+(value,),budget-value)
    for hit in rows((),bound):
        # If no avoiding word can satisfy every clause, this test is constant.
        support=0
        for i,y in zip(widths,hit):
            if y<A[i]:support|=i
        if support!=full:continue
        if any(not z and all(y>=u for y,u in zip(hit,t))for z,t in winners):continue
        chosen=[0]*len(A)
        for i,y in zip(widths,hit):chosen[i]=y
        rest=tuple(a-y for a,y in zip(A,chosen))[1:]
        for x in range(min(A[0],bound-sum(hit))+1):
            if x and any(x>=z and all(y>=u for y,u in zip(hit,t))for z,t in winners):break
            B=(A[0]-x,)+rest
            m=ways(d,B)
            tries['queries']+=1
            if not m or total-m>window:break
            if m>window or m==total:continue
            P=(x,)+tuple(chosen[1:])
            if known(d,B+P,h-1):
                winners.append((x,hit))
                break
            if known(d,B,h-1):continue
            raise AssertionError((d,A,h,P,B,m,total))
    return 'split'
L={}
D,N=20,56
special={(6, 24): (19, 10), (9, 32): (27, 9), (10, 36): (30, 5), (11, 36): (32, 10), (11, 39): (33, 7), (12, 39): (35, 12), (12, 42): (36, 11), (12, 43): (36, 6), (13, 46): (39, 8), (14, 46): (41, 11), (15, 49): (44, 12), (17, 53): (49, 13)}
def ordinary(n,d):
    h=(comb(n,d)-1).bit_length()
    if d==n-1:return d
    if 0<d<n-1:
        x=L[n-1,d];y=L[n-1,d-1]
        h=max(h,x,1+min(max(x,y),1+y))
    return h
if "proofs" not in globals():
    from pathlib import Path
    import runpy
    proofs=runpy.run_path(str(Path(__file__).with_name("mask280.py")))["proofs"]
for n in range(1,N+1):
    for d in range(min(D,n)+1):
        L[n,d]=ordinary(n,d)
        if (n,d) in proofs:
            for a,b,h,E in proofs[n,d]:
                assert 0<=b<a<=n and all(0<e<1<<a for e in E)
                A=encode(a,E)
                why=prove_hint(b,A,h)
                checked.add((b,h,index(A)))
                tries[why]+=1
                if len(checked)%2500==0:print(len(checked),tries,flush=True)
            assert (d,L[n,d],index((n,))) in checked
            L[n,d]+=1
            if (d,n) in special:print('checked',d,n,L[n,d],tries,flush=True)
print('Verified',len(checked),'states',tries)
targets=[(d,n)for d in range(1,21)for n in range(d+1,14*d//5+1)]
assert all(L[n,d]==n-1 for d,n in targets),[(d,n,L[n,d])for d,n in targets if L[n,d]!=n-1]
assert L[27,9]==25 and L[25,9]==24
print('PASS',len(targets),'pairs 1<=d<=20, d<n, 5*n<=14*d, including M(9,25)=24')
~~~

### vector25.py

~~~python
"""Independent finite OR replay using exact counts on incidence vectors."""
from itertools import product
from math import comb
from functools import lru_cache
if not __debug__:raise RuntimeError('Assertions required')
L={}
@lru_cache(50000)
def ways(d,A):
    # Inclusion and exclusion over all clauses missed.
    V=list(A);k=len(A).bit_length()-1
    for j in range(k):
        for i in range(len(A)):
            if i>>j&1:V[i]+=V[i^(1<<j)]
    return sum((-1)**(k-i.bit_count())*comb(v,d)for i,v in enumerate(V))
def shortcut(d,A,h):
    n=sum(A);k=len(A).bit_length()-1
    if not k:return L[n,d]>h
    if n<=d:return False
    if A[-1] and L[n-1,d-1]+(A[-1]>1)>h:return True
    return (d>=k and all(v==0 for i,v in enumerate(A) if i.bit_count()>1)
        and all(A[1<<i]>=2 for i in range(k)) and L[n-k,d-k]+k>h)
def drop(A,b):
    # Remove one position carrying mask b, drop covered clauses.
    B=list(A);B[b]-=1
    for j in reversed(range(b.bit_length())):
        if b>>j&1:
            B=[x+B[i|(1<<j)] for i,x in enumerate(B) if not i>>j&1]
    assert sum(B)==sum(A)-1 and min(B)>=0
    return tuple(B)
@lru_cache(50000)
def blocked(d,A,h,steps,both):
    size=ways(d,A)
    if size>2**h:return True
    if size<2 or steps<1:return False
    if both and len(A)>1 and d>=2:
        for i in range(1,len(A)):
            if A[i]==0:continue
            R=drop(A,i)
            if shortcut(d-1,R,h):return True
            if A[i]==2 and i.bit_count()==1 and not any(x for j,x in enumerate(A) if i!=j and i&j):
                if blocked(d-1,R,h-1,steps,both):return True
    for q in product(*(range(a+1)for a in reversed(A[1:]))):
        V=tuple(a-x for a,x in zip(A[1:],reversed(q)))
        for x in range(A[0]+1):
            B=(A[0]-x,)+V
            miss=ways(d,B)
            if miss==size:continue
            if not miss or size-miss>2**(h-1):break
            if miss>2**(h-1) or shortcut(d,B,h-1):continue
            P=(x,)+q[::-1]
            if shortcut(d,B+P,h-1):break
            if both and steps>1 and blocked(d,B,h-1,steps-1,both):continue
            if steps>1 and blocked(d,B+P,h-1,steps-1,both):break
            return False
    return True
def fill(D,N,extra):
    for n in range(1,N+1):
        for d in range(min(D,n)+1):
            h=(comb(n,d)-1).bit_length()
            if 0<d<n-1:
                x=L[n-1,d];y=L[n-1,d-1]
                h=max(h,x,1+min(max(x,y),1+y))
            if d==n-1:h=d
            L[n,d]=h
            if 2<=d<n and h<n-1 and blocked(d,(n,),h,4,False):L[n,d]+=1
            if (d,n) in extra:
                k,target=extra[d,n]
                if L[n,d]<target:
                    assert blocked(d,(n,),L[n,d],k,True),(d,n,k)
                    L[n,d]+=1
                assert L[n,d]>=target
                print('anchor',d,n,L[n,d],flush=True)
if __name__=='__main__':
    fill(25,68,{(12,43):(6,36),(14,50):(6,42),(15,53):(8,45),(17,60):(8,51)})
    t=[(d,n) for d in range(1,26)for n in range(d+1,(41*d-1)//15+1)]
    assert all(L[n,d]==n-1 for d,n in t)
    assert L[46,17]==45 and L[62,23]==61 and L[27,9]<26
    print('PASS',len(t),'integer pairs',ways.cache_info(),blocked.cache_info())
~~~

### bounds.py

~~~python
from math import comb
from functools import lru_cache
anchors={(6,24):19,(9,32):27,(10,36):30,(11,36):32,(11,39):33,(12,39):35,(12,42):36,(12,43):36,(13,46):39,(14,46):41,(15,49):44,(17,53):49,(15,53):45}
@lru_cache(None)
def B(g,d):
 if d==0 or g==0:return 0
 if g==1:return d
 x,y=B(g-1,d),B(g,d-1)
 return max((comb(d+g,d)-1).bit_length(),anchors.get((d,d+g),0),x,1+min(max(x,y),1+y))
~~~

### check.py

~~~python
"""Independent postorder checker. It imports no search code, only the original numerical anchors."""

from bounds import anchors
from collections import Counter
from functools import lru_cache
from math import comb
from itertools import combinations
import json
assert __debug__
L={}
for n in range(1,59):
    for d in range(n+1):
        v=(comb(n,d)-1).bit_length()
        if 0<d<n-1:
            m=L[n-1,d]
            y=L[n-1,d-1]
            v=max(v,m,min(max(m,y)+1,y+2))
        if d==n-1: v=d
        L[n,d]=max(v,anchors.get((d,n),0))
def shape(s): return ''.join(sorted(s))
@lru_cache(None)
def count(n,d,s):
    if sum(map(int,s))>n: return 0
    p=[1]
    for c in s:
        w=int(c)
        out=[0]*(len(p)+w)
        for j,x in enumerate(p):
            for r in range(1,w+1): out[j+r]+=x*comb(w,r)
        p=out
    return sum(x*comb(n-len(p)+1,d-i) for i,x in enumerate(p) if i<=d)
def verify(targets,dag,strong=True,monotone=False):
    facts={}
    stats=Counter()
    def lb(g,d,s):
        k=len(s)
        s=shape(s)
        if g<1 or d<k: return -1
        return max(facts.get((g,d,s),0),L[d+g-k,d-k]+k,(count(g+d,d,s)-1).bit_length())
    def rule(g,d,s,h):
        k=len(s)
        n=g+d
        assert d>=k and 8<=n<=58 and g>1 and s==shape(s)
        assert set(s)<=set('23456') and 1<=h<n-1
        if n>sum(map(int,s)) and lb(g-1,d,s)>h: return 'zero'
        if s and lb(g,d-1,s[1:])>=h and (k==1 or lb(g,d-1,s[1:-1])>h): return 'private'
        assert lb(g,d,s)>=1
        if k>=2: assert lb(g,d-1,s[:-2])>=h
        assert max(lb(g-1,d,s),lb(g,d-1,s))>=h
        for c in set(s):
            t=s.replace(c,'',1)
            if c=='2':
                assert lb(g,d-1,t)>=h
            else:
                assert lb(g,d,t+'2')>=h
                assert max(lb(g,d-1,t),lb(g-1,d,t+str(int(c)-1)))>=h
        used=False
        for q in range(2,7):
            if lb(g,d,s+str(q))>=h:
                if monotone: break
                continue
            assert q<6 and g>=q
            for mask in range(1<<k):
                if mask.bit_count()>q: continue
                a=[int(c)-((mask>>i)&1) for i,c in enumerate(s)]
                if 1 in a: continue
                t=shape(''.join(map(str,a)))
                if lb(g-q,d,t)>=h: continue
                assert strong and sum(map(int,s))+q-mask.bit_count()<=n
                assert count(n,d,s)-count(n-q,d,t)>1<<(h-1)
                used=True
                stats['hit comparisons']+=1
        return 'queries with hit bound' if used else 'queries without hit bound'
    for g,d,s,h in dag:
        stats[rule(g,d,s,h)]+=1
        facts[g,d,s]=max(facts.get((g,d,s),0),h+1)
    for g,d,s,h in targets: assert lb(g,d,s)>h
    return sorted(stats.items())
~~~

### adv.py

~~~python
"""Width profile search with a lower bound for the hit count conditional on the proposed miss shape."""
min_marks=globals().get("min_marks",10)

from math import comb
from functools import lru_cache
from bounds import B
from itertools import combinations
@lru_cache(None)
def volume(g,d,e):
    if g<0 or d<0: return 0
    if not e: return comb(g+d,d)
    return volume(g,d,e[1:])-volume(g-e[0],d,e[1:])
@lru_cache(None)
def base(g,d,e):
    if d<len(e) or g<1: return -1
    v=volume(g,d,e) if d+g>=sum(e) else 0
    return max((v-1).bit_length(),len(e)+B(g,d-len(e)))
def pop(e,i): return e[:i]+e[i+1:]
def shrink(e,i): return tuple(sorted(pop(e,i)+(e[i]-1,)))
@lru_cache(None)
def misses(e,q):
    a={e}
    for i in range(1,min(len(e),q)+1):
        for ix in combinations(range(len(e)),i):
            if e[ix[0]]>2: a.add(tuple(sorted(k-(j in ix) for j,k in enumerate(e))))
    return sorted(a)
def hit(g,d,e,q,u,h):
    return sum(e)+q<=g+d and volume(g,d,e)-volume(g-q,d,u)>1<<h
@lru_cache(None)
def ok(g,d,e,h):
    if base(g,d,e)>h: return True
    if g<=1 or d<len(e) or len(e)>=11 or d+g-1<=h or d<min_marks: return False
    if g+d>sum(e) and g>2 and ok(g-1,d,e,h): return True
    if e and ok(g,d-1,e[1:],h-1) and (len(e)==1 or ok(g,d-1,e[1:-1],h)): return True
    return fail(g,d,e,h)==None
def fail(g,d,e,h):
    if len(e)>=2 and len(e)-2+B(g,d-1-len(e)+2)<=h-1:
        if not ok(g,d-1,e[:-2],h-1): return ('deg',g,d-1,e[:-2],h-1)
    if e and e[0]==2 and not ok(g,d-1,e[1:],h-1): return ('pair',g,d-1,e[1:],h-1)
    for i,w in enumerate(e):
        if w==2 or (i and w==e[i-1]): continue
        f=tuple(sorted(pop(e,i)+(2,)))
        if not ok(g,d,f,h-1): return ('double',g,d,f,h-1)
        f=shrink(e,i)
        if not (ok(g-1,d,f,h-1) or ok(g,d-1,pop(e,i),h-1)): return ('single',g-1,d,f,h-1)
    if not(ok(g-1,d,e,h-1) or ok(g,d-1,e,h-1)): return ('free',g-1,d,e,h-1)
    for q in range(2,7):
        if q<6 and all(hit(g,d,e,q,u,h-1) or ok(g-q,d,u,h-1) for u in misses(e,q)): continue
        f=tuple(sorted(e+(q,)))
        if not ok(g,d,f,h-1): return ('wide'+str(q),g,d,f,h-1)
    return None
~~~

### prove.py

~~~python
"""Generate a postorder proof with only successful subproblems as in the previous search."""

import adv as a
from functools import lru_cache
import json,runpy
assert __debug__
targets=[(36,20,e,50) for e in ['2356','2446','2455','3346','3355']]
def make(targets,path='proof.json',min_marks=10):
    a.min_marks=min_marks
    orig=runpy.run_path('adv.py',init_globals=dict(min_marks=min_marks))['ok']
    step=a.ok.__wrapped__
    dag=[]
    @lru_cache(None)
    def record(g,d,e,h):
        if not orig(g,d,e,h): return False
        if a.base(g,d,e)>h: return True
        assert step(g,d,e,h)
        dag.append((g,d,''.join(map(str,e)),h))
        return True
    a.ok=record
    for g,d,s,h in targets:
        assert record(g,d,tuple(map(int,s)),h)
        print(g,d,s,h+1,len(dag),flush=True)
    with open(path,'w') as f:
        json.dump([targets,dag],f,separators=(',',':'))
        f.write('\n')
~~~

### anchors.py

~~~python
"""Additional universal numerical lower bounds from the same method."""

from check import verify
import json
goals=[(g,d,'',v-1) for d,entries in [
    (9,[(36,31)]),
    (10,[(35,33),(36,33),(38,34)]),
    (11,[(34,35),(35,35),(37,36),(38,36)]),
    (12,[(34,37),(35,37),(36,38),(37,38),(38,38)]),
    (13,[(36,40),(37,40),(38,40)]),
    (14,[(35,42),(36,42),(37,42),(38,43)]),
    (16,[(37,47)])] for g,v in entries]
~~~

### produce.py

~~~python
"""Exhaustive six-pool forest replay. Run inside pairhit."""
from hashlib import sha256
from itertools import combinations, permutations, product
from pathlib import Path
import json
import subprocess
import sys
import tempfile

assert __debug__
sys.path.insert(0,str(Path.cwd()))
from bounds import B, anchors
T = json.loads(Path('anchors.json').read_text())[0]
assert len(T) == 21
for g,d,e,h in T:
    assert e == ''
    anchors[d,g+d] = max(h+1, anchors.get((d,g+d),0))
B.cache_clear()
table = ''.join(' '.join(str(B(g,b)) for b in range(21))+'\n' for g in range(39))
assert B(37,21)>=57
for t in range(6):
    b = 20-t
    assert B(38,b)>=2*b+15
    for r in range(2,t+1):
        assert B(38,b+r-1)-r>=2*b+15
    if t<4:
        assert all(B(g,b)>=2*b+15 for g in (36,37))
for b in (16,15):
    assert B(36,b) >= 2*b+14 and B(34,b) >= 2*b+14
    assert B(38,b) >= 2*b+15
    for ell in (0,1,2):
        for r in (range(2*ell,6) if ell else (0,)):
            for g in (34,35):
                assert B(g,b+r-ell)-r >= 2*b+14
    for r in range(2,6):
        assert B(36,b+r-1)-r >= 2*b+14
print('rank inputs checked, including 21 new targets')

# Leading term is the label count, followed by the six widths.
profiles = [(56,'223333'),(58,'333333')]
def dominates(actual, target):
    return all(a>=t for a,t in zip(sorted(actual),sorted(target),strict=True))
def check_reduction(starter, profiles):
    assert any(n==58 and dominates(starter+'33',w) for n,w in profiles)
    for step in (0,1):
        pos = list(map(int,starter+'3'*step))
        for k in range(3):
            for touch in combinations(range(len(pos)),k):
                w = ''.join(str(x-(j in touch)) for j,x in enumerate(pos))+'3'*(2-step)
                assert any(n==56 and dominates(w,v) for n,v in profiles), (w,touch)
check_reduction('3333', profiles)
opening = list(product(*(range(3,4+i) for i in range(4))))
histories = [''.join(map(str,sorted(seq))) for seq in opening]
print('sorted profiles covered', sorted(set(s for s in histories if dominates(s,'3333'))))
print('uncovered width sequences', sum(not dominates(s,'3333') for s in histories),'of',len(histories))

edges = [(i,j) for i in range(6) for j in range(i)]
def domain(s):
    # Grow forests by edge subsets. A failed union would create a cycle.
    widths = list(map(int,s))
    def compatible(chosen):
        rem = widths.copy()
        comp = list(range(6))
        for u in chosen:
            a,b = edges[u]
            rem[a] -= 1
            rem[b] -= 1
            if rem[a]<0 or rem[b]<0 or comp[a]==comp[b]:
                return False
            x,y = comp[a],comp[b]
            comp = [x if a==y else a for a in comp]
        return True
    full = {sum(1<<j for j in group) for k in range(6)
            for group in combinations(range(15),k) if compatible(group)}
    maps = []
    for perm in permutations(range(6)):
        if all(s[i]==s[perm[i]] for i in range(6)):
            maps.append([1<<edges.index(tuple(sorted((perm[i],perm[j]), reverse=True))) for i,j in edges])
    seen = set()
    reps = []
    for m in sorted(full):
        if m in seen:
            continue
        active = [j for j in range(15) if (m>>j)&1]
        orbit = {sum(p[j] for j in active) for p in maps}
        assert not orbit.intersection(seen) and m==min(orbit)
        seen.update(orbit)
        reps.append(m)
    assert seen==full
    return len(full),reps

cases = []
for n,w in profiles:
    total,reps = domain(w)
    print('labels',n,'widths',w,'forests',total,'orbits',len(reps))
    cases.extend((n,w,m) for m in reps)
assert len(cases)==105
data = ''.join(f'{n} {w} {i}\n' for n,w,i in cases)
Path('domain.txt').write_text(data)
with tempfile.TemporaryDirectory(dir='.') as td:
    exe = Path(td).resolve()/'search'
    flags = ['-O3','-std=c++17','-fsanitize=undefined','-fno-sanitize-recover=undefined']
    if Path('/proc/cpuinfo').is_file() and 'popcnt' in Path('/proc/cpuinfo').read_text():
        flags += ['-mpopcnt']
    subprocess.run(['g++',*flags,'search.cpp','-o',exe],check=True)
    z = subprocess.run([exe],input=table+data,text=True,cwd=td,capture_output=True)
    if z.returncode:
        print(z.stderr)
        z.check_returncode()
    assert z.stdout==''.join(f'{n} {w} {i} 1\n' for n,w,i in cases)
    print(z.stderr.strip(),'excluded',len(cases),'of',len(cases))
    for name in ('width.txt','exact.txt'):
        raw=(Path(td)/name).read_bytes()
        print(name,'rows',raw.count(b'\n'),'sha256',sha256(raw).hexdigest())
        Path(name).write_bytes(raw)
print('PASS')
~~~

### search.cpp

~~~cpp
// Six-pool certificate generator. Compile with assertions enabled.
// Incidence sum routines adapted from 20261217T202458Z/uppercheck/incidence.cpp.
// The profile routine implements the induction used by ../pairmiss.
#include <algorithm>
#include <cassert>
#include <fstream>
#include <iostream>
#include <numeric>
#include <set>
#include <string>
#include <unordered_map>
#include <vector>
using namespace std;
using Z=long long;
using V=vector<int>;
Z C[60][60],calls,reductions,tests,by[60];
int maxlen;
inline Z pow2(int h){assert(h>=0 && h<60);return Z(1)<<h;}
int low(int x){return x&-x;}
void compress(V& a,int k,int drop){
 for(auto &u:a){
  int v=0,j=0;
  for(int i=0;i<k;i++)if(!(drop>>i&1))v|=(u>>i&1)<<j++;
  u=v;
 }
}
template<typename T>void zeta(vector<T>& a){
 int z=a.size();
 for(int s=1;s<z;s*=2)
  for(int j=0;j<z;j+=2*s)
   for(int i=j;i<j+s;i++)a[i+s]+=a[i];
}

struct Hash {
 size_t operator()(const V&v)const{
  size_t z=43;
  for(auto i:v) z=z*1000003+i;
  return z;
 }
};
int LB[39][21];
ofstream wf("width.txt"),ef("exact.txt");
bool recordFacts=false;
namespace widths {
using namespace std;
using Z=long long;
using U=unsigned long long;
using V=vector<int>;


inline Z cap(int h){assert(h>=0&&h<60);return 1LL<<h;}
inline int cnt(U u){return __builtin_popcountll(u);}
inline int low(U u){return __builtin_ctzll(u);}
// Each four-bit digit stores the multiplicity of a width from two to six.
inline int unit(int i){assert(i>=2 && i<=6);return 1<<(4*(i-2));}
struct Profile{
 int sz=0,sum=0,first=0,last=0;
 V all;
 Profile(int e){
  for(int i=2;i<=6;i++)for(int j=0;j<(e/unit(i)%16);j++)all.push_back(i),sz++,sum+=i;
  if(sz)first=all.front(),last=all.back();
 }
 V miss[6];
 const V &misses(int e,int q){
  if(miss[q].empty()){
   set<int> out;
   for(int mask=0;mask<(1<<sz);mask++){
    if(cnt(mask)>q || (mask && all[low(mask)]==2))continue;
    int u=e;
    for(int m=mask;m;m&=m-1)u+=unit(all[low(m)]-1)-unit(all[low(m)]);
    out.insert(u);
   }
   miss[q]=V(out.rbegin(),out.rend());
  }
  return miss[q];
 }
};
unordered_map<int,Profile> profiles;
Profile &get(int e){ return profiles.try_emplace(e,e).first->second; }
unordered_map<U,Z> volmem;
unordered_map<U,bool> memo;
inline U key(int g,int d,int e,int h){
 assert(g>=0 && g<39 && d>=0 && d<=20 && e>=0 && h>=0 && h<60);
 return U(e)<<18|g<<12|d<<6|h;}
Z vol(int g,int d,int e){
 if(g<0)return 0;
 if(!e)return C[g+d][d];
 U k=key(g,d,e,0);
 auto it=volmem.find(k);if(it!=volmem.end())return it->second;
 int i=get(e).first;
 Z v=vol(g,d,e-unit(i))-vol(g-i,d,e-unit(i));
 if(volmem.size()<4000000)volmem[k]=v;
 return v;
}
bool width(int g,int d,int e,int h);
// For nonbase profile claims the rule is zero deletion, private endpoint,
// or an exclusion for every possible query.
bool wp(int g,int d,int e,int h,Profile& p){
 int n=g+d,k=p.sz;
 if(n>p.sum && g>2 && width(g-1,d,e,h))return true;
 if(k && width(g,d-1,e-unit(p.first),h-1) && (k==1||width(g,d-1,e-unit(p.first)-unit(p.last),h)))return true;
 if(k>=2 && !width(g,d-1,e-unit(p.last)-unit(p.all[k-2]),h-1))return false;
 if(k&&p.first==2&&!width(g,d-1,e-unit(2),h-1))return false;
 for(int i=3;i<=6;i++)if(e/unit(i)%16){
  int f=e-unit(i);
  if(!width(g,d,f+unit(2),h-1))return false;
  if(!width(g-1,d,f+unit(i-1),h-1)&&!width(g,d-1,f,h-1))return false;
 }
 if(!width(g-1,d,e,h-1)&&!width(g,d-1,e,h-1))return false;
 for(int q=2;q<=6;q++){
  // When generic misses do not suffice, prove the hit on a q-subset.
  // Such a proof handles every wider test too.
  bool need=q==6 || g<=q;
  if(!need)for(int u:p.misses(e,q)){
   if(p.sum+q<=n && vol(g,d,e)-vol(g-q,d,u)>cap(h-1))continue;
   if(!width(g-q,d,u,h-1)){need=true;break;}
  }
  if(need){
   if(width(g,d,e+unit(q),h-1))return true;
   return false;
  }
 }
 return true;
}
bool width(int g,int d,int e,int h){
 auto &p=get(e);int k=p.sz,n=g+d;
 if(k>d || g<1 || h>=n-1)return false;
 if(LB[g][d-k]+k>h)return true;
 if(p.sum<=n && vol(g,d,e)>cap(h))return true;
 if(g<=1 || k>=11 || d<6 || h<=0)return false;
 U z=key(g,d,e,h);
 auto it=memo.find(z);if(it!=memo.end())return it->second;
 bool v=wp(g,d,e,h,p);
 if(v && recordFacts){
  wf<<n<<" "<<d<<" "<<h;
  for(int w:p.all)wf<<" "<<w;
  wf<<"\n";
 }
 if(memo.size()<3200000)memo[z]=v;
 return v;
}

int profile(const V&a){
 int e=0;
 for(int x:a){assert(x>=2);e+=unit(min(6,x));}
 return e;
}
}
int cut[60];
unordered_map<V,signed char,Hash> memo;
bool compute(V a,int k,int d,int h,int depth);
bool reject(V a,int k,int d,int h,int depth,bool preserve=false){
 // Remove forced singleton marks, redundant supersets and private pairs.
 // An attached pair may also be tried intact if its contraction is inconclusive.
 for(;;){
  if(k>d||d>=(int)a.size()||d<1||h<0)return false;
  assert(k<=16 && d<=20 && (int)a.size()-d<=38);
  V count(k);
  for(int x:a)for(int w=x;w;w-=low(w))count[__builtin_ctz(w)]++;
  if(count.empty())break;
  assert(*min_element(count.begin(),count.end())>=1);
  auto it=find(count.begin(),count.end(),1);
  if(it!=count.end()){
   int i=it-count.begin();
   auto t=find_if(a.begin(),a.end(),[&](int u){return u>>i&1;});
   int m=*t;
   a.erase(t);d--;compress(a,k,m);k-=__builtin_popcount(m);
   continue;
  }
  int g=(int)a.size()-d;
  if(k<=d && k+LB[g][d-k]>h)return true;
  if(k<=d && k>=2)for(int u:a){
   int z=__builtin_popcount(u);
   if(z>=2 && k-z+LB[g][d-1-k+z]>h)return true;
  }
  if(k<11 && widths::width(g,d,widths::profile(count),h))return true;
  int m=0;
  int contain[20];fill(contain,contain+k,(1<<k)-1);
  for(int x:a)for(int w=x;w;w-=low(w))contain[__builtin_ctz(w)] &= x;
  for(int i=0;i<k;i++)if(contain[i]!=(1<<i)){m=contain[i]^(1<<i);break;}
  if(m){compress(a,k,m);k-=__builtin_popcount(m); continue;}
  for(int i=0;i<k;i++)if(count[i]==2 && std::count(a.begin(),a.end(),1<<i)>=1){m=1<<i;break;}
  if(!m)break;
  auto pos=find_if(a.begin(),a.end(),[&](int x){return x!=m && (x&m);});
  if(pos!=a.end() && depth>0 && h>=34){
    if(preserve)break;
    V c=a;c.erase(find(c.begin(),c.end(),m));compress(c,k,m);
    if(reject(move(c),k-1,d-1,h-1,depth))return true;
    return reject(move(a),k,d,h,depth,true);
  }
  ++reductions;
  a.erase(find(a.begin(),a.end(),m));--d;--h;compress(a,k,m);--k;
 }
 if(h>=(int)a.size()-1)return false;
 if(depth<1)return compute(move(a),k,d,h,depth);
 // Reorder pools by number of shared occurrences and width.
 // Check the complete sorted incidence list, not just the hash.
 if(k>=2){
   unsigned ranks[20]={},idx[20]={},src[20]={};
   for(int x:a)for(int w=x;w;w-=low(w))ranks[__builtin_ctz(w)]+=1+((x!=low(x))?128:0);
   for(int i=0;i<k;i++)idx[i]=i;
   sort(idx,idx+k,[&](int a,int b){return ranks[a]!=ranks[b]?ranks[a]<ranks[b]:a<b;});
   bool changed=false;
   for(int i=0;i<k;i++){src[idx[i]]=1<<i;if(idx[i]!=i)changed=true;}
   if(changed)for(int &x:a){int u=0;for(int w=x;w;w-=low(w))u|=src[__builtin_ctz(w)];x=u;}
  }
 sort(a.begin(),a.end());
 V key(a.begin(),a.end());key.insert(key.end(),{k,d,h});
 auto it=memo.find(key);
 if(it!=memo.end() && (it->second<0 || it->second>=depth))return it->second<0;
 bool result=compute(move(a),k,d,h,depth);
 if(memo.size()<1050000)memo[move(key)]=result?-1:depth;
 return result;
}
bool compute(V a,int k,int d,int h,int depth){
 ++calls;++by[depth];
 int n=a.size();
 if(k>15)return false; // An oversized table is inconclusive.
 assert(k<=15 && d>=0 && d<=n && n<=58 && h>=0);
 // sums[l][U] counts completions with l specified marks satisfying
 // every pool in U, when none of those marked labels meet U.
 int r=1<<k;
 V b(r);
 for(int u:a)b[u]++;
 zeta(b);
 vector<vector<Z>> sums;
 auto ensure=[&](int j){
  while((int)sums.size()<=j){
   int l=sums.size();vector<Z> f(r);
   for(int m=0;m<r;m++)if(d>=l && b[m]>=d)
    f[r-1-m]=(__builtin_parity(r-1-m)?-1:1)*C[b[m]-l][d-l];
   zeta(f);sums.push_back(move(f));
  }
 };
 ensure(0);Z vol=sums[0].back();
 assert(vol>0);
 if(vol>pow2(h))return true;
  if(h<42 && (__int128)100*vol<65*pow2(h)){
   for(int i=0;i<k;i++)if(count(a.begin(),a.end(),1<<i)==1 && count_if(a.begin(),a.end(),[&](int v){return (v>>i)&1;})==2)return false;
  }
 int shared=0;
 for(int x:a)if(x!=low(x))shared|=x;
 if(__builtin_popcount(shared)>10 || k>13)return false;
 if(!depth || (__int128)100*vol<cut[h]*pow2(h) || vol==1)return false;
 assert(h>0);Z cap=pow2(h-1);
 sort(a.begin(),a.end());
 V pick;
 // Pools in one component cannot be touched twice at a rank-tight node.
 // Consecutive equal-width isolated pools can be freely permuted.
  bool tight=(k<=d && k+LB[n-d][d-k]>=h);
 int e=0;
  int conn[20]={},same[20]={},width[20]={};
  for(int x:a)for(int w=x;w;w-=low(w))width[__builtin_ctz(w)]+=1+((x!=low(x))?128:0);
  if(k<11)for(int i=0;i<k;i++)e+=widths::unit(min(6,width[i]%128));
  for(int i=1;i<k;i++)if(width[i]<128 && width[i]==width[i-1])same[i]=1<<(i-1);
  if(tight)for(int x:a)for(int w=x;w;w-=low(w))conn[__builtin_ctz(w)]|=x;
  if(tight)for(int i=0;i<k;i++)for(int j=0;j<k;j++)if(conn[j]&(1<<i))conn[j]|=conn[i];
 // Each recursive extension adds a concrete label. Equal choices at this
 // depth are skipped. A too-large hit prunes just that query and supersets.
 int local=0;auto test=[&](auto&& self,int start)->bool{
  for(int i=start;i<n;i++){
   if(i>start && a[i]==a[i-1])continue;
   if(a[i] && __builtin_popcount(a[i])>=2 && k<11){
      int sub=e;
      for(int w=a[i];w;w-=low(w))sub-=widths::unit(min(6,width[__builtin_ctz(w)]%128));
      if(widths::width(n-d,d-1,sub,h-1))continue;
   }
   if(a[i] && same[__builtin_ctz(a[i])]){
     int prev=same[__builtin_ctz(a[i])],r=0;
     for(int j:pick)r+=(a[j]==prev)-(a[j]==a[i]);
     if(r<=0)continue;
   }
   if(tight && a[i]){
    bool twice=false;
    for(int j:pick)if(a[j]&conn[__builtin_ctz(a[i])]){twice=true;break;}
    if(twice)continue;
   }
   pick.push_back(i);int j=pick.size();
   maxlen=max(maxlen,j);++tests;
   if(j>=2 && k<10 && widths::width(n-d,d,e+widths::unit(min(j,6)),h-1)){pick.pop_back();continue;}
   if(++local>1500 || j>=8)return false;
   ensure(j);Z miss=vol;
   int incidence[128]={};
   for(int s=1;s<(1<<j);s++){
    int u=incidence[s]=incidence[s-low(s)]|a[pick[__builtin_ctz(s)]];
    Z v=sums[__builtin_popcount(s)][r-1-u];
    miss+=__builtin_parity(s)?-v:v;
   }
   assert(miss>=0 && miss<=vol);
   if(vol-miss<=cap){
    {
     auto child=[&](bool hit){
      V c=a;
      if(hit)for(int pos:pick)c[pos]|=r;
      else for(auto t=pick.rbegin();t!=pick.rend();++t)c.erase(c.begin()+*t);
      return reject(move(c),k+int(hit),d,h-1,depth-1);
     };
     // A hit permits fixing a touched label marked.
     int prior=0;
     for(int j:pick)prior=max(prior,__builtin_popcount(a[j]));
     if(prior>0 && k-prior+LB[n-d][d-1-k+prior]>=h){pick.pop_back();continue;}
     if(miss<=cap) {
      if(vol-miss>=miss) {
       if(child(true)){pick.pop_back();continue;}
       if(!child(false))return false;
      }else{
       if(!child(false)){
        if(!child(true))return false;
        pick.pop_back();continue;
       }
      }
     }
     if(j>=4 && vol!=miss && miss>cap && child(true)){pick.pop_back();continue;}
    }
    if(!self(self,i+1))return false;
   }
   pick.pop_back();
  }
  return true;
 };
 bool success=test(test,0);
 if(success && recordFacts){
  ef<<n<<" "<<d<<" "<<h;
  for(int u:a)if(u)ef<<" "<<u;
  ef<<"\n";
 }
 return success;
}
bool build(int id,V w,V &a){
 int c[6]={0,1,2,3,4,5};
 a.clear();
 for(int i=1;i<(int)w.size();i++)for(int j=0;j<i;j++)if(id>>(i*(i-1)/2+j)&1){
  if(c[i]==c[j]||--w[i]<0||--w[j]<0)return false;
  int u=c[i];for(auto &s:c)if(s==u)s=c[j];
  a.push_back((1<<i)|(1<<j));
 }
 for(int i=0;i<(int)w.size();i++)a.insert(a.end(),w[i],1<<i);
 return true;
}
int main(){
 for(auto& row:LB)for(int &v:row)assert(cin>>v);
 for(int i=0;i<60;i++){
  C[i][0]=1;
  for(int j=1;j<=i;j++)C[i][j]=C[i-1][j]+C[i-1][j-1];
 }
 assert(wf && ef);
 assert(reject(V(6),0,2,4,1));
 assert(!reject(V(8),0,1,3,5));
 assert(reject({1,1,1,0,0,0},1,2,3,3));
 assert(!reject({1,1,1,0,0,0},1,2,5,5));
 assert(!reject({1,3,2,0,0,0},2,2,5,5));
 V tmp;
 assert(!build(7,V(6,3),tmp));
 assert(!build(11,V(6,2),tmp));
 assert(build(11,V(6,3),tmp));
 memo.clear();
 widths::memo.clear();
 recordFacts=true;
 calls=tests=reductions=maxlen=0;
 // Limits stop inconclusively and do not justify any rejection.
 for(int h=0;h<60;h++)cut[h]=h>=40?0:min(94,50+5*(39-h));
 string s;
 int n,id;
 while(cin>>n>>s>>id){
  assert((n==56||n==58) && s.size()==6 && id>=0 && id<32768);
  V a,w;
  for(char u:s)w.push_back(u-'0');
  assert(build(id,w,a) && (int)a.size()<=n);
  a.resize(n);
  bool b=reject(a,6,20,(n==56?48:49),27);
  cout<<n<<" "<<s<<" "<<id<<" "<<b<<"\n";
 }
 wf.close();ef.close();
 assert(wf && ef);
 cerr<<"calls "<<calls<<" queries "<<tests<<" maximum "<<maxlen<<"\n";
}
~~~

### verify.py

~~~python
"""Verify numerical premises, then regenerate the complete six-pool domains independently."""
from pathlib import Path
from itertools import product,permutations
from functools import cache
from math import comb
import sys,subprocess,tempfile,json,os
assert __debug__
here=Path(__file__).resolve().parent
os.chdir(here)
sys.path.insert(0,str(here))
import check as ch
from anchors import goals
from bounds import anchors
def parse(loc):
 for x in open(loc):
  n,d,h,*w=map(int,x.split());yield (n-d,d,''.join(map(str,w)),h)
def prem():
 T,D=json.load(open('anchors.json'))
 assert T==[list(x) for x in goals]
 print('numerical inputs',ch.verify(T,D))
 for g,d,s,h in T:
  assert s==''
  anchors[d,d+g]=h+1
 for n in range(1,59):
  for d in range(n+1):
   L=ch.L
   if 0<d<n-1:L[n,d]=max(L[n,d],L[n-1,d],min(max(L[n-1,d],L[n-1,d-1])+1,2+L[n-1,d-1]))
   L[n,d]=max(L[n,d],anchors.get((d,n),0))
 W=list(parse('width.txt'))
 print('width certificates',len(W),ch.verify([],W,monotone=True),flush=True)
 for g in range(1,39):
  for d in range(21):
   for b in range(d):assert ch.L[d+g,d]>=ch.L[b+g,b]+(d-b)
 return '\n'.join(' '.join(str(ch.L[b+g,b]) for b in range(21))for g in range(1,39))+'\n'
def forests():
 # Rooted at the extra vertex 6. Removing it from a labelled tree yields a forest.
 # Any forest lifts this way by selecting one root in each component.
 seen=set()
 for w in product(range(7),repeat=5):
  left=set(range(7));E=[]
  for j,c in enumerate(w):
   u=min(left.difference(w[j:]));left.remove(u)
   if max(u,c)<6:E.append(tuple(sorted([u,c])))
  assert 6 in left
  seen.add(tuple(sorted(E)))
 assert len(seen)==2932
 return seen
def cases():
 F=forests()
 rows=[]
 for n,S in [(56,'223333'),(58,'333333')]:
  group=[p for p in permutations(range(6)) if ''.join(S[j] for j in p)==S]
  ok={w for w in F if all(sum(i in uv for uv in w)<=int(a) for i,a in enumerate(S))}
  seen=set();t=len(rows)
  def encode(w,p):
   return sum(1<<(a*(a-1)//2+b)for a,b in (sorted([p[u],p[v]],reverse=True)for u,v in w))
  for E in sorted(ok):
   z=encode(E,range(6))
   if z in seen:continue
   orbit={encode(E,p) for p in group}
   assert not (orbit&seen)
   rows.append((n,S,min(orbit)));seen|=orbit
  assert len(seen)==len(ok)
  print('labels, widths, feasible labelled forests, orbits',n,S,len(ok),len(rows)-t)
 assert len(rows)==105
 return ''.join('%d %s %d\n'%r for r in sorted(rows))
if __name__=='__main__':
 p=prem();z=cases();assert z==Path('domain.txt').read_text()
 with tempfile.TemporaryDirectory()as tmp:
  bin=Path(tmp)/'check'
  subprocess.run(['g++','-std=c++17','-O3','-fsanitize=undefined','-fno-sanitize-recover=undefined','audit.cpp','-o',str(bin)],check=True)
  for flag in ['--no-records','--check']:
   r=subprocess.run([str(bin),flag],input=p+z,text=True,check=True)
~~~

### audit.cpp

~~~cpp
// Standalone replay of six-pool exact facts. The proof producer is never linked.
// Each state uses explicit subsets of a label ground set. No incidence zeta tables,
// search depth bounds, heuristic cutoffs, or assumptions on optimal query width.
#include <bits/stdc++.h>
using namespace std;
using M=uint64_t;
using I=int64_t;
using Cuts=vector<M>;
using VI=vector<int>;
int wt(M x){return __builtin_popcountll(x);}
M bit(int j){ assert(j>=0 && j<60); return M(1)<<j; }
int idx(M x){ assert(x); return __builtin_ctzll(x); }
I cap(int h){ assert(h>=0&&h<=58);return I(1)<<h; }
I C[60][60];
int LB[39][21];
long long rows,queries,actual,contracted,fromMemo,split;
struct H{size_t operator()(const VI&v)const{size_t x=3097;for(int i:v)x=x*171169+i;return x;}};
unordered_map<VI,int,H> exactFacts,widthFacts;
VI widths(int n,int d,const Cuts&P){
 VI row{n,d};
 for(M p:P)row.push_back(min(6,wt(p)));
 sort(row.begin()+2,row.end());
 return row;
}
bool budget(const unordered_map<VI,int,H>&facts,const VI&row,int h){
 auto a=facts.find(row);return a!=facts.end()&&a->second>h;
}
VI encode(int n,int d,Cuts P){
 // Order the pools then allow all label permutations. The choice of ordering
 // affects lookup only. A collision is possible only under an isomorphism.
 M seen=0,multi=0;
 for(M p:P)multi|=seen&p,seen|=p;
 stable_sort(P.begin(),P.end(),[&](M a,M b){
  return make_pair(wt(a&multi),wt(a))<make_pair(wt(b&multi),wt(b));
 });
 VI row{n,d};
 for(M r=seen;r;r&=r-1){
  int x=0;
  for(int j=P.size();j-->0;)x=2*x+((P[j]>>idx(r))&1);
  row.push_back(x);
 }
 sort(row.begin()+2,row.end());return row;
}
I count_all(int n,int d,const Cuts&p,int i,M m){
 if(n-wt(m)<d)return 0;
 if(i==(int)p.size())return C[n-wt(m)][d];
 return count_all(n,d,p,i+1,m)-count_all(n,d,p,i+1,m|p[i]);
}
bool easy(int n,int d,int h,Cuts p){
 // Any true return proves V>h without taking the result of an unresolved
 // search on trust. d and n count only the remaining labels.
 for(;;){
  int k=p.size(),g=n-d;
  if(k>d||g<1||d<1||h<0)return false;
  assert(g<=38&&d<=20&&k<=16);
  M u=0,both=0,single=0;
  for(M t:p){if(!t)return false;both|=u&t;u|=t;if(wt(t)==1)single=t;}
  assert(wt(u)<=n);
  if(single){
   p.erase(remove_if(p.begin(),p.end(),[&](M t){return t&single;}),p.end());--n;--d;continue;
  }
  if(LB[g][d-k]+k>h)return true;
  for(M m=both;m;m&=m-1){
   int r=count_if(p.begin(),p.end(),[&](M a){return a&bit(idx(m));});
   if(k-r+LB[g][d-1-k+r]>h)return true;
  }
  if(budget(widthFacts,widths(n,d,p),h))return true;
  if(budget(exactFacts,encode(n,d,p),h)){++fromMemo;return true;}
  if(count_all(n,d,p,0,0)>cap(h))return true;
  bool again=false;
  for(int i=0;i<k&&!again;i++)for(int j=0;j<k;j++)if(i!=j&&(p[i]&~p[j])==0){
   p.erase(p.begin()+j);again=true;break;
  }
  if(again)continue;
  for(int i=0;i<k;i++)if(wt(p[i])==2 && (p[i]&~both)){
   p.erase(p.begin()+i);--n;--d;--h;again=true;++contracted;break;
  }
  if(!again)return false;
 }
}
struct State{
 int n,d,h,k;
 Cuts P;
 VI masks;
 vector<pair<M,int>> cls;
 vector<pair<M,int>> terms;
 I total=0;
 M share=0;
 State(int a,int b,int c,Cuts v):n(a),d(b),h(c),k(v.size()),P(v){
  assert(0<d&&d<n&&d>=k&&n<=58&&h>=1&&h<n-1&&n-d<=38&&k<=15);
  M u=0;
  for(M x:P){assert(wt(x)>=2 && x<bit(n));share|=u&x;u|=x;}
  map<int,M> by;
  for(int i=0;i<n;i++){
   int t=0;for(int j=0;j<k;j++)if(P[j]&bit(i))t|=1<<j;
   by[t]|=bit(i);
  }
  for(auto [t,g]:by){cls.push_back({g,t});masks.push_back(t);}
  terms={{0,1}};
  for(M p:P){
   int z=terms.size();
   for(int i=0;i<z;i++)terms.push_back({terms[i].first|p,-terms[i].second});
  }
  total=survive(0);
 }
 I survive(M q){
  // After the q labels are set to zero, alternate directly over unions
  // of violated pools. Accumulate wide, including for cancelling terms.
  __int128 sum=0;
  for(auto [u,sign]:terms)sum+=sign*C[n-wt(q|u)][d];
  assert(sum>=0&&sum<=C[n][d]);return (I)sum;
 }
 bool tightCycle(M q){
  // Repeated contact with one connected component closes an incidence cycle.
  if(k+LB[n-d][d-k]<h || wt(q)<2)return false;
  for(M m=q;m;m&=m-1){
   M u=bit(idx(m)),old=0;
   while(old!=u){
    old=u;for(M a:P)if(a&u)u|=a;
   }
   if(wt(u&q)>1)return true;
  }
  return false;
 }
 bool fix(M q){
  for(M x=q;x;x&=x-1){
   M f=bit(idx(x));Cuts v;
   for(M p:P)if(!(p&f))v.push_back(p);
   if(d-1>=(int)v.size() && ((int)v.size()+LB[n-d][d-1-v.size()]>=h ||
     budget(widthFacts,widths(n-1,d-1,v),h-1)))return true;
  }
  return false;
 }
 bool walk(int start,M q){
  if(q){
   ++queries;
   if(tightCycle(q)||fix(q))return true;
   Cuts pos=P;pos.push_back(q);
   if(wt(q)>1 && budget(widthFacts,widths(n,d,pos),h-1))return true;
   ++actual;I z=survive(q);
   assert(z<=total);
   if(total-z>cap(h-1))return true;
   if(z<=cap(h-1)){
    Cuts neg=P;for(M &a:neg)a&=~q;
    if(!easy(n-wt(q),d,h-1,neg)&&!easy(n,d,h-1,pos)){
     cerr<<"unproved child h "<<h<<" miss "<<z<<" hit "<<total-z<<" Q:";
     for(auto [m,u]:cls)if(q&m)cerr<<" ("<<u<<","<<wt(q&m)<<")";
     cerr<<endl;return false;
    }
   }
   // Failure on a positive branch excludes all supersets by inclusion.
   if(easy(n,d,h-1,pos))return true;
  }
  for(int i=start;i<(int)cls.size();i++){
   auto [a,u]=cls[i];M unused=a&~q;
   if(!unused)continue;
   if(u&&wt(u)==1){
    int j=idx(u);
    if(j>0 && !((P[j]|P[j-1])&share) && wt(P[j])==wt(P[j-1]) && wt(q&P[j])>=wt(q&P[j-1]))continue;
   }
   if(!walk(i,q|bit(idx(unused))))return false;
  }
  return true;
 }
 bool valid(){
  if(total>cap(h))return true;
  assert(total>1);
  ++split;
  return walk(0,0);
 }
};
Cuts read_masks(const VI&a){
 int k=0;for(int x:a)k=max(k,32-__builtin_clz(unsigned(x)));
 Cuts p(k);
 for(int i=0;i<(int)a.size();i++)for(int j=0;j<k;j++)if(a[i]&(1<<j))p[j]|=bit(i);
 return p;
}
void verify_records(){
 ifstream f("exact.txt");string line;
 while(getline(f,line)){
  istringstream in(line);int n,d,h,x;in>>n>>d>>h; VI a;
  while(in>>x){assert(0<x&&x<32768);a.push_back(x);}
  assert((int)a.size()<=n&&is_sorted(a.begin(),a.end()));
  Cuts p=read_masks(a);
  if(!State(n,d,h,p).valid()){
   cerr<<"bad proof line "<<rows+1<<" "<<line<<endl;exit(2);
  }
  VI row=encode(n,d,p);exactFacts[row]=max(exactFacts[row],h+1);rows++;
  if(rows%10000==0)cerr<<"replayed "<<rows<<" facts, tested "<<queries<<" queries"<<endl;
 }
}
int main(int argc,char**argv){
 assert(argc==2);
 bool full=string(argv[1])=="--check";
 for(int n=0;n<=58;n++){C[n][0]=C[n][n]=1;for(int i=1;i<n;i++)C[n][i]=C[n-1][i-1]+C[n-1][i];}
 for(int g=1;g<=38;g++)for(int b=0;b<=20;b++){cin>>LB[g][b];assert(cin);}
 ifstream f("width.txt");string line;
 while(getline(f,line)){
  int n,d,h,x;istringstream in(line);in>>n>>d>>h;VI v{n,d};while(in>>x)v.push_back(x);
  widthFacts[v]=max(widthFacts[v],h+1);
 }
 if(full)verify_records();
 int n,id;string w;map<int,int> pass,all;
 while(cin>>n>>w>>id){
  assert((n==56&&w=="223333")||(n==58&&w=="333333"));int j=0;Cuts p(6);
  for(int a=0;a<6;a++)for(int b=0;b<a;b++)if(id&bit(a*(a-1)/2+b)){
   p[a]|=bit(j);p[b]|=bit(j++);
  }
  for(int a=0;a<6;a++){
   assert(wt(p[a])<=w[a]-'0');
   while(wt(p[a])<w[a]-'0')p[a]|=bit(j++);
  }
  ++all[n];
  if(easy(n,20,n==56?48:49,p))++pass[n];
  else if(full){cerr<<"unverified root "<<n<<" "<<id<<endl;return 2;}
 }
 assert(all[56]==88&&all[58]==17);
 if(!full){assert(pass[56]<all[56]&&pass[58]<all[58]);cout<<"negative control, missing exact records rejected"<<endl;return 0;}
 cout<<"exact rows "<<rows<<" query nodes "<<split<<" queries "<<queries<<" inclusion-exclusion checks "<<actual<<" private pairs "<<contracted<<" earlier exact invocations "<<fromMemo<<endl;
 cout<<"PASS "<<pass[56]<<"/88 paired and "<<pass[58]<<"/17 triple orbits"<<endl;
}
~~~

### seed.py

~~~python
from pathlib import Path
import runpy,sys
sys.path.insert(0,str(Path.cwd()))
from bounds import anchors
A=runpy.run_path('vector280packed.py')['L']
import vector25 as v
v.fill(15,53,{(12,43):(6,36),(14,50):(6,42),(15,53):(8,45)})
for (d,n),k in anchors.items():
 table=v.L if (d,n)==(15,53) else A
 assert table[n,d]>=k,(n,d,table[n,d],k)
print('Verified all thirteen starting bounds')
~~~

### profiles.py

~~~python
from pathlib import Path
import sys,json
sys.path.insert(0,str(Path.cwd()))
from anchors import goals
from prove import make
from check import verify
extra=[(37,20,'2233',50),(37,20,'23333',49)]
make(goals+extra,'all.json',6)
T,D=json.load(open('all.json'))
assert T==[list(x)for x in goals+extra]
print('including both singleton bounds',len(D),verify(T,D))
# Include the final two subsidiary graphs in D. The first 21 goals alone are fed to the next step.
Path('anchors.json').write_text(json.dumps([goals,D]))
~~~

### nine.py

~~~python
"""Regenerate and verify the separate nine-mark endpoint in an empty directory."""
from pathlib import Path
import os,sys,subprocess,tempfile
from math import comb
from hashlib import sha256
src=Path(__file__).resolve().parent
if not (src/'check.py').is_file():sys.path.insert(0,str(src.parent/'pairmiss'))
else:sys.path.insert(0,str(src))
os.chdir(src)
import check
assert __debug__
def table():
 L=check.L
 L.clear()
 for n in range(1,59):
  for d in range(n+1):
   v=(comb(n,d)-1).bit_length()
   if 0<d<n-1:
    x,y=L[n-1,d],L[n-1,d-1]
    v=max(v,x,1+min(max(x,y),1+y))
   if d==n-1 or (d<n and d<=20 and 5*n<=14*d):v=n-1
   L[n,d]=v
 return '\n'.join(' '.join(str(L[g+d,d]) for d in range(21))for g in range(1,39))+'\n'
def prove():
 mat=table()
 s=Path('search.cpp' if (src/'search.cpp').exists() else '../pairhit/search.cpp').read_text()
 s=s[:s.index('int main(')].replace('h>=34','h>=1').replace('h<42','h<0')
 s+="""
int main(){
 for(auto& row:LB)for(int &v:row)assert(cin>>v);
 for(int i=0;i<60;i++){
  C[i][0]=1;
  for(int j=1;j<=i;j++)C[i][j]=C[i-1][j]+C[i-1][j-1];
 }
 recordFacts=true;
 assert(reject(V(28),0,9,25,32));
 wf.close();ef.close();assert(wf&&ef);
}
"""
 a=Path('audit.cpp' if (src/'audit.cpp').exists() else '../proof/audit.cpp').read_text().replace('../pairhit/','')
 a=a[:a.index(' int n,id;')]+'''
 assert(full==easy(28,9,25,{}));
 if(!full){cout<<"PASS null control"<<endl;return 0;}
 cout<<"PASS 28 9 25 rows "<<rows<<" queries "<<queries<<" counts "<<actual<<" contractions "<<contracted<<endl;
}
'''
 with tempfile.TemporaryDirectory() as t:
  root=Path(t)
  for name,code in [('search',s),('audit',a)]:
   (root/(name+'.cpp')).write_text(code)
   subprocess.run(['g++','-O3','-std=c++17','-fsanitize=undefined','-fno-sanitize-recover=undefined',name+'.cpp','-o',name],cwd=t,check=True)
  subprocess.run(['./search'],cwd=t,text=True,input='0 '*21+'\n'+mat,check=True)
  W=[]
  for line in open(root/'width.txt'):
   n,d,h,*w=map(int,line.split())
   assert d<=9 and n<=28
   W.append([n-d,d,''.join(map(str,w)),h])
  print('nine profiles',len(W),check.verify([],W,monotone=True),flush=True)
  q=(root/'exact.txt').read_bytes()
  assert q.splitlines()[-1]==b'28 9 25'
  assert all(int(x.split()[0])<=28 and int(x.split()[1])<=9 for x in q.splitlines())
  print('nine exact',len(q.splitlines()),sha256(q).hexdigest(),flush=True)
  for flag in ['--no-records','--check']:
   subprocess.run(['./audit',flag],cwd=t,text=True,input=mat,check=True)
 L=check.L
 L[28,9]=26
 for n,d in [(29,9),(29,10),(30,10),(31,11)]:
  x,y=L[n-1,d],L[n-1,d-1]
  L[n,d]=max(L[n,d],x,1+min(max(x,y),1+y))
  print('ordinary bound',d,n,L[n,d])
 assert all(L[n,d]>=v for d,n,v in [(9,28,26),(9,29,26),(10,29,28),(10,30,28),(11,31,30)])
if __name__=='__main__':prove()
~~~

### local.py

~~~python
from fractions import Fraction as F
from itertools import product
from math import comb
if not __debug__:raise RuntimeError('assertions required')
def mul(a,b):
    x=[0]*(len(a)+len(b)-1)
    for i,t in enumerate(a):
        for j,u in enumerate(b):x[i+j]+=t*u
    return x
def power(a,j):
    b=[1]
    for _ in range(j):b=mul(b,a)
    return b
def operators():
    # Coefficientwise domination, with or without loss of the last pair credit.
    P=[3,3,1];z=F(9114,10000)
    R=[1+2*z,2+2*z,1];L=2/(1+z)
    table=[[3587,9114],[749,1853,5399],[187,430,1020,2620],[49,110,250,580,1402]]
    for j in range(1,5):
        B=power(P,j)
        for s,x in enumerate(table[j-1]):
            y=F(x,10000);H=2/(1+y)
            D=power([2,1],s)+[0]*(2*j-s)
            E=power([1,1],s)+[0]*(2*j-s)
            for last in [False,True]:
                U=mul(power(P,j-1),[3,3,0] if last else P)
                V=mul(power(R,j-1),[1+2*z,2+z,0] if last else R)
                m=1 if j==s==1 else F(1,2)if j==s==2 else 0
                for i in range(2*j+1):
                    count=0 if last and i==s else s
                    extra=F(2**count,2**int(j==4))*y*E[i]
                    assert H*B[i]>=L**j*U[i]
                    assert H*(B[i]-D[i]+extra)>=L**j*((1-m)*U[i]+m*V[i])
    print('full/miss polynomial comparisons passed')
def loglo(x):
    # 80 binary digits by integer squaring with directed rounding.
    e=0
    while x<1:x*=2;e-=1
    while x>=2:x/=2;e+=1
    D=1<<200
    l=x*D//1;h=-((-x*D)//1)
    for _ in range(80):
        l=l*l//D;h=-((-h*h)//D);e*=2
        if l>=2*D:l//=2;h=(h+1)//2;e+=1
        else:assert h<2*D
    return F(e,1<<80)
p=F(391,2000);r=1-p
sigma=F(8,25);ell=F(7,200)
err=F(1,2**80)
a=loglo(1/p);b=loglo(1/r)
Lo=(1-b-err)/(a+err-1);Hi=(1-b)/(a-1)
def prices():
    assert F('.506484237583118')<Lo<Hi<F('.506484237583119')
    assert F('2.974395106098')<1+1/Hi<1+1/Lo<F('2.974395106099')
    assert F('.354759487354')<a-2<a+err-2<F('.354759487355')
    assert p*(1-p)*(9-6*p)/(3-3*p+p*p)**2<F('.31')
    assert 3*69>205 and 15*7>3*31
    assert F('.11')+F('.30')<F('.50') and F('.11')<sigma-2*ell
    alpha=a+err-2
    assert F('.525')*(1+1/alpha)>2
    assert p< F(1,5) and 3-9*p>1+p
    for z,B in [(F(0),1-Lo),(alpha,b+err)]:
        assert z*max(F('2.70'),F('2.50')+sigma-2*ell,2+2*sigma)<1
        assert B+3*z/2<1 and 2*B+z*(1+ell)<1
        assert B+z*F('.11')<F('.50')
    assert F('.525')+4*F('.149')+1<F('2.122')
    assert loglo(F(28))/2+F('.73')>3
    assert F('.73')<loglo(F(5,3))<loglo(F(5,3))+err<F('.738')
    assert 79*(1+Hi)<3*41
    for g in range(1,6):
        d=int(Hi*g)
        assert int(Lo*g)==d
        assert loglo(F(comb(d+g,d)))>=2*d+(1-Lo)*g-F('1.263')-loglo(1+3*(1+Lo)*g)/2
    print('prices and mode constants passed')
def thresholds():
    for d in range(25,38):
        g=7*d//4
        assert d-Hi*g>F('-.737')+(loglo(3*(1+Hi)*g+1)+err)/2
    for y,d in [
        (F('1.75'),38),(F('1.80'),51),
        (F('1.85'),76),(F('1.90'),139),(F('1.93'),253),
        (F('1.95'),500),(F('1.96'),907),(F('1.965'),1463),
        (F('1.967'),1910),(F('1.967275'),1992),(F('1.97'),3400),
        (F('1.972'),6637),(F('1.973'),12000),(F('1.974'),47317)]:
        assert 2*d*(1-Hi*y)>F('.244')+loglo(3*(1+Hi)*y*d+1)+err>2
    print('fourteen thresholds and small counts passed')
def graph(n,pools):
    W=[]
    for w in range(1<<n):
        if all(w&pool for pool in pools):
            mass=p.numerator**w.bit_count()*r.numerator**(n-w.bit_count())
            W.append((w,mass))
    def miss(mask):
        return F(sum(m for w,m in W if not w&mask),sum(m for w,m in W))
    return F(sum(m for w,m in W),p.denominator**n),miss
def graphs():
    assert loglo(16*graph(6,[7,9,18,36])[0])+(a-2)*(sigma+F(3,2))>0
    assert loglo(1-p/2)>-F('.149')
    assert p*(2+4*r)>1
    # Enumerate path words, including actual far-end constraints.
    W=[];A=[];B=[];ret=[]
    for i in range(6):
        pairs=[3<<j for j in range(i)]
        prob,miss=graph(i+1,pairs)
        W.append((2**i)*prob);A.append(miss(1))
        B.append(graph(i+3,pairs+[7<<i])[1](1))
        ret.append(miss(1|(1<<i)))
    assert W[4]>W[5] and min(W[2:])>4*p
    J=graph(8,[3,6,12,56,80,160])[1](1)
    names='0NPBE234IJ5'
    F0=[1000000,951148,794783,812999,860238,946148,879999,890104,883658,886419,907157]
    Q0=[806420,592956,446419,446419,629036,697531,557529,620728,557529,571418,648291]
    f=dict(zip(names,[F(x,10**6)for x in F0]))
    u=dict(zip(names,[F(x,10**6)for x in Q0]))
    for x,t in zip(names,[A[0],B[0],A[1],A[1],B[1],max(A[2],B[2]),A[3],B[3],A[3],J,max(A[4],B[4])]):
        assert t<=u[x],x
    assert 2*graph(3,[7])[0]>=f['N']
    assert W[1]**2>=4*p*f['P']**2 and W[1]>=f['B']*f['E']
    assert W[2]>=f['2']**2 and W[5]>=f['5']**2
    assert W[3]>=max(f['3']*f['4'],f['I']*f['J'])
    assert all(W[j]**2>=4*p*f[x]**2 for j,x in [(2,'2'),(3,'3'),(3,'I'),(5,'5')])
    q=F(59,100)
    for z in [q,u['5']]:
        assert q<=r*(1-z)/(1-r*z)<=u['5']
    assert q<=min(A[4],B[4]) and max(ret[4:])<F('.46')
    g,w,h=map(F,['1.071333','1.007767','1.025906'])
    for mult,price in [(g,sigma),(w,ell),(h,F(11,100))]:
        assert loglo(mult)+err<(a-2)*price
    found=set()
    for x,y,z in product(names,repeat=3):
        s=''.join(sorted([x,y,z]))
        if s in ['000','PPP','3PP','4PP']:continue
        gain=(1 if '0'in s or 'N'in s else g if all(i in 'PBE' for i in s)else w)
        assert 2*gain*f[x]*f[y]*f[z]*(1-u[x]*u[y]*u[z])>1
        found.add(s)
    assert len(found)==282
    for x in names:
        for i in range(1,5):
            gain=h if i==2 and x in '0N'else w
            Z=ret[i]if i<4 else F(46,100)
            assert gain*2*f[x]*W[i if i<4 else 5]*(1-u[x]*Z)>1
    print('word, path and product checks passed')
def joint():
    # Unscaled rational probability distributions and normalized capacities.
    P0=K=[F(1)]
    z=F(9114,10000);x=p/r;v=p/(2-p)
    full=[3,3,1]
    for t in range(1,49):
        op=[1+2*z,2+z*(1 if t==1 else 2),1]
        K=[min(l,h)*2/(1+z)for l,h in zip(mul(K,full),mul(K,op))]
        K[-1]=0
        P0=mul(P0,full)
        if t<3:continue
        P=[z0*x**i/(3+3*x+x*x)**t for i,z0 in enumerate(P0)]
        T=[z0*x**i*(2*p*r*r)**t for i,z0 in enumerate(K)]
        for b0 in range(5):
            if b0:P=mul(P,[1-v,v]);T=mul(T,[r,p])
            m=P.index(max(P));H=F(31,50);V=P+[0]
            slope=max([0]+[(H*P[i]-T[i])/(H*(P[i+1]-P[i]))for i in range(m)])
            h=0
            while h<len(P) and T[h]>=H*((1+slope)*P[h]-slope*V[h+1]):h+=1
            assert h>m and 31*(1+slope)*V[h]<=P[m],(t,b0,m,h)
    assert (2*(1-r**3))**2*(1-p/2)**4>F(3,5)
    print('230 rational joint ranks passed')
if __name__=='__main__':operators();prices();graphs();thresholds();joint()

"""Mode estimates via exact finite Fourier sums, using only integers."""
from math import factorial
from fractions import Fraction as F
if not __debug__:raise RuntimeError('assertions required')
def integrals(H=1024):
    C=10**11
    values={}
    N=(22*H+6)//7
    H2=H*H
    # Lower bounds on s*(1-2*s/3), s=sin(u/2)^2. Use left endpoints.
    L=[]
    for i in range(N+1):
        j=i*i
        a=j*(20160*H2**3-j*(1680*H2**2-j*(56*H2-j)))
        b=80640*H2**4
        assert 0<=a<=b
        L.append(min(C//3,C*a*(3*b-2*a)//(3*b*b)))
    for A in range(20,145):
        B=A+1
        total=0
        n=3*B//8
        for i in range(1,H+1):
            a=23*B*i**3
            b=160*H*(3*H2-i*i)
            # z=23*(B/4)*u^3/(120*(1-u^2/3))
            if 20*a>31*b:break
            den=8*n*H2
            g=(den-B*i*i)**n
            u=720*b**6-360*b**4*a**2+30*b**2*a**4-a**6
            assert g>0 and u>0
            total+=C*g*u//(den**n*720*b**6)
        else:i=H+1
        for x in L[i-1:N]:
            # lower Taylor approximation to exp(A*x/(2*C))
            y=C
            for j in range(16,0,-1):y=C+A*x*y//(2*C*j)
            total-= -((-C*C)//y)
        assert total>0
        values[B]=F(7*total,22*C*H)
    return values
def factors():
    x=p/r
    v=p/(2-p)
    z=F(9114,10000)
    K=[1]
    for t in range(30):
        if t:
            K=[min(l,h)*2/(1+z)for l,h in zip(mul(K,[3,3,1]),mul(K,[1+2*z,2+z*(1 if t==1 else 2),1]))]
            K[-1]=0
        P=[y*x**i/(3+3*x+x*x)**t for i,y in enumerate(power([3,3,1],t))]
        B=[y*x**i*(2*p*r*r)**t for i,y in enumerate(K)]
        for b in range(5):
            if b:P=mul(P,[1-v,v]);B=mul(B,[r,p])
            rate=(2*(1-r**3))**t*(1-p/2)**b
            if t>=3:
                rate=max(rate,F(3,5))
                m=P.index(max(P))
                for a0 in [710,700,690,680,670,661,650,641,640,630]:
                    q=F(a0,1000)
                    w=max([0]+[(q*P[i]-B[i])/(q*(P[i+1]-P[i]))for i in range(m)])
                    V=P+[0]
                    h=next((i for i in range(len(P))if B[i]<q*((1+w)*P[i]-w*V[i+1])),len(P))
                    if h>m and a0*(1+w)*V[h]<=P[m]:
                        rate=max(rate,q-F(1,1000))
                        break
            if (t<=3 and b==4) or (t in [2,3] and b==3):
                u=[F('.92'),F('.78'),F('.65'),F('.70')if b==3 else F('.56')][t]
                trial=F('.70')if t<3 else F('.69')if b==3 else F('.672')
                if (t,b)==(2,3):u=F('.8');trial=F('.71')
                idx=min(B[i]/P[i]for i in range(1,len(P)-1))
                assert B[0]/P[0]<idx
                assert B[0]/P[0]*u+idx*(1-u-P[-1]/P[0])>=trial
                cuts=[u]+([F('.65')]if u<F('.65')else[])+[1]
                for l,h in zip(cuts,cuts[1:]):
                    left=(1/l-1)*P[0]/P[1];right=1/l-P[1]/P[0]
                    assert 0<=left<1 and 0<=right<1
                    raw=(2*(1-r**3))**t*(1-p/2)**b
                    assert raw*P[0]/(1+left/(1-left)+right/(1-right))>F('.0674')*h
                rate=trial
            yield t,b,rate
def check():
    raw=integrals()
    def mode(quarter):
        return min([F(1,8)]+[z for k,z in raw.items() if k-1<quarter])
    assert mode(145)>F('.064')
    assert p*r*(9-6*p)/(3-3*p+p*p)**2<F('.21')
    v=p/(2-p)
    assert v*(1-v)<F('.10')
    assert loglo(F('1.029'))+err<1-F('2.70')*(a+err-2)
    rows=list(factors())
    for m,goal in [(73,F('.0674')),(87,F('.057'))]:
        tests=[]
        for t,b,h in rows:
            if 3*t+2*b>m:continue
            V=m+1-int(b>=3)-F('2.16')*t-F('1.6')*b
            y=mode(V)*h*(F('1.029') if b>=3 else 1)
            assert y>goal,(m,t,b,float(y))
            tests.append((y,t,b))
        x,t,b=min(tests)
        print('initial size',m,'certified rate x10^6 >',int(x*10**6),'tight row',t,b)
    A=a+err-2
    for g in range(1,97):
        assert int(Lo*g)==int(Hi*g)
        f=Hi*g-int(Hi*g)
        c=F('.525')if g>=68 else A*(1+f)if g%2==0 else max(A*f,1-Lo*g+int(Lo*g))
        assert F('.25')<c<=F('.525')
        assert int(Hi*g)+g<=(73 if g<=49 else 87 if g<=58 else 144)
    for d in range(21,54):
        g=(45*d)//16-d if d>=22 else (59*d-1)//21-d
        f=Hi*g-int(Hi*g)
        c=F('.525')if g>=68 else A*(1+f)if g%2==0 else max(A*f,1-Lo*g+int(Lo*g))
        y=F('.0674')if g<=49 else F('.057')if g<=58 else F('.038')
        assert d-Hi*g+2-c+loglo(y)>0,d
    for d in range(54,76):
        g=(45*d)//16-d
        assert 2*d-2*Hi*g>F('.244')+loglo(3*(1+Hi)*g+1)+err
    print('spectral and parity checks passed')
if __name__=='__main__':check()
~~~

### ratios.py

~~~python
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
"""Exact finite comparisons for the strict 31/11 extension of #13160."""
from fractions import Fraction as F
from functools import lru_cache
from local import integrals

assert __debug__

# For x in [1,2], both endpoints enclose ln x. Sum the first 18 odd terms.
def ln12(x):
    assert 1 <= x <= 2
    z=(x-1)/(x+1)
    t=sum(2*z**i/i for i in range(1,36,2))
    return t,t+2*z**37/(37*(1-z*z))

l2,u2=ln12(F(2))
@lru_cache(None)
def lg(x):
    x=F(x)
    assert x>0
    e=0
    while x<1:
        x*=2
        e-=1
    while x>=2:
        x/=2
        e+=1
    l,u=ln12(x)
    return e+l/u2,e+u/l2

p=F(391,2000)
a0,a1=lg(1/p)
b0,b1=lg(1/(1-p))
kl,ku=F('.506484237583118'),F('.506484237583119')
A=F('.354759487355')
assert kl<(1-b1)/(a1-1)<(1-b0)/(a0-1)<ku
assert a1-2<A
assert int(ku*69)+69==103
assert int(ku*98)+98==147
assert (3*147+1)==442 and 3*49==147 and 3*50>147
assert F(31,11)<F(57,20)
raw=integrals()
cells=[raw[j] for j in range(21,105)]
assert min(cells)>F('.076')
print('Fourier minimum through B=104 exceeds',int(10**6*min(cells)),'millionths')
assert lg(F('.0456'))[1]<-3
assert F('1.263')+lg(3*(1+ku)*5+1)[1]/2 < F('.525')-lg(F('.0456'))[1]
assert F('1.263')+lg(3*(1+ku)*5+1)[1]/2 < F('1.525')+lg(442)[0]/2
def gap(d,n):
    g=n-d
    assert 6<=g<=2*d and d>ku*g
    if g==49:
        j=int(kl*g)
        assert j==int(ku*g)
        C=max(A*(ku*g-j),1-kl*g+j)
        E=C-lg(F('.0674'))[0]
        tag='11a'
    elif g<=69:
        E=F('.525')-lg(F('.0456'))[0]
        tag='mode'
    elif g<=96:
        E=F('.525')-lg(F('.038'))[0]
        tag='11b'
    elif g<=98:
        E=F('1.525')+lg(442)[1]/2
        tag='joint'
    else:
        E=F('2.122')+lg(3*(1+ku)*g+1)[1]/2
        tag='1'
    return d-ku*g+2-E,tag

extra=[(d,n) for d in range(1,76) for n in range(d+1,3*d+1)
       if 16*n>45*d and 11*n<31*d]
first=[(d,n) for d,n in extra if 27*n<76*d]
assert first==[(43,121),(59,166),(70,197),(75,211)]
assert len(extra)==11 and (27,76) in extra
print('d n g rule gap_lower_millionths')
for d,n in extra:
    t,tag=gap(d,n)
    assert t>0 and int(t*10**6)>0
    print(d,n,n-d,tag,int(t*10**6))
print('strict 76/27 extras',len(first))
print('strict 31/11 extras',len(extra))
assert gap(22,62)[0]<0
print('Control confirmed unchanged estimates insufficient at (22,62)')
~~~

### multiples.py

~~~python
"""Exact inequalities for four multiples of (11,31). Run from this directory."""
import sys
from contextlib import redirect_stdout
from io import StringIO
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent))

with redirect_stdout(StringIO()):
    from ratios import F,p,ku,lg,raw,gap
from local import factors
assert __debug__
assert int(ku*60)+60==90
def mode(u):
    assert 0<=u<=145
    return min([F(1,8)]+[v for B,v in raw.items() if B-1<u])
tests=[]
for t,b,q in list(factors())+[(30,0,F(3,5))]:
    if 3*t+2*b>90:
        continue
    u=91-int(b>=3)-F('2.16')*t-F('1.6')*b
    rate=mode(u)*q*(F('1.029') if b>=3 else 1)
    assert rate>F('.0600')
    tests.append((rate,t,b))
assert len(tests)==sum(3*t+2*b<=90 for t in range(31) for b in range(5))
v,t,b=min(tests)
print('size 90 rows',len(tests),'minimum x 10^6 >',int(v*10**6),'row',t,b)
assert lg(F('.0600'))[1]<-3
assert F('1.263')+lg(3*(1+ku)*5+1)[1]/2 < F('.525')-lg(F('.0600'))[1]
assert int(ku*100)+100==150 and 3*150+1==451
assert 3*49+2*2>150
assert lg(1-p/2)[0]>-F('.149')
for d,n,m in [
        (33,93,33-ku*60+2-F('.525')+lg(F('.0600'))[0]),
        (44,124,gap(44,124)[0]),
        (55,155,55-ku*100+2-F('1.674')-lg(451)[1]/2),
        (66,186,gap(66,186)[0])]:
    assert 11*n==31*d and d>ku*(n-d) and m>0
    print('d n',d,n,'gap x 10^6 >',int(m*10**6))
~~~

### further.py

~~~python
"""Post-boundary comparisons. The gap at (22,62) remains outside the conclusion."""
import sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parent))
from ratios import F,ku,kl,raw,gap,lg
assert __debug__
assert int(ku*71)==int(kl*71)==35
assert min(raw[j]for j in range(21,108))>F('.075')
assert F('.6')*F('.075')==F('.045')
extra=[(d,n)for d in range(1,76)for n in range(d+1,3*d+1)if 31*d<11*n and 28*n<79*d]
assert extra==[(39,110),(50,141),(61,172),(67,189),(72,203)]
for d,n in extra:
 v=d-ku*71+2-F('.525')+lg(F('.045'))[0] if d==39 else gap(d,n)[0]
 assert v>0
 print('extension',d,n,int(v*10**6))
assert F(79,28)<F(57,20)
assert [(d,n)for d in range(1,76)for n in range(d+1,3*d+1)if 11*n==31*d]==[(11*t,31*t)for t in range(1,7)]
print('PASS five further points below 79/28')
~~~

### run.py

~~~python
from pathlib import Path
import subprocess,sys,os
assert __debug__
os.chdir(Path(__file__).resolve().parent)
for program in ['seed.py','profiles.py','produce.py','verify.py','nine.py','local.py','ratios.py','multiples.py','further.py']:
 print('Running',program,flush=True)
 subprocess.run([sys.executable,'-I','-B',program],check=True)
print('PASS M(21,59) >= 58 under the stated reductions')
~~~
