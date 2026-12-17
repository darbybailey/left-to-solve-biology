# Defining a binary tree after arbitrary character losses

Darby Bailey with OpenAI Codex · 17 December 2026 · Mathematical candidate for independent review

## 1. Indexed question and results

Let $T$ be a binary unrooted tree with $n$ distinctly labelled leaves, all internal degrees three. A character partitions the leaves into at most $r$ nonempty classes. It is convex when the subtrees spanned by its classes are pairwise vertex-disjoint. An indexed list **protects to order $t$** if its characters are convex on $T$ and every other phylogenetic tree on those leaves violates convexity in at least $t$ positions. Competitors have internal degrees at least three. Repeated positions are allowed and charged in full. Equivalently, after deletion of any fewer than $t$ positions, $T$ is uniquely determined. Orders and capacities are integers, $t\ge1$ and $r\ge2$.

Put $q=r-1$, $m=n-3=pq+a$ with $0\le a<q$. Let $K=\lceil tm/q\rceil$.

**Main results.** Every list needs at least $K$ positions. For every integer $r\ge2$ and every $t\ge1$, equality holds on every binary tree whenever $n\ge4r-1$. We give sharper thresholds for small capacities. Define $N_r(t)$ as the least leaf count from which all larger sizes attain the bound on every binary tree at that order.

| States | Order one | Each fixed order $t\ge2$ |
|---|---|---|
|3|8|9|
|4 through 7|$3r+1$|$3r+1-\lceil(r-1)/t\rceil$|

In particular, with six states the thresholds for orders one through five are **19, 16, 17, 17, 18**. The threshold stays 18 at all higher orders. Requiring the list to tolerate a loss can lower the threshold for equality since it increases the available budget of positions. The indexed extension concerns that change of budget. It gives no new answer to the original ordinary question.

**Proof guide.** Sections 2–5 prove the basic lower bound, a lifting lemma and the following intermediate result. For $p\ge4$ we attain $K$ under any of these conditions.

1. $q\le6$.
2. $3a\le q$.
3. $p\ge5$ and $3a\le(p-4)q+6$.
4. Writing $j=t\bmod q$, either $j=0$ or $ja>(j-1)q$.

Section 6 removes those four conditions using a construction with a fifth available color and a periodic certificate. Sections 7 and 8 give sharp small-capacity results using separate finite checks of full splits. This is a mathematical argument with computer-assisted parts. The source code is included for local replay. The index count always includes repeated characters.

For example, on 25 leaves at order two with six states, $K=9$. Repeating an optimal five-character defining family costs ten. The construction uses three groups of five cuts and one group of seven. The first three groups cost two positions each and the last costs three.

With $t=e+2b+1$, after $e$ known erasures and arbitrary replacements at $b$ more positions, $T$ is the only tree with at most $b$ violations among the remaining positions. Indeed a rival has at least $t-e-b>b$. No efficient decoding claim is needed.

