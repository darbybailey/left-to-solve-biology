# Locality and parameterized compatibility of partially observed binary splits

Darby Bailey with OpenAI Codex · 17 December 2026 · Mathematical note for independent review

A partial split $A\mid B$ on a common set $X$ of $n$ leaves has disjoint sides of size at least two. It omits the remaining leaves. A display is an unrooted tree with an edge separating $A$ from $B$. A family is compatible if one tree displays it all. This is precisely perfect phylogeny for complete characters with two nonsingleton states, with the omitted leaves encoded by singleton states. Characters having at most one nonsingleton state can be ignored.

Let $f(d)$ denote the supremum size of an inclusion-minimal incompatible family, over all $n$, if each partial split omits at most $d$ leaves.

**Main results.**

* Compatibility is decidable in polynomial time if $n\ge4d-2$, in particular when every column observes at least three quarters of all leaves. For $n>4d$ a minimal failure has at most $3d+2$ columns. In the slightly wider range $n\ge4d-2$ we prove the bound $5d+10$ for $d\ge3$.
* Put $t=\max(0,4d-n)$. For $n>3d$ the decision time is $(t+1)2^t$ times a polynomial. This is polynomial for $4d-n=O(\log n)$. Over all sizes a minimal failure has $O((d+1)4^t)$ columns, so locality remains linear whenever $t$ is bounded.
* Over arbitrary numbers of leaves, for $d\ge2$,
$$
 \left\lfloor\frac{(d+2)^2}4\right\rfloor+1\le f(d)\le6d^2.
$$
The order is quadratic. We make no sharpness claim for the upper constant.
* The first four values $f(0),f(1),f(2),f(3)$ are $2,3,5,7$. For the seven-column threshold we give an analytic reduction to at most eleven leaves followed by a finite proof. This is the case of five-state complete characters with two nonsingleton states. The general five-state case stays open here.

Omissions may overlap arbitrarily. No leaf need be observed in every column. Part I proves the general bounds and the algorithm. Part II proves the seven-column result. The appendices contain a standalone finite verifier and implementations and cross-checks of both general algorithms.

## Part I. Arbitrarily many omissions

The general lower bound is the grid of [Shutters, Vakati and Fernández-Baca, 2013, Theorems 6–7](https://doi.org/10.1186/1748-7188-8-11). We use [Aho et al., 1981](https://doi.org/10.1137/0210030) for rooted triples, [Pe’er et al., §4](https://doi.org/10.1137/S0097539702406510) for the directed setting with omissions, [Lane Watkins, revision 6, §2](https://open-author-production.up.railway.app/files/c1d12e2b-4760-4ee8-956f-fc56bbc739f3.pdf) for marker-region geometry, and Darby's prior [rank inequality, desk #6356](https://lefttosolve.com/api/desk/board?problem=perfect-phylogeny-local-obstructions-four-states&since=6355) and [rooted locality argument, desk #13082](https://lefttosolve.com/api/desk/board?problem=perfect-phylogeny-local-obstructions-four-states&since=13081). We include their short arguments to make the dependencies explicit. See also [#13065](https://lefttosolve.com/api/desk/board?problem=perfect-phylogeny-local-obstructions-four-states&since=13064) for private omissions. Related work includes [Satya, 2008](https://doi.org/10.1109/TCBB.2007.70218) on an undirected model and [Kirkpatrick and Stevens, 2014](https://doi.org/10.1109/TCBB.2014.2316005) under a joint richness hypothesis. The steps explored here are reduction of the unrooted problem by single-label tests on the completions of a large partial split, and the resulting bound in terms of $d$ alone. We make no priority or official verification claim.

## 1. Rooted test

An oriented requirement $(D,P)$ asks for a rooted cluster containing $D$ and avoiding $P$. Singleton negatives are allowed. A rooted display exists precisely when for every subset $Z$ of at least two leaves the following graph is disconnected. For each requirement with $P\cap Z\ne\varnothing$, add a clique on $D\cap Z$. Indeed the child branches of the lowest common ancestor of $Z$ separate the graph. Conversely recursively divide the current set into its graph components. When $D$ first splits, the current cluster already avoids $P$. This is both the criterion and a polynomial test.

A minimal rooted failure with at most $d$ omissions per requirement has size $\ell\le d+2$. Take a smallest connected witness $Z$. Each clique is essential, with at least two vertices. Contract any one clique and take a spanning tree of the quotient. It must still use all $\ell-1$ other colours, so $|Z\setminus D|\ge\ell-1$ for every requirement. If $\ell\ge d+3$, then $|Z\cap P|\ge2$ for every colour. Remove one leaf of an uncontracted spanning tree on $Z$. All colours stay active and the remaining graph is connected on at least two vertices, a contradiction.

If all observed shorter sides have size at most $a$, orient them positive, breaking ties arbitrarily. Every completion of such a side has size at most $a+d$. For $n\ge2(a+d)$ an unrooted display gives a rooted one. Indeed choose one exposing edge per column. Two of the chosen completed positive sides can overlap without containment only if they cover all leaves, which would require their sizes to sum to more than $n$. Thus they are nested or disjoint, and can be realized as clusters by inclusion, adjoining singletons and the full leaf set. A rooted display always gives an unrooted one.

## 2. Exposing a complete split

Throughout §§2–3 first assume $n>4d$. Take a pivot $A\mid B$ with both observed sides larger than $d$, and let $H$ be its omitted leaves. A completion $L\mid U$ assigns every member of $H$ to one shore, with $A\subseteq L$ and $B\subseteq U$. Call it blocked if some other column has both its observed sides crossing between the two shores. Such a completion cannot be exposed by an edge in any common display.

For an unblocked completion, test each shore by replacing its opposite shore by one marker leaf. If a state crosses the split, assign its label to the marker. Otherwise use an isolated singleton. This is exact. One may restrict an exposing tree and retain the port of the deleted shore, or glue two successful marked trees at their ports. The crossing hulls then join through that edge and all remaining hulls stay on their own shores. Here a hull is the minimal subtree spanning the leaves of a state. Display of a partial split is equivalent to disjointness of its two hulls.

Each column observes at least one leaf of each shore, by their sizes. Thus the only nontrivial tests on $U$ arise from columns with one state $R$ crossing and the other $D$ contained in $U$. Root at the marker, applying §1 to $D$ against $P=R\cap U$. At most $d$ leaves of $U$ are omitted. The same holds on $L$ by symmetry.

**Automatic test.** If all columns except the pivot are jointly compatible and $|L|>2d$, the marked test on $U$ passes. Fix a common tree of the other columns, subdivide every edge once, and consider the requirements on $U$ just identified. For each, remove the hull of $D$ and use the component containing the hull of $R$ as its allowed attachment region for the marker. Any two such regions intersect, since their crossing states each contain all but at most $d$ leaves of $L$. Subtrees of a tree have the Helly property, so the regions have a common attachment point. For example, root the tree and take the deepest among their nearest-to-root vertices. Subdividing edges allows attachment even next to a leaf. Attach the marker there and restrict to $U$ plus marker.

**Monotonicity.** If a marked test passes on $U$, it also passes on any smaller shore $U'\subseteq U$ arising in another unblocked completion of this same pivot. Each requirement on $U'$ comes from a column with $D\subseteq U'$ and with $R$ meeting both $U'$ and the opposite shore. Already in the original completion $R$ had to meet $L$, since $D$ misses $L$ and $|L|>d$. Its other occurrence in $U'$ shows that this was a requirement on $U$. Restrict the old display. Equivalently a failed marked test on a smaller shore persists on larger ones, with the same witnessing columns.

## 3. Ordered assignments

Write $x=1$ to assign $x\in H$ to $L$. The unblocked assignments are described by unit constraints and implications $x\Rightarrow y$.

* If one state of an ordinary column already meets both $A$ and $B$, the other state may not cross. If it meets both, reject. If it meets just one, fix all its undecided leaves on the same side. If it meets neither, equate all its leaves by implications both ways.
* Otherwise the two states meet opposite observed sides. Indeed each of $A,B$ is observed somewhere by that column. A leaf $x$ of the $B$-state assigned to $L$ forces every undecided leaf $y$ of the $A$-state to $L$. These are exactly the implications required.

The implication constraints have a least and greatest model if satisfiable, also after fixing additional values. Forward propagation of true units gives the least one and backward propagation of false units gives the greatest one. Contradictory forced values mean there is no model.

**Single-label tests.** An assignment is identified with $L$. Test the greatest unblocked assignment at its marked $U$ shore, and the least at its marked $L$ shore. Failure of either test rules out every assignment, by monotonicity. For each $x\in H$ also consider these two branches.

* Pin $x$ to $U$. If possible, test the greatest unblocked assignment with this pin at its marked $U$ shore.
* Pin $x$ to $L$. If possible, test the least unblocked assignment with this pin at its marked $L$ shore.

An infeasible pin or failed test excludes that whole branch. Reject if both branches are excluded for any $x$.

**Claim.** Suppose the remaining family without the pivot has a common display. Then the tests pass if and only if the full family is compatible.

Necessity follows from §2. For sufficiency suppose instead the full family fails, and take a common tree of the remaining family. Assume the unblocked assignments are nonempty. Each must be low, $|L|\le2d$, or high, $|U|\le2d$, since if both were larger both marked tests would pass. These classes are disjoint since $n>4d$. In every low assignment the marked $U$ test fails, and in every high one the marked $L$ test fails. If only one class occurs, a test without a pin already rejects.

We show that the high assignments are closed under intersection. They are assignments satisfying implications and units, so their intersection is unblocked. Suppose two of them intersect in a low assignment $L$. Write $T_1,T_2$ for the disjoint sets which must be added to $L$ to recover the two high assignments. Both sets have size greater than $\delta=2d-|L|$. Indeed each high assignment has more than $2d$ labels on its $L$ side.

For the failed marked $U$ test at $L$, take a minimal incompatible rooted subfamily. By the allowed-region argument of §2 two of its columns $j,k$ have disjoint regions in the common tree. In particular their crossing states $R_j,R_k$ are disjoint as sets of leaves. Every leaf of $L$ is omitted by at least one of these two columns. Thus together they have at most $\delta$ omissions on $U$.

On $U$ each of $j,k$ has two nonempty parts $P_i=R_i\cap U$ and $D_i$. If a transfer $T\subseteq H\cap U$ is unblocked and contains no whole part, both $R_i$ still cross and each $D_i$ still meets $U\setminus T$. Hence neither $D_i$ can meet $T$. Every leaf transferred would then be omitted by at least one of $j,k$, giving $|T|\le\delta$.

Consequently each of $T_1,T_2$ contains a whole part. Each column has at most one part available, since $B$ meets at least one part and cannot be transferred. By disjointness, after renaming, $T_1$ takes one part of $j$ and $T_2$ takes one of $k$. If $T_1$ takes $P_j$, then $D_j$ meets $B$. In the transfer $T_2$ the part $P_j$ remains untouched, so $D_j$ cannot move at all. Then $T_2$ consists entirely of omissions of $j$, impossible. Thus $T_1$ takes $D_j$, and symmetrically $T_2$ takes $D_k$. This leaves $B$ covered by $R_j$ and the omissions of $j$, and also by $R_k$ and the omissions of $k$. Their crossing states are disjoint, so $|B|\le\delta<d$, a contradiction.

Dually the low assignments are closed under union. When both classes occur, let $L_0$ be the largest low assignment and $L_1$ the smallest high one. Since $|L_1|>|L_0|$, some $x\in H$ lies in $L_1\setminus L_0$. Every low assignment omits $x$ from $L$, and every high one includes it. The two pinned tests for $x$ are precisely the failed tests at $L_0,L_1$. This proves the claim.

For decision, test and remove the pivot. The current family is compatible exactly when the test passes and the remaining family is compatible. Iterate while a pivot with both observed sides larger than $d$ exists. When none remains, apply §1 with $a=d$. Each pivot uses at most $2d+2$ rooted tests. Every step is polynomial, counting $n$ in the input size. For smaller $n$ one can enumerate binary trees, giving fixed-parameter tractability in $d$ over all sizes.

For a constructive display, build the tree in reverse order. At a successful pivot, pin its variables one by one, retaining a choice for which the test still passes with all earlier pins. The claim also holds with extra fixed units throughout, since intersection and union preserve them. The final exposing assignment has both marked tests successful. Use their rooted trees and glue them. Alternatively one obtains an inclusion-minimal failure by testing successive column deletions.

## 4. Uniform locality

For $n>4d$, take a minimal incompatible family of $k$ columns. Without a pivot as above §1 bounds $k$ by $d+2$. Given such a pivot, the remaining family has a common display. An immediate blocking contradiction needs one ordinary column. Inconsistency of the implications and units needs a path from a true unit to a false unit, at most $d+1$ ordinary columns including the endpoint units.

We sharpen the cost of a failed marked $U$ test at low $L$. It uses at most $\delta+2$ ordinary columns, where $\delta=2d-|L|$. Indeed choose a minimal rooted failure with $\ell$ columns and the two allowed-region witnesses $j,k$ from §3. In the rooted criterion the graph on the union of the positive sets $D_i$ is connected, with all colours needed. This union contains a connected witness $Z$, every negative set meets $Z$, and every positive clique meets $Z$. Outside $D_j\cup D_k$ there are at most $\delta$ leaves of $U$, since $R_j,R_k$ are disjoint.

If the two positive sets intersect, contract their union to one vertex. Otherwise at least one of $D_j\not\subseteq R_k$ or $D_k\not\subseteq R_j$ holds. Indeed if both containments held, the positive hulls would be disjoint, and an interior point on their connecting open bridge would belong to both allowed regions. Thus one of the $\delta$ possible omissions on $U$ is already spent inside $D_j\cup D_k$. In this case contract the two cliques separately. Either way the quotient has at most $\delta+1$ vertices. A spanning tree still uses the $\ell-2$ other colours, giving $\ell\le\delta+2$.

If all assignments are low, the greatest one is preserved as an upper bound by keeping at most $d$ supplying columns. For each variable forced false, retain one false unit or one implication on a shortest path to such a unit. Keep its marked witness as well. Any putative display for this subfamily would be bounded by the tested greatest model, contradicting monotonicity. Including the pivot this costs at most $1+d+(d-1)+2=2d+2$ columns. The all-high case is symmetric.

With both classes, keep the corresponding forcing columns in the two pinned tests for the separating variable $x$. Each test needs at most $d-1$ supplying columns, as the pin itself is free. Put $\delta=2d-|L_0|$ and $\epsilon=2d-|X\setminus L_1|$. Then
$$
 \delta+\epsilon=4d-n+|L_1|-|L_0|\le d-1
$$
since only labels of $H$ can move. The total cost with marked witnesses is at most
$$
 1+2(d-1)+(\delta+2)+(\epsilon+2)\le3d+2 .
$$
This proves dense locality. The case $d=0$ also follows directly from ordinary complete-split compatibility.

Now take $n\le4d$. We recall the rank bound. For a column with side sizes $a,b$,
$$
 k\le \binom{n-2}2+2-(a-1)(b-1).
$$
A required quartet $ij\mid uv$ gives the linear functional $d_{iu}+d_{jv}-d_{iv}-d_{ju}$ on pair distances. On a positive trivalent tree this vanishes exactly for the displayed quartet, by the four-point condition. A partial split is displayed if and only if every required quartet holds. Indeed intersecting hulls give intersecting paths on four leaves. Choose one fixed leaf in each side and vary the other two. The $(a-1)(b-1)$ resulting rows are independent by their respective free cross-pair entries.

Omit one other column and consider a trivalent display of the remaining family. Refinement preserves exposed edges. For each of the other $k-2$ columns still present, choose a row violated by a trivalent display omitting just that column from the whole family. Such a row exists by minimality. Evaluation on these latter trees proves independence of the chosen rows modulo the fixed column's rows. All the rows annihilate the $2n-3$ independent edge distances of the first display. Edge lengths are recovered linearly from the pair distances, using the three-leaf formula for a pendant edge and the four-leaf formula for an internal edge with one leaf in each adjacent branch. Thus the rank is at most $\binom n2-(2n-3)=\binom{n-2}2$.

Let $a$ be the largest short observed side, and $b\ge a$ its partner. Unless §1 gives $k\le d+2$, we have $a>(n-2d)/2$. For $n\le2d+1$ the rank bound immediately gives $k\le6d^2$. Otherwise put $a_0=\lfloor(n-2d)/2\rfloor+1$. We have $a\ge a_0$ and $a_0\le(n-d)/2$. Since $a+b\ge n-d$, the product $(a-1)(b-1)$ is at least
$$
 (a_0-1)(n-d-a_0-1)\ \ge\ (n-2d-1)(n-4)/4.
$$
For the first inequality, for fixed $a+b$ the product increases as its smaller argument rises to the midpoint. The rank bound now gives
$$
 k\le\frac{n^2+(2d-5)n+16-8d}4
 \le\frac{(4d)^2+2d(4d)}4=6d^2.
$$
This proves the upper bound.

For the lower bound take two lists of leaves of lengths $p,q$ as equal as possible with $p+q=d+4$. Separate each consecutive pair of one list from each consecutive pair of the other. Finally separate the two first leaves from the two last leaves. The grid forces disjoint hulls of the lists, as each hull is the union of consecutive paths. Both final paths would have to traverse the bridge between these hulls. Removing the final requirement permits the list separation. Removing cell $(i,j)$ permits a central edge with both prefixes as separate branches at one endpoint, both suffixes as separate branches at the other, cutting the lists after $i,j$. This gives $(p-1)(q-1)+1$ essential requirements with $d$ omissions each. ∎


## 5. Up to two leaves below the density threshold

We extend the algorithm to $n\ge4d-2$. Only $n\le4d$ needs proof here. For $d\ge3$ we also give a linear locality bound of $5d+10$ on these sizes. Smaller values of $d$ in this short interval have bounded $n$ and can be decided by direct enumeration. The rooted and unrooted marker criteria, their monotonicity and the allowed-region argument from §§1–2 continue to apply whenever the two observed pivot sides exceed $d$. The strict inequality $n>4d$ was used when concluding that at least one marked test passes automatically.

### A pin at the boundary

Suppose a pivot has both observed sides larger than $d$, the remaining columns have a common display, and $L$ is an unblocked assignment of the pivot with $|L|,|U|\le2d$. Call such assignments central. If the marked test on $U$ fails, at most four ordinary columns exclude all assignments retaining a certain single leaf in $U$. If the leaf is already in $B$, this excludes every assignment.

Indeed $0\le\delta=2d-|L|\le2$. Choose the minimal rooted failure and two columns $j,k$ with disjoint allowed regions as in §4. The proof there gives at most $\delta+2$ columns in this witness. Retain all of them. Let
$$
 P=R_j\cap D_k,\qquad Q=R_k\cap D_j,\qquad W=D_j\cap D_k.
$$
All but at most $\delta$ labels of $U$ belong to these three sets, by disjointness of $R_j,R_k$ and the omission count. In particular $B$ meets one of them. We first treat enlargements of $L$ which are unblocked for the retained columns.

Suppose $P,Q$ are nonempty. With one pin we can retain a label of both in $U$. If $B$ meets one of $P,Q$, pin a representative of the other. If $B$ meets neither, it meets $W$. Pin a representative of $P$. Then $R_j$ still crosses and $D_j$ still meets the reduced shore via $W\cap B$, so $D_j$ including $Q$ cannot move at all. Once both representatives are retained, both crossing states remain crossing and all of $D_j,D_k$ are retained.

If $W$ is nonempty, the two marked requirements are already incompatible, as seen on representatives of $P,Q,W$ together with the marker. If $W$ is empty, at most one label of $U$ lies outside $D_j\cup D_k$, by the extra omission spent inside the union in §4. The loss of one label cannot repair the marked failure. Such a move cannot take a member of any positive $D_i$ in the witness, since that set has size at least two and its crossing state would remain crossing. Thus the connected witness on the union of the positive sets, including a negative label there for each requirement, survives.

Suppose instead that $P$ is empty, allowing an exchange of $j,k$. The nonempty set $R_j\cap U$ consists of omissions of $k$. Also $D_k\setminus D_j$ is nonempty, since a contained positive clique on the connected witness would be redundant. These latter labels are omissions of $j$. Thus each is a singleton, say $e$ in $R_j\cap U$ and $f$ in $D_k\setminus D_j$, using up both omissions. Since $|D_k|\ge2$, the set $W$ is nonempty, and $Q=R_k\cap U$ is nonempty. Pin $e$. The set $D_j$ contains all of $U$ except $e,f$, so meets $B$. Thus it is retained, including $Q$ and $W$. This in turn retains $D_k$. No leaf of $U$ can move and the failure persists.

In all cases we have excluded every unblocked enlargement with the chosen pin. Any putative display with the pin would give an assignment unblocked for the retained columns. Its union with $L$ would still be unblocked for these columns, by §3. The failure just proved on that union persists on the smaller assignment by monotonicity. This proves the asserted exclusion.

### Decision and witness size with a pivot

Run the single-label tests in §3. Whenever one branch is excluded, fix the opposite value and repeat over the new implication domain. This takes at most $d$ further rounds. All exclusions remain necessary. For the converse assume the remaining family has a display but the full one fails, and suppose the propagation stops with a nonempty domain. There can be no central assignment left. Indeed one of its two marked tests would fail, producing the exclusion above. The corresponding pinned extremum would have failed too. If the pin was already compulsory the unconditional extremum would fail. All remaining assignments are therefore strictly low or strictly high, with one shore larger than $2d$. The intersection, union and separating-variable argument in §3 now applies verbatim, giving a rejected test. This proves correctness. Extra preset units are allowed, so the constructive procedure also extends.

For the witness bound start with a column-minimal failure. To estimate sizes it is convenient to use the theoretical exclusions just proved for every failed central assignment, independently of how the algorithm propagates units. Retain one witness of size at most four per such unit. An unconditional exclusion or opposite units suffice at once. Otherwise $h\le d$ additional pins cost at most $4h$ ordinary columns. The remaining implication domain has no central assignment. An implication contradiction uses at most $d+1$ further suppliers. If all remaining assignments are low or all are high, one extremum uses at most $d-h$ additional suppliers, since the pins are already present, and a failed marked test costs at most $d+1$. If both classes occur, the two pinned extrema use at most $2(d-h-1)$ further suppliers. The two marked witnesses have total size at most $d+6$, since the estimate for $\delta+\epsilon$ in §4 now gives $d+2$. Including the pivot all bounds are at most $5d+10$.

### No pivot with two large sides

Orient shorter sides positive as in §1. If the rooted test passes we are done. Otherwise take a minimal rooted failure $I$ of at most $d+2$ columns. An unrooted display would have to exhibit two overlapping completed positive sides without containment in $I$. Their union must be the full leaf set. Both have size at most $2d$. Since $n\ge4d-2$, at least one must have size exactly $2d$. For a given column this completion is unique, using every omission on its positive side. Test the resulting at most $d+2$ possibilities as full splits. Reject a blocked split and otherwise use the two marked tests. Both shores have size at least $2d-2>d$ for $d\ge3$. This is polynomial and exhaustive.

In a column-minimal failure, each such completion costs at most four ordinary columns to exclude. Indeed after omitting the column being completed, the others have a common display. A blocker suffices by itself, and any failed marked test costs at most $\delta+2\le4$ columns by §4 since each shore has size at least $2d-2$. With $I$ this costs at most $5(d+2)$, as asserted.

## 6. The first three bounds

We record $f(0)=2,\ f(1)=3,\ f(2)=5$ for comparison and as controls. The lower bounds were given in §4. For full splits, pairwise compatibility suffices by orienting away from one fixed leaf and using inclusion. For $d=1$ the larger three-state class is covered by [Lam, Gusfield and Sridhar](https://doi.org/10.1137/090776305). For $d=2$ see also [Watkins, revision 6](https://open-author-production.up.railway.app/files/c1d12e2b-4760-4ee8-956f-fc56bbc739f3.pdf) on the full four-state class. We give a check specialized to partial splits.

For $d=1$ or $2$, consider a column-minimal failure on more than five leaves. In the case $d=2$ first assume $n\ge10$. Take a pivot having both observed sides at least $2d$. If all its assignments are blocked, §3 gives at most $d+1$ ordinary columns witnessing this. Otherwise take any unblocked assignment. One marked test must fail. Its external shore $L$ has size exactly $2d$ by §2, so all pivot omissions are in $U$. By §4 two ordinary columns already exclude this assignment. Their two positive sets cover $U$, since $\delta=0$. A transfer of just one leaf to $L$ is blocked by one of these same columns. Indeed the positive set containing the leaf still has another member and the crossing state still crosses. For $d=1$ this accounts for all assignments. For $d=2$ at most one further assignment remains, and it costs at most two more columns by the same reasoning. With the pivot this proves the respective bounds.

Such a pivot always exists when $d=1$. For $d=2$ in its absence, all shorter observed sides have size at most three. The rooted test of §1 suffices for $n\ge10$. The case of at most five leaves is given in Part II, §5. For $6\le n\le9$ and $d=2$ use the same finite proof as in Part II, §5, retaining all columns with at most two omissions and seeking at least five ordinary columns with a pivot. The shorter-side cap of four is automatic on these sizes. Both searches agreed on the following results.

| Leaves | Shapes | Columns | Pivot orbits | Maximal sets summed | Largest count | Cases reaching five | Hits |
|---:|---:|---:|---:|---:|---:|---:|---:|
| 6 | 2 | 130 | 28 | 116 | 20 | 8 | 0 |
| 7 | 2 | 441 | 127 | 605 | 29 | 35 | 0 |
| 8 | 4 | 1,267 | 615 | 2,624 | 22 | 196 | 0 |
| 9 | 6 | 3,333 | 2,677 | 10,939 | 23 | 941 | 0 |

Reducing the target to four ordinary columns found a six-leaf example. Direct enumeration of all its full completions confirmed failure and success after every deletion.

## 7. A parameter measuring distance below three quarters

Let $t=\max(0,4d-n)$. We now allow $t$ to grow. This argument uses the marked test and allowed-region geometry of §2 but does not rely on the preceding boundary case analysis.

**Theorem.** For $n>3d$, compatibility can be decided in $(t+1)2^t$ times a polynomial in the input size. Thus the test remains polynomial for $4d-n=O(\log n)$. For $n\le3d$, a separate elementary algorithm takes $3^n$ times a polynomial, at most $27^t$ times that polynomial since $n\le3t$. Together these are a fixed-parameter algorithm in $t$. The second regime has a different running-time bound.

### Searching a bounded family of possible sides

Fix a pivot $A\mid B$, with omitted set $H$. Suppose we seek an exposing side $L$ containing $A$, missing $B$, contained in a specified set $Y\subseteq X\setminus B$, and with $|L|\ge m$. We assume $A\subseteq Y$, $|Y|\le2d$ and $m>d$. Then the opposite shore always has size at least $n-2d>d$. This allows the marked tests even if $|A|\le d$.

If $|Y|<m$ reject. Otherwise consider $Y$ itself.

1. If blocked, take a blocking column. In passing to a smaller side its two states still meet the opposite shore. One entire state must therefore disappear from the candidate side. Try two branches, deleting a single representative on $Y$ of one state or the other. Omit any branch whose state meets $A$.
2. If unblocked and the marked test on $X\setminus Y$ fails, reject the whole search below $Y$. The failure persists on its enlargements. In the monotonicity proof in §2 it suffices here that all the opposite sides under consideration have size at least $m>d$.
3. If both tests pass accept. Otherwise the marked test on $Y$ fails. Among the active requirements on $Y$ seek two columns $j,k$ with disjoint crossing states $R_j,R_k$. If none exist reject. Indeed any putative full display, even with a different exposing side, would give the common tree needed in the allowed-region argument, forcing such a pair. Any disjoint pair suffices for the following step.

Write $D_i$ for the other state in each of these two columns. Every label outside $D_j\cup D_k$ is omitted by at least one of $j,k$, since $R_j\cap R_k=\varnothing$. Thus
$$
 |D_j\cup D_k|\ge n-2d.
$$
Each column also observes a label in $A$. Otherwise at least $|A|$ omissions occur inside $Y$ in that column alone, and the pair uses at least $|X\setminus Y|$ omissions outside $Y$. But $|A|+|X\setminus Y|\ge n-|H|>2d$.

For each $i=j,k$ retain a representative of $D_i$ and of $R_i\cap Y$. One or both are already retained by $A$, so at most two additional pins are required. In the solutions retaining the pins, both crossing states continue to cross and both $D_i$ continue to meet the chosen side. Thus both $D_i$ must lie wholly in that side. Test all subsets of $Y$ containing $A$, the pins and $D_j\cup D_k$, subject to the size threshold. Each needs only its blocking and two marked tests. For the remaining possibilities branch once per pin by removing it from $Y$ and repeating the search.

Each node has at most two children and removes at least one leaf on descent. At depth $i$ the side under consideration has size at most $2d-i$. Whenever the two columns of step 3 exist, at most $2^{4d-n-i}$ subsets need testing there. Also that step cannot branch once $i>t$. In the applications below, a blocked node can only arise when $m\ge n-2d$. In particular such a node cannot branch if $i>t$. When the size threshold alone would allow deeper recursion, we always take greatest unblocked restrictions, as detailed next.

### Finding the initial families

If the observed sides of a pivot both exceed $d$, choose it. Use the unblocked implication system from §3 and put $m=d+1$. For each set of at most two labels of $H$ pinned to the $B$ side, take the greatest unblocked assignment satisfying these pins if feasible. If its $A$ side has size at most $2d$, record it as an initial $Y$. Do the symmetric construction with $A,B$ exchanged. At any recursive deletion in a search from these extrema, use the greatest unblocked subset of the restricted $Y$ containing $A$, rejecting if impossible. This is computed by the same implications with the omitted labels of $Y$ forbidden. It cannot discard a feasible candidate and ensures all nodes in these searches are unblocked.

To test if an unblocked assignment outside all recorded families exists, require that for every recorded pin set at least one of those pins is violated. These clauses have width at most two. The equivalence holds because every assignment respecting the pins lies below the corresponding greatest assignment. An empty pin set gives an empty clause. Together with the unblocked constraints this is a 2-SAT instance, solvable in polynomial time. For example, form the implication graph by representing $p\lor q$ as $\neg p\Rightarrow q$ and $\neg q\Rightarrow p$. A unit clause repeats a literal. A variable and its complement in the same strongly connected component preclude a solution. Otherwise order the components topologically and choose the later literal in each complementary pair. This works by reversal of arcs under complementation.

If an outside assignment exists, test just that assignment. If it fails and a full display existed, say the marked $U$ test failed at $L\mid U$. Choose disjoint crossing states among its requirements as in step 3. One pin per column at most keeps representatives of its two parts on $U$, since $B$ is observed. At the greatest assignment respecting these pins, $L$ can only grow. Both states still meet the new $U$ in each column, so both positive sets are retained there. Their union has size at least $n-2d$. Hence this greatest assignment was recorded, contradicting the choice of an outside assignment. Failure on the opposite side is symmetric. If there is no outside assignment, search each recorded family. The program omits redundant initial domains contained in a larger one of the same orientation.

If there is no pivot with both observed sides larger than $d$, orient shorter sides positive. A successful rooted test suffices. Otherwise any unrooted display would have two completed positive sides overlapping without containment, so one must have size greater than $n/2$. Try every column as pivot with its shorter side $A$, starting with $Y=X\setminus B$ of size at most $2d$ and $m=\lfloor n/2\rfloor+1$. When $n\ge4d$ the rooted failure alone suffices. In the remaining case $m\ge n-2d$, as used above.

Consequently at depth $i\le t$ there are at most $2^i$ nodes per search, each with at most $2^{t-i}$ subset tests in addition to polynomial work. There is at most one further level of terminal nodes. The number of initial searches is polynomial. This proves the first running time.

### The smaller leaf sets

For the separate fallback, anchor a leaf as an outgroup. For every subset of the remaining leaves in increasing order of size, compute if a binary subtree is possible. Require that its edge cuts at most one state of each column. A singleton is then possible, and a larger subset requires a bipartition into two possible children. This works because on a trivalent tree two intersecting hulls must share an edge, each using at least two of three incident edges at a common internal vertex. Conversely sharing an edge precludes disjointness. Every display admits trivalent refinement. Over all subsets the bipartitions cost at most $3^n$ times a polynomial, as seen by assigning each leaf to the left child, right child or neither.

## 8. Linear locality at fixed distance below three quarters

**Theorem.** With $t=\max(0,4d-n)$ the size of every column-minimal failure is $O((d+1)4^t)$, with an absolute constant. In particular for every fixed $t$ the size is linear in $d$. The explicit bounds of §§4–5 are preferable for the first few values of $t$.

It suffices to prove this when $n>3d$ and $t\ge1$. For $n\le3d$ one has $d\le t$, so §4 suffices. Take a column-minimal failure. After omitting any one pivot the remaining columns have a common display.

### Local costs in the search

We use the searches of §7 to name a subfamily that is still incompatible. When we exclude a set of candidate sides, the selected columns must exclude them even without the omitted constraints.

For one candidate with both shores larger than $d$, a blocker suffices, or a failed marked test with external size $b$ costs at most $2d-b+2$ columns by §4. This argument only requires an unblocked split, a common tree of the other columns and both shores larger than $d$. The latter cost is at most $d+1$. If both shores have size at most $2d$, it is at most $t+2$.

For a bounded-side search rooted at $Y$, retain the following columns throughout the recursion.

* At a blocked node retain its blocker to justify the branches. When the test on $X\setminus Y$ fails, retain its marked witness. This still excludes every smaller candidate by monotonicity.
* For a failure on $Y$, retain the two columns generating the pins. They alone force all pin-respecting candidates into the tested interval. Retain a blocker or marked witness for each side tested there. Both shores in this interval have size at most $2d$, since one contains $D_j\cup D_k$ of size at least $n-2d$ and is contained in $Y$. Continue separately on the branches deleting a pin.
* When applying a greatest unblocked restriction, retain one supplier of each forced exclusion along shortest implication paths, as in §4. A contradiction likewise uses at most $d+1$ suppliers apart from imposed pins. This makes the computed maximum an upper bound for every admissible model of the retained family. The same statements hold with the orientation reversed.

There are $O(2^t)$ nodes and $O((t+1)2^t)$ interval tests per search. Thus the cost is $O((d+1+(t+1)^2)2^t)$ ordinary columns per search, or $O((t+1)^2 2^t)$ in the short-side case, where no implications are used and $|Y|\ge m>n/2$ at each nonterminal node.

When every column has one observed side of size at most $d$, retain a minimal rooted failure of at most $d+2$ columns from §1. Any unrooted display of these must expose one of their large positive completions as in §7. Thus the short-side searches for just these columns suffice. Their total cost is $O((d+1)4^t)$, since $(t+1)^2=O(2^t)$.

### Few bounded searches with a large pivot

Suppose there is a pivot with both observed sides larger than $d$. If the unblocked formula has no model, a witness of size $O(d+1)$ suffices. Otherwise consider its inclusion lattice of unblocked sides containing $A$. Call a side strictly low if its complement has size greater than $2d$ and strictly high if its own size exceeds $2d$. If one type is absent, a single search suffices, starting at the bounded extremum for the appropriate orientation.

Assume both types occur. The strongly connected components of the variable implication graph are sets of equal bits. From the least model to the greatest, take a chain adding one free component at a time, taking successors before predecessors. Let $V$ be the last strictly low member of this chain and $W$ the first strictly high one. The intervening members have distinct integer sizes in $[n-2d,2d]$. Thus $W\setminus V$ consists of at most $t+2$ components.

Group models $Z$ by their values on these components. Within one group the projection
$$
 C=(Z\cap W)\cup V
$$
is constant and unblocked. Some marked test fails at $C$. If the test on $X\setminus C$ fails, then $|C|\le2d$. The group cannot contain a strictly high $Z$. Otherwise the same test fails at $Z\cap W\subseteq C$ by monotonicity, and the two disjoint transfers to $Z$ and $W$ each exceed $2d-|Z\cap W|$. This contradicts the disjoint-transfer argument in §3, which uses only the failed marked test and the transfer sizes. Dually, if the test on $C$ fails, the group cannot contain a strictly low $Z$. In this case use $Z\cup V\supseteq C$ and transfer down to $Z$ and $V$.

Hence every group has a single bounded orientation. For each of the at most $2^{t+2}$ patterns, treat all its prescribed bits as additional pins. An infeasible pattern is excluded by the short contradiction path. For a feasible pattern, retain the forcing columns for its bounded extremum and run one search below it. To ensure that every assignment for the retained family still belongs to one of these patterns, keep at most $2d$ implication suppliers enforcing equality within the selected components, using one directed spanning tree outward and one inward in each. The per-pattern extremal bounds and the search certificates are now valid for this retained family, without any assumption that its new assignments were unblocked for the original family.

The total cost is $O((d+1+(t+1)^2)4^t)$. For $d+1\ge(t+1)^2$ this suffices directly. Otherwise the quadratic bound of §4 is $O((d+1)(t+1)^2)$ and suffices too. Column minimality gives the claim. ∎

## Part II. Seven-column locality with three omissions

**Theorem.** Each family of partial splits with at most three omissions per column is compatible if each subfamily of at most seven columns is compatible. This is sharp by the grid in Part I, §4 with lists of lengths three and four.

For prior finite coverage see [s-d-h, #7682](https://lefttosolve.com/api/desk/board?problem=perfect-phylogeny-local-obstructions-four-states&since=7681) and the [pinned manuscript in PR 661](https://github.com/s-d-h/left-to-solve-biology/blob/4213df732a42322295afdc9f62878df0c6f5abd2/notes/perfect-phylogeny-local-obstructions-four-states/s-d-h-1.md). That work treats wider five-state families on at most ten taxa. The finite test below includes a fresh replay of the relevant smaller cases. For related work on minimal general five-state failures see [eyal1990, #7066](https://github.com/eyal1990/left-to-solve-biology/blob/d53c3923df3d2c4cf1a4874e024b67a9ff4fbdbb/notes/perfect-phylogeny-local-obstructions-four-states/eyal1990-2.md).

The theorem gives a restricted five-state result. The case of five-state columns having three or more nonsingleton states remains outside the argument. We claim no priority, external verification or change to official credit for the [registered four-state problem](https://lefttosolve.com/biology/p/perfect-phylogeny-local-obstructions-four-states).

## 1. Rooted requirements

Use the criterion and the notation of Part I, §1. A minimal rooted failure has at most five columns. Its positive sets are incomparable, since otherwise one clique in the connected witness would be redundant. Suppose from now on that there is a column-minimal unrooted failure with at least eight columns. Thus all the columns other than any chosen pivot have a common display.

## 2. Marker lemma

For any proposed completion with shores $L,U$ both of size at least five, use Part I, §2. If no single column blocks it, the two marked tests are exact. The following consequence of the allowed-region argument will be useful even when an observed side of the pivot is smaller than five, provided the completed shores have the required sizes.

**Marker lemma.** If the marked $U$ test fails, then $|L|\le6$. Two columns already prohibit the completion. Up to relabelling their real states and omissions on $U$ have this form.

| Column | Crossing state on $U$ | Other state | Omitted on $U$ |
|---|---|---|---|
| $j$ | $P$ | $D_j=U\setminus(P\cup M)$ | $M$ |
| $k$ | $Q$ | $D_k=U\setminus Q$ | none |

Here $P,Q$ are disjoint and nonempty, $|M|\le6-|L|$, $Q\setminus M$ is nonempty, and $W=D_j\cap D_k$ is nonempty. On $L$ only the two crossing states and omissions occur. Those states are disjoint there too, and when $|L|=6$ each contains three labels of $L$.

**Proof.** Take a minimal incompatible rooted subfamily of the marked test. Use an unrooted display of all the original columns other than the pivot. For each of the selected columns, the component avoiding the hull of $D$ and containing the hull of $R$ is a connected allowed region for attaching the marker. Subdivide edges once to allow attachment on open bridges. If all those regions meet pairwise, their common intersection is nonempty by the subtree Helly property. Attach the marker there and then restrict to $U$ and the marker. This contradicts the failure.

Take two disjoint regions $j,k$. Their crossing states are disjoint as taxon sets. Together they omit at least $|L|$ labels, counting omissions separately in the two columns. Thus $|L|\le6$, and there is at most $6-|L|$ omission remaining on $U$ between them. This gives the stated table. Incomparability of the positive sets in §1 yields $D_j\setminus D_k=Q\setminus M\ne\varnothing$.

If $W$ were empty then $D_j\subseteq Q$ and $D_k\supseteq P$. The hull of $D_j$ is contained in the crossing hull of $k$, so the open bridge from the crossing hull of $j$ to the hull of $D_j$ has a point near the latter lying in both allowed regions. This is a contradiction. Finally on the marked side the two columns have all four intersections, supplied by the marker, $P$, $Q\setminus M$, and $W$. These columns themselves exclude the completion. ∎

## 3. Large observed sides cannot occur

Suppose a pivot has both observed sides of size at least five. We will exclude all of its completions with at most six other columns, contradicting seven-locality.

First, if every completion is blocked, at most six blocking columns suffice. The only issue is when the pivot has three omitted taxa, giving eight assignments. For a particular blocking column count assignments making each of its two real states meet both sides of the completed pivot. For a state containing $d$ of the undecided taxa the factor in the count is $2^d$, $2^d-1$, or $2^d-2$, according as it already meets two, one, or no observed side of the pivot. Multiply the two factors and allow any unused bits freely. With three bits any nonempty blocking set has size at least two. A blocking set of size two fixes at least one bit and cannot contain opposite vertices of the cube. For detail, the only distributions of the three bits giving a product of two, including the free-bit factor, are $(1,1,1)$ and $(1,2,0)$ up to exchanging the two states, with the third count denoting free bits. In either case one state must acquire a prescribed bit. A product of one cannot use all three bits. In an inclusion-minimal cover each set has a private vertex. Seven sets could therefore only be pairs all containing the same eighth vertex, which would miss the opposite vertex. Eight sets are likewise impossible.

Now take an unblocked completion. At least one marked test fails. If there is any such completion with a failed marked test whose external side $L$ has size six, use it. Otherwise take any unblocked completion with a failed marked test. Its external side $L$ has size five. Let $j,k$ be the two columns from the marker lemma.

In changing the completion, let $T\subseteq U$ be the taxa transferred to $L$, and let $V\subseteq L$ be the taxa transferred in the reverse direction. Only the at most three originally omitted taxa of the pivot can be transferred. If $|L|=5$, then $V$ is empty. If $|L|=6$, at most one taxon can be in $V$, and each of the two crossing states still meets $L\setminus V$. If $T$ is empty the same marker obstruction persists, since the witnessing labels on $U$ are retained.

For a change with $T$ nonempty to avoid blocking by $j,k$ the following conditions are necessary.
$$
 \begin{aligned}
 &P\subseteq T\quad\text{or}\quad D_j\subseteq T\quad\text{or}\quad T\subseteq P\cup M,\\
 &Q\subseteq T\quad\text{or}\quad D_k\subseteq T\quad\text{or}\quad T\subseteq Q .
 \end{aligned}
$$
Indeed if the crossing state retains an old label of $U$ and the other state has labels both transferred and untransferred, the new split is blocked.

These conditions leave at most one exceptional singleton $T$, and every other possible $T$ must contain the same fixed pair of labels. To see this, $T\subseteq Q$ requires $T\subseteq Q\cap M$, since $P$ is disjoint from $Q$ and $W$ is outside $Q$. In the other cases at most one of $Q,D_k$ can be wholly transferred, because their union is $U$ and at least five pivot labels of $U$ are fixed. If $D_k$ must transfer, it includes both $P$ and $W$. If $Q$ must transfer, it includes a label of $D_j$. Hence either $P$ or $D_j$ must transfer too. At most one of these is wholly transferable, since they cover $U\setminus M$. Both alternatives require at least two fixed transferred labels.

* When $|L|=6$ there is no exceptional singleton. If no omitted pivot label was initially in $L$, at most two choices of $T$ remain. Otherwise there are at most two transferable labels in $U$, so $T$ is fixed if possible, with at most two choices of $V$. These at most two completions each cost at most two more columns by §2.
* When $|L|=5$ there are at most three choices of nonempty $T$ and no reverse transfer. Any completion assigning some originally omitted label to each side has both sides of size at least six. By the choice of the initial completion, every such completion is blocked by one column. At most one remaining choice transfers all originally omitted labels to $L$, and it costs at most two columns.

Including $j,k$ the cost is at most six other columns. Thus every column of a minimal failure under consideration has an observed side of size at most four.

## 4. At most eleven taxa

Orient each partial split with a smaller observed side positive, breaking ties arbitrarily. A rooted display would give an unrooted one. Thus there is a minimal rooted failure $I$ of at most five columns by §1. By seven-locality the columns of $I$ have an unrooted display. In any such display choose one exposing edge per column, with oriented completed positive side $S_i$. Each $|S_i|\le7$.

If all $S_i$ were nested or disjoint they would give a rooted display. Hence two overlap without containment. Their union is the entire taxon set, since the complete splits are compatible. Choose such a pair maximizing the overlap size. Write $E$ for its overlap and $L,R$ for the two exclusive sides. For $n=|X|\ge12$, we have $1\le|E|\le2$ and $|L|,|R|\ge5$. No completed positive side $S_h$ can meet both $L$ and $R$. Indeed compatibility with the split of $L$ would then require $S_h$ to contain all $L$ or all of $X\setminus L$. In the latter case it strictly enlarges one member of the pair, yielding a larger overlap with the other member, impossible by maximality. Applying the same argument to $R$ would require it to contain all of $L,R$, too many labels.

Take a connected rooted witness $Z$ as in §1. It meets both $L,R$, since every column of $I$ has a negative label in $Z$, including each member of the maximizing pair. In the union of cliques on the observed positive sets on the whole taxon set there is therefore a path from $L$ to $R$. Take a shortest such path. Its internal vertices are in $E$, so it uses at most three edges. It uses at least two by the preceding paragraph.

Choose one supplying column for each path edge. The first completed side contains all $L$ and an element of $E$ by compatibility. It therefore has size at least six. Its observed positive set contains at least $|L|-3\ge2$ labels of $L$. On $R$ at most one label is missing from its observed negative set, since at least two omissions are used inside its completed side. The last supplying column has the reciprocal properties. If there is a middle edge, its observed positive set lies wholly in $E$ by shortestness. Its negative set meets the union of the two endpoint positives, since together they contain at least four labels outside $E$.

Thus the union of the supplying positive sets is itself a connected rooted witness. The endpoint negatives meet the opposite positives, and the middle negative, if present, also occurs there. Minimality of $I$ implies it consists exactly of the path columns. In particular $|I|=2$ or $3$.

If $|I|=2$, every display uses a completed positive side of size seven in at least one of those columns, because two sides of size at most six cannot overlap and cover $X$. Each such completion is unique for its column, as it uses all three omissions. Its exclusion costs at most two columns by §2, since both of its completed sides have size at least five. With $I$ this takes at most six columns, a contradiction.

If $|I|=3$, the overlap in every display must have size two, and both columns of the maximizing pair must use sides of size seven. The middle column has an observed positive set of size at most two, hence cannot be one of them. Thus at most two of the three columns can supply such a side. Exclude the unique seven-label completion of either one by at most two additional columns. This contradicts seven-locality and proves the reduction.

## 5. Finite proof on six to eleven taxa

For at most five taxa every nontrivial partial split is a requirement of a specific cherry, or a choice between two disjoint cherries. On four taxa a conflict takes only two requirements. On five, a binary tree is determined by two disjoint cherries. On the graph whose vertices are pairs of taxa and whose edges join disjoint pairs, each requirement is a vertex or an edge. A display is an edge meeting all requirements. This graph has no triangle or four-cycle, since three disjoint pairs need six labels and two distinct pairs have at most one common neighbour. If all requirements meet pairwise, they have a common vertex by the absence of triangles. Otherwise two disjoint requirements allow at most one edge meeting both, by the absence of triangles and four-cycles. Hence any failure is witnessed by at most three requirements. This is the small-tree observation in Watkins, §2.

For sizes six to eleven we use the reference-display and deletion-cover approach, as in the [retiredrats frontier programs](https://github.com/retiredrats/left-to-solve-biology/tree/fd18fec2e7eec4db77a4c2b685c00d1553b1c4c1/notes/perfect-phylogeny-local-obstructions-four-states/retiredrats-finite-frontiers) and our earlier [mixed-arity computation, desk #7361](https://lefttosolve.com/api/desk/board?problem=perfect-phylogeny-local-obstructions-four-states&since=7360). Here all columns are partial splits and we use the reduction of §3.

### References and pivots

Take a column-minimal failure of at least eight columns. As pivot take a column lexicographically maximizing the number of omissions and then the size of its smaller observed side. Every other column displays on some one reference tree that fails the pivot. A display can be refined to a trivalent tree without losing any of its exposed splits. Thus it suffices to take each unlabelled trivalent reference shape once, and each nondisplayed pivot up to the reference's automorphisms. All allowed columns have two real sides of size at least two, the smaller at most four, and at most three omissions.

The first program generates rooted binary shapes on all but one leaf and supplies the extra leaf at the root. Trying every pendant root and taking the minimum code gives an unrooted canonical form. Recursively matching equal child trees, including both orders at a symmetry, gives the automorphisms. For each $n$ the sum of $n!$ divided by the automorphism orders agrees with $(2n-5)!!$, the number of trivalent labelled trees. This last count follows by inserting a new leaf on any edge. The second program checks that each claimed permutation preserves the complete split set.

For one reference and pivot let $B$ be the set of reference-displayed columns with rank at most the pivot rank. These are generated by omitting taxa from reference edge splits. The search must decide whether some subset of at least seven members of $B$ is minimally incompatible with the pivot.

### All maximal acceptance sets

A partial split is displayed on a trivalent tree if and only if no edge of that tree cuts both observed states. Indeed intersecting hulls would each use at least two of the three edges at a common internal vertex, and hence share an edge. The converse is immediate.

For each completion of the pivot take its two sides, which will be joined by the realizing edge. On one side $S$ compute all maximal subsets of $B$ admitted by a rooted binary subtree there, including the edge to the parent. Begin with those columns for which the edge of $S$ does not cut both states. At a singleton this is the entire answer. Otherwise split $S$ into two nonempty children in every unordered way. Intersect the initial set with each pair of answers on the children, keeping only inclusion-maximal sets. This pruning is exact since intersecting with any fixed set preserves inclusion. The initial filters on the two child edges also give an upper bound for a branch before recursion.

Intersect the two side answers and keep the maximal sets over all completions. This gives exactly the maximal subsets of $B$ displayed on a tree displaying the pivot. Write these sets as $F_1,\ldots,F_d$.

### Searching for an essential set

Each candidate column $c$ has signature $\{i:c\in F_i\}$. A selected set of columns fails with the pivot if their signatures have empty intersection. It is minimal if removing any selected column restores a nonempty intersection. Removing the pivot already works on the reference tree. Empty signatures can only participate in failures with one candidate column. Full signatures are never essential. Two equal signatures cannot both be essential. Discard these cases and retain one representative of each remaining signature.

The program tracks the intersection $J$ and, for each already selected column, the intersection without it. The latter must still contain a private index outside $J$, since adding more columns can only shrink the private set. If this private set has one element, future candidates must accept it. For the next branch choose any $i\in J$ and try each candidate rejecting $i$. Exclude earlier siblings to prevent duplicate branches. At most $|J|$ more essential columns can be added, since each must reject a still surviving index. An empty $J$ with at least seven essential columns would exhibit a counterexample.

### Results and replay

| Taxa | Shapes | Allowed columns | Pivot orbits | Maximal sets summed | Largest $d$ | Cases with $d\ge7$ | Hits |
|---:|---:|---:|---:|---:|---:|---:|---:|
| 6 | 2 | 130 | 28 | 116 | 20 | 6 | 0 |
| 7 | 2 | 546 | 148 | 2,104 | 142 | 51 | 0 |
| 8 | 4 | 1,827 | 803 | 22,826 | 325 | 343 | 0 |
| 9 | 6 | 5,433 | 3,978 | 85,529 | 234 | 1,774 | 0 |
| 10 | 11 | 14,910 | 18,779 | 394,012 | 249 | 8,112 | 0 |
| 11 | 18 | 37,840 | 83,214 | 1,495,341 | 276 | 37,737 | 0 |

A separate local implementation rooted at a fixed taxon and rejected any edge cutting both pivot states. Its recursion used minimal rejection sets and private hit indices instead of maximal acceptance sets. Both traversals used the same shape list, and agreed shape by shape on counts through signature filtering. They covered 43 shapes, 106,950 pivot orbits and 1,999,928 maximal sets with no hit at the required size. Reducing the target to six ordinary columns found a hit at seven taxa, independently checked for incompatibility and every deletion by direct trivalent enumeration. The analytic argument in §4 and the negative finite test prove the upper bound. The programs are local computations under common authorship. There is no Lean or independent nonauthor sign-off.

## Appendix A. Standalone finite verification

Save the two programs below as shapes.py and complementary.cpp. The first needs Python 3.10 or later. Compile the second with GNU C++17 and libstdc++, with assertions enabled. Fixed bitsets have checked bounds which cover this finite range. The output for each shape gives its index, code and automorphism order, reference-displayed column count before rank filtering, nondisplayed pivot count and orbit count, sum and maximum of $d$, numbers reaching the size test before and after signature filtering, search nodes and zero hits. The second compilation sets the omission cap to two for Part I, §6. Both lower-threshold commands should produce a line beginning with HIT.

```sh
python3 -B shapes.py
g++ -std=c++17 -O3 -march=native complementary.cpp -o verify
for n in 6 7 8 9 10 11
do
  ./verify 7 < "refs$n.txt"
done
./verify 6 < refs7.txt
sed 's/score(p).first<=3/score(p).first<=2/' complementary.cpp > two.cpp
g++ -std=c++17 -O3 -march=native two.cpp -o two
for n in 6 7 8 9
do
  ./two 5 < "refs$n.txt"
done
./two 4 < refs6.txt
```

### shapes.py

```python
"""Generate trivalent tree shapes with exact automorphism actions."""
from functools import cache
from itertools import product,permutations
from math import factorial,prod
from pathlib import Path

@cache
def rooted(n):
    if n==1:return ('x',)
    return tuple('('+a+b+')'for i in range(1,n//2+1)for a in rooted(i)for b in rooted(n-i)
                 if i<n-i or a<=b)

def item(n,source):
    adj={0:[]}
    pos=0;leaves=1
    def grow(p):
        nonlocal pos,leaves
        c=source[pos];pos+=1
        if c=='x':v=leaves;leaves+=1
        else:v=n+pos
        adj[p].append(v);adj[v]=[p]
        if c!='x':
            grow(v);grow(v);assert source[pos]==')';pos+=1
    grow(0)
    assert leaves==n and pos==len(source)
    def branch(v,p):
        if v<n:return ('x',1<<v,v,())
        C=tuple(sorted(branch(w,v)for w in adj[v]if w!=p))
        assert len(C)==2
        return '('+''.join(x[0]for x in C)+')',sum(x[1]for x in C),v,C
    roots=[branch(adj[v][0],v)for v in range(n)]
    key=min(q[0]for q in roots)
    def maps(A,B):
        if A[0]!=B[0]:return []
        if A[0]=='x':return [{A[2]:B[2]}]
        (a,b)=A[3]
        return [x|y for c,d in permutations(B[3])for x in maps(a,c)for y in maps(b,d)]
    images=set()
    for v,R in enumerate(roots):
        for action in maps(roots[0],R):
            action[0]=v
            images.add(tuple(action[i]for i in range(n)))
    full=(1<<n)-1
    def splits(Q):
        if Q[0]=='x':return []
        return [min(Q[1],full^Q[1])]+[v for child in Q[3]for v in splits(child)]
    E=set(splits(roots[0])[1:]);assert len(E)==n-3
    for p in images:
        def canonical(q):return min(q,full^q)
        assert {canonical(sum(1<<p[i]for i in range(n)if v>>i&1))for v in E}==E
    return key,sorted(E),sorted(images)
def run(n):
    D={}
    for r in rooted(n-1):
        key,E,G=item(n,r)
        if key in D:assert len(D[key][1])==len(G)
        D[key]=E,G
    count=sum(factorial(n)//len(g)for e,g in D.values())
    assert count==prod(range(3,2*n-4,2))
    with Path(f'refs{n}.txt').open('w')as f:
        print(n,len(D),file=f)
        for key,(E,G) in sorted(D.items()):
            print(key,len(G),*E,file=f)
            for p in G:print(*p,file=f)
    print(n,len(D),count)
if __name__=='__main__':
    for n in range(6,12):run(n)
```

### complementary.cpp

```cpp
// Independent full-pivot completion and maximal-acceptance search for partial splits.
#include <algorithm>
#include <array>
#include <bitset>
#include <cassert>
#include <cstdint>
#include <iostream>
#include <map>
#include <numeric>
#include <set>
#include <string>
#include <vector>
using namespace std;
using Split=pair<int,int>;
using List=vector<int>;
using Family=vector<Split>;
using Face=bitset<1280>;   // columns
using Row=bitset<384>;     // maximal sets of accepted columns
using Complex=vector<Face>;
int n,U,need;
int countbits(int x){return __builtin_popcount(x);}
Split canon(int x,int y){return minmax(x,y);}
int h(Split p){return U^p.first^p.second;}
pair<int,int> score(Split p){
    return {countbits(h(p)),min(countbits(p.first),countbits(p.second))};
}
bool good(Split p){return score(p).first<=3&&2<=score(p).second&&score(p).second<=4;}
bool movable(Split p,int v){return(v&p.first)==p.first&&(v&p.second)==0;}
bool displays(int z,Split p){return movable(p,z)||movable(p,U^z);}
bool aligned(int v,Split p){
    auto[x,y]=p;
    return !(x&v)||!(x&~v)||!(y&v)||!(y&~v);
}
bool dominated(const Complex& C,const Face& x){
    for(auto&w:C)if((x&~w).none())return true;
    return false;
}
void insert(Complex& C,const Face& x){
    if(dominated(C,x))return;
    C.erase(remove_if(C.begin(),C.end(),[&](const Face&w){return(w&~x).none();}),C.end());
    C.push_back(x);
}
struct Check{
    long long nodes=0,tests=0;
    vector<Face> reject;
    vector<Row> signatures;
    vector<int> chosen;
    bool step(Row public_rows,const vector<Row>&minus,Face free){
        nodes++;
        int d=minus.size();
        if(public_rows.none())return d>=need;
        if(d+int(public_rows.count())<need)return false;
        for(auto&r:minus){
            Row alone=r&~public_rows;
            if(alone.count()==1)free&=~reject.at(alone._Find_first());
        }
        Face cand;
        int best=1281;
        for(size_t i=public_rows._Find_first();i<384;i=public_rows._Find_next(i)){
            Face q=free&reject[i];
            if(q.none())return false;
            if(int(q.count())<best){best=q.count();cand=q;}
        }
        for(size_t c=cand._Find_first();c<1280;c=cand._Find_next(c)){
            free.reset(c);
            Row reduced=public_rows&signatures[c];
            vector<Row> next;
            bool ok=true;
            for(auto&r:minus){
                Row z=r&signatures[c];
                if(z==reduced){ok=false;break;}
                next.push_back(z);
            }
            if(!ok)continue;
            next.push_back(public_rows);
            chosen.push_back(int(c));
            if(step(reduced,next,free))return true;
            chosen.pop_back();
        }
        return false;
    }
    bool visit(const Complex&C,const Face&eligible,int width){
        assert(C.size()<=384);
        if(int(C.size())<need)return false;
        Row all;
        for(int i=0;i<int(C.size());i++)all.set(i);
        signatures.assign(width,Row());
        reject.assign(C.size(),Face());
        Face free;
        map<array<uint64_t,6>,int> seen;
        for(int j=0;j<width;j++)if(eligible[j]){
            array<uint64_t,6> key{};
            for(int r=0;r<int(C.size());r++){
                if(C[r][j]){
                    signatures[j].set(r);key[r>>6]|=uint64_t(1)<<(r&63);
                }else reject[r].set(j);
            }
            if(signatures[j].none()||signatures[j]==all)continue;
            if(seen.emplace(key,j).second)free.set(j);
        }
        if(int(free.count())<need)return false;
        tests++;
        return step(all,{},free);
    }
};
struct Frontier{
    Family base;
    int width;
    vector<Complex> parts;
    vector<Face> admitted;
    vector<List> division;
    List cached;
    int stamp=0;
    Face eligible;
    Check check;
    Frontier(const List&edges):parts(U+1),admitted(U+1),division(U+1),cached(U+1){
        set<Split> displayed;
        for(int p:edges)for(int m=0;m<=U;m++)if(countbits(m)<=3){
            auto q=canon(p&~m,(U^p)&~m);
            if(good(q))displayed.insert(q);
        }
        base.assign(displayed.begin(),displayed.end());width=base.size();
        assert(width<=1280);
        for(int s=1;s<U;s++){
            Face&E=admitted[s];
            for(int j=0;j<width;j++)E[j]=aligned(s,base[j]);
        }
        for(int s=1;s<U;s++){
            List&V=division[s];
            for(int t=(s-1)&s;t;t=(t-1)&s)if(t<s/2+1)V.push_back(t);
            sort(V.begin(),V.end(),[&](int x,int y){
              return (admitted[x]&admitted[s^x]).count()>(admitted[y]&admitted[s^y]).count();
            });
        }
    }
    const Complex& sub(int s){
        auto&C=parts[s];
        if(cached[s]==stamp)return C;
        C.clear();cached[s]=stamp;
        Face possible=eligible&admitted[s];
        if(!(s&(s-1))){C.push_back(possible);return C;}
        for(int t:division[s]){
            int r=s^t;
            if(dominated(C,possible&admitted[t]&admitted[r]))continue;
            const auto&a=sub(t);
            const auto&b=sub(r);
            for(auto&x:a)for(auto&y:b){
                Face z=possible&x&y;
                if(z==possible){C.assign(1,z);return C;}
                insert(C,z);
            }
        }
        assert(!C.empty());return C;
    }
    Complex solve(Split p){
        stamp++;
        eligible.reset();
        for(int j=0;j<width;j++)if(score(base[j])<=score(p))eligible.set(j);
        Complex D;
        for(int v=h(p);;v=(v-1)&h(p)){
            int side=p.first|v;
            Face upper=admitted[side]&eligible;
            if(!dominated(D,upper)){
                const auto&L=sub(side);const auto&R=sub(U^side);
                for(auto&l:L)for(auto&r:R)insert(D,l&r);
            }
            if(!v)break;
        }
        assert(!D.empty());return D;
    }
};
int main(int argc,char**argv){
    assert(argc>=2);need=stoi(argv[1]);
    int shapes;cin>>n>>shapes;U=(1<<n)-1;
    long long mass=1;for(int i=2;i<=n;i++)mass*=i;
    long long represented=0;
    Family candidates;
    for(int ac=2;ac<=4;ac++)for(int x=1;x<U;x++)if(countbits(x)==ac)
        for(int y=(U^x);y;y=(y-1)&(U^x))
            if((countbits(y)>ac||(countbits(y)==ac&&x<y))&&good({x,y}))candidates.push_back(canon(x,y));
    for(int k=0;k<shapes;k++){
        int d;string key;cin>>key>>d;List edges(n-3);
        set<int> E;
        for(auto&e:edges){cin>>e;E.insert(e);}
        assert(E.size()==size_t(n-3));represented+=mass/d;
        set<List> actions;
        for(int j=0;j<d;j++){
            List v(n);for(int&x:v)cin>>x;
            List sorted=v;sort(sorted.begin(),sorted.end());
            for(int t=0;t<n;t++)assert(sorted[t]==t);
            List image(U+1);
            for(int t=1;t<=U;t++)for(int i=0;i<n;i++)if(t>>i&1)image[t]|=1<<v[i];
            for(int e:edges)assert(E.count(min(image[e],U^image[e])));
            actions.insert(move(image));
        }
        assert(int(actions.size())==d);
        if(argc>2&&k>=stoi(argv[2]))continue;
        Frontier G(edges);
        long long orbits=0,rows=0,maximum=0,trials=0,nonbase=0;
        set<Split> seen;
        for(auto p:candidates){
            if(any_of(edges.begin(),edges.end(),[&](int v){return displays(v,p);}))continue;
            nonbase++;
            if(seen.count(p))continue;
            for(auto&im:actions)seen.insert(canon(im[p.first],im[p.second]));
            orbits++;
            auto facets=G.solve(p);
            rows+=facets.size();maximum=max(maximum,(long long)facets.size());
            trials+=int(facets.size())>=need;
            if(G.check.visit(facets,G.eligible,G.width)){
                cout<<"HIT "<<n<<" "<<k<<" "<<p.first<<" "<<p.second;
                for(int i:G.check.chosen)cout<<" "<<G.base[i].first<<" "<<G.base[i].second;
                cout<<endl;return 0;
            }
        }
        assert((long long)seen.size()==nonbase);
        cout<<k<<" "<<key<<" "<<d<<" "<<G.width<<" "<<nonbase<<" "<<orbits<<" "<<rows<<" "<<maximum<<" "<<trials<<" "<<G.check.tests<<" "<<G.check.nodes<<" 0"<<endl;
    }
    long long expected=1;
    for(int j=3;j<=2*n-5;j+=2)expected*=j;
    assert(represented==expected);
}
```


## Appendix B. Polynomial decision and direct checks

Save the two Python programs below as dense.py and dense_challenge.py. Run python3 -B dense_challenge.py using Python 3.11 or later. A call peel(n,d,pairs) accepts $n\ge4d-2$ and a list of disjoint mask pairs, bits numbered from zero. For example, peel(7,2,[(15,112),(7,24),(11,36)]) returns false. The implementation outputs a decision. The constructive extension is described in Part I.

The independent test lists all full completions of each column and checks pairwise split compatibility by backtracking. The first two tests exhaust multisets of labelled column-status rows up to leaf permutation, retaining ordered columns and oriented sides. Repeated rows and columns are allowed. The final test uses planted split trees and seeded perturbations. They check 228,200 triples with $(n,d)=(7,2)$, 8,221 pairs with $(n,d)=(10,3)$, and 6,000 seeded instances for $2\le d\le7$. The program asserts agreement on each instance.

As negative controls, forcing only the rooted residual test led to 1,368, 32 and 4 errors respectively. Skipping the marked tests led to 1,176, 0 and 1 errors. On those data the two further mutations skipping pins or dropping non-unit implications gave no disagreements. This last observation does not justify omitting either step. These checks test the code. The density and locality theorems are proved above independently of this experiment, except for the indicated finite small-omission checks.

### dense.py

```python
"""Constructive bounded-omission decision recursion from BoundedOmissions.md.
Taxa are bits 0,...,n-1. Each input is a mask pair (A,B).
"""
from collections import Counter

def bits(x):
    while x:
        z=x&-x
        yield z
        x-=z

def root(universe,pairs):
    todo=[universe]
    while todo:
        Z=todo.pop()
        if Z.bit_count()<2:
            continue
        comps=list(bits(Z))
        for D,P in pairs:
            if P&Z:
                if not D&Z:
                    continue
                d=D&Z
                keep=[]
                for c in comps:
                    if c&d:
                        d|=c
                    else:
                        keep.append(c)
                comps=keep+[d]
                if len(comps)==1:
                    return False
        todo.extend(comps)
    return True

def marked(W,opp,pairs):
    req=[]
    for a,b in pairs:
        if a&opp and a&W and not b&opp:
            req.append((b,a&W))
        if b&opp and b&W and not a&opp:
            req.append((a,b&W))
    return root(W,req)

def allowed(X,A,B,pairs,mode=''):
    H=X^A^B
    c={h:h for h in bits(H)}
    yes=no=0
    for a,b in pairs:
        if b&A and b&B:
            a,b=b,a
        if a&A and a&B:
            if b&A:
                if b&B:
                    return None
                yes|=b&H
            elif b&B:
                no|=b&H
            else:
                for p in bits(b):
                    c[p]|=b
        else:
            if b&A:
                a,b=b,a
            assert a&A and b&B
            if mode!='drop-implications':
                for p in bits(b&H):
                    c[p]|=a&H
    for m in c:
        for p in c:
            if c[p]&m:
                c[p]|=c[m]
    fixed=sum(p for p in c if c[p]&no)
    must=yes
    for p in bits(yes):
        must|=c[p]
    if fixed&must:
        return None
    return c,must,H^fixed

def pivot(X,A,B,d,pairs,stats,mode=''):
    P=allowed(X,A,B,pairs,mode)
    if P is None:
        stats['contradiction']+=1
        return False
    c,lo,hi=P
    if mode=='skip-markers':
        return True
    def first(mask):
        shore=A|mask
        return marked(X^shore,shore,pairs)
    def second(mask):
        shore=A|mask
        return marked(shore,X^shore,pairs)
    while True:
        if not first(hi) or not second(lo):
            stats['failed-unpinned']+=1
            return False
        if mode=='skip-pins':
            return True
        for x in bits(hi^lo):
            u=hi^sum(y for y in bits(hi) if c[y]&x)
            v=lo|c[x]
            a=first(u)
            b=second(v)
            stats['pin'+str(int(a))+str(int(b))]+=1
            if not a and not b:
                return False
            if not a:
                lo=v
                break
            if not b:
                hi=u
                break
        else:
            return True

def small_sides(n,d,X,pairs,stats,mode):
    if root(X,pairs):
        return True
    if n>=4*d or mode=='force-root':
        return False
    for a,b in pairs:
        if n-b.bit_count()!=2*d:
            continue
        # The complete split X except b versus b must be exposed.
        L=X^b
        if any(p&L and p&b and q&L and q&b for p,q in pairs):
            continue
        stats['short-test']+=1
        if marked(L,b,pairs) and marked(b,L,pairs):
            return True
    return False

def tiny(X,pairs,chosen=()):
    if not pairs:
        return True
    a,b=pairs[0]
    h=X^a^b
    q=h
    while True:
        s=a|q
        if not any(s&t and s&~t and t&~s and X^(s|t) for t in chosen):
            if tiny(X,pairs[1:],chosen+(s,)):
                return True
        if not q:
            return False
        q=(q-1)&h

def peel(n,d,pairs,stats=None,mode=''):
    X=(1<<n)-1
    assert n>=4*d-2 and d>=0
    if stats is None:
        stats=Counter()
    small=[]
    big=[]
    for a,b in pairs:
        assert not a&b and not (a|b)&~X and min(a.bit_count(),b.bit_count())>=2
        assert (X^a^b).bit_count()<=d
        if a.bit_count()>b.bit_count():
            a,b=b,a
        (big if a.bit_count()>d else small).append((a,b))
    if n<=6 and n<=4*d-2:
        return tiny(X,list(set(pairs)))
    while big:
        a,b=big.pop()
        stats['pivot']+=1
        if not pivot(X,a,b,d,big+small,stats,mode):
            return False
    stats['root']+=1
    return small_sides(n,d,X,small,stats,mode)
```

### dense_challenge.py

```python
"""Cross-check the decision recursion against direct split completions."""
from collections import Counter
from random import Random
from itertools import combinations,product
from dense import peel,bits
import json

def direct(n,pairs):
    # Independent CSP on all edge splits completing each partial split.
    X=(1<<n)-1
    sets=[]
    for a,b in pairs:
        m=X^a^b
        opts=[]
        i=m
        while True:
            opts.append(a|i)
            if not i:
                break
            i=(i-1)&m
        sets.append(opts)
    def dfs(sets):
        if not sets:
            return True
        sets.sort(key=len,reverse=True)
        for s in sets.pop():
            newsets=[]
            for old in sets:
                viable=[t for t in old if not(s&t and s&~t and t&~s and X^(s|t))]
                if not viable:
                    break
                newsets.append(viable)
            else:
                if dfs(newsets):
                    return True
        return False
    return dfs(sets)

def planted(n,d,rng):
    X=(1<<n)-1
    cl=[1<<i for i in range(n)]
    pairs=[]
    while len(cl)>3:
        c=cl.pop(rng.randrange(len(cl)))|cl.pop(rng.randrange(len(cl)))
        cl.append(c)
        left=list(bits(c))
        right=list(bits(X^c))
        rng.shuffle(left)
        rng.shuffle(right)
        opts=left[2:]+right[2:]
        rng.shuffle(opts)
        h=sum(opts[:(d if rng.random()<0.75 else rng.randrange(d+1))])
        pairs.append((c&~h,X&~c&~h))
    rng.shuffle(pairs)
    return pairs

def mutate(n,pairs,rng):
    i=rng.randrange(len(pairs))
    x=1<<rng.randrange(n)
    a,b=pairs[i]
    if x&(a|b):
        y=rng.choice(list(bits(a if x&b else b)))
        a^=x|y
        b^=x|y
    else:
        if rng.randrange(2):
            a|=x
        else:
            b|=x
    pairs[i]=(a,b)
    
def sample():
    rng=Random(33977)
    for d in range(2,8):
        for n in sorted({4*d-2,4*d-1,4*d,4*d+1}):
            for i in range(250):
                p=planted(n,d,rng)[:rng.randrange(2,9)]
                for _ in range(i%4):
                    mutate(n,p,rng)
                yield n,d,p

def exhaustive(n,d,m):
    # Unordered taxon orbits of ordered, oriented m-column matrices.
    # Column statuses 0/1 are the two sides and 2 is missing.
    # Lex ordered nondecreasing rows enumerate exactly multisets.
    choices=list(product(range(3),repeat=m))
    A=[0]*m
    B=[0]*m
    def grow(i,start):
        left=n-i
        if any(max(2-a.bit_count(),0)+max(2-b.bit_count(),0)>left or i-(a|b).bit_count()>d for a,b in zip(A,B)):
            return
        if i==n:
            yield n,d,list(zip(A,B))
        else:
            bit=1<<i
            for j in range(start,len(choices)):
                for k,v in enumerate(choices[j]):
                    if v==0:
                        A[k]|=bit
                    elif v==1:
                        B[k]|=bit
                yield from grow(i+1,j)
                for k in range(m):
                    A[k]&=~bit
                    B[k]&=~bit
    yield from grow(0,0)

def run(seq,controls):
    stats=Counter()
    tally=Counter()
    errors=Counter()
    example={}
    for n,d,p in seq:
        a=peel(n,d,p,stats)
        b=direct(n,p)
        assert a==b,(n,d,p,a,b)
        tally[f'd={d},pass={int(a)}']+=1
        for mode in controls:
            t=peel(n,d,p,mode=mode)
            if t!=b:
                errors[mode]+=1
                if mode not in example or n<example[mode][0]:
                    example[mode]=[n,d,p,b,t]
    print(json.dumps(dict(count=sum(tally.values()),tally=tally,stats=stats,errors=errors,example=example),sort_keys=True),flush=True)

if __name__=='__main__':
    controls=['skip-markers','drop-implications','skip-pins','force-root']
    run(exhaustive(7,2,3),controls)
    run(exhaustive(10,3,2),controls)
    run(sample(),controls)
```

## Appendix C. Parameterized decision and direct checks

Save the following two programs as slack.py and slack_challenge.py in the same directory as the files in Appendix B. The function solve(n,d,pairs) takes the same masks as peel but allows any positive number of leaves. Run python3 -B slack_challenge.py with assertions enabled.

The direct completion oracle of Appendix B checks every answer on 228,200 triples at $(n,d)=(7,2)$, 8,221 pairs at $(10,3)$ and 11,200 seeded cases. The seven-leaf tests additionally compare the unrooted trivalent recurrence. The seeded cases include 400 calls to the fallback algorithm. Omitting the search outside the initial families changed 343 answers on the seeded data. Removing the recursive pin branches or removing the tests for assignments retaining all pins gave no discrepancies on these three samples. Accordingly the final two controls deliberately exercise these steps. Explicit compatible split trees on 16 and 40 leaves are rejected if the corresponding step is deleted.

### slack.py

```python
"""Compatibility of binary partial splits. Reuses dense.py."""
from collections import Counter
from itertools import combinations
from dense import bits,root,marked,allowed

def trivalent(n,pairs):
    # Keep the last leaf outside every non-root cluster.
    if n<=1:
        return True
    K=1<<(n-1)
    ok=bytearray(K)
    for s in range(1,K):
        if s&(s-1)==0:
            ok[s]=1
            continue
        if any(a&s and a&~s and b&s and b&~s for a,b in pairs):
            continue
        u=(s-1)&s
        while u>s//2:
            if ok[u] and ok[s^u]:
                ok[s]=1
                break
            u=(u-1)&s
    return bool(ok[-1])

def outside(H,clauses):
    # Literals are signed, nonzero single-bit values.
    reach={u:{u} for x in bits(H) for u in (x,-x)}
    for q in clauses:
        if not q:
            return None
        a,b=q[0],q[-1]
        reach[-a].add(b)
        reach[-b].add(a)
    for v in reach:
        for u in reach:
            if v in reach[u]:
                reach[u].update(reach[v])
    if any(-x in reach[x] and x in reach[-x] for x in bits(H)):
        return None
    # Same reachability sets give the same component. Sorting by
    # decreasing set size and breaking ties by minimum is topological.
    def key(x):
        return -len(reach[x]),min(reach[x])
    val=sum(x for x in bits(H) if key(x)>key(-x))
    assert all(any(bool(abs(x)&val)==(x>0) for x in q) for q in clauses)
    return val

def solve(n,d,pairs,stats=None,mode=''):
    X=(1<<n)-1
    assert n>=1 and d>=0
    for a,b in pairs:
        assert not a&b and not (a|b)&~X
        assert min(a.bit_count(),b.bit_count())>=2
        assert (X^a^b).bit_count()<=d
    if stats is None:
        stats=Counter()
    if n<=3*d:
        stats['fallback']+=1
        return trivalent(n,pairs)
    def blocker(L):
        for a,b in pairs:
            if a&L and a&~L and b&L and b&~L:
                return a,b
        return None
    def expose(L):
        return (not blocker(L) and marked(L,X^L,pairs)
                and marked(X^L,L,pairs))
    def active(L):
        for a,b in pairs:
            if b&L and b&~L and not a&~L:
                yield a,b
            if a&L and a&~L and not b&~L:
                yield b,a
    def search(A,L,floor,other=None):
        if other is not None:
            # Largest unblocked subset still respecting all deletions.
            c,lo,hi=allowed(X,A,other,pairs)
            if lo&~L:
                return False
            L=A|sum(x for x in bits(hi) if not c[x]&~L)
        if L.bit_count()<floor:
            return False
        assert A&L==A and L.bit_count()<=2*d
        stats['nodes']+=1
        conflict=blocker(L)
        if conflict:
            assert other is None and floor>=n-2*d
            stats['blocked']+=1
            return any(search(A,L^next(bits(a&L)),floor)
                       for a in conflict if not a&A)
        if not marked(X^L,L,pairs):
            stats['up']+=1
            return False
        if marked(L,X^L,pairs):
            return True
        for (a,b),(c,e) in combinations(active(L),2):
            if b&e:
                continue
            pins=set()
            for s in (a,b&L,c,e&L):
                if not s&A:
                    pins.add(next(bits(s)))
            assert len(pins)<=2
            base=A|a|c|sum(pins)
            free=L^base
            assert base.bit_count()>=n-2*d
            stats['pins'+str(len(pins))]+=1
            i=free
            while i and mode!='skip-interval':
                i=(i-1)&free
                z=base|i
                if z.bit_count()>=floor:
                    stats['interval']+=1
                    if expose(z):
                        return True
            if mode=='skip-branches':
                return False
            return any(search(A,L^x,floor,other) for x in sorted(pins))
        stats['no-pair']+=1
        return False

    small=[]
    for A,B in pairs:
        if A.bit_count()>B.bit_count():
            A,B=B,A
        if A.bit_count()<=d:
            small.append((A,B))
            continue
        stats['pivot']+=1
        W=allowed(X,A,B,pairs)
        if W is None:
            return False
        c,lo,hi=W
        H=X^A^B
        clauses=[(x,) for x in bits(lo)]+[(-x,) for x in bits(H^hi)]
        clauses.extend((-x,y) for x,r in c.items() for y in bits(r^x))
        domains=set()
        for size in (0,1,2):
            for Q in combinations(c,size):
                if not lo&sum(Q):
                    y=hi^sum(v for v in bits(hi) if c[v]&sum(Q))
                    L=A|y
                    if L.bit_count()<=2*d:
                        domains.add((A,L))
                        clauses.append(Q)
                if not sum(Q)&~hi:
                    y=lo
                    for v in Q:
                        y|=c[v]
                    U=X^(A|y)
                    if U.bit_count()<=2*d:
                        domains.add((B,U))
                        clauses.append(tuple(-v for v in Q))
        val=outside(H,clauses)
        if val is not None:
            stats['outside']+=1
            return mode!='skip-outside' and expose(A|val)
        domains={(S,Y) for S,Y in domains
                 if not any(S==T and Y!=Z and not Y&~Z for T,Z in domains)}
        stats['domains']+=len(domains)
        return any(search(S,Y,d+1,B if S==A else A) for S,Y in sorted(domains))
    if root(X,small):
        return True
    stats['short']+=1
    return any(search(A,X^B,n//2+1) for A,B in small)
```

### slack_challenge.py

```python
"""Cross-check slack.py with direct completions and bad variants."""
from dense_challenge import direct,planted,mutate,exhaustive
from slack import solve,trivalent
from random import Random
from collections import Counter
import json

def generate():
    rng=Random(33978)
    for d in range(2,8):
        for n in sorted({3*d+1,4*d-2,4*d-1,4*d,4*d+2}):
            for i in range(400):
                p=planted(n,d,rng)[:rng.randrange(2,8)]
                for _ in range(i%5):
                    mutate(n,p,rng)
                yield n,d,p

def check(seq,small=False):
    stats=Counter()
    failures=Counter()
    controls={}
    for n,d,p in seq:
        b=direct(n,p)
        a=solve(n,d,p,stats)
        assert a==b,(n,d,p,a,b)
        if small:
            assert trivalent(n,p)==b
        stats['yes' if a else 'no']+=1
        for mode in ('skip-outside','skip-branches','skip-interval'):
            c=solve(n,d,p,mode=mode)
            if c!=b:
                failures[mode]+=1
                if mode not in controls or n<controls[mode][0]:
                    controls[mode]=[n,d,p,b,c]
    print(json.dumps(dict(stats=stats,failures=failures,controls=controls),sort_keys=True),flush=True)

def demo(d):
    # Four disjoint complete blocks. 'a' and 'b' denote list halves.
    j=(3*d+1-4)//4
    L=(1<<j)-1
    a,b,c,e=[L<<(q*j) for q in range(4)]
    x,y,u,v=[1<<(4*j+q) for q in range(4)]
    n=4*j+4
    X=(1<<n)-1
    A=a|b
    B=c|e
    p=[(A,B)]
    if d==13:
        p.extend([(a,b|c),(b,a|e),(c,e|a),(e,c|b)])
    p.extend([(A|y|u|v,c|x),(A|x|u|v,e|y),(B|x|y|v,a|u),(B|x|y|u,b|v)])
    # One trivalent refinement can take these disjoint blocks as clusters.
    tree=[a,b,c,e,a|u,b|v,c|x,e|y,A|u|v]
    assert all(any(not ((C&~s) or (D&s)) or not ((D&~s)or(C&s))for s in tree)for C,D in p)
    assert all(not(s&t and s&~t and t&~s and X^(s|t))for s in tree for t in tree)
    bad='skip-branches' if d==5 else 'skip-interval'
    assert solve(n,d,p)
    assert not solve(n,d,p,mode=bad)
    print(n,d,bad,'rejected an exhibited display')

if __name__=='__main__':
    check(exhaustive(7,2,3),True)
    check(exhaustive(10,3,2))
    check(generate())
    demo(5)
    demo(13)
```