**Context.** The [six-state desk](https://lefttosolve.com/biology/p/semple-steel-threshold-six-states) asks the ordinary question $t=1$. See [Bordewich and Semple](https://www.math.canterbury.ac.nz/~c.semple/papers/BS15a.pdf), [Long and Wang, 2025](https://arxiv.org/abs/2508.15533), and [Li and Long, June 2026](https://arxiv.org/abs/2606.06905). I use the intersection method in npnelson's [PR #525](https://github.com/lefttosolve-bio/left-to-solve-biology/pull/525) and [proof associated with desk #3079](https://github.com/npnelson/left-to-solve-biology/blob/a23a60d394c443b8fb6f7cf2c0c6d6560ac97c54/proofs/semple-steel-threshold-six-states.lean), especially Cuts.defines_of_full and the branch certificates. That proof gives the ordinary bound from $3r+1$ for $r\ge4$. My local replay of the existing proof is separate from the new indexed argument here. No new sign-off, priority, or official acceptance is claimed.

## 2. Distinguishing, splitting and adding orders

An internal edge $vw$ is distinguished if $v,w$ lie in hulls of two different states of the same character. Contracting the edge spoils precisely those characters distinguishing it. Indeed the only possible new intersection of hulls is the identified endpoint. The contracted tree is an allowed rival. Thus each internal edge must be distinguished at least $t$ times. For one character extend its disjoint hulls to connected vertex regions partitioning the tree, for example by growing them one vertex at a time. There are at most $q$ edges between regions, including all distinguished edges. Summing proves the lower bound.

Convexity passes to restrictions on subsets of leaves and is preserved on refining a multifurcation into binary vertices. To see the second assertion, expand the old vertex inside the unique state hull containing it, if any. A multifurcation has multiple binary resolutions, so ruling out binary rivals suffices.

A group of $s$ internal cuts gives a character by deleting the cuts and using the resulting components, provided every component has a leaf. A partition into $s+1$ states may exceed the capacity. For each subset of cuts form the coarser character deleting only this subset. **Any collection of these coarsenings covering all cuts recovers the full constraint.** Indeed any two different full states are separated by some covered cut, so their hulls must be disjoint in every tree satisfying the surviving coarsenings.

For $s\ge q$, concatenate $t$ copies of the same cyclic ordering of the $s$ cuts and break the sequence into consecutive groups of $q$ entries with a possibly shorter last group. The entries of each group are distinct. Each cut occurs in $t$ positions among $\lceil ts/q\rceil$ positions, hence survives any $t-1$ erasures. For $s<q$ use $t$ copies of the entire character. A list of groups originally defining $T$ can therefore be protected group by group. Also, concatenating two protecting lists adds their orders.

## 3. Inserting many leaves with one additional group

**Lemma.** For $n\ge10$, and any $1\le s\le\lceil n/4\rceil$, one may delete $s$ leaves and suppress their attachment vertices to obtain a binary tree $B$ with the following property. Every order-$t$ list on $B$ lifts without increasing its state counts. Adding a single group of $s$ cuts, protected as in Section 2, gives order $t$ on $T$.

**Selecting the leaves.** Let $H$ be the tree on internal vertices of $T$. At a vertex $u$ of degree $d(u)$ in $H$, place $3-d(u)$ copies. This is the number of its attached leaves, so there are $n$ copies. Around each $u$ take the closed neighborhood in $H$. Its total number of copies is at most four except for a degree-three center $C$ with two degree-one neighbors $x,y$ and one degree-two neighbor $b$. Indeed three degree-one neighbors would give six leaves, a degree-two vertex with two degree-one neighbors five, and adjacent degree-one vertices four. A degree-two $b$ shared between two exceptional centers would give nine leaves. These small cases are excluded.

At each exceptional center remove one copy at $x$ and give the single copy at $b$ value two. Other retained copies have value one. Total value is still $n$, and every closed neighborhood now has at most four copies. Give the copies four colors so that two copies whose neighborhoods intersect have different colors. To do this, root $H$ and process the neighborhoods by increasing depth of their highest vertex, with ties arbitrary. An earlier intersecting neighborhood contains the highest vertex of the new neighborhood, since both contain a common descendant and are connected. Thus at most three colors are unavailable.

A heaviest color class has value at least $\lceil n/4\rceil$. Its ordinary vertices are mutually at distance at least three. In addition, for each selected $b$ take the extra vertex $x$ at its center. Keep exactly $s$ vertices by dropping extras first if trimming is necessary. Delete one leaf $\ell_u$ at each retained vertex $u$, then suppress $u$. All these vertices are nonadjacent. Denote their distinct restored edges in $B$ by $v_u w_u$. They form a matching except that $b,x$ in a selected double configuration share the endpoint $C$. Indeed $x$ is terminal in $H$, and any other ordinary vertex within distance two of $x$ would lie at $C,y$ or $b$, forbidden except for $b$.

Orient each restored edge with $v_u$ internal. For a double configuration let $v_b$ be the other neighbor of $b$ besides $C$, so $w_b=C$. Set $v_x=C$ and let $w_x$ be the retained leaf at $x$.

**Lifting and recovery.** Fix connected extensions on $B$ of the individual characters. Give $u$ and $\ell_u$ the state of $v_u$. This retains convexity and the same states. The new group consists of all $v_u u$ in $T$. To see the leaf content of its components, first remove the restored edges from $B$. All internal vertices now have degree at least two except the double centers $C$, each left adjacent to $y$ and hence in a component with old leaves. In fact, each exceptional residual component is just $C,y$ and the two leaves at $y$. All other residual components have old leaves in every direction at their internal vertices. Recover the cut components of $T$ by attaching $u,\ell_u$ to $w_u$ for each insertion. In particular all $s+1$ components have leaves.

After fewer than $t$ losses, the surviving old columns force the restriction to old leaves to be $B$. The surviving new columns imply the full group by Section 2. Consider an ordinary insertion separately, restricting to the old leaves and $\ell_u$. A binary competitor attaches this one leaf to some edge of $B$. In the new group, both other directions at $v_u$ contain old leaves of its state, and the opposite side of the restored edge has an old leaf of the distinct state of $\ell_u$. Attachment strictly on the $v_u$ side makes the two hulls meet at $v_u$. If $w_u$ is internal, some surviving old column distinguishes $v_uw_u$ in $B$ by Section 2. The new leaf copies the state at $v_u$ in this column. Placement strictly beyond $w_u$ forces distinct hulls to meet at $w_u$. A terminal $w_u$ admits no placement beyond it. This forces the indicated edge.

The ordinary insertions occupy distinct edges. Their individual positions determine the simultaneous extension, since a pendant subtree with two new leaves, or two insertions on the same subdivided edge, would give identical individual positions. Now retain the ordinary leaves and consider an extra $x$. The two directions from $C$ away from $x$ contain a leaf at $y$ and the just located $\ell_b$, both of the state of $C$ in the new group. The retained leaf $w_x$ shares the other state with $\ell_x$. The same exclusion on the $C$ side forces the pendant edge $Cw_x$. All such edges are distinct and were unaffected by ordinary insertions. This proves the lemma.

## 4. Four cut groups and a finite check valid at all sizes

Here is the second ingredient. For any $m\ge4$ there is a defining proper coloring of the internal edges with four colors of loads differing by at most one. We also need a less balanced statement.

**Profile lemma.** For all positive integers $b\le h\le4b/3$, there is a defining proper coloring of the internal edges of any binary tree with $m=h+3b$ internal edges, with loads $(h,b,b,b)$.

Proper means that incident edges in $H$ have different colors. Each color defines a character by cutting all edges of that color. Each internal vertex retains at least two incident edges in that character, so every component contains at least two leaves. Empty groups are harmless constants.

Here is a self-contained reduction to finite tests. In a binary rival displaying the characters, at a vertex $v$ of $H$ consider the four state hulls corresponding to the four components containing $v$ in the original tree. A pair fact at $v$ means two such hulls intersect in the rival. Call the vertex full if it has all six facts. An attached labelled leaf gives all facts.

Across an edge of color $c$ all other colors are unchanged. Their pair facts transfer either way. Suppose at both ends we have the two pair facts $ci,cj$. Then $ij$ holds too. Indeed the two $c$ hulls are disjoint. The connected hulls for $i,j$ both meet each of them, so both contain the unique bridge between them.

Fullness everywhere forces equality of the trees. Pairwise intersecting connected subtrees of a tree have a common vertex, by taking the deepest among their highest points. For each $v$ choose such a point in the rival. The point can be taken internal since every hull contains at least two leaves. Two different original vertices differ in some component label along their path, so their chosen points are distinct. Both trees have $n-2$ internal vertices. For an edge of color $c$ the path between the corresponding chosen points is in every other color's hull. Any intermediate internal point would correspond to a third vertex differing from the first in at most color $c$. Its path from the first could use only $c$ edges, and properness allows only the one step to the given neighbor. Thus all adjacencies are preserved. A labelled leaf's internal neighbor belongs to all its hulls in the rival, so has to be the image of its original neighbor.

**Branch rules.** Root $H$ at a cherry. The single downward branch has $m$ edges including its stem. At each other internal vertex there are two younger branches, possibly empty for a labelled leaf. A signature records the stem color, the four loads including that stem, and a set of guaranteed pair facts at its lower endpoint. It promises those facts without input, and promises full recovery throughout the branch if supplied all facts avoiding its stem color at that endpoint. Empty children correspond to leaves.

At a fork require distinct incident colors. A leaf child gives fullness immediately. Otherwise take all facts from each child avoiding its stem. Close under the bridge rule, also using that a child becomes full as soon as all facts avoiding its stem are present. Separately test the same closure starting with every pair avoiding the parent stem. Retain the output only when this second test gives fullness. After the first pass, facts may be discarded. This establishes both promises by induction. The cherry root supplies the required incoming facts. No assumption of completeness of these inference rules is used.

For fixed total size, a signature is certified for every shape if for **each** split of the remaining size there is **some** allowed choice of the two universal child signatures. At size zero use an empty branch. Compute sizes in increasing order. For each load and stem, after one split take downward closure of the available facts under inclusion. Intersect across splits. One may store just maximal sets. The split need only be checked up to swapping the two children.

**Passing from finite to infinite.** Use the two increments
$$
 E=(1,1,1,1),\qquad D=(4,3,3,3).
$$
The certificate has seed sizes 10 through 22. Below size 10 use the small direct computation. For every size at least 10 take the seeds translated by all nonnegative combinations of $E,D$ keeping the same stem and pair facts. The verifier checks that every claimed signature is justified by child signatures for every split through total size 46. For a larger size a claimed signature has at least one increment. Remove one such increment from it and subtract its size (4 or 13) from the larger child. The latter still has size at least 10. In the resulting smaller problem choose the two signatures by induction and put that increment back on the reduced child. Its signature is allowed by translation, all local rules remain identical and the loads add correctly. Formally one inducts on the existence of child decompositions for all signatures and all splits, then applies them recursively.

The verifier checks the claimed balanced and unbalanced load vectors through 46. Balanced targets beyond this subtract $E$. The profile target is exactly $(h-b)D+(4b-3h)E$. For larger sizes remove an increment with positive coefficient to reach a smaller target, still of size at least 10. Restoring the increment preserves membership. This proves both claims.

## 5. Obtaining the exact number of positions

For $m=pq$ with $p\ge4$, start at $4q$ with four groups of size $q$. Increase the size by $q$ repeatedly using the insertion lemma in reverse, choosing the reduced tree for the given larger tree at each step. Here and below the inserted size $q$ fits since $n\ge4q+3$. For $q=1$ use every internal split directly. Each group of size $q$ costs $t$.

For $a>0$ with $3a\le q$, start instead at $4q+a$ with the profile $(q+a,q,q,q)$ and insert groups of $q$ as before. Cyclic splitting gives $(p-1)t+\lceil t(q+a)/q\rceil=K$ positions. Under condition 3 insert $s=q+a$ at once, leaving $(p-1)q$. Indeed $s\le\lceil n/4\rceil$ exactly when $3a\le(p-4)q+6$. The same count applies.

An order-$q$ list of exactly $m$ positions is obtained by cyclic splitting the four balanced groups since all loads are at least $q$. This reduces any order to the remainder $j$ after adding full blocks of order $q$, with no rounding loss. If $j>0$ and $ja>(j-1)q$ insert $a$ leaves above $pq$ at order $j$. The $j$ copies of the last group cost exactly $\lceil ja/q\rceil$.

Finally for $2\le q\le6$, the finite verifier checks the remaining cases $4q\le m<5q$ and $1\le j\le q$. It searches the certified load vectors $s_i$ for
$$
 \sum_{i=1}^4 \max\{j,\lceil j s_i/q\rceil\}=\lceil jm/q\rceil
$$
with all loads positive, using the elementary insertions above when applicable. It explicitly checks the cyclic groups and all cut multiplicities. For larger $m$ restore groups of $q$ until in this range, and stack full blocks of order $q$. This proves the intermediate result.

## 6. Extension to every capacity for $m\ge4q$

**Theorem.** With the notation and indexed convention of Sections 1–5, for every integer $q\ge1$, every binary unrooted tree with $m=n-3\ge4q$ internal edges, and every integer order $t\ge1$, the minimum length of an order-$t$ protecting list using at most $q+1$ states per position is
$$
 K=\lceil tm/q\rceil.
$$
This is an extension for indexed lists. The ordinary desk question has $t=1$.

**Dependencies.** Use Sections 2, 3 and 5 for the edge-contraction lower bound, addition of orders, insertion of groups, and the cases $3a\le q$, order $q$, and $ja>(j-1)q$. In particular the $3a\le q$ argument uses the four-color profile of Section 4. The flexible construction below extends the pair-intersection method of npnelson in [PR #525](https://github.com/lefttosolve-bio/left-to-solve-biology/pull/525) and the [corresponding proof](https://github.com/npnelson/left-to-solve-biology/blob/a23a60d394c443b8fb6f7cf2c0c6d6560ac97c54/proofs/semple-steel-threshold-six-states.lean). Here an edge may have two candidate colors, and the proof must work over **every nonempty subpalette**, including both colors surviving together.

It suffices to construct the lists for $m=4q+a$, $0\le a<q$. For larger $m$ repeatedly apply Section 3 to the given tree with $s=q$, then lift in reverse, adding exactly $t$ positions each time. For order $t=kq+j$, $0\le j<q$, Section 5 supplies $k$ blocks of order $q$, each of length $m$, and reduces the task to order $j$ when $j>0$. Write $t$ for this remaining order. We may assume
$$
 q\ge2,\qquad 3a>q,\qquad 1\le t<q,\qquad ta\le(t-1)q.
$$
Indeed the excluded remainder cases are covered by Section 5. These assumptions imply $m\ge16$ since $q=2,3$ yield no such case.

### The flexible palette

In the internal tree a vertex incident to a labelled leaf is called a tip vertex. Use colors $0,1,2,3,4$ and the eight **types** of candidate palettes
$$
 \{i\}\text{ and }\{i,4\},\qquad i=0,1,2,3.
$$
Require palettes on incident edges to be disjoint. Each indexed position has a color and cuts some of the edges with that candidate color. The actual palette at an edge is the subset of colors still cutting it after erasures. Require this subset to be nonempty. The character of a cut set assigns equal states to leaves in the same component after cutting.

For each color its surviving characters imply the character of the union of their cuts. Indeed the union partition is the common refinement, since two leaves stay together exactly when none of these cuts separates them. On any competing tree two distinct classes in this refinement lie in different classes of at least one of the surviving partitions. Their minimal connecting subtrees are therefore disjoint. An unused color has a single state.

Every aggregate set of cuts is a matching. Each component of the original leaf-labelled tree after cutting this matching has its original internal vertices of degree at least two, so they all lie in its state hull. In particular each class contains at least two labels.

On any competing phylogenetic tree displaying the surviving characters, associate to each original internal vertex $v$ and color $i$ the convex hull of the labels of the state of $v$ in the aggregate character $i$, restricted to internal vertices. Every state contains at least two distinct labels, so its hull contains an internal vertex and its restriction is nonempty and connected. A pair fact $ij$ at $v$ means these two hulls intersect. At a tip vertex all pairs are true since the neighbor of the corresponding labelled leaf in the competitor belongs to every such hull.

Consider a parent $v$, child $u$ and the candidate palette $A$ of their edge. Every pair avoiding $A$ transfers unchanged. In addition we may infer $ij$ avoiding $A$ at $v$ when, for **every** $a\in A$, $ai$ and $aj$ are known at both $u$ and $v$. Indeed choose any actual color $a$ on this edge. The two $a$-hulls are disjoint, while the $i$- and $j$-hulls persist across the edge. Each intersects both $a$-hulls, hence both contain their connecting path. The rule is valid uniformly over all surviving subpalettes.

If all pair facts hold at every vertex, the subtree Helly property selects an image of each vertex in every one of its assigned hulls. Any two vertices have distinct images since some edge on their path has an actual cutting color. A competing phylogenetic tree, including a nonbinary one, has at most $n-2$ internal vertices by degree counting, so this injection is a bijection. Each original edge with candidates $A$ maps to an edge. Every image on its connecting path has the same states as its endpoints for all colors outside $A$. On the original tree only these two vertices can have that tuple, since leaving this edge requires an adjacent edge with nonempty palette disjoint from $A$. Thus there is no intermediate vertex. For a labelled leaf, its neighboring vertex in the competitor belongs to every corresponding hull. By bijectivity and disjointness for different state tuples, it must be the image of the original leaf neighbor. The competitor is the original tree up to label-preserving isomorphism.

### Branch test

A rooted branch includes one incoming internal edge, its stem. Its bottom vertex has two further connections, each to a leaf or another rooted branch. A signature records its stem palette $P$, the counts of edge types and an upper bound $H$ on the pairs that may still be missing at the bottom vertex after an upward pass. In addition, if all pairs avoiding $P$ are given at that vertex, all pair facts throughout the branch must follow.

Given two child signatures with palettes $A,B$ and missing sets $H_A,H_B$, let $s(A)$ mean the pairs meeting $A$. Initially the possible holes are
$$
 (s(A)\cup H_A)\cap(s(B)\cup H_B).
$$
A leaf supplies all pairs. Repeatedly remove holes using the rule above, counting a child as full once all pairs avoiding its own stem palette are known at the current vertex. This is justified by transfer and the child's second guarantee. The end set gives the new $H$. Also run the process from the same initial holes intersected with $s(P)$. Accept only if this second closure is empty. Fullness of the current vertex then completes both children. Adjacent palettes must be disjoint. For a whole tree root at a cherry and start the one remaining branch with all pairs avoiding its stem, available from the tip vertex at the cherry.

### Periodic branch certificate

Write $b_i$ for the number of edges typed $\{i\}$ or $\{i,4\}$, and $h_i$ for the number typed $\{i,4\}$, called marked edges of primary color $i$. The branch size is $d=\sum_i b_i$. A signature stores its stem, missing-pair bound, and the eight residual counts
$$
 x_i=b_i-\lfloor d/4\rfloor,\qquad y_i=h_i-\lfloor d/14\rfloor.
$$
Use the 44 classes consisting of exact sizes $0,\ldots,15$ and, from size 16 onward, the 28 residues modulo 28. For class indices $0,\ldots,15$ put $e$ equal to the index. For indices $16,\ldots,43$ let $e$ be the index minus 16. Class zero is a leaf and has a single empty signature.

For each unordered pair of child classes the parent size is $l+r+1$, so the parent class is determined. For each claimed parent signature the checker requires **some** pair of signatures in the child classes passing the branch test and giving the prescribed load. For a coordinate normalized by $k=4$ or $14$, if the corresponding stem contribution is $c\in\{0,1\}$, the parent residual is the sum of the child residuals plus
$$
 c+\lfloor e_l/k\rfloor+\lfloor e_r/k\rfloor-\lfloor(e_l+e_r+1)/k\rfloor .
$$
Both divisors divide 28, so this identity holds at every actual pair of sizes. The required child signatures may vary with the split. Induction on the **actual** size proves every certified signature for every branch shape in its class. This is valid even when a child has the same residue class as its parent, since each actual child size is strictly smaller.

In the certificate the eleven entries of a row are the class index, $x_0,\ldots,x_3$, $y_0,\ldots,y_3$, stem type and missing-pair mask. The stem codes $i$ and $i+4$ respectively mean $\{i\}$ and $\{i,4\}$. Bits from low to high refer to pairs $01,02,03,04,12,13,14,23,24,34$. Each row stands for all 24 permutations of the four primary colors, with color 4 fixed. This relabeling preserves the load equations and every inference. Thus it suffices to check parent representatives against all expanded children. The checker also checks load validity at the smallest size of each class. Adding 28 adds seven to each $b_i$ and two to each $h_i$.

The table generator uses a restricted search, starting with the possible residuals in $[-1,2]$ and imposing
$$
 \max b_i-\min b_i\le2,\quad \max h_i-\min h_i\le1,\quad
 \left|\sum_i h_i-4d/14\right|\le1.
$$
For a fixed stem and load, a smaller missing set dominates a larger one. Different splits may use different witnesses, with their missing sets combined by union. After computing the small sizes the search repeatedly weakens or drops unsupported periodic signatures until stable. **Soundness uses the separate checker alone**. The search bounds, packing scheme and termination on other parameters are immaterial to the proof.

For every residue the checker finds a signature satisfying
$$
 \lfloor m/4\rfloor\le b_i\le\lceil m/4\rceil,\qquad
 h_i\ge\lfloor m/14\rfloor .
$$
Indeed $x_i\in\{0,1\}$ and $\sum_i x_i=m\bmod 4$, so for $4\mid m$ all $x_i$ vanish. For the finite schedules below the verifier may also use other certified signatures.

### Turning a profile into a list

Put $u=\lceil ta/q\rceil\le t$. Choose $f$ positions of color 4, $0\le f\le u$, and $p_i\ge t$ positions of primary color $i$. The following tests suffice:
$$
 f+\sum_i p_i\le4t+u,\qquad
 D_i=\max(0,t b_i-q p_i)\le f h_i,\qquad \sum_i D_i\le q f .
$$

Assign each edge $t$ occurrences. For primary color $i$ transfer $D_i$ occurrences to color 4, distributing this transfer as evenly as possible among its $h_i$ marked edges. No edge transfers more than $f\le t$, and when $h_i=0$ the transfer is zero. For each color independently concatenate the occurrences in blocks of equal edges and distribute them in order cyclically over its positions. Empty color lists need no distribution. Every block has size at most the number of positions of that color, hence no position cuts an edge twice. The total load is at most $q$ times the number of positions, so no position takes more than $q$ cuts. All are matchings, and each resulting character has at most $q+1$ states. Each edge is cut in exactly $t$ distinct positions. Any fewer than $t$ erasures therefore leave nonempty actual palettes. By the branch argument this protects the tree. Section 2 forces equality in the length bound.

For $q\ge55$ take a balanced signature as above, $p_i=t$ and $f=u$. Since $3a>q$,
$$
 h_i\ge \lfloor m/14\rfloor\ge 13q/42-1
 \ge q/4+9/4 > q\lceil a/4\rceil/a.
$$
Here the middle inequality follows from $5q\ge273$. Thus $D_i=t(b_i-q)\le t\lceil a/4\rceil\le u h_i$ and $\sum_iD_i=ta\le qu$.

For $2\le q\le54$ the checker exhausts exactly the remaining range. At each available signature and $f=0,\ldots,u$ it tries
$$
 p_i=\max\{t,\lceil (t b_i-f h_i)/q\rceil\}.
$$
The numerator is nonnegative since $t\ge f$ and $b_i\ge h_i$. It accepts only if all three tests hold. Completeness of this scheduling heuristic is unnecessary, since every required instance has a witness. This finishes the proof.

### Reproduction

Save the following C++17 listings as `palette_search.cpp` and `palette_check.cpp` in an empty directory. The search prints the certificate to standard output, with informational counts on standard error. The checker consumes only the text certificate. No solver, network access, or other data is required.

~~~sh
g++ -std=c++17 -O3 palette_search.cpp -o palette_search
g++ -std=c++17 -O3 palette_check.cpp -o palette_check
./palette_search > palette.rows
sha256sum palette.rows
./palette_check < palette.rows
~~~

The generated certificate has 4,458 rows and SHA-256 `9a5c26a1b7a935b2680dd712581884de1330a28415ee3b37b60f5a65fd231821`. The independent algorithm checks the following counts.

~~~text
4458 representatives, 101765 expanded including leaf
129181 representative/split checks passed
Balanced loads for every residue verified
29173 schedules passed, 4847 direct insertions
VERIFIED
~~~

The direct insertion cases here are precisely the skipped finite-range instances with $ta>(t-1)q$, proved in Section 5. These checks are local computational evidence for the mathematical argument. They do not constitute a Lean formalization or external sign-off.

#### `palette_search.cpp`

~~~cpp
// Search for a period-28 family of robust branch signatures.
// Arguments and profile verification are in Flexible.md.
// Compile with g++ -std=c++17 -O3 palette_search.cpp -o palette_search
// Run ./palette_search > palette.rows
#include <cstdint>
#include <array>
#include <vector>
#include <algorithm>
#include <iostream>
#include <cassert>
#include <utility>
#include <string>
using namespace std;
constexpr int C=5,E=10,K=8;
constexpr int palettes[K+1]={1,2,4,8,17,18,20,24,0}; // singleton, marked, or leaf
int star[K+1],edge[C][C],requirements[K+1][E];
int low[E],high[E];
int pack(int s,int h){return (s<<E)+h;}
int color(int x){return x>>E;}
int holes(int x){return x&1023;}
struct Rule{int allowed,hole;};
int close(int H,int a,int b){
 for(;;){
  int old=H;
  for(int i:{a,b}){
   int p=color(i);
   for(int rest=H&~star[p];rest;rest&=rest-1){
    int k=__builtin_ctz(rest),mask=requirements[p][k];
    if(!(H&mask)&&(!(mask&holes(i))||!(H&~star[p])))H&=~(1<<k);
   }
  }
  if(old==H)return H;
 }
}
Rule build(int a,int b){
 Rule r{0,0};
 int i=color(a),j=color(b),used=palettes[i]|palettes[j];
 if(palettes[i]&palettes[j])return r;
 int H=(star[i]|holes(a))&(star[j]|holes(b));
 r.hole=close(H,a,b);
 for(int p=0;p<K;p++)if(!(used&palettes[p])&&!close(H&star[p],a,b))r.allowed|=1<<p;
 return r;
}
struct Family{
 // Maintain just the strongest guarantees
 vector<int> masks;
 void add(int h){
  for(int k:masks)if(!(k&~h))return;
  masks.erase(remove_if(masks.begin(),masks.end(),[&](int k){return !(h&~k);}),masks.end());
  masks.push_back(h);
 }
 void meet(Family& b){
  Family t;
  for(int h:masks)for(int k:b.masks)t.add(h|k);
  swap(masks,t.masks);
 }
};
struct Profile{int idx;};
struct Block{int sig;vector<Profile> loads;};
constexpr int M=16,X=2,Y=1,F=4,G=28,D=14,m=M+G;
using Load=array<int,K>;
using Signature=array<Family,K>;
struct Row{Load v; Signature s;};
using Layer=vector<Row>;
struct Shape{
 Layer rows;vector<Block> table,rep;
 int version=0,e=0;
 int count=0;
};
vector<Shape> nodes;
vector<vector<int>> cache(9<<10);
inline int allowed(int a,int b){
 if(palettes[color(a)]&palettes[color(b)])return 0;
 if(a>b)swap(a,b);
 if(cache[a].empty())cache[a].resize((8<<10)+1,-1);
 int &v=cache[a][b];
 if(v<0){auto R=build(a,b);v=(R.allowed<<10)+R.hole;}
 return v;
}
constexpr int B=8;
int key(Load w){int x=0;for(int i=1;i<8;i++)x=B*x+w[i];return x;}
int J[K];
const int endix=1<<21,off=4*((endix-1)/7);
vector<int> rid(endix,-1);

void gen(int i){
 auto&n=nodes[i];
 bool big=i>=M;
 n.e=big?(i-M):i;
 int d=n.e;
 Load w;
 auto step=[&](auto&&step,int p,int rest,int h)->void{
  if(p==4){
   if(rest||abs(D*h-4*(d%D))>F*D/4)return;
   if(i==0&&h)return;
   auto [a,b]=minmax_element(w.begin(),w.begin()+4);
   auto [c,e]=minmax_element(w.begin()+4,w.end());
   if(*b-*a>X||*e-*c>Y)return;
   n.rows.push_back({w,{}});
   if(big)for(auto&f:n.rows.back().s)f.add(0);
   return;
  }
  for(int x=-1;x<=2;x++)for(int y=-1;y<=2;y++){
   if(!big&&(x+d/4<y+d/D||y+d/D<0)) continue;
   w[p]=x; w[p+4]=y;step(step,p+1,rest-x,h+y);
  }
 };
 step(step,0,d%4,0);
 if(!i){assert(n.rows.size()==1);n.table.push_back({pack(K,0),{{0}}});n.count=1; n.version=1;n.rep=n.table;}
}
struct Perm{
 array<int,5> a;
 int mask[1024],stem[8];
 Load rename(Load w){
  Load r{};for(int j=0;j<4;j++){r[a[j]]=w[j];r[4+a[j]]=w[4+j];}
  return r;
 }
 int rename(int z){return pack(stem[color(z)],mask[holes(z)]);}
};
Perm perms[24];
void setupperms(){
 array<int,5>a{0,1,2,3,4};int n=0;
 do{
  auto&g=perms[n++];g.a=a;
  for(int i=0;i<8;i++)g.stem[i]=a[i%4]+i/4*4;
  for(int u=1;u<1024;u++){
   int j=__builtin_ctz(u);g.mask[u]=g.mask[u&(u-1)]|edge[a[low[j]]][a[high[j]]];
  }
 }while(next_permutation(a.begin(),a.begin()+4));assert(n==24);
}
bool canonical(Load w,int z){
 for(auto&g:perms){
  Load u=g.rename(w);
  if(u<w||(u==w&&g.rename(z)<z))return false;
 }
 return true;
}
void install(int i){
 auto&n=nodes[i];n.version++;
 n.table.clear();n.rep.clear();n.count=0;vector<int> ids((K+1)<<10,-1),rep((K+1)<<10,-1);
 for(auto&u:n.rows)for(int t=0;t<K;t++)for(int h:u.s[t].masks){
  int z=pack(t,h);
  if(ids[z]<0){ids[z]=n.table.size();n.table.push_back({z,{}});}
  n.table[ids[z]].loads.push_back({key(u.v)}); n.count++;
  if(canonical(u.v,z)){
   if(rep[z]<0){rep[z]=n.rep.size();n.rep.push_back({z,{}});}
   n.rep[rep[z]].loads.push_back({key(u.v)});
  }
 }
}
bool same(Family&a,Family&b){
 if(a.masks.size()!=b.masks.size())return false;
 sort(a.masks.begin(),a.masks.end());sort(b.masks.begin(),b.masks.end());return a.masks==b.masks;
}
struct Check{int l,r;int vl=0,vr=0;};
using Tests=vector<Check>;
vector<Tests> tests;
int combine(int i,Check& test,bool first=false){
 int l=test.l,r=test.r;
 auto&a=nodes[l];auto&b=nodes[r];auto&p=nodes[i];auto&L=p.rows;
 if(!first&&test.vl==a.version&&test.vr==b.version)return 0;
 test.vl=a.version;test.vr=b.version;
 Load bump;
 int d=a.e+b.e+1;
 assert(d%G==p.e%G);
 for(int j=0;j<K;j++){
  int s=j<4?4:D;
  bump[j]=a.e/s+b.e/s-d/s;
 }
 // Prove separation from the next radix value by a per-coordinate range check.
 for(int j=1;j<K;j++){
  auto range=[&](auto&x){
   int u=100,v=-100;
   for(auto&t:x.rows){u=min(u,t.v[j]);v=max(v,t.v[j]);}
   return pair{u,v};
  };
  auto [x0,x1]=range(a);auto [y0,y1]=range(b);auto [z0,z1]=range(p);
  assert(x0+y0+bump[j]-z1> -B&&x1+y1+bump[j]+1-z0<B);
 }
 int sh=off+key(bump);
 vector<Signature> got(L.size());
 for(int k=0;k<(int)L.size();k++){
  int ix=off+key(L[k].v);assert(ix>=0&&ix<endix&&rid[ix]<0);rid[ix]=k;
 }
 for(auto&ga:a.rep)for(auto&gb:b.table){
  int comb=allowed(ga.sig,gb.sig);
  if(comb<1024)continue;
  for(auto x:ga.loads)for(auto y:gb.loads){
   int base=sh+x.idx+y.idx;
   for(int t=comb>>10;t;t&=t-1){
    int j=__builtin_ctz(t);
    int ix=base+J[j];
    if(ix<0||ix>=endix)continue;
    int k=rid[ix];
    if(k>=0&&(first||!L[k].s[j].masks.empty()))got[k][j].add(holes(comb));
   }
  }
 }
 vector<Signature> all(L.size());
 for(int k=0;k<(int)L.size();k++)for(int t=0;t<K;t++)if(!got[k][t].masks.empty()){
  for(auto&g:perms){
   int r=rid[off+key(g.rename(L[k].v))];assert(r>=0);
   for(int h:got[k][t].masks)all[r][g.stem[t]].add(g.mask[h]);
  }
 }
 got.swap(all);
 bool changed=first;
 for(int k=0;k<(int)L.size();k++){
  rid[off+key(L[k].v)]=-1;
  for(int t=0;t<K;t++){
   auto&f=L[k].s[t];
   if(first)swap(f,got[k][t]);
   else if(!f.masks.empty()){
    Family old=f;f.meet(got[k][t]);if(!same(old,f))changed=true;
   }
  }
 }
 return changed?1:0;
}
void buildtests(int l,int r){
 int d=nodes[l].e+nodes[r].e+1;
 int i=(r<M&&d<M)?d:M+d%G;
 tests[i].push_back({l,r});
}
int main(){
 int w=0;
 for(int i=0;i<C;i++)for(int j=i+1;j<C;j++){
  low[w]=i;high[w]=j;edge[i][j]=edge[j][i]=1<<w;w++;
 }
 for(int p=0;p<K;p++){
  Load v{};v[p%4]=1;if(p>=4)v[p]=1;J[p]=key(v);
  for(int r=0;r<E;r++)for(int i=0;i<C;i++)if(palettes[p]>>i&1){
   if(low[r]==i||high[r]==i)star[p]|=1<<r;
   requirements[p][r]|=edge[low[r]][i]|edge[high[r]][i];
  }
 }
 setupperms();nodes.resize(m);tests.resize(m);
 for(int i=0;i<m;i++)gen(i);
 for(int l=0;l<m;l++)for(int r=l;r<m;r++)buildtests(l,r);
 for(int d=1;d<M;d++){
  bool start=true;
  for(auto&chk:tests[d]){combine(d,chk,start);start=false;}
  install(d);cerr<<d<<" "<<nodes[d].count<<endl;
  assert(nodes[d].count);
 }
 for(int d=M;d<m;d++)install(d);
 for(int iter=0;iter<50;iter++){
  bool ok=true;
  cerr<<"pass "<<iter<<" ";
  for(int d=M;d<m;d++){
   int n=0;
   for(auto&chk:tests[d])n+=combine(d,chk);
   if(n){ok=false;install(d);}
   cerr<<nodes[d].count<<" "<<flush;
   assert(nodes[d].count);
  }
  cerr<<"ok "<<ok<<endl;
  if(ok){
   for(int d=1;d<m;d++)for(auto&w:nodes[d].rows){
    for(int p=0;p<K;p++){
     auto&f=w.s[p].masks;sort(f.begin(),f.end());
     for(int h:f)if(canonical(w.v,pack(p,h))){
      cout<<d;
      for(int x:w.v)cout<<" "<<x;
      cout<<" "<<p<<" "<<h<<"\n";
     }
    }
   }
   return 0;
  }
 }
 return 1;
}
~~~

#### `palette_check.cpp`

~~~cpp
// Standalone checker of palette.rows. No dependency on the generator.
// Compile with g++ -O3 -std=c++17 palette_check.cpp -o palette_check
// Run ./palette_check < palette.rows
#include <algorithm>
#include <array>
#include <cstdlib>
#include <iostream>
#include <map>
#include <set>
#include <utility>
#include <vector>
using namespace std;
[[noreturn]] void fail(){cerr<<"INVALID\n";exit(1);}
void check(bool x){if(!x)fail();}
using Load=array<int,8>;
using Perm=array<int,5>;
struct Sig{Load w; int stem,facts;};
struct Data{
 vector<Sig> reps;
 map<Load,set<pair<int,int>>> all;
} dataTable[44];
constexpr int FULL=1023;
int bit[5][5],outside[32];
int palette(int s){return s==8?0:(1<<(s%4))+(s>=4?16:0);}
int residue(int n){return n<16?n:n-16;}
int shape(int l,int r){
 int d=residue(l)+residue(r)+1;
 return l<16&&r<16&&d<16?d:16+d%28;
}
void init(){
 int b=1;
 for(int i=0;i<5;i++)for(int j=i+1;j<5;j++){
  bit[i][j]=bit[j][i]=b;
  for(int m=0;m<32;m++)if(!(m>>i&1)&&!(m>>j&1))outside[m]|=b;
  b*=2;
 }
 dataTable[0].all[Load{}].insert({8,FULL});
 int d;
 while(cin>>d){
  check(d>=1&&d<44);
  Load w{};int s=0,h=0;
  for(int&x:w){cin>>x;check(x>=-1&&x<=2);}
  cin>>s>>h;
  check(cin.good()&&s>=0&&s<8&&h>=0&&h<=FULL);
  int u=residue(d);while(d>=16&&u<16)u+=28;
  int sum=0;
  for(int i=0;i<4;i++){
   int a=u/4+w[i],b=u/14+w[i+4];
   check(a>=b&&b>=0);
   if(i==s%4)check((s>=4?b:a-b)>0);
   sum+=a;
  }
  check(sum==u);
  auto&t=dataTable[d];
  t.reps.push_back({w,s,FULL^h});
  Perm p{0,1,2,3,4};
  do{
   Load a{};int facts=0;
   for(int i=0;i<4;i++){
    a[p[i]]=w[i];a[p[i]+4]=w[i+4];
    for(int j=i+1;j<5;j++)if(!(h&bit[i][j]))facts|=bit[p[i]][p[j]];
   }
   t.all[a].insert({p[s%4]+(s>=4?4:0),facts});
  }while(next_permutation(p.begin(),p.begin()+4));
 }
 check(cin.eof());
}
// Acquired pairs at the parent. A full child is available as soon
// as the parent knows every pair outside its stem.
int closure(int facts,int A,int f,int B,int g){
 for(;;){
  int old=facts;
  for(auto [P,have]:{pair{A,f},pair{B,g}}){
   if((facts&outside[P])==outside[P])have=FULL;
   for(int i=0;i<5;i++)for(int j=i+1;j<5;j++){
    if(!(bit[i][j]&outside[P])||(facts&bit[i][j]))continue;
    int need=0;
    for(int a=0;a<5;a++)if(P>>a&1)need|=bit[i][a]|bit[j][a];
    if((facts&have&need)==need)facts|=bit[i][j];
   }
  }
  if(old==facts)return facts;
 }
}
bool possible(Sig p,int l,int r){
 int P=palette(p.stem);
 // Residual sum needed from the two children.
 Load goal=p.w;
 goal[p.stem%4]--;
 if(p.stem>=4)goal[p.stem]--;
 int x=residue(l),y=residue(r);
 for(int i=0;i<8;i++){
  int k=i<4?4:14;goal[i]+=(x+y+1)/k-x/k-y/k;
 }
 auto*L=&dataTable[l].all;auto*R=&dataTable[r].all;
 if(L->size()>R->size())swap(L,R);
 for(const auto&[u,S]:*L){
  Load v;
  for(int j=0;j<8;j++)v[j]=goal[j]-u[j];
  auto it=R->find(v);if(it==R->end())continue;
  for(auto [a,f]:S){
   int A=palette(a);if(P&A)continue;
   for(auto [b,g]:it->second){
    int B=palette(b);if(B&(P|A))continue;
    int start=(f&outside[A])|(g&outside[B]);
    int got=closure(start,A,f,B,g);
    if((got&p.facts)==p.facts&&closure(start|outside[P],A,f,B,g)==FULL)return true;
   }
  }
 }
 return false;
}
int ceildiv(int x,int q){return (x+q-1)/q;}
bool schedule(const Load&w,int q,int a,int t){
 int m=4*q+a,extra=ceildiv(t*a,q);
 for(int f=0;f<=extra;f++){
  int space=f,load=0;
  for(int i=0;i<4;i++){
   int b=m/4+w[i],h=m/14+w[4+i];
   int p=max(t,ceildiv(t*b-f*h,q));
   int overflow=max(0,t*b-q*p);
   check(overflow<=f*h);
   space+=p-t;load+=overflow;
  }
  if(space<=extra&&load<=q*f)return true;
 }
 return false;
}
int main(){
 init();
 int reps=0,expanded=0,tests=0;
 for(auto&t:dataTable){
  check(!t.all.empty());
  reps+=t.reps.size();
  for(auto&z:t.all)expanded+=z.second.size();
 }
 cout<<reps<<" representatives, "<<expanded<<" expanded including leaf"<<endl;
 for(int l=0;l<44;l++)for(int r=l;r<44;r++){
  int d=shape(l,r);
  for(auto p:dataTable[d].reps){
   tests++;
   if(!possible(p,l,r)){
    cerr<<"No witnesses for parent "<<d<<", children "<<l<<","<<r<<"\n";
    fail();
   }
  }
 }
 cout<<tests<<" representative/split checks passed"<<endl;
 for(int e=0;e<28;e++){
  bool ok=false;
  for(auto p:dataTable[16+e].reps){
   bool good=true;
   for(int i=0;i<4;i++)
    good=good&&(p.w[i]==0||p.w[i]==1)&&p.w[4+i]>=0;
   ok=ok||good;
  }
  check(ok);
 }
 cout<<"Balanced loads for every residue verified"<<endl;
 int active=0,skipped=0;
 for(int q=2;q<=54;q++)for(int a=q/3+1;a<q;a++)for(int t=1;t<q;t++){
  if(t*a>(t-1)*q){skipped++;continue;}
  int m=4*q+a;check(m>=16);
  bool ok=false;
  for(auto p:dataTable[16+m%28].reps)if(schedule(p.w,q,a,t)){ok=true;break;}
  if(!ok){cerr<<"Missing schedule "<<q<<" "<<a<<" "<<t<<"\n";fail();}
  active++;
 }
 cout<<active<<" schedules passed, "<<skipped<<" direct insertions"<<endl;
 cout<<"VERIFIED"<<endl;
}
~~~

## 7. A sharp simultaneous threshold at small capacities

Here and below the threshold is the least leaf count **from which all larger sizes** attain the bound for every tree and every order simultaneously.

**Theorem.** For $4\le r\le7$ the simultaneous threshold is $3r+1$. For $r=3$ the simultaneous threshold is nine and the ordinary threshold is eight. For $r=2$ a split at each internal edge repeated $t$ times is optimal at every size.

**Necessity for $r\ge4$.** The ordinary snowflake obstruction already suffices. Here is the argument for completeness. Join three degree-three arm vertices to a central vertex. From each arm grow two branches, each with at least two leaves. This is possible at $n=3r$ since $3r\ge12$. To reach $K=3$ at order one, each of the three characters must distinguish exactly $q$ internal edges and together partition all $3q$ internal edges. By Section 2 these distinguished edges exhaust the boundaries in any connected extension of that character. They form a matching. Indeed if a boundary endpoint lies in a state hull, both other directions must lead to that state's leaves. Thus each character is exactly the cut character of its color in a proper three-edge coloring.

Name the arms by the colors of their edges to the center. Regard the six intact rooted branches as six terminals. At color A the two terminals on arm A are joined in one state. On each other arm exactly one terminal is uncut from that arm at A. These two are joined in a second state through the center. The other two terminals are separate. This describes the states at the roots of the branches, since an edge cut in one color is uncut in the others. Over the three colors the three cross-arm pairs are disjoint and cover the six terminals. Regroup the six branches as cherries of these cross-arm pairs about a new center. For each color its cross-arm pair occupies a single cherry. The two terminals from its original arm sit in the other two cherries and are joined through the new center, disjoint from that first cherry. The two remaining terminals stay separate. Keep every state extension inside each original branch unchanged. This realizes all three characters on a different binary tree. Hence equality fails at $3r$ already at order one.

**Three states.** At eight leaves choose a tree whose internal tree has a degree-three vertex. At order two the formula gives five positions. Every distinguished edge is part of a matching for its column, even without saturation. Thus the three incident edges require at least six positions, a contradiction. At nine leaves there are six internal edges. Color them properly with three colors by working away from a root. Balance the loads to $(2,2,2)$ by the alternating-path exchange below. Apply Section 4 with three colors and three pair facts. Of the seven internal vertices at most two have internal degree three by degree counting. All others have all facts from leaves. At an isolated degree-three vertex the three neighboring tips transfer all three facts. For adjacent degree-three vertices with common edge of color A, the B and C directions supply AC and AB to both ends. The bridge across A supplies BC. Fullness proves definition. Repeating the three columns gives the bound at every order. For ten leaves and above use the reduction below. For order one the same three-color proof works at eight leaves with loads $(2,2,1)$. At seven leaves an internal three-arm star needs three positions instead of two. This proves the ordinary threshold as well.

**Reducing the base.** For $2\le q\le6$ Section 6 supplies $m\ge4q$. Equivalently one can use the last finite check in Section 5. It remains to cover $m=3q+a$, $1\le a<q$. The four balanced groups of Section 4 all have size at most $q$, giving the optimal four positions at order one. For order $j\le q$ the target is $3j+\lceil ja/q\rceil$. Concatenate earlier lists if $j=u+v$ with the two ceiling terms adding without loss. It suffices to reach order $q$, since each additional block of order $q$ costs exactly $m$ positions. The following table lists the additional orders certified directly. Entries in a row correspond to successive $a=1,\ldots,q-1$.

| $q$ | $a=1$ | $a=2$ | $a=3$ | $a=4$ | $a=5$ |
|---|---|---|---|---|---|
|2|2|||||
|3|2,3|3||||
|4|2,3,4|2|4|||
|5|2,3,4,5|2,5|3,5|5||
|6|2,3,4,5,6|2,3|2|3|6|

For example at $q=5,a=3$ use $1+1$ for order two, $1+3$ for order four and certify orders three and five directly. The replay below checks every decomposition.

**Direct certificates.** Let $H$ be the tree on $m+1$ internal vertices, of maximum degree three. Conversely every such tree is possible after attaching $3-\deg_H(v)$ leaves at each $v$. Relabelling is immaterial. An edge $e$ receives a set $P_e$ of exactly $j$ distinct indices among $K=\lceil mj/q\rceil$. Incident edges have disjoint sets. For each index $i$ cut all edges carrying $i$ to obtain the column. No index may occur on more than $q$ edges. As the cuts for one index form a matching, every component has at least two leaves.

Here is a sufficient test independent of how the sets were found. Fix $e$. For each $i\in P_e$, consider the two distinct states of column $i$ at the endpoints of $e$. On any tree satisfying that column, these states can be separated by an edge whose split is a union of whole states on each side. To see this, extend the disjoint hulls to connected regions and take a boundary edge on their joining path. For each such split $S$ other than the true split of $e$, form its blocker set $B(S)$ of columns having **at least two** states each meeting both sides of $S$. No tree displaying $S$ satisfies any of those columns, as each crossing state must contain both ends of the separating edge in its hull.

For each $i\in P_e$ the options are the singleton $\{i\}$ and all the sets $B(S)$ just described. A rival missing the true split of $e$ would have to violate a union of one option from every such $i$, since it either violates $i$ itself or displays an alternative split. If all these unions have size at least $j$, fewer than $j$ violations force the true split. Check every internal edge this way. All internal splits of a binary tree determine it among phylogenetic trees. For instance root at a fixed leaf and recover the inclusion hierarchy of all clusters on the other leaves. No further internal splits fit. This proves protection. Failure of the test alone would be inconclusive.

**Search and independent replay.** The generator roots $H$ at a centroid and forms unordered child tuples canonically. Every tree has a centroid, by walking toward any component containing more than half the vertices. If an edge halves the size, choose one order of its two planted halves. For each shape, fill the $P_e$ top down, using at least $3j$ indices so a choice always exists. Balance the loads by exchanging a most used and a least used index on a path with one extra use of the former. Edges carrying both indices are isolated from this exchange. All others using either index form alternating paths, so such a path exists whenever the loads differ by at least two. Each exchange decreases the sum of squared loads, and at termination the largest load is at most $\lceil mj/K\rceil\le q$. The seed affects only the search for a witness. Each accepted witness is checked directly.

The second checker rebuilds the components using disjoint sets and propagates minimal possible unions of blockers as antichains instead of a depth-first search. It also checks the load and matching conditions. A separate shape check canonicalizes at the center by leaf peeling and compares the distinct count to tree dissymmetry. Explicitly let $B$ count nonempty planted trees by vertices. Then $B=x(1+B+(B^2+B(x^2))/2)$. Vertex-rooted trees add the term $x(B^3+3B B(x^2)+2B(x^3))/6$ to $B$. Add unordered edge-rooted trees $(B^2+B(x^2))/2$ and subtract directed-edge-rooted trees $B^2$ to get the unrooted count. The identity follows by orienting the path from a distinguished noncentral vertex or edge toward the center. Each vertex root off the center gives the first edge directed toward the center, and an edge root off the center gives that edge directed away from the center. If the center is an edge, its two endpoint roots account for the two orientations there. In all cases one central root remains.

For the six-state case the nine files contain 142,357 certificates and 2,551,835 internal edge checks. The two checkers inspect the same witnesses. These are separate local implementations. Neither is a nonauthor sign-off.

**Negative controls.** In the six-state calculation a search using only local pair propagation left unresolved cases. The split test recovers sufficient certificates for all shapes, without taking the unresolved cases as evidence against equality. A change to the indices on a 16-edge example that preserves the loads and matching condition can invalidate the split test. The rejection only concerns the certificate.

## 8. Sharp thresholds when the order is fixed

For $4\le r\le7$ and each fixed integer $t\ge2$, the least leaf count from which **every** larger size and every binary tree attain the counting bound at that order is
$$
 N_r(t)=3r+1-\left\lceil\frac{r-1}{t}\right\rceil .
$$
In particular $N_6(2)=16$, $N_6(3)=N_6(4)=17$, and $N_6(t)=18$ for $t\ge5$. At $18$ leaves even a snowflake therefore attains the bound at every order except one. Here $q=r-1$ and $m=n-3$ as before. Lists are indexed, so equal characters may occur at different positions.

**Necessity.** The distinguished edges of *any* one character form a matching, even without saturation of capacity. If an internal vertex lies in a state hull it has at least two directions leading to leaves of that state. Neither direction can start with a distinguished edge. A degree-three vertex of the internal tree therefore requires at least $3t$ positions, by contracting each of its three incident edges in turn. At the predecessor of $N_r(t)$ we have $m=3q-\lceil q/t\rceil$, so $\lceil tm/q\rceil\le3t-1$. A subcubic internal tree with a degree-three vertex exists there, for example by subdividing a three-arm star until it has $m$ edges.

**Sufficiency.** Section 7 covers $n\ge3r+1$. The additional computation below treats $m=3q$ at orders two and three. It gives $3t$ positions, all obtained by cutting only internal edges. Concatenate blocks since every integer $t\ge2$ is a sum of twos and threes. A rival incurs the sum of its violations in the blocks, hence incurs at least the sum of their orders.

If $N_r(t)\le n<3r$, then $3q-q/t<m<3q$ and the bound remains $3t$. Replace $3r-n$ distinct leaves by cherries, retaining the original labels and adding one new label in each. There are enough original leaves since $3r-n\le q-1$. Apply the construction at $3r$ and delete the new labels. Within each cherry the two leaves agree in every position. A competing tree on the original labels would extend by the same cherry replacements, which preserve every satisfied character by giving the new leaf the state of its twin. Indeed the new short pendant branch is disjoint from all other state hulls. The extension remains a rival since restriction recovers the original competitor. Thus the restricted list protects at the same order.

### The finite check at $m=3q$

We extend the split test of Section 7. Give each internal edge a palette of $t$ positions among $3t$, disjoint at incident edges, with each position occurring on $q$ edges. A position cuts a matching, giving $q+1$ states. Consider each deletion of exactly $t-1$ positions. Smaller deletions leave at least as many constraints. Maintain a set of true internal splits forced in every competing tree satisfying all survivors. Start with the empty set.

Fix an edge $e$ and a surviving position carried by $e$. Any such competitor must separate the two endpoint states by a split grouping whole states of that position, by extending the disjoint state hulls to connected regions and taking a boundary on their joining path. One choice is the true split. Reject every other choice that cuts two states of a surviving position **or crosses an already forced split**. Both exclusions are necessary since tree splits are pairwise compatible. If no alternative remains, force the true split. Iterate. For every listed instance all $m$ splits are forced, determining the original tree. The test is sufficient. A stalled iteration proves nothing about other certificates.

The first listing generates shapes by centroid and balances the random initial assignments by alternating paths as in Section 7. It checks each resulting list using this strengthened rule. Only successful witnesses are emitted. The second listing is a separate deterministic check. It generates the shape set by adding one vertex in every possible position of degree below three, up to isomorphism. This is exhaustive because every tree with at least two vertices has a terminal vertex that can be removed. To canonicalize, encode a rooted vertex by an opening bit 1, the sorted child codes and a closing bit 0. The minimum code over all roots is an unrooted invariant separating isomorphism classes, since the balanced brackets uniquely recover the rooted tree. At most 19 vertices use at most 38 bits.

A witness line gives the parenthesized internal tree, followed in preorder by one decimal palette bitmask per nonroot vertex for the edge to its parent. The second listing recomputes states and true splits by graph traversals. For each column it enumerates all nonempty unions of states on the side missing the first leaf. It represents the six or 36 deletion patterns simultaneously as bits and applies the forcing rule in synchronous rounds. The number of triples consisting of capacity, order and shape tested is 53,116, comprising 1,115,436 deletion tests. Among these 53,116 certificates, 18,717 needed more than one synchronous round. The peak was three rounds.

| $q$ | Shapes per order | Order-two deletions | Order-three deletions | Multiple rounds at order two | Multiple rounds at order three |
|---|---|---|---|---|---|
|3|37|222|1,332|4|3|
|4|265|1,590|9,540|51|48|
|5|2,410|14,460|86,760|704|633|
|6|23,846|143,076|858,456|8,882|8,392|

**Negative control.** At $q=3,t=2$ consider the shape with a center, three arm vertices and six terminal vertices. Repeating any proper balanced three-coloring twice leaves the rival in Section 7. Inserting the following row in place of that shape in the first output file causes the checker to reject while preserving palette sizes, matching, capacities and shapes.

~~~text
((()())(()())(()())) 3 12 48 12 3 48 48 3 12
~~~

**Replay.** Save the two C++17 listings below using their indicated filenames. Leave assertions enabled.

~~~sh
set -e
g++ -std=c++17 -O3 Border.cpp -o Border
g++ -std=c++17 -O3 VerifyBorder.cpp -o VerifyBorder
for q in 3 4 5 6
do
  for t in 2 3
  do
    ./Border "$q" "$t" > "$q-$t.rows"
    ./VerifyBorder "$q" "$t" < "$q-$t.rows"
  done
done
~~~

These are local computational certificates with mathematical arguments. This extension concerns the fixed-order indexed problem. It gives no new formalization or independent nonauthor sign-off on the ordinary desk question.

### Border.cpp

~~~cpp
// Fixed-order thresholds. C++17, leave assertions enabled.
// Generate direct witnesses and test forced-split closure on every erasure.
// Example: ./Border 5 3 > 5-3.rows
#include <algorithm>
#include <cassert>
#include <cstdint>
#include <iostream>
#include <random>
#include <string>
#include <vector>
using namespace std;
using M=uint32_t;
int weight(M a){return __builtin_popcount(a);}
M bit(int i){return M(1)<<i;}

vector<string> shapes(int m){
 vector<vector<string>> planted(m+1);
 planted[0]={""};
 int cap=(m+1)/2;
 for(int d=1;d<=cap;++d)for(int i=0;i*2<d;++i){
  int j=d-1-i;
  for(auto &a:planted[i])for(auto &b:planted[j])
   if(i!=j||a<=b)planted[d].push_back("("+a+b+")");
 }
 vector<string> result;
 for(int i=0;3*i<=m;++i)for(int j=i;2*j<=m-i;++j){
  int h=m-i-j;
  if(h>cap)continue;
  for(auto &a:planted[i])for(auto &b:planted[j])for(auto &c:planted[h]){
   if((i==j&&a>b)||(j==h&&b>c))continue;
   if(2*h==m+1&&"("+a+b+")">c)continue;
   result.push_back("("+a+b+c+")");
  }
 }
 return result;
}

struct Tree{
 int m,k,t,q;
 int up[24],deg[24]{},used[24][10]{},load[10]{};
 M P[24]{},leaf[24],side[24];
 Tree(int capacity,int order,const string& code):
   m(3*capacity),k(3*order),t(order),q(capacity){
  int v=-1,n=0;
  for(char c:code)if(c=='('){
   if(v>=0){deg[v]++;deg[n]++;}
   up[n]=v;v=n++;
  }else v=up[v];
  assert(n==m+1&&v==-1);
  int offset=0;
  for(int i=0;i<n;++i){
   int d=3-deg[i];assert(d>=0);
   side[i]=leaf[i]=(bit(d)-1)<<offset;
   offset+=d;
  }
  assert(offset==m+3);
  for(int i=m;i>0;--i)side[up[i]]|=side[i];
 }
 void add(int e,int i){
  assert(!used[e][i]&&!used[up[e]][i]);
  used[e][i]=used[up[e]][i]=e;
  P[e]|=bit(i);++load[i];
 }
 void remove(int e,int i){
  used[e][i]=used[up[e]][i]=0;
  P[e]^=bit(i);--load[i];
 }
 void color(mt19937& rng){
  for(int e=1;e<=m;++e)for(int i=0;i<k;++i)if(P[e]&bit(i))remove(e,i);
  for(int e=1;e<=m;++e)for(int j=0;j<t;++j){
   int choices[10],count=0;
   for(int i=0;i<k;++i)if(!used[up[e]][i])choices[count++]=i;
   assert(count);add(e,choices[rng()%count]);
  }
  while(true){
   int a=max_element(load,load+k)-load,b=min_element(load,load+k)-load;
   if(load[a]==load[b])return;
   bool fixed=false;
   for(int s=0;s<=m;++s)if(used[s][a]&&!used[s][b]){
    vector<int> path;
    for(int v=s,c=a;used[v][c];c^=a^b){
     int e=used[v][c];path.push_back(e);v^=e^up[e];
    }
    if(path.size()%2==0)continue;
    int c=a;
    for(int e:path){remove(e,c);c^=a^b;}
    c=b;
    for(int e:path){add(e,c);c^=a^b;}
    fixed=true;break;
   }
   assert(fixed);
  }
 }
 bool forced(){
  M region[10][24],states[10][7],all=bit(m+3)-1;
  for(int c=0;c<k;++c){
   assert(load[c]==q);
   copy(leaf,leaf+m+1,region[c]);
   for(int v=m;v>0;--v)if(!(P[v]&bit(c)))region[c][up[v]]|=region[c][v];
   int count=0;
   for(int v=0;v<=m;++v){
    if(!v||(P[v]&bit(c))){
     assert(count<=q&&weight(region[c][v])>=2);
     states[c][count++]=region[c][v];
    }else region[c][v]=region[c][up[v]];
   }
   assert(count==q+1);
  }
  struct Test{M blockers,crossings;};
  vector<Test> alt[24][10];
  for(int e=1;e<=m;++e){
   assert(weight(P[e])==t);
   for(int c=0;c<k;++c)if(P[e]&bit(c)){
    M a=region[c][e],b=region[c][up[e]],cuts[32]={a};
    int size=1,truth=0;
    for(int i=0;i<=q;++i)if(states[c][i]!=a&&states[c][i]!=b){
     for(int j=0;j<size;++j)cuts[j+size]=cuts[j]|states[c][i];
     size*=2;
    }
    assert(size==1<<(q-1));
    for(int j=0;j<size;++j){
     M s=cuts[j],B=0,C=0;
     if(s==side[e]){++truth;continue;}
     for(int u=0;u<k;++u){
      int count=0;
      for(int d=0;d<=q;++d)if((s&states[u][d])&&(~s&states[u][d]))++count;
      if(count>=2)B|=bit(u);
     }
     if(weight(B)>=t)continue;
     for(int f=1;f<=m;++f){
      M w=side[f];
      if((s&w)&&(s&~w)&&(w&~s)&&(all&~(s|w)))C|=bit(f);
     }
     assert(C);
     alt[e][c].push_back({B,C});
    }
    assert(truth==1);
   }
  }
  for(M lost=0;lost<bit(k);++lost)if(weight(lost)==t-1){
   M known=0;
   while(weight(known)<m){
    M prev=known;
    for(int e=1;e<=m;++e)if(!(known&bit(e))){
     for(int c=0;c<k;++c)if(P[e]&~lost&bit(c)){
      bool clear=true;
      for(auto z:alt[e][c])if(!(z.blockers&~lost)&&!(z.crossings&known)){
       clear=false;break;
      }
      if(clear){known|=bit(e);break;}
     }
    }
    if(prev==known)return false;
   }
  }
  return true;
 }
};

int main(int argc,char**argv){
 assert(argc==3);
 int q=stoi(argv[1]),t=stoi(argv[2]);
 assert(3<=q&&q<=6&&(t==2||t==3));
 mt19937 rng(278932);
 int peak=0,count=0,trials=0;
 for(const auto &s:shapes(3*q)){
  Tree x(q,t,s);
  int j=0;
  do{
   if(++j>100){cerr<<"INCONCLUSIVE "<<s<<'\n';return 1;}
   ++trials;x.color(rng);
  }while(!x.forced());
  ++count;peak=max(peak,j);
  cout<<s;
  for(int e=1;e<=x.m;++e)cout<<' '<<x.P[e];
  cout<<'\n';
 }
 cerr<<q<<' '<<t<<" shapes "<<count<<" trials "<<trials<<" max "<<peak<<'\n';
}
~~~

### VerifyBorder.cpp

~~~cpp
// VerifyBorder.cpp. Independent replay by direct leaf growth and
// simultaneous erasure propagation. Example: ./VerifyBorder 5 3 < 5-3.rows
#include <algorithm>
#include <cstdint>
#include <iostream>
#include <map>
#include <set>
#include <sstream>
#include <stdexcept>
#include <string>
#include <vector>
using namespace std;
using U=uint64_t;
U flag(int i){return U(1)<<i;}
void check(bool p){if(!p)throw runtime_error("invalid certificate");}

struct Graph{
 int n=1,len[20]{},adj[20][3]{};
 void append(int p){
  check(0<=p&&p<n&&n<20&&len[p]<3);
  adj[p][len[p]++]=n;adj[n][len[n]++]=p;++n;
 }
 U key(int v,int prev) const{
  U a[3]{};int k=0;
  for(int i=0;i<len[v];++i)if(adj[v][i]!=prev)a[k++]=key(adj[v][i],v);
  for(int i=0;i<k;++i)for(int j=0;j<i;++j)if(a[i]<a[j])swap(a[i],a[j]);
  U z=1;
  for(int i=0;i<k;++i)z=(z<<(64-__builtin_clzll(a[i])))|a[i];
  return z<<1;
 }
 U canon() const{
  U best=~U(0);
  for(int v=0;v<n;++v)best=min(best,key(v,-1));
  return best;
 }
};

set<U> allShapes(int n){
 map<U,Graph> previous{{2,Graph{}}};
 for(int d=1;d<n;++d){
  map<U,Graph> grown;
  for(auto &[code,g]:previous)for(int v=0;v<d;++v)if(g.len[v]<3){
   Graph y=g;y.append(v);grown.emplace(y.canon(),y);
  }
  previous.swap(grown);
 }
 set<U> result;
 for(auto &item:previous)result.insert(item.first);
 return result;
}

struct Checker{
 int q,t,m,k,total=0;
 U all,X,live[9]{},waves=0,late=0;
 Checker(int q0,int t0):q(q0),t(t0),m(3*q0),k(3*t0){
  for(int s=0;s<(1<<k);++s)if(__builtin_popcount(s)==t-1){
   for(int i=0;i<k;++i)if(!(s>>i&1))live[i]|=flag(total);
   ++total;
  }
  all=flag(total)-1;X=flag(m+3)-1;
 }
 U audit(string line){
  istringstream input(line);
  string text;check(bool(input>>text)&&text.size()==size_t(2*(m+1))&&text[0]=='(');
  Graph g;
  vector<int> path{0},par{-1};
  for(size_t h=1;h<text.size();++h){
   check(!path.empty());
   if(text[h]=='('){
    par.push_back(path.back());g.append(path.back());path.push_back(g.n-1);
   }else{check(text[h]==')');path.pop_back();}
  }
  check(path.empty()&&g.n==m+1);
  vector<int> paints(m+1,0),used(m+1,0),loads(k,0);
  for(int i=1;i<=m;++i){
   int a;check(bool(input>>a)&&a>0&&a<(1<<k)&&__builtin_popcount(a)==t);
   paints[i]=a;
   for(int v:{i,par[i]}){check(!(a&used[v]));used[v]|=a;}
   for(int j=0;j<k;++j)loads[j]+=(a>>j)&1;
  }
  string extra;check(!(input>>extra));
  for(int v:loads)check(v==q);
  vector<U> leaf(g.n,0);int pos=0;
  for(int v=0;v<g.n;++v)for(int i=g.len[v];i<3;++i)leaf[v]|=flag(pos++);
  check(pos==m+3);
  auto flood=[&](int root,int skip,int col){
   vector<int> todo{root};
   U visited=0,res=0;
   while(!todo.empty()){
    int v=todo.back();todo.pop_back();
    if(visited&flag(v))continue;
    visited|=flag(v);res|=leaf[v];
    for(int j=0;j<g.len[v];++j){
     int w=g.adj[v][j],e=max(v,w);
     if(e!=skip&&!(paints[e]&col))todo.push_back(w);
    }
   }
   return res;
  };
  U target[20]{},at[9][20]{};
  set<U> groups[9];
  for(int v=1;v<=m;++v)target[v]=flood(v,v,0);
  for(int c=0;c<k;++c){
   for(int v=0;v<=m;++v)groups[c].insert(at[c][v]=flood(v,0,1<<c));
   check(int(groups[c].size())==q+1);
  }
  // All nontrivial whole-state cuts in this column, one orientation.
  struct Option{U side,possible,forbidden;};
  vector<Option> options[9];
  for(int c=0;c<k;++c){
   vector<U> unions{0};
   for(U state:groups[c])if(!(state&1)){
    int size=unions.size();
    for(int j=0;j<size;++j)unions.push_back(state|unions[j]);
   }
   for(U z:unions)if(z){
    U possible=live[c],bad=0;
    for(int d=0;d<k;++d){
     int crosses=0;
     for(U state:groups[d])if((state&z)&&(state&~z))++crosses;
     if(crosses>=2)possible&=~live[d];
    }
    if(!possible)continue;
    for(int e=1;e<=m;++e){
     U y=target[e];
     if((z&y)&&(z&~y)&&(y&~z)&&((z|y)!=X))bad|=flag(e);
    }
    options[c].push_back({z,possible,bad});
   }
  }
  // unknown[e] is the mask of erasures under which edge e is unresolved.
  vector<U> unknown(g.n,all);unknown[0]=0;
  for(int pass=0;;++pass){
   vector<U> after=unknown;
   for(int c=0;c<k;++c){
    U alt[20]{};
    for(auto p:options[c]){
     U usable=p.possible;
     for(U v=p.forbidden;v;v&=v-1)usable&=unknown[__builtin_ctzll(v)];
     if(!usable)continue;
     for(int e=1;e<=m;++e)if(paints[e]>>c&1){
      if(p.side==target[e]||p.side==(X^target[e]))continue;
      if(bool(at[c][e]&p.side)!=bool(at[c][par[e]]&p.side))alt[e]|=usable;
     }
    }
    for(int e=1;e<=m;++e)if(paints[e]>>c&1)after[e]&=alt[e]|~live[c];
   }
   check(unknown!=after);
   unknown.swap(after);
   if(*max_element(unknown.begin(),unknown.end())==0){
    waves=max(waves,U(pass+1));late+=(pass>0);break;
   }
  }
  return g.canon();
 }
};

int main(int argc,char**argv){
 try{
  check(argc==3);
  int q=stoi(argv[1]),t=stoi(argv[2]);check(3<=q&&q<=6&&2<=t&&t<=3);
  auto missing=allShapes(3*q+1);size_t count=missing.size();
  Checker checkrow(q,t);
  string line;
  while(getline(cin,line))check(missing.erase(checkrow.audit(line))==1);
  check(cin.eof()&&missing.empty());
  cout<<q<<' '<<t<<" PASS "<<count<<" shapes, "<<count*checkrow.total
      <<" erasures, "<<checkrow.late<<" needing multiple passes, peak "<<checkrow.waves<<'\n';
 }catch(const exception &e){cerr<<"REJECT "<<e.what()<<'\n';return 1;}
}
~~~

## Appendix A. Replaying Sections 4 and 5

Save each listing under its heading. Run in an empty directory under Python 3.12 and a C++17 compiler, leaving assertions on. The first program generates the finite candidates. The Python checker reads those candidates and verifies their local obligations. No optimality, convergence or correctness of the search itself is assumed. Different unordered-map iteration orders may reorder generated rows.

~~~sh
set -e
g++ -O3 -std=c++17 fourth.cpp -o fourth
./fourth 10 2> fourth10.rows
python3 -B closure.py
python3 -B positive.py
~~~

The final lines should report 94,094 local checks and coverage through $q=6$. Section 6 has its own two listings and checks.

#### `fourth.cpp`

~~~cpp
// Universal proper edge-colouring profiles, with closure under two load increments.
#include <algorithm>
#include <iostream>
#include <array>
#include <vector>
#include <tuple>
#include <cassert>
#include <unordered_map>
#include <cstdint>
using namespace std;
using U=uint64_t;
int star[4],pairbit[4][4],xv[6],yv[6];
int cap=12; // branch threshold 
int lsum[4]={1,256,65536,16777216};
int E=1+256+65536+16777216,D=3*E+1;
int ix(int c,int h){return 64*c+h;}
int color(int i){return i>>6;}
int missing(int i){return i&63;}
U bit(int j){return U(1)<<j;}
int close(int H,int i,int j){
 for(;;){
  int old=H;
  for(int k:{i,j}){
   int c=color(k),K=missing(k);
   for(int t=0;t<6;t++){
    if(!(H>>t&1) || (star[c]>>t&1))continue;
    int m=pairbit[c][xv[t]]|pairbit[c][yv[t]];
    if((m&H)==0 && ((K&m)==0 || (H&~star[c])==0)) H&=~(1<<t);
   }
  }
  if(old==H)return H;
 }
}
U weaken[64]; // all supersets of a missing mask
U cert[257][257][4];
void setup(){
 int z=0;
 for(int i=0;i<4;i++)for(int j=i+1;j<4;j++){
  star[i]|=1<<z;star[j]|=1<<z;
  pairbit[i][j]=pairbit[j][i]=1<<z;
  xv[z]=i;yv[z]=j;z++;
 }
 for(int i=0;i<64;i++)for(int j=0;j<64;j++)if((j&i)==i)weaken[i]|=bit(j);
 for(int i=0;i<=256;i++)for(int j=0;j<=256;j++)for(int p=0;p<4;p++){
  int a=color(i),b=color(j);
  if(a==p||b==p||(a==b&&a<4))continue;
  if(a==4||b==4){cert[i][j][p]=~U(0);continue;}
  int h=(star[a]|missing(i))&(star[b]|missing(j));
  if(!close(h&star[p],i,j))cert[i][j][p]=weaken[close(h,i,j)];
 }
}
using T=unordered_map<int,array<U,4>>;
using X=vector<pair<int,int>>;
X edges(const T&t){
 X r;
 for(const auto& [w,p]:t)for(int j=0;j<4;j++){
  U rest=p[j];
  while(rest){
   int h=__builtin_ctzll(rest);
   r.emplace_back(w,ix(j,h));
   rest&=~weaken[h];
  }
 }
 return r;
}
void meet(T&a,const T&b,int shift=0){
 for(auto it=a.begin();it!=a.end();){
  auto jt=b.find(it->first+shift);U any=0;
  if(jt!=b.end())for(int j=0;j<4;j++) any|=(it->second[j]&=jt->second[j]);
  if(!any)it=a.erase(it);
  else it++;
 }
}
void unite(T&a,const T&b,int shift){
 for(auto& [k,q]:b){
  auto& t=a[k+shift];
  for(int j=0;j<4;j++) t[j]|=q[j];
 }
}
T possible(const vector<X>&A,int n){
 T result;
 for(int l=0;l<=(n-1)/2;l++){
  int r=n-1-l;T ways;
  for(auto [w,i]:A[l])for(auto [v,j]:A[r]){
   if(i<256&&color(i)==color(j))continue;
   for(int p=0;p<4;p++){
    U x=cert[i][j][p];
    if(x)ways[w+v+lsum[p]][p]|=x;
   }
  }
  if(l==0)result=move(ways);
  else meet(result,ways);
  if(result.empty())break;
 }
 return result;
}
bool member(const T& t,int w){
 return t.count(w)>0;
}
int target(int a,int b){return (a-b)+b*E;}
int main(int argc,char**argv){
 setup();
 if(argc>1)cap=atoi(argv[1]);
 const int M=cap,R=2*(M+13);
 assert(R<120);
 vector<T> G(R+1),B(R+1);
 vector<X>A(R+1);A[0]={{0,256}};
 for(int n=1;n<M+13;n++){
  G[n]=possible(A,n);A[n]=edges(G[n]);if(n>=M)B[n]=G[n];
 }
 for(int iter=1;;iter++){
  bool ok=true;
  for(int n=M;n<=R;n++){
   G[n]=B[n];
   if(n>=M+13)assert(G[n].empty());
   if(n>=M+4)unite(G[n],G[n-4],E);
   if(n>=M+13)unite(G[n],G[n-13],D);
   auto exact=possible(A,n);
   auto test=G[n];
   meet(test,exact);
   if(test!=G[n]){
    ok=false;
    // Forbid precisely those seeds implying a signature not produced on this size.
    for(int m=M;m<=min(M+12,n);m++)
     for(int k=0;m+13*k<=n;k++){
      int f=n-m-13*k;
      if(f%4==0)meet(B[m],exact,D*k+E*(f/4));
     }
   }
   A[n]=edges(G[n]);
  }
  cout<<"M="<<M<<" pass="<<iter<<" good="<<ok<<" seeds ";
  for(int m=M;m<M+13;m++)cout<<edges(B[m]).size()<<" ";
  cout<<endl;
  if(ok)break;
 }
 for(int n=1;n<=R;n++){
  for(int b=1;4*b<=n;b++){
   int a=n-3*b;
   if(a*3<=4*b&&!member(G[n],target(a,b)))cout<<"FAILED "<<a<<" "<<b<<"\n";
  }
 }
 for(int m=M;m<=M+12;m++)for(auto [w,c]:edges(B[m])){
  cerr<<m<<" "<<color(c)<<" "<<missing(c);
  for(int s:lsum)cerr<<" "<<((w/s)&255);
  cerr<<"\n";
 }
}
~~~

#### `positive.py`

~~~python
"""Check universal defining character sizes in the four-colour model.
Independent of mixed.py. Python >=3.9. Use python3 positive.py, no -O."""
from functools import cache
from itertools import combinations, permutations, product

colors = range(4)
allpairs = frozenset(frozenset(e) for e in combinations(colors,2))
away = {c:frozenset(e for e in allpairs if c not in e) for c in colors}

@cache
def attach(i,X,j,Y,p=0):
    # A vertex adjacent to a labelled tip.
    if i is None or j is None: return allpairs
    assert i!=j and i!=p and j!=p
    def extend(F):
        F=set(F)
        while True:
            n=len(F)
            for c,K in ((i,X),(j,Y)):
                F.update(K & away[c])
                below=allpairs if away[c]<=F else K
                joint={x for e in F & below if c in e for x in e if x!=c}
                F.update(frozenset(e) for e in combinations(joint,2))
            if n==len(F):return frozenset(F)
    if extend(away[p]) != allpairs:return None
    return extend(())

def insert(H,K):
    if any(K<=L for L in H):return
    H.difference_update([L for L in H if L<K])
    H.add(K)

def forced(M,cap,details=False):
    # Given each choice of the smaller child size, keep only maximal sets of
    # provable positive facts. Intersect across choices, with witnesses allowed
    # to depend on the split. Include every permutation of each proven profile.
    A={0:{(None,(0,0,0,0),allpairs)}}
    profiles={}
    for m in range(1,M+1):
        good=None
        for left in range((m+1)//2):
            right=m-left-1
            options={}
            for i,U,X in A[left]:
                if i==0:continue
                for j,V,Y in A[right]:
                    if j==0 or (i is not None and i==j):continue
                    w=(1+U[0]+V[0],U[1]+V[1],U[2]+V[2],U[3]+V[3])
                    if max(w)>cap or (good is not None and w not in good):continue
                    R=attach(i,X,j,Y)
                    if R is not None:insert(options.setdefault(w,set()),R)
            if good is None:good=options
            else:
                keep={}
                for w,choices in options.items():
                    keep[w]=set()
                    for L,R in product(choices,good[w]):insert(keep[w],L&R)
                good=keep
        A[m]=set()
        for w,choices in good.items():
            for p in permutations(colors):
                W=tuple(w[p.index(i)] for i in colors)
                for K in choices:
                    Q=frozenset(frozenset(p[x] for x in e)for e in K)
                    A[m].add((p[0],W,Q))
        profiles[m]=sorted({tuple(sorted(w)) for i,w,X in A[m]})
        print(m,len(A[m]),len(profiles[m]),flush=True)
    return A if details else profiles

def ceiling(a,b):return -(-a//b)
def blocks(s,t,q):
    if s<q:return [tuple(range(s))]*t
    return [tuple(i%s for i in range(b,min(t*s,b+q)))for b in range(0,t*s,q)]
def verify(A,q):
    missing=[]
    for m in range(4*q,5*q):
        for t in range(1,q+1):
            if t==1:
                # Restore the last m-4q leaves from a balanced 4q-core.
                assert (q,)*4 in A[4*q] and m-4*q<=ceiling(m+3,4)
                continue
            if (m%q)*t>(t-1)*q:
                assert m%q>0 and (q,)*4 in A[4*q] and t*5==ceiling(m*t,q)
                continue
            for w in A[m]:
                if min(w)==0:continue
                B=[blocks(s,t,q)for s in w]
                if sum(map(len,B))==ceiling(m*t,q):
                    for s,G in zip(w,B):
                        assert all(len(set(g))==len(g)<=q and g for g in G)
                        assert all(sum(i in g for g in G)==t for i in range(s))
                    print('coverage',q,m,t,w,flush=True)
                    break
            else:missing.append((m,t))
    return missing
if __name__=='__main__':
    A=forced(29,10)
    for q in range(2,7):
        fail=verify(A,q)
        assert not fail,fail
    assert (4,4,4,4) not in A[17]
    print('PASS profiles and cyclic subsets q=2..6')
~~~

#### `closure.py`

~~~python
"""Independent checker of the two-increment closure. No C++ generator dependency except input data."""
from collections import defaultdict
from functools import cache
from itertools import combinations, permutations
from positive import allpairs, attach, forced, colors, insert
from pathlib import Path
import sys
P=list(map(frozenset,combinations(colors,2)))
def add(w,v):return tuple(a+b for a,b in zip(w,v))
def pairs(h):return frozenset(p for j,p in enumerate(P) if h>>j&1==0)
def read(path,base,steps):
    lim=max(map(sum,steps))
    cert=defaultdict(set)
    for line in Path(path).read_text().splitlines():
        n,p,h,*u=map(int,line.split())
        assert len(u)==4 and min(u)>=0 and sum(u)==n and 0<=p<4 and u[p]>=1 and 0<=h<64
        assert base<=n<base+lim
        cert[n].add((p,tuple(u),pairs(h)))
    assert cert
    return cert
def thin(A):
    g=defaultdict(set)
    for p,w,X in A:insert(g[p,w],X)
    return {(p,w,X)for (p,w),L in g.items()for X in L}
def index(A):
    g=defaultdict(list)
    for p,w,X in A:g[w].append((p,X))
    return g
def cycle(a):
    p,w,H=a
    result=set()
    for v in permutations((1,2,3)):
        s=(0,)+v
        W=tuple(w[s.index(i)]for i in colors)
        J=frozenset(frozenset(s[x]for x in e)for e in H)
        result.add((s[p],W,J))
    return result
def up(w,c):return tuple(x-(j==c) for j,x in enumerate(w))
def witness(c,w,H,L,R):
    K=up(w,c)
    for V,Y in L.items():
        U=(K[0]-V[0],K[1]-V[1],K[2]-V[2],K[3]-V[3])
        X=R.get(U)
        if not X:continue
        for i,Z in X:
            if i==c:continue
            for j,F in Y:
                if j==c or (i==j and i is not None):continue
                A=attach(i,Z,j,F,c)
                if A is not None and H<=A:return True
    return False
def run(path,base,steps):
    M=max(map(sum,steps))
    A=forced(base-1,base-1,True)
    I={n:index(a)for n,a in A.items()}
    C=read(path,base,steps)
    cases=0
    for n in range(base,2*(base+M)+1):
        for v in steps:
            m=n-sum(v)
            if m>=base:C[n].update((c,add(w,v),H) for c,w,H in A[m])
        A[n]=thin(C[n])
        rem=set(A[n])
        while rem:
            a=rem.pop()
            row=cycle(a)
            assert row<=A[n]
            rem-=row
            for l in range((n+1)//2):
                r=n-1-l
                assert witness(*a,I[l],I[r]),(n,a,l)
                cases+=1
        I[n]=index(A[n])
        print(n,len(A[n]),cases,flush=True)
    for b in range(1,len(I)):
        for a in range(b,b*4//3+1):
            n=a+3*b
            if n in I:assert (a,b,b,b)in I[n]
    for n in range(4,len(I)):
        b,h=divmod(n,4)
        assert (b+1,)*h+(b,)*(4-h) in I[n],n
    print('PASS universal seed closure',cases)
if __name__=='__main__':
    run('fourth10.rows',10,[(1,)*4,(4,3,3,3)])
~~~


## Appendix B. Replaying Section 7

The end-to-end driver checks the omitted ceiling decompositions and regenerates, verifies and then releases the intermediate file for each of 28 cases in turn. For a short example replace the final command by `python3 cases.py 3 10 2`. Use `python3 cases.py --table` to list the triples in order. Each certificate line has the same parenthesis and decimal bitmask format as Section 8. The large cases are intended for offline replay and may take considerably longer than a routine repository check. No sandbox timing claim is made for the full mathematical note.

~~~sh
set -e
for f in Direct shapes erasure
do
    g++ -O3 -std=c++17 "$f.cpp" -o "$f"
done
python3 -B cases.py
~~~

#### `cases.py`

~~~python
"""All small order decompositions for 3q < m < 4q. Python >= 3.9."""
from pathlib import Path
import subprocess as sp
import sys,hashlib
if not __debug__:raise RuntimeError('assertions required')
cases={2:[[2]],3:[[2,3],[3]],4:[[2,3,4],[2],[4]],5:[[2,3,4,5],[2,5],[3,5],[5]],6:[[2,3,4,5,6],[2,3],[2],[3],[6]]}
def grid():
    for q,Q in cases.items():
        assert len(Q)==q-1
        for a,orders in enumerate(Q,1):
            m=3*q+a
            cost=lambda j:(m*j+q-1)//q
            assert cost(1)==4 and cost(q)==m
            for j in range(2,q+1):
                if j in orders:yield q,m,j
                else:assert any(cost(i)+cost(j-i)==cost(j) for i in range(1,j))
def main():
    tasks=list(grid())
    assert len(tasks)==28
    if len(sys.argv)==2 and sys.argv[1]=='--table':
        for args in tasks:print(*args)
        return
    if len(sys.argv)==4:
        task=tuple(map(int,sys.argv[1:]))
        assert task in tasks
        tasks=[task]
    else:assert len(sys.argv)==1
    for q,m,j in tasks:
        path=Path('witness.rows')
        assert not path.exists()
        with path.open('xb') as f:sp.run(['./Direct',str(q),str(m),str(j),'dump'],stderr=f,check=True)
        with path.open('rb') as f:
            h=hashlib.sha256()
            for chunk in iter(lambda:f.read(2**20),b''):h.update(chunk)
        print(q,m,j,h.hexdigest(),flush=True)
        sp.run(['./shapes',str(path)],check=True)
        sp.run(['./erasure',str(m),str(q),str(j),str(path)],check=True)
        path.unlink()
    print('PASS direct cases',len(tasks))
if __name__=='__main__':main()
~~~

#### `Direct.cpp`

~~~cpp
// Defining binary trees after erasures. Run without -DNDEBUG.
#include <algorithm>
#include <vector>
#include <random>
#include <set>
#include <iostream>
#include <cassert>
#include <map>
#include <numeric>
#include <string>
#include <cstdint>
using namespace std;
const int N=32;
using Mask=uint32_t;
int pop(Mask v){return __builtin_popcount(v);}
int lo(Mask v){return __builtin_ctz(v);}
#define EACH(i,b) for(Mask _##i=(b),i=0;_##i&&((i=lo(_##i)),true);_##i&=_##i-1)
Mask bit(int i){return Mask(1)<<i;}
mt19937 rng(278932);
vector<string> B[N];
vector<string> trees(int m){
 int n=m+1;
 B[0]={""};
 for(int k=1;k<=n/2;k++){
  B[k].clear();
  for(int i=0;i*2<=k-1;i++)for(auto&x:B[i])for(auto&y:B[k-1-i]){
   if(x.size()==y.size()&&x>y)continue;
   B[k].push_back("("+x+y+")");
  }
 }
 vector<string> out;
 for(int i=0;i<=m/3;i++)for(int j=max(1,i);j<=(m-i)/2;j++){
  int k=m-i-j;
  if(k>n/2)continue;
  for(auto&x:B[i])for(auto&y:B[j])for(auto&z:B[k]){
   if((i==j&&x>y)||(j==k&&y>z))continue;
   if(2*k==n&&"("+x+y+")">z)continue;
   out.push_back("("+x+y+z+")");
  }
 }
 return out;
}
int m,q,t,k,deg[N],up[N],inc[N][3],load[N];
Mask P[N],used[N],ALL;

void parse(string code){
 int u=-1,r=-1;
 fill(deg,deg+N,0);
 for(char c:code){
  if(c==')'){u=up[u];continue;}
  ++r; up[r]=u;
  if(u!=-1){inc[u][deg[u]++]=r;inc[r][deg[r]++]=r;}
  u=r;
 }
 assert(u==-1&&r==m);
}
int other(int v,int e){return v^e^up[e];}
void build(){
 fill(used,used+N,0);fill(load,load+N,0);
 for(int e=1;e<=m;e++){
  int v=up[e];Mask avail=ALL^used[v],w=0;
  for(int j=0;j<t;j++){
   int r=rng()%pop(avail);Mask s=avail;
   while(r--)s&=s-1;
   int b=lo(s);w|=bit(b);avail^=bit(b);load[b]++;
  }
  used[e]=P[e]=w;used[v]|=w;
 }
 // Alternate two colours on a path with one more occurrence of the larger class.
 for(;;){
  int a=max_element(load,load+k)-load,b=min_element(load,load+k)-load;
  if(load[a]-load[b]<=1)break;
  Mask x=bit(a),y=bit(b);bool changed=false;
  for(int u=0;u<=m;u++)if((used[u]&(x|y))==x){
   int path[N],l=0,v=u;Mask s=x;
   while(used[v]&s){
    int e=0;for(int h=0;h<deg[v];h++)if(P[inc[v][h]]&s){e=inc[v][h];break;}
    assert(e);path[l++]=e;v=other(v,e);s^=x|y;
   }
   if(l%2){
    for(int h=0;h<l;h++)P[path[h]]^=x|y;
    used[u]^=x|y;used[v]^=x|y;load[a]--;load[b]++;changed=true;break;
   }
  }
  assert(changed);
 }
}
struct Force {
 using B=uint32_t;
 static constexpr int N=28;
 struct Row{B state[7];int count;};
 int m,k,t;B full;int parent[N],deg[N];B leaf[N],cut[N];Row group[N];
 struct Choices{int count;B x[33];};
 B erased;int failed;
 static int pop(B s){return __builtin_popcount(s);}
 static B one(int i){return B(1)<<i;}
 void tree(int M,int K,int T,const int*par){
  m=M;k=K;t=T;
  assert(m+3<N&&k<N&&t>=1&&t<=6);
  fill(deg,deg+m+1,0);
  for(int v=1;v<=m;v++){
   int a=parent[v]=par[v];assert(0<=a&&a<v);
   deg[v]++;deg[a]++;
  }
  int z=0;
  for(int v=0;v<=m;v++){
   int d=3-deg[v];assert(d>=0);leaf[v]=(one(d)-1)<<z;z+=d;cut[v]=leaf[v];
  }
  full=one(z)-1;assert(z==m+3);
  for(int v=m;v>0;v--)cut[parent[v]]|=cut[v];
 }
 bool witness(Choices *C,int n,B s){
  if(pop(s)>=t)return false;
  if(n==0){erased=s;return true;}
  const auto& c=C[n-1];
  for(int j=0;j<c.count;j++)if(witness(C,n-1,s|c.x[j]))return true;
  return false;
 }
 bool accepts(const B*p){
  int owner[N][N];B used[N]={},ban[N][64];
  for(int e=1;e<=m;e++){
   assert(pop(p[e])==t && p[e]<one(k));
   for(int v:{e,parent[e]}){assert(!(used[v]&p[e]));used[v]|=p[e];}
  }
  for(int i=0;i<k;i++){
   B a[N];copy(leaf,leaf+m+1,a);
   auto& r=group[i];r.count=0;
   for(int e=m;e>0;e--){
    if(p[e]&one(i)){assert(a[e]&&r.count<6);owner[i][e]=r.count;r.state[r.count++]=a[e];}
    else a[parent[e]]|=a[e];
   }
   assert(a[0]);owner[i][0]=r.count;r.state[r.count++]=a[0];
   for(int e=1;e<=m;e++)if(!(p[e]&one(i)))owner[i][e]=owner[i][parent[e]];
  }
  // For each bipartition into unions of states, list the columns it contradicts.
  for(int i=0;i<k;i++){
   auto& r=group[i];
   B sides[64]={};
   for(int a=1;a<(1<<(r.count-1));a++){
    B x=sides[a]=sides[a&(a-1)]|r.state[__builtin_ctz(a)],d=0;
    for(int j=0;j<k;j++)if(j!=i){
     auto& s=group[j];int crossed=0;
     for(int h=0;h<s.count;h++)if((s.state[h]&x)&&(s.state[h]&~x)){
      if(++crossed==2){d|=one(j);break;}
     }
    }
    ban[i][a]=d;
   }
  }
  for(int e=1;e<=m;e++){
   Choices c[6];int l=0;
   for(B w=p[e];w;w&=w-1){
    int i=__builtin_ctz(w);const auto& r=group[i];int a=owner[i][e],b=owner[i][parent[e]];
    assert(a!=b);
    auto& d=c[l++];d.count=1;d.x[0]=one(i);
    int alt=0;
    for(int h=1;h<(1<<(r.count-1));h++)if(((h>>a)^(h>>b))&1){
     B u=0;
     for(int j=0;j<r.count;j++)if(h>>j&1)u|=r.state[j];
     if(u==cut[e]||u==(full^cut[e])){alt++;continue;}
     B y=ban[i][h];if(pop(y)>=t)continue;
     bool redundant=false;
     for(int j=0;j<d.count;j++)if((d.x[j]&y)==d.x[j]){redundant=true;break;}
     if(!redundant)d.x[d.count++]=y;
    }
    assert(alt==1);
   }
   sort(c,c+l,[](auto &a,auto &b){return a.count>b.count;});
   if(witness(c,l,0)){failed=e;return false;}
  }
  return true;
 }
};

int main(int argc,char**argv){
 // Optional final argument dumps one certificate per tree to standard error.
 assert(argc==4||argc==5);q=atoi(argv[1]);m=atoi(argv[2]);t=atoi(argv[3]);
 assert(2<=q&&q<=6&&m>3*q&&m<4*q&&1<=t&&t<=q);
 k=(m*t+q-1)/q;assert(3*t<=k);ALL=bit(k)-1;
 ios::sync_with_stdio(false);
 cerr.tie(nullptr);cerr.unsetf(ios::unitbuf);
 Force F;int peak=0,trial=0,cnt=0;
 for(const auto& s:trees(m)){
  parse(s);F.tree(m,k,t,up);
  bool ok=false;
  for(int h=1;h<=1000;h++){
   build();trial++;
   if(!F.accepts(P))continue;
   peak=max(peak,h);ok=true;
   if(argc==5){cerr<<s;for(int e=1;e<=m;e++)cerr<<" "<<P[e];cerr<<"\n";}
   break;
  }
  if(!ok){cout<<"INCONCLUSIVE "<<s<<endl;return 2;}
  ++cnt;
 }
 cout<<"PASS "<<q<<" "<<m<<" "<<t<<" shapes "<<cnt<<" trials "<<trial<<" max "<<peak<<endl;
}
~~~

#### `shapes.cpp`

~~~cpp
// Independently count unrooted subcubic trees and canonicalize every stored tree
// by minimum-height centers. Does not use the centroid generator's ordering.
#include <algorithm>
#include <array>
#include <cassert>
#include <cstdint>
#include <fstream>
#include <iostream>
#include <string>
#include <vector>
using namespace std;
using Z=uint64_t;
Z countall(int v){
 // planted trivalent trees (omitted children allowed), then vertex-rooted
 // + edge-rooted - directed-edge-rooted trees by tree dissymmetry.
 vector<Z> B(v+1);
 for(int r=1;r<=v;r++){
  Z x=r==1?1:B[r-1],y=0;
  for(int a=1;a<r-1;a++)y+=B[a]*B[r-1-a];
  if(r%2==1)y+=B[(r-1)/2];
  B[r]=x+y/2;
 }
 Z triples=0;
 for(int i=1;i<v-1;i++)for(int j=1;i+j<v-1;j++)triples+=B[i]*B[j]*B[v-1-i-j];
 for(int i=1;2*i<v-1;i++)triples+=3*B[i]*B[v-1-2*i];
 if((v-1)%3==0)triples+=2*B[(v-1)/3];
 Z d=0;for(int i=1;i<v;i++)d+=B[i]*B[v-i];
 return B[v]+triples/6+(d+(v%2==0?B[v/2]:0))/2-d;
}
struct T{
 int n,deg[30]={},adj[30][3]={};
 Z rooted(int x,int y){
  Z s[3];int l=0;
  for(int i=0;i<deg[x];i++)if(adj[x][i]!=y)s[l++]=rooted(adj[x][i],x);
  sort(s,s+l);
  Z m=1;
  for(int i=0;i<l;i++)m=(m<<(64-__builtin_clzll(s[i])))|s[i];
  return m<<1;
 }
 Z form(const string& S){
  int stack[32],L=0;n=0;
  for(char c:S){
   if(c=='('){
    assert(n<30&&(L||!n));
    if(L){
     int x=stack[L-1];assert(deg[x]<3);
     adj[x][deg[x]++]=n;adj[n][deg[n]++]=x;
    }
    stack[L++]=n++;
   }else{assert(c==')'&&L>0);--L;}
  }
  assert(!L&&n>1);
  int d[30],q[30],a=0,b=0;
  for(int i=0;i<n;i++)if((d[i]=deg[i])==1)q[b++]=i;
  while(n-a>2){
   int stop=b;
   while(a<stop){
    int u=q[a++];d[u]=0;
    for(int h=0;h<deg[u];h++){
     int x=adj[u][h];if(d[x]&&--d[x]==1)q[b++]=x;
    }
   }
  }
  assert(b==n);
  Z x=rooted(q[a],-1);
  if(n-a==2)x=min(x,rooted(q[a+1],-1));
  return x;
 }
};
int main(int argc,char**argv){
 for(int i=1;i<argc;i++){
  ifstream f(argv[i]);assert(f.is_open());string code,line;int n=0;
  vector<Z> keys;
  while(f>>code){
   getline(f,line);T h;
   keys.push_back(h.form(code));
   if(n)assert(n==h.n);n=h.n;
  }
  assert(n>0&&keys.size()==countall(n));
  sort(keys.begin(),keys.end());
  assert(adjacent_find(keys.begin(),keys.end())==keys.end());
  cout<<"PASS "<<argv[i]<<" vertices "<<n<<" shapes "<<keys.size()<<endl;
 }
}
~~~

#### `erasure.cpp`

~~~cpp
// Standalone checker for matching palettes on an internal tree.
// Build with g++ -std=c++17 -O3 -march=native erasure.cpp -o erasure
// Run ./erasure m q t < file.rows, or append a path. q is cuts per column.
// No assumptions about exhaustiveness, shape order, or shape uniqueness.
#include <algorithm>
#include <array>
#include <cstdint>
#include <fstream>
#include <iostream>
#include <numeric>
#include <sstream>
#include <stdexcept>
#include <string>
#include <vector>

using Mask = uint32_t;
using Word = uint64_t;
using std::vector;
using std::string;
using std::array;

static void demand(bool ok, const string &why) {
    if (!ok) throw std::runtime_error(why);
}
static int wt(Mask x) { return __builtin_popcount(x); }
static Mask flag(int i) { return Mask(1) << i; }
static int loc(Mask x) { return __builtin_ctz(x); }
static int first(Word x) { return __builtin_ctzll(x); }

struct DSU {
    vector<int> p;
    explicit DSU(int v) : p(v) { std::iota(p.begin(),p.end(),0); }
    int root(int x) { return p[x]==x ? x : p[x]=root(p[x]); }
    void join(int x,int y) { p[root(x)] = root(y); }
};

// In r states, the nontrivial union cuts have one representative
// a with 1 <= a < 2^(r-1). Slot zero of each Word is unused.
// crossed[r][b] marks the cuts separating two members of state set b.
struct Tables {
    Word crossed[8][128]{};
    Tables() {
        for (int r=1; r<=7; ++r) {
            for (int b=0; b<(1<<r); ++b) {
                for (int a=1; a<(1<<(r-1)); ++a) {
                    if ((b&a) && (b&~a)) crossed[r][b] |= Word(1)<<a;
                }
            }
        }
    }
};
static const Tables T;

struct Column {
    int r=0;
    vector<int> vertex, leaf;
    array<int,7> representative{};
    array<Mask,64> veto{};
};

struct Audit {
    int m,q,t,k,n;
    uint64_t lines=0, edges=0, forcing=0, alternatives=0, small=0, products=0;
    size_t peak=0;
    explicit Audit(int M,int Q,int D):m(M),q(Q),t(D),k((M*D+Q-1)/Q),n(M+3) {}

    // Keep only the inclusion-minimal ways to disable the witnesses
    // processed so far. Supersets cannot improve any future union.
    static void add(vector<Mask>& minimal, Mask x) {
        for (Mask u:minimal) if ((x&u)==u) return;
        minimal.erase(std::remove_if(minimal.begin(), minimal.end(),
                    [x](Mask u){return (x&u)==x;}), minimal.end());
        minimal.push_back(x);
    }

    void verify(const string& line) {
        ++lines;
        std::istringstream in(line);
        string tree;
        demand(bool(in>>tree),"missing tree");
        vector<int> parent,degree,after,stack;
        for (char c:tree) {
            if (c=='(') {
                int v=int(parent.size());
                demand(v<=m && (v==0 || !stack.empty()),"too many roots or vertices");
                parent.push_back(v?stack.back():-1);
                degree.push_back(v?1:0);
                after.push_back(-1);
                if (v) ++degree[parent[v]];
                stack.push_back(v);
            } else {
                demand(c==')' && !stack.empty(),"malformed tree");
                after[stack.back()]=int(parent.size());
                stack.pop_back();
            }
        }
        demand(stack.empty() && int(parent.size())==m+1,"wrong tree size");
        vector<int> tips;
        for (int v=0;v<=m;++v) {
            demand(degree[v]<=3,"degree exceeds three");
            for (int r=degree[v]; r<3; ++r) tips.push_back(v);
        }
        demand(int(tips.size())==n,"wrong number of leaves");

        vector<Mask> paint(m+1), touched(m+1,0);
        for (int v=1;v<=m;++v) {
            long long x;
            demand(bool(in>>x) && x>=0 && x<flag(k),"invalid palette");
            Mask p=paint[v]=Mask(x);
            demand(wt(p)==t,"wrong palette multiplicity");
            demand(!((touched[parent[v]]|touched[v])&p),"two incident edges share a colour");
            touched[parent[v]]|=p;
            touched[v]|=p;
        }
        in>>std::ws;
        demand(in.eof(),"trailing input");

        vector<Column> col(k);
        for (int c=0;c<k;++c) {
            Column& z=col[c];
            DSU sets(m+1);
            int count=0;
            for (int v=1;v<=m;++v) {
                if (paint[v]&flag(c)) ++count;
                else sets.join(v,parent[v]);
            }
            demand(count<=q,"column exceeds cut capacity");
            vector<int> id(m+1,-1);
            for (int v=0;v<=m;++v) {
                int a=sets.root(v);
                if (id[a]<0) {
                    z.representative[z.r]=v;
                    id[a]=z.r++;
                }
                z.vertex.push_back(id[a]);
            }
            demand(z.r==count+1,"component count mismatch");
            int seen=0;
            for (int v:tips) {
                z.leaf.push_back(z.vertex[v]);
                seen|=1<<z.vertex[v];
            }
            demand(seen==(1<<z.r)-1,"a component contains no leaf");
        }

        // Project each d-state onto the c-states it meets. Accumulate
        // cuts that separate the projection of at least two d-states.
        for (int c=0;c<k;++c) for (int d=0;d<k;++d) if (c!=d) {
            auto& A=col[c];
            const auto& B=col[d];
            int projection[7]{};
            for (int h=0;h<n;++h) projection[B.leaf[h]] |= 1<<A.leaf[h];
            Word once=0, twice=0;
            for (int a=0; a<B.r; ++a) {
                Word z=T.crossed[A.r][projection[a]];
                twice |= once & z;
                once |= z;
            }
            for (Word z=twice;z;z&=z-1) A.veto[first(z)] |= flag(d);
        }

        vector<Mask> current, next, moves;
        for (int v=1;v<=m;++v) {
            ++edges;
            current.assign(1,0);
            for (Mask cs=paint[v];cs;cs&=cs-1) {
                ++forcing;
                int c=loc(cs);
                const auto& A=col[c];
                int i=A.vertex[v], j=A.vertex[parent[v]];
                demand(i!=j,"marked endpoints coincide");
                int truecut=0;
                for (int a=0;a<A.r;++a) {
                    int h=A.representative[a];
                    if (v<=h && h<after[v]) truecut|=1<<a;
                }
                if (truecut >= 1<<(A.r-1)) truecut ^= (1<<A.r)-1;
                demand(truecut && ((((truecut>>i)^(truecut>>j))&1)==1),
                       "endpoints do not straddle the true cut");
                demand(!A.veto[truecut],"true cut rejected by input");
                Word candidates=T.crossed[A.r][(1<<i)|(1<<j)] & ~(Word(1)<<truecut);
                alternatives+=__builtin_popcountll(candidates);
                moves.assign(1,flag(c)); // erase this witness column itself
                for (Word z=candidates;z;z&=z-1) {
                    Mask killed=A.veto[first(z)];
                    if (wt(killed)<t) {++small; add(moves,killed);}
                }
                next.clear();
                for (Mask f:current) for (Mask g:moves) {
                    ++products;
                    if (wt(f|g)<t) add(next,f|g);
                }
                current.swap(next);
                peak=std::max(peak,current.size());
            }
            if (!current.empty()) {
                throw std::runtime_error("unforced edge "+std::to_string(v)
                          +" after erasing mask "+std::to_string(current.front()));
            }
        }
    }
    void report() const {
        std::cout<<"PASS m="<<m<<" q="<<q<<" t="<<t<<" k="<<k<<" n="<<n
                 <<" rows="<<lines<<" edges="<<edges<<" witnesses="<<forcing
                 <<" alternatives="<<alternatives<<" small_veto="<<small
                 <<" products="<<products<<" largest_antichain="<<peak<<"\n";
    }
};

int main(int argc,char** argv) {
    uint64_t row=0;
    try {
        demand(argc==4 || argc==5,"usage: erasure m q t [file.rows]");
        int m=std::stoi(argv[1]), q=std::stoi(argv[2]), t=std::stoi(argv[3]);
        demand(1<=m && m<=144 && 2<=q && q<=6 && 1<=t && t<=6 && m*t<=24*q,
               "requires 2<=q<=6, 1<=t<=6, ceil(m*t/q)<=24");
        Audit checker(m,q,t);
        std::ifstream file;
        if (argc==5) {
            file.open(argv[4]);
            demand(bool(file),"cannot open file");
        }
        std::istream& input=argc==5?static_cast<std::istream&>(file):std::cin;
        string line;
        while (std::getline(input,line)) {
            ++row;
            checker.verify(line);
        }
        demand(input.eof() && row>0,"empty or unreadable input");
        checker.report();
        return 0;
    } catch (const std::exception& err) {
        std::cerr<<"FAIL row "<<row<<" "<<err.what()<<"\n";
        return 1;
    }
}
~~~
