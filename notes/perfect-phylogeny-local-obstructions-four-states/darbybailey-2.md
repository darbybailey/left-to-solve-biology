# Sharp arity and row bounds for local obstructions to perfect phylogeny

Darby Bailey with OpenAI Codex · 17 December 2026 · Supplementary research note for independent review

## Main results

A **character** is a partition of a common nonempty finite set of taxa. Its states are its nonempty classes and its arity is their number. All characters are complete and unordered. A tree displays a character if the state labels extend to the tree with each state connected. A family is compatible if one tree displays all its characters. It is $d$-local if every subfamily of size at most $d$ is compatible. A **minimal failure** is an incompatible family that becomes compatible after deleting any single column. We use $t$ for the number of distinct joint rows, which can be smaller than the number of taxa.

**Theorem 1. Two exceptional characters.** Compatibility is decidable in polynomial time if all except at most two characters have arity at most three. There is no bound on the two exceptional arities, the number of other characters or the number of taxa. With just one exceptional character, 3-locality suffices. With two exceptions of arity at most $r\ge3$, the sharp locality threshold is
$$
 2+\min\{r-2,\lfloor4r/5\rfloor\}.
$$

**Theorem 2. Exact parameters.** Fix two exceptional arities $a\le b$ and $l\ge2$ other columns, of which $p$ are binary and $l-p$ ternary. Write
$$
 g=\max\{2,\lceil l/4\rceil,\lceil p/2\rceil\}.
$$
A minimal failure with these parameters and $t$ distinct rows exists exactly when
$$
 a\ge l+g,\qquad
 b+g\le t\le a+b-p-\max(0,3l-2a).
$$
In particular the threshold when all other columns are binary is $2+\min\{r-2,\lfloor2r/3\rfloor\}$ for $r\ge2$. The binary case has a description by cycles with marked edges.

**Theorem 3. Arbitrary arities.** For a minimal failure on $k\ge4$ characters of observed arities $r_1\le\cdots\le r_k$,
$$
 t\le 1+\sum_{i=1}^k(r_i-1)-3.
$$
For three and four columns we obtain all attainable arities and row counts.

| Columns | Necessary and sufficient arities | All attainable distinct-row counts |
|---|---|---|
| 3 | $r_1\ge2,\ r_2\ge3$ | $r_3+2$ through $\sum_i r_i-3$ |
| 4 | $r_1\ge2,\ r_3\ge4$ | $r_4+2$ through $\sum_i r_i-6$ |

The proofs of Theorems 1–3 use no computer search. Appendix A implements the decision procedure. A detachable computational supplement in Appendix B counts all minimal triples with two arities at most four and a third of any size. Among them exactly 51 types are minimal under both column and taxon deletion, up to relabelling. Each uses at most eight taxa.

### Approach and scope

A binary split cuts a state if it has taxa of that state on both sides. In a display with two exceptional characters, a split cutting one state of each can force an unobserved pair of state labels. We determine the pairs that every display would have to add. Compatibility reduces to checking that they do not create a cycle in the observed bipartite incidence forest. One then counts the ordinary columns needed to force such a cycle. For general arities a separate argument bounds $t$ by analysing linear dependencies among state indicators.

The classical three-state locality theorem is due to [Lam, Gusfield and Sridhar](https://doi.org/10.1137/090776305). We include an induction recovering it as a special case. [Hellmuth, Schaller and Stadler, Proposition 7.3](https://arxiv.org/pdf/2104.14146#page=17) give the one-character refinement criterion used in §1. For minimal incompatible families and lower bounds see [Shutters, Vakati and Fernández-Baca](https://pmc.ncbi.nlm.nih.gov/articles/PMC3694002/). The scope of our complexity result differs from bounds in terms of the total number of characters or the maximum arity. See [Jorke M. de Vlas, SOFSEM 2024](https://doi.org/10.1007/978-3-031-52113-3_12), especially [the introductory discussion and Theorem 3](https://arxiv.org/abs/2305.02800). Both total count and maximum arity can grow in Theorem 1.

These are proposed restricted results related to the [Left to Solve four-state question](https://lefttosolve.com/biology/p/perfect-phylogeny-local-obstructions-four-states). Theorem 1 includes the case of at most two four-state characters among any number of smaller characters. It does not establish the uniform four-state threshold or improve its registered lower bound. Section 11 gives additional context and local checks. We claim no priority, external verification or official credit.

## 1. Splits, resolutions and two-character incidences

Taxa may be pendant leaves, by making copies if necessary. The hull of a state is the smallest connected subtree joining its taxa. A tree displays a character exactly when that character's state hulls are vertex-disjoint. Disjoint hulls can be grown to cover all remaining vertices. Repeated joint rows can be deleted or restored beside a copy.

A split is a binary character. Two splits cross if all four intersections of sides are nonempty. Splits display together exactly when no two cross. For necessity remove the two realizing edges. For sufficiency orient each split away from a fixed taxon, so the far sets are nested or disjoint. Adjoin singletons and the full set and take the inclusion tree. Its only additional splits are pendant ones, with one side a singleton.

A split **cuts** a state if that state has taxa on both sides. In a tree displaying the split, exactly those state hulls use the realizing edge. An edge may therefore cut at most one state of any displayed character.

A ternary character has three state splits, each separating one of its states from the other two. It is displayed precisely when the tree exposes at least two of these splits. For necessity contract its connected regions to the three vertices of a path. For sufficiency the two splits separate every two distinct state hulls. We may thus resolve a ternary character by choosing any two of its state splits.

For two characters $X,Y$ form the bipartite graph $F$ with one vertex per state and one edge per distinct observed pair of states. They display together exactly when $F$ is a forest. To see necessity extend both labelings and subdivide any edges with simultaneous transitions so that only one label changes at a time. Contract edges carrying no change. Each fixed pair occupies a connected set by intersection, so all contracted vertices have distinct pairs. If $a,b$ are the arities, there are $(a-1)+(b-1)$ transitions. The resulting $a+b-1$ pairs give a connected incidence graph on $a+b$ vertices, hence a tree containing $F$. Conversely, within each component of a forest, take its edges as nodes. At every state connect all its incident nodes by an arbitrary tree. This gives a connected graph on the nodes with one fewer edge than nodes, and displays the two state partitions. Join different components arbitrarily and attach the indicated taxa as pendant copies.

### A refinement criterion for one or two characters

Let $\mathcal S$ be pairwise noncrossing splits. To display them with one character $X$, the exact condition is that every split cuts at most one $X$ state. To display them with two characters $X,Y$, require this separately for each character. For every split cutting both an $X$ state $x$ and a $Y$ state $y$, insert the edge $xy$ in $F$ if absent. The **additional and sufficient** condition is that this augmented simple graph be a forest.

Necessity follows from the hull observation. Whenever the same edge lies in both hulls, the labels $x,y$ occur together in the extension. The incidence tree just constructed contains every such pair.

For sufficiency take the inclusion tree displaying exactly the requested nontrivial splits. Pendant edges cut at most one state of each character and any pair cut there is observed. At an internal vertex make a local taxon for each incident branch. For each character label the local taxon by the state cut by the edge to its branch. If there is none, use a fresh private state for that branch. In the two-character case the local incidence graph is a subgraph of the augmented graph with some private leaves or isolated edges added. Hence there is a local display. With one character there is always a local display.

Replace each internal vertex by its local tree with labelled ports as leaves. Join the corresponding ports across each old edge and connect pendant taxa to their assigned ports. This still realizes the requested splits. For each state hull the paths it used across an old vertex now run inside the local hull on its ports, since every branch edge used was labelled by that state. Different states of the same character therefore have disjoint hulls throughout the new tree. Singleton states require only their own taxon leaves. This proves sufficiency.

## 2. The elementary obstruction with one split and two ternaries

Suppose the split $G$ with two ternaries $K,L$ is a minimal failure. In their forest $F$ the split must cut a state $b$ of $K$ and a state $c$ of $L$ with $bc$ absent and its endpoints in the same component. Indeed only this can create a cycle by the refinement criterion. Each endpoint has degree at least two in $F$. Otherwise its only neighbour would also be cut, making the demanded edge observed.

The path between $b,c$ has odd length at least three. An extra edge at each end forces at least five edges. Since $F$ has six vertices it consists precisely of a five-edge path. Write its occupied cells in order as

| Cell | 1 | 2 | 3 | 4 | 5 |
|---|---|---|---|---|---|
| $K$ | $b$ | $b$ | $w$ | $w$ | $w'$ |
| $L$ | $z'$ | $z$ | $z$ | $c$ | $c$ |

Every cell lies wholly on one side of $G$, since one of its states is uncut. Cells $2,3,4$ are together by $z,w$, with $1,5$ on the other side by $b,c$. Conversely these data are a minimal failure by the criterion. One taxon in each cell witnesses sharpness of the first result.

When resolving $K,L$ individually with $G$, the splits of $b,c$ cross $G$ and must be omitted. In particular $K$ requires the split for $w$ and $L$ requires the split for $z$. These two splits cross.

## 3. One exceptional character and global prohibitions

Let $Y$ be the exceptional character and call the other characters ordinary. Assume 3-locality and discard ordinary constants. Prohibit a split if it cuts two or more states of $Y$. A binary ordinary column cannot be prohibited. Each ternary ordinary column has at most one prohibited state split, by compatibility with $Y$. Replace each ternary having a prohibited split by the other two splits, both mandatory in any display with $Y$. Leave every other ordinary character unchanged. Temporarily set aside $Y$.

We claim the resulting ordinary family is 3-local. Any test involving at most two original ordinary sources works by taking their display with $Y$. With three distinct sources and no replacements use 3-locality of the original family. It remains to test three columns from distinct sources with at least one replacement.

If two or more test columns are binary, their joint compatibility follows from the pair tests alone by the one-character refinement criterion. Otherwise we have a mandatory split $G$ from a ternary $A$ and two unchanged ternaries $K,L$. Suppose this test fails. Then it is exactly the configuration of §2, with each numbered cell possibly containing many taxa.

Let $Q$ be the state of $A$ with prohibited split and $R$ the state giving the other mandatory split. We use the same letters for the states and their splits. The third state gives $G$. The sets $Q,R$ partition one side of $G$. Three observations will be used.

* Neither $K$ nor $L$ has a prohibited state split because both were unchanged.
* The split $R$ cannot cross either $w$ or $z$. The display of $A,K,Y$ requires $G,R,w$, and $A,L,Y$ similarly requires $G,R,z$.
* In a display of $A,K,L$, using $G$ is impossible by the supposed failure. Thus this display realizes both $Q$ and $R$.

If $Q,R$ partition the side consisting of cells $1,5$, neither can meet both cells. A split with such a side would cut $b,c$ and demand the same cycle edge. Hence $Q$ equals cell $1$ or cell $5$, making its split one of $L$ or $K$'s state splits. This contradicts the first observation.

Otherwise $Q,R$ partition the union of cells $2,3,4$. Both $w=\{3,4\}$ and $z=\{2,3\}$, in cell notation, avoid cells $1,5$. Noncrossing with both means $R$ is contained in one of the three individual cells. Indeed meeting two would force $R$ to contain one of $w,z$ and then the other.

If $R$ is contained in cell $3$, then $Q$ cuts both $b,w$, contradicting the third observation. If $R$ is contained in cell $2$ but leaves part of it in $Q$, then $Q$ cuts both $z,c$. Therefore $R$ must be the whole of cell $2$, giving $Q=w$, again impossible. Symmetrically if $R$ is contained in cell $4$, it must be that entire cell, giving $Q=z$. These contradictions prove the claim.

Now induct on the number of ordinary ternary characters. With none, the splits are noncrossing and cut at most one state of $Y$, so the result follows from §1. In general the reduced ordinary family displays. If it consists of splits this follows from pair compatibility. Otherwise designate one remaining ternary as the new exception and invoke induction on the proved 3-local family, with strictly fewer ordinary ternaries.

Choose resolutions from a display of that reduced family. All chosen splits are permitted by construction. Apply §1 to realize them together with $Y$. Resolving each original ternary by its corresponding two splits finishes the proof.

### Consequence for arbitrary prohibitions

A resolution of a binary character is its unique split. A resolution of a ternary chooses two of its three state splits. Given an arbitrary list of prohibited splits, shared by all ordinary characters, there are simultaneous compatible resolutions avoiding the list if and only if

* every ordinary triple displays without regard to the list, and
* every one or two ordinary columns have compatible resolutions avoiding the list.

For necessity restrict the choices. For sufficiency the same replacement works. The triple argument above used only compatibility of the original ordinary triple, the two restricted pair tests, and the absence of prohibited splits in unchanged ternaries. Hence the reduced family is 3-local. The result just proved implies three-state locality by taking one ordinary character as the exception. Thus the reduced family displays and supplies the requested resolutions.

## 4. A polynomial test for two unrestricted characters

Now let $X,Y$ be arbitrary. All other columns are ordinary, of arity at most three. Discard any constant ordinary columns.

Test that the observed incidence graph $F$ of $X,Y$ is a forest and all triples of ordinary columns display. For a split, prohibit it if it cuts two states of either exceptional character. If it cuts a single state $x$ of $X$ and a single state $y$ of $Y$ and $xy$ is absent in $F$, say that it demands edge $xy$. Prohibit the split also if such an insertion would already create a cycle. An eligible split is one not prohibited. Thus each eligible demand joins two different components of $F$.

For each single ordinary column and each pair, enumerate all compatible resolutions using eligible splits only. For this test we do not require the chosen demands to be jointly acyclic. Reject if any test has no resolution. For each test intersect the sets of edges demanded by its possible resolutions. Take $M$ to be the union of these intersections. The last test is whether $F+M$ is a forest. We prove that passing all tests is sufficient. Necessity follows at once from the two-character refinement criterion.

### Optional demands

An edge available from some eligible resolution of an ordinary column but not forced by that column alone will be called optional in the column. Such a column must be ternary with all three state splits eligible. For each exceptional character at most one of its states can occur in more than one class of this ternary. Indeed two subsets of size at least two of a three-element set intersect, and the state split for a common class would then be ineligible.

Consequently all demands from this column are for the same edge $xy$. If optional, exactly one of the three splits demands it. Write the states of the column as $A,B,C$ so the split of $A$ demands $xy$. The supports of $x,y$ among the three states are precisely $\{A,B\},\{A,C\}$, after possibly exchanging $B,C$. The splits of $B,C$ cut only $x$ and only $y$, respectively. Every other state vertex of $F$ has a singleton support in this column. The unique resolution avoiding the demand, called the default below, uses $B,C$.

### Suppressing all nonmandatory demands simultaneously

Prohibit also the splits demanding edges outside $M$. Single columns still resolve. In a pair only optional edges can be newly prohibited, and there is at most one such edge per column. One distinct edge can be avoided by the definition of $M$. Suppose there are two distinct edges to avoid, with ternary state names $A,B,C$ and $A',D,E$ respectively. The defaults choose $B,C$ and $D,E$.

Suppose a default split of each crosses, say $B,D$ after renaming the default states within each column. The two demands can be avoided individually. Avoiding the first one forces the other column to use $A',E$ because $D$ crosses $B$. Avoiding the second similarly forces $A,C$. Thus $A,C$ are each noncrossing with $D$, and $A',E$ with $B$.

Since $D$ crosses $B$, both $A,C$ must lie wholly on one side or the other of $D$ and they occupy opposite sides. The same holds for $A',E$ relative to $B$. Consequently $B^c\cap D^c$ is one of $A,C$ and also one of $A',E$. If it is $A$ or $A'$, these two splits must coincide since both cut states of both exceptional characters while $C,E$ each cut a state of just one. Their demands would coincide, contrary to assumption. Otherwise $C=E$, with $A\subseteq D$. The exceptional state cut by $C$ occurs also in $A$, and so is cut by $D$. But $D,E$ cut states of different exceptional characters. This contradiction proves both defaults work together.

By §3 the ordinary family now has compatible resolutions using only demands in $M$. In fact every edge of $M$ occurs in them, by its defining single or pair test. This conclusion about ordinary resolutions holds even if $F+M$ is cyclic. When it is a forest, §1 realizes the chosen splits with $X,Y$, proving the test.

All tests use at most three ordinary characters at once, with at most three resolution choices each. A direct implementation has polynomial running time. A display can also be recovered by trying each possible resolution of one ternary in turn, replacing it by the two selected binary columns whenever the remaining instance passes. Some choice must succeed by the decision theorem. At the end apply the constructive refinement proof.

## 5. The binary case and its marked cycles

For the next argument we first need the structure of a failure with only binary ordinary columns. In this section $k$ counts those binary columns.

Take a minimal failure with $X,Y$ of arities $a,b\ge3$ and $k\ge1$ binary characters. The binary splits are pairwise compatible, each cuts at most one state apiece, and the incidence graph $F$ of $X,Y$ is a forest. By §1 the augmented graph has a cycle. Every split must contribute a distinct unobserved edge of that cycle, since otherwise the split could be deleted. In particular no split separates taxa carrying the same $X,Y$ pair. The number $t$ of distinct rows equals the number of edges of $F$.

The augmented graph has cycle rank one because removing any one new edge leaves a forest. Contract the components of $F$. The new edges form a single cycle of length $k$ together with possible isolated vertices. Indeed a new edge outside the cycle would be deletable. A loop when $k=1$ and parallel edges when $k=2$ are allowed in this contracted picture. In $F$ the endpoints of each new edge have degree at least two by §2.

### Extracting a minimal set of rows

Call the components around this cycle the principal components. In each such component the incoming and outgoing cycle edges specify two vertices, the **ports**, possibly coincident. Keep the unique path joining the ports. Write $d_i$ for its length in the $i$th component, allowing zero. Each cycle edge corresponds to its own binary split. We now add two outer edges to each path.

* For distinct ports, add one edge at each port with split value opposite to that of the incident path edge, using the split assigned to that port. This exists because the split cuts the port state. When $k=1$ the same split cuts both ports, and the path between them has odd length at least three since the demanded pair is absent.
* For coincident ports, two different splits both vary among the incident edges. Two of those edges must differ in both bits. Indeed a subset of the binary square varying in both coordinates must contain opposite corners. Retain such a pair.

Retain one taxon per edge selected. In the restricted forest all demanded states are still cut, hence every cycle edge is still demanded. The restricted family remains incompatible. Every single-column deletion displays since this held before restriction. Moreover, deleting any one of these taxa restores compatibility. Deleting an outer edge removes a demanded cut at its port. Deleting an interior edge breaks the unique cycle through it in the augmented graph. No new cuts can appear upon restricting the taxa, so §1 applies.

The result is therefore minimal under both row and column deletion. We call such a failure a core. Every core in this regime is obtained this way, since a proper selection of rows would contradict its minimality. In particular its incidence forest consists of $k$ paths of lengths
$$
 \ell_i=d_i+2,\qquad d_i\ge0 .
$$

### How the binary splits sit on the paths

We show that each split of a core isolates a pair of outer edges, one at each of its ports, and all these pairs are disjoint. Taxa of the core are identified with forest edges.

For $k=1$ the path joining the ports has constant split value, as none of its internal vertices is cut. Both outer edges have the opposite value.

For $k=2$ orient the two splits so the pattern $11$ is absent, using noncrossing. In each component both splits vary. For coincident ports the two outer edges must give $10,01$. For distinct ports the interior path has a constant pair of values. Each outer edge changes precisely the bit of its own port because the other split does not cut that vertex. The three observed patterns must thus be $00,10,01$, with $00$ on the interior path.

For $k\ge3$, fix a split $i$. Off its two incident components its value is constant in each component, since none of their states is cut by $i$. These constants agree. In fact across any adjacent pair of these components the split joining them takes both values in each, so differing constants would cause crossing. The off-pair components form a nonempty chain. Orient each split to give this common value $0$.

For any two splits, the patterns $00,10,01$ occur. Each split has an incident component outside the other's two where it takes both values. Thus $11$ cannot occur. In a component with distinct ports the interior path is constant in both incident bits and each outer edge changes its own bit only. Again the interior bits are $00$ and the outer bits $10,01$. For coincident ports the two outer edges must give the two latter patterns, and may be assigned to the two ports accordingly. This proves the description.

### Classification and exact ranges

The vertices of the inner paths joined by the demanded edges form an alternating cycle in the original augmented bipartite graph. Its length is
$$
 L=k+\sum_i d_i .
$$
It follows that $L$ must be even and at least four. Half its vertices belong to each part. At the ends of the inner paths the outer edges add one vertex of each part per cycle jump. Thus the two arities of every core are equal to
$$
 r=k+L/2,\qquad t=2r-k.
$$

Conversely take any cyclic list of nonnegative integers $d_i$ with $L$ even and at least four. On a cycle of length $L$ mark $k$ jump edges with $d_i$ unmarked edges between successive jumps. Colour the vertices alternately by the two exceptional characters. Remove each marked edge and replace it by a new pendant edge at each of its endpoints. Give each resulting forest edge one taxon carrying its endpoint states. For each jump require a binary split isolating the two pendant taxa just added for this jump.

The binary splits are disjoint on their chosen sides. Each cuts just its assigned port on each side of the incidence graph. The demanded edges restore exactly the marked jumps, producing the cycle. Removing any split breaks this cycle. Removing either exceptional character leaves a display by §1. Row minimality follows by the outer and interior edge argument above.

This gives a classification up to relabelling of taxa, states and columns by cyclic lists modulo reversal and rotation. Indeed the observed forest and the demanded jumps recover the cycle, and its two alternating colourings differ just by exchanging $X,Y$. For $k=1$ the inner length must be odd and at least three. For $k=2$ the list $(0,0)$ is excluded because it would give a cycle of length two before contraction.

For prescribed $k$ the smallest possible $r$ is $s_k=\max(k+2,\lceil3k/2\rceil)$. This follows from $L\ge4$, $L\ge k$ and parity, and one can place all unmarked edges in a single gap. For any original failure its core uses at least $s_k$ states on each side, proving necessity in the second result. The original principal components use at least that many states. Every additional component requires at least one more state on each side. Hence the total number of components is between $k$ and $k+\min(a,b)-s_k$. Since $F$ is a forest, this gives exactly the stated bounds on $t$.

To obtain any intermediate value, start with a core of arity $s_k$. Add $j$ rows with fresh states at both exceptional columns, where $0\le j\le\min(a,b)-s_k$. Then raise either arity as needed by adding one row at a time with a fresh state at that column alone. Each addition copies all remaining coordinates of any existing row. Proper column restrictions still display by attaching a sibling of the copied taxon. The old rows still preclude compatibility. The number of rows is $a+b-k-j$, as required.

Taking the largest possible $k$ proves the threshold for $r\ge3$. A minimal failure with fewer than two nonbinary columns has size at most two by the one-character refinement criterion. For $r=2$ use two crossing splits and the noncrossing criterion.

### Counting the cores

For $r\ge s_k$ put $t=2r-k$. The number of cores on $t$ labelled taxa with unordered characters and states is
$$
 \frac{t!}{2k}\binom{t-k-1}{k-1}.
$$
Choose an initial jump and a traversal direction. This gives $2k$ choices, even for a single jump. The ordered gaps sum to $t-2k$, giving the binomial factor. Assign the $t$ distinct taxon names to the ordered forest edges. The two alternating colourings specify the same unordered pair of exceptional characters. Conversely the ordered traversal of a labelled core recovers exactly this data. In particular the count has no assumption of a free action on the gap lists alone.

## 6. A cycle of mandatory edges in the mixed case

Return to $l$ ordinary columns, $p$ binary and $l-p$ ternary. Assume $a\le b$.

In a minimal failure with $l=2$ ordinary columns, both exceptional arities must be at least four by the one-exception theorem. This gives the asserted lower bound. Suppose henceforth $l\ge3$. Then every subfamily of at most four characters displays. In particular all tests prior to the forest test of $F+M$ pass. Fix compatible ordinary resolutions as in §4 with demand set exactly $M$.

Contract the components of $F$ and choose a simple cycle of $m$ edges from $M$ after contraction. Here $m\ge2$ and a parallel pair is permitted. Call the $m$ components it visits principal, and all others extra. For each cycle edge choose one split demanding it in the fixed resolutions. These $m$ splits together with $X,Y$ form a minimal failure by the refinement criterion. Hence the binary cycle lemmas of §5 apply. The principal components together use at least
$$
 s_m=\max(m+2,\lceil3m/2\rceil)
$$
states on each side.

In the uncontracted augmented graph using just these jumps, there is one simple cycle $\Gamma$. Its edges alternate between the two vertex parts in the usual bipartite sense. Its unmarked portions are paths in the principal components, possibly of zero length. Call a side of a chosen split rare if in the extracted binary core it isolates the pair of outer edges at its jump. This terminology refers only to the orientation. The side can be large in the original family.

The following facts hold simultaneously for all splits in the fixed resolutions demanding edges of this cycle, even when several splits demand the same edge.

1. For any one jump its rare side avoids all other principal components apart from its two, and avoids all observed edges of $\Gamma$. The splits for different jumps have disjoint rare sides, and each pair of them has some taxon outside both.
2. The orientation of each such split is well-defined independently of the split chosen at any other jump.

Indeed the binary core has patterns $00,10,01$ for every two different jumps, precluding $11$ in the whole family. The observed cycle edges were retained in that core. The split is constant on any nonincident component because none of its vertices is cut. For $m\ge3$ such a component fixes its ordinary side. For $m=2$ the simple cycle $\Gamma$ has length at least four and therefore contains an observed edge fixing the same side. Any one choice of representatives can be replaced by another, proving both facts. A rare side either contains an entire extra component or is disjoint from it, since neither of the cut states belongs to that component.

### Keeping enough witnesses

For each jump edge $e=xy$ of $\Gamma$ choose a test witnessing membership in $M$, using one ordinary character if possible, otherwise two. One character suffices whenever some character forces $e$ alone. In a two-character witness, each character whose fixed resolution demands $e$ must have it as an optional demand. Use the notation $A,B,C$ above for such a character $S$, whose selected split demanding $e$ is the split of $A$.

Keep ordinary characters by these rules.

* For a single witness keep its one character.
* For a two-character witness, if any such $S$ has **$A$ as the rare side**, keep just that $S$ for this jump.
* In the remaining case keep both characters. Write $h$ for the number of jumps handled this way. Here for every character in the pair whose fixed resolution demands $e$, the rare side is $B\cup C$.

Two claims justify the count.

#### Claim 1. The retained characters with $X,Y$ still fail.

Otherwise take compatible resolutions from a joint display. Every jump in the first and third cases is demanded. This follows from the definitions of the tests because all splits of a joint display are eligible. The cycle cannot have all its jumps demanded. For a missing jump $e$ we are thus in the second case, with $A$ the rare side in the fixed resolutions. The new display must use the default splits $B,C$ of $S$.

Follow the path in $\Gamma$ from $x$ to $y$ avoiding $e$. Every internal vertex has a singleton $S$ label. This label is $B$ or $C$. Indeed it occurs either on an incident observed cycle edge outside $A$, or on the rare side of the fixed split of an incident different jump, also outside $A$. Assign $B$ to the starting vertex $x$, which has support $\{A,B\}$, and $C$ to the ending vertex $y$, which has support $\{A,C\}$. There must be consecutive vertices assigned different labels. They cannot be joined by an observed edge, so write $f$ for their jump. At least one endpoint of $f$ is an internal path vertex, since the path contains no direct edge $xy$. Their supports in $S$ are disjoint.

This jump $f$ cannot be demanded in the new display. In fact a split demanding $f$ has to cut both corresponding vertex states. One of these lies wholly in $B$ or wholly in $C$, with the other disjoint from that class. Cutting both would cross its mandatory default split. Therefore $f$ too belongs to the second case. Its retained character $T$ has rare state $D$ in the fixed resolutions, and must now use both its other state splits, say $E,H$.

The set $D$ meets both $B,C$. It has a taxon of each endpoint state of $f$ and is disjoint from $A$. Each of $E,H$ must be noncrossing with both $B,C$. Since $D$ meets both, any of $E,H$ meeting $B$ is contained in $B$, and likewise for $C$. Consequently each of $E,H$ is wholly in one of $A,B,C$. Together they contain all of $A$ and also a taxon outside $A$, since $A,D$ do not cover the taxa. One of $E,H$ must therefore equal $A$. This is impossible, as the split of $A$ cuts both exceptional characters, and each default split of $T$ cuts just one. This proves Claim 1.

#### Claim 2. Each jump for which both characters were kept requires an extra component of its own.

Fix its witnessing pair $S,T$ and an edge $e=xy$. Suppose first that only $S$ demands $e$ in the fixed resolutions. We choose a compatible resolution of this pair in which $S$ demands $e$ and no split of $T$ demands an edge between the two components of $F$ containing $x,y$.

* If $T$ has no possible demand $e$, take a display of $S,T,X,Y$, which exists by 4-locality. Every such pair resolution must demand $e$ because this test witnesses $e\in M$. Thus $S$ supplies it. A different demand between those components would form a cycle together with $e$ and contradict that display.
* If $T$ can demand $e$, the demand is optional in $T$. Its only possible demand is $e$ by §4. Use the fixed resolutions of $S,T$, in which $T$ avoids it.

In both cases the split of $A$ is used.

Let $B$ be the omitted state split of $S$, so that $A,C$ are chosen. As in §4, interchange the names of the two exceptional characters if needed so that $B$ cuts only $x$ and $C$ cuts only $y$. Some chosen split of $T$ crosses $B$, since otherwise the pair could avoid $e$ by using the default of $S$. This split is noncrossing with $A,C$, so it separates $A$ and $C$ and cuts $y$. It does not cut $x$, which would demand $e$. Let $Z$ be the nonempty part of $B$ on the $C$ side of this split.

No cell of $Z$ belongs to the component of $y$. The only vertices with nonconstant $S$ support are $x,y$, and the component of $y$ uses only $A,C$. Nor can a cell of $Z$ lie in the component of $x$. All edges at $x$ are on the $A$ side. Along a chain of observed edges to the cell of $Z$ some other vertex of this component would have to be cut. It cannot be on the same side of the bipartition as $y$ since $y$ is already cut. Thus the chosen split of $T$ would demand an edge between the two components, a contradiction. Since $Z$ is inside the rare side $B\cup C$, its cells also avoid all nonincident principal components. An extra component has been found.

Suppose instead both fixed resolutions of $S,T$ demand $e$. Their two rare sides each consist of the union of their default states. If either rare side contains an extra component we are done. Otherwise each is confined to the two incident principal components. Each default state in either character is exactly the restriction of its rare side to one of these components. This follows from its singleton support on all vertices except $x,y$, just as above. The two rare sides are nested or disjoint, since their splits are compatible and a common ordinary-side taxon exists by the orientation argument of §6. Their restrictions to the two components are also nested or disjoint in all pairs. Therefore both defaults could be chosen together, contrary to the choice of the witnessing pair.

This finds an extra component inside a rare side in all cases. Rare sides for different jumps are disjoint and contain entire extra components whenever they meet them. Claim 2 follows.

## 7. Optimization and matching examples

By minimality and Claim 1 every ordinary character must have been kept. Thus $l\le m+h$. Moreover $h\le m$ and $h\le l-p$, since each of these $h$ jumps has a ternary with that optional demand and a ternary cannot have two distinct optional demands. By Claim 2,
$$
 \min(a,b)\ge s_m+h
   = m+h+\max(2,\lceil m/2\rceil).
$$
We have $m\ge\lceil l/2\rceil$ and $m\ge p$, proving the asserted lower bound.

Conversely let $m=\max(2,\lceil l/2\rceil,p)$ and $h=l-m$. Take a binary core with $m$ jumps and arities $s_m,s_m$ from §5. Choose $h$ jumps to enlarge. At each such jump the original binary split isolated two outer taxa $u,v$, one carrying each of its port states. Add a taxon $z$ with a fresh state in both exceptional characters, distinct at every enlargement. Replace the old binary split by

* a ternary with states the rest of the taxa, $\{u,z\}$, $\{v\}$, and
* a binary split isolating $\{v,z\}$.

All unmodified splits still isolate their original pairs. State complements are taken on the new full taxon set. At each enlarged jump the split of $\{u,z\}$ crosses that of $\{v,z\}$. Thus the ternary must use the split of $\{u,v,z\}$ and the split of $\{v\}$. The former demands the original jump. The latter and the helper split demand no edge. All chosen splits for different jumps are on disjoint blocks, and all chosen splits in one block are compatible. Thus the cycle still forces failure.

Removing either character of an enlarged jump permits the survivor to avoid its demand. If the ternary survives use $\{u,z\},\{v\}$. The chosen splits remain compatible and the augmented graph loses that jump. Removing an unmodified binary similarly breaks the cycle. After removing either exception use the full indicated choice of splits and the one-character criterion. Hence the new family is minimal. Its exceptional arities are
$$
 s_m+h=l+\max(2,\lceil l/4\rceil,\lceil p/2\rceil).
$$
It has $h$ ternaries and $m$ binaries. To obtain exactly $p$ binaries, raise $m-p$ of the binary arities by one. Further raise either exceptional arity as desired. Each step appends a sibling copy with one fresh state in the indicated column. This preserves minimality.

For cap $r\ge3$, the largest $l$ allowed when $p$ is free is $\min(r-2,\lfloor4r/5\rfloor)$, with the small case $r=3$ supplied by the three-character obstruction. This proves Theorem 1 and the arity condition in Theorem 2.

## 8. Exact distinct-row intervals

Suppose $a\le b$ and the arity profile is feasible. Put $g=\max(2,\lceil l/4\rceil,\lceil p/2\rceil)$. Then the attainable numbers $t$ of distinct joint rows are precisely the integers
$$
 b+g\ \le\ t\ \le\ a+b-p-\max(0,3l-2a). \tag{*}
$$

For $l=2$ the upper bound is the four-column rank theorem proved in §9, because the arities sum to $a+b+6-p$. For the lower bound $Y$ must have at least two nonsingleton states after duplicate rows are removed. A character with at most one nonsingleton displays on every leaf-labelled tree.

For $l\ge3$ use the cycle and $h$ counted above. The number $|F|$ of observed pairs is $a+b$ minus the number of components of the forest. At least $s_m$ vertices of the smaller part lie in the principal components. Thus there are at most $m+a-s_m$ components, yielding
$$
 t\ge |F|\ge b+s_m-m\ge b+g.
$$

For the upper bound, the $h$ distinct extra components give $|F|\le a+b-m-h$. Consider a fixed pair cell, meaning all taxa having the same $X,Y$ pair. A split demanding an unobserved pair is constant on every cell. Otherwise the states of the split cell would both be cut, forcing an observed pair instead. Any eligible split varies on at most one cell, since that cell would have to consist of its two cut states. In any optional-demand character all state splits are constant on all cells, by the support description of §4.

Every retained character has at least one resolution including a split constant on every cell. For a character supplying a demand take the demanding split. In Claim 2 the other character, if it has no demand $e$ available, uses a split crossing $B$ but separating $A,C$. This split cuts $y$, all of whose taxa are in $A,C$, each lying on just one side. It cannot split a cell, since that cell would have to carry $y$, and $A,B,C$ are themselves constant on every cell. Thus the assertion also holds in this case. The chosen resolutions here need not be simultaneous.

Consequently binary ordinary characters are constant on every cell. Any ternary can vary on at most one cell, using at most two values there, since its two chosen splits separate its three states. At least $h$ distinct ternaries, the optional-demand sources counted above, cannot vary at all within cells. On any one cell the ordinary characters are compatible by column minimality. If $j$ vary there, at most $1+j$ distinct rows occur there by cutting their realizing edges. Summing gives
$$
 t\le |F|+l-p-h\le a+b-p-h.
$$
As $a\ge l+\lceil m/2\rceil$ and $h\ge l-m$, we get $h\ge3l-2a$. This proves the required upper bound.

### Attaining intermediate sizes

We use the constructions in §7 with any
$$
 \max(2,\lceil l/2\rceil,p)\le m\le\min(l,2(a-l)),\qquad h=l-m.
$$
Before any arity increases, both exceptional arities equal $s=s_m+h\le a$, the number of distinct rows is $2s-l$, and there are $m$ binary ordinary columns. We may increase a binary column to ternary either by adding a fresh sibling row as before or **without adding a row** as follows.

* At an unmodified jump with port states $x,y$, split off a singleton taxon on the complementary side which carries neither $x$ nor $y$. Such a taxon exists. In the binary core the two states each occur on two edges and there are at least six edges. The old two-taxon side and the remaining complementary side each give a state split cutting $x,y$. Thus any ternary resolution still demands the jump if eligible. In deletion displays requiring the original choice, use its old pair split and the pendant singleton split.
* At an enlarged jump replace its binary helper by the ternary with states $\{v,z\},\{u\}$ and the rest of the taxa. If neither ternary of this jump demands it, the splits isolating $\{u,z\}$ and $\{v,z\}$ are both compulsory and cross. The earlier full choice for the helper uses $\{v,z\}$ and the pendant $\{u\}$. If either ternary is removed the other can use its two small states, avoiding the jump.

These changes can be made independently. The displayed choices add at most pendant splits to the earlier choices, and every full display would still demand every jump. After making any chosen changes without extra rows, the other increases by sibling copies preserve all deletion displays.

For the range up to $a+b-l$ take the smallest permitted $m$, so $s=l+g$. Make all $m-p$ ordinary increases without new rows. Raise the exceptional arities using sibling copies, allowing a fresh state in both exceptional columns in each of $j$ copies, $0\le j\le a-s$. This realizes $a+b-l-j$ rows, down to $b+g$.

For the upper range use the largest permitted $m$, and raise exceptional arities separately. Use between zero and $m-p$ increases of an ordinary arity with a new row, meaning increases by one sibling row. Use the no-extra-row version for the rest. The maximum reached is $a+b-l+m-p$, exactly the upper endpoint of $(*)$. This completes Theorem 2 subject to the independent rank bound proved next.

## 9. A row bound without any arity restriction

Here $k\ge3$ denotes the total number of columns. Consider an arbitrary minimal failure. We prove $t\le\sum_i r_i-3$ if $k=3$, and $t\le1+\sum_i(r_i-1)-3$ otherwise.

### Incidences and dimension

For a nonempty group $U$ of columns, write $F_U$ for the character whose states are the distinct projected rows on $U$, and $t(U)$ for their number. For disjoint groups $U,V$, the bipartite incidence graph $I(U,V)$ has these two sets of states as vertices. Two states are joined when the corresponding joint row occurs. We suppress singleton braces for individual columns.

Every pair of original characters is compatible, so its incidence graph is a forest by §1.

On the rows of any projection the rational span of the individual-state indicators is closed under multiplication. Products within one column are immediate. A product across columns indicates an occupied edge of a forest or vanishes. Every function on forest edges is the sum of endpoint potentials, by propagation from one vertex per component. This proves closure. Products selecting one state per column now show that the span is the full space of functions on projected rows.

It follows that **every grouped incidence $I(U,V)$ is a forest**. Every function on its edges can be written as a sum of endpoint functions, by the span result on $U\cup V$. Such sums have zero alternating sum on any cycle, whereas general edge functions do not.

Define the deficit

$$
d(U)=1+\sum_{i\in U}(r_i-1)-t(U).
$$

This is nonnegative by the span result. It is the dimension of the space of linear dependencies between the individual-column function spaces modulo constants. Indeed, the addition map from the direct sum of those spaces modulo constants onto all functions of the projection modulo constants is surjective, with that kernel dimension. If $I(U,V)$ has $h$ components, the forest edge count gives

$$
 d(U\cup V)=d(U)+d(V)+h-1. \tag{1}
$$

### Path property

In the incidence forest, a path between two $F_U$ states agreeing in a particular original coordinate $i\in U$ uses only $F_U$ states agreeing in that same coordinate. Project the path to $I(i,V)$. This gives a closed walk with no repeated $F_V$ vertex. In a forest a nontrivial walk from a vertex back to itself must traverse its first edge again. Since the opposite endpoint cannot repeat, the next two-step segment returns immediately. Repeat for the rest of the walk.

### Grouping lemma

For every nontrivial bipartition $U,V$ of the full column set, $I(U,V)$ is disconnected.

Suppose it were a tree. For every vertex on the $F_U$ side take a display of the columns in $V$ restricted to the taxa with that $F_U$ value. This exists by column minimality. Give this piece the constant labels of its $U$ value. Make the analogous piece for each vertex on the other side. Use one taxon per distinct joint row, identify the copies of that taxon across its incidence edge and join in this way over the incidence tree. The result is a tree. A state of $i\in U$ is connected through all $F_U$ vertices carrying it, since on every connecting path the path property applies and the intervening $F_V$ pieces connect the required labels internally. Within any $F_V$ piece such a state occurs only if some observed taxon has it, so every occurrence attaches to this union. The other side is symmetric. Repeated rows may be copied back. This contradicts incompatibility.

Equation (1) is therefore strict over every bipartition of the full set. In particular its deficit is at least one, proving the three-character bound.

### Connected pairs and their graphs of possible adjacencies

For two characters $X,Y$ whose incidence is a tree, define $G(X,Y)$ on the states of $X$. Two states are adjacent if some $Y$ state meets both. Thus each $Y$ neighbourhood induces a clique. These cliques meet according to the incidence tree. In graph terminology $G(X,Y)$ is a block graph.

In a display, contract the connected regions of an extended character to obtain a tree on its states. For $X,Y$ as above, a specified pair of state trees is realizable exactly if each is a spanning tree of its respective graph $G(X,Y)$ or $G(Y,X)$.

For necessity subdivide edges changing both labels so that labels change separately. There are $r_X+r_Y-2$ transitions. Hence the extension has at most $r_X+r_Y-1$ distinct joint labels. The observed incidence already has this many, so every joint label in the extension is observed. Adjacent $X$ regions therefore share an observed $Y$ state and vice versa.

For sufficiency take a spanning tree in each graph. An edge of the $X$ tree lies in exactly one $Y$ neighbourhood, since two common neighbours would create a cycle. In each neighbourhood of size $s$ there are at most $s-1$ such edges, and these upper bounds sum to $r_X-1$. Thus every neighbourhood is connected in that spanning tree. The same holds on the other side. Now make a tree on the occupied joint labels. Within each fixed $Y$ neighbourhood use these $X$ edges, and within each fixed $X$ neighbourhood use the $Y$ edges. This graph is connected by incidence connectivity and has exactly one fewer edge than vertices. Its contractions give the prescribed state trees.

We will combine these pairwise choices. Every state-tree edge induces a split of the taxa. Splits from a family of chosen state trees can be realized together precisely when no two cross, where crossing means that all four intersections of sides are nonempty. Orient splits away from a fixed taxon. The far sets are nested or disjoint, so their inclusion tree with all singletons and the full set realizes the splits. For each character cutting its $r-1$ prescribed edges separates all states without splitting any one state, leaving exactly $r$ connected regions. In particular pairwise realizability of the chosen state trees suffices for simultaneous realizability.

### Intersection lemma

For $s\ge1$ let $G_1,\ldots,G_s$ be graphs of the form just described on a common vertex set. If every two have connected edge intersection, then their total intersection is connected. Moreover a subset inducing a connected subgraph in every $G_i$ induces a connected subgraph in the total intersection.

For one graph the shortest path between two vertices is obtained by reading alternate vertices along the unique path in its incidence tree. Every path in the graph includes those vertices, since it lifts to a walk in the incidence tree. In particular each connected induced set contains the shortest path between any two of its vertices.

One further observation is useful. If a simple graph path from $x$ to $y$ passes through $z$, then both distances from $z$ to its endpoints are at most the distance from $x$ to $y$. In the lifted walk no state vertex on the graph side repeats. If $z$ lies off the direct incidence-tree path, its branch must leave this path at an opposite-side vertex, and $z$ must be immediately adjacent to that vertex. Otherwise the detour would repeat a graph-side vertex. The distance assertion follows by reading the two halves of the direct path.

For the lemma fix distinct $x,y$ in the desired set, which may be the full vertex set. Induct on the sum of their distances in the graphs. If the pair is an edge everywhere we are done. Otherwise choose a graph $G_j$ where its shortest path has an internal vertex $z$. That vertex is in the desired set. For each $i\ne j$, take a simple path in $G_i\cap G_j$ from $x$ to $y$. It includes $z$ by the property of $G_j$. Thus neither new distance increases in $G_i$. Both decrease in $G_j$. Applying induction to $x,z$ and $z,y$ proves the lemma.

Consequently, if all pair incidences are connected trees and every triple is compatible, the full family displays. For each character apply the lemma to its graphs against all other characters. Triple compatibility supplies the pairwise connected intersections by the state-tree criterion. Choose a spanning tree in each total intersection and combine the state trees as above.

### Assuming a deficit at most two

Let $k\ge4$ and suppose the full deficit is at most two. Some pair $A,B$ is disconnected by the connected-pair result above, since all triples display. By (1) and the grouping lemma this pair has deficit exactly one. Its incidence has two components, called $P,Q$.

Every other pair is connected. A disjoint second disconnected pair would contradict strictness in (1), grouping the first pair against the rest. A second disconnected pair sharing a column would give two independent dependencies on at most three columns. Indeed each pair dependency is nonconstant in each of its two coordinates, so the two dependencies are independent by looking at their private coordinates. This proper subset would already have deficit at least two, again impossible.

Group $A,B$ into the joint character $F$. Its states are the occupied $AB$ cells, the edges of the two incidence trees $P,Q$. For every other column $C$, the proper set $A,B,C$ has deficit at most one. By (1), $I(F,C)$ is connected. Thus all incidences in the grouped family are trees.

We need a common choice for the $F$ state tree which also respects the original labels. For each $A$ state $a$ let $S_a$ be the $F$ cells carrying that state, and define $S_b$ similarly for each $B$ state. These sets are connected in every $G(F,C)$ by the path property. If the intersection of the $G(F,C)$ is connected and the intersection lemma applies, then each $S_a,S_b$ is connected there. Select a spanning tree on each of those subsets. Their union has no duplicated edges since distinct $F$ cells cannot share both original labels. The union connects the cells within each of $P,Q$. It has $2t(F)-r_A-r_B=t(F)-2$ edges, so these are two trees. Join them by one edge of the connected intersection. This is a spanning tree of $F$ respecting the original labels. Once realized, replacing every $F$ label by its two coordinates gives connected state classes for both originals.

For $k\ge5$, every triple of the grouped family is compatible. Indeed a triple involving $F$ uses at most four original columns, which have a display. A display of $A,B$ also displays $F$ because any two distinct joint states are distinguished by at least one of the two original characters, so their hulls are disjoint. The same connected-pair result now applies, and the $F$ choice of the preceding paragraph gives the contradiction.

### The remaining case of four columns

Name the two remaining columns $C,D$. The three grouped characters are $F,C,D$. We check their choices individually.

### The $C,D$ choices

We have

$$
G(C,F)=G(C,A)\cap G(C,B).
$$

One inclusion follows from the definition. For the other, suppose two $C$ states both meet some $A$ state $a$ and both meet some $B$ state $b$. In the incidence tree $I(F,C)$ the cells in $S_a$ together with their $C$ neighbours form a connected subtree by the path property. The same holds for $S_b$. The path between the two $C$ states therefore uses only cells carrying both $a,b$. There is at most one such cell, so both states meet it.

The three graphs $G(C,A),G(C,B),G(C,D)$ have pairwise connected intersections by compatibility of the three relevant original triples and the connected-pair criterion. Their total intersection is connected by the intersection lemma, giving the required $C$ tree. The same argument works for $D$.

### Connectivity inside each of $P,Q$

Write $H=G(F,C)\cap G(F,D)$. On $S_a$, the map taking an $F$ cell to its $B$ coordinate identifies $G(F,C)[S_a]$ with the subgraph of $G(B,C)$ induced by the corresponding $B$ states. The forward implication is direct. For the reverse, the unique incidence path between two cells in $S_a$ stays on cells with $A$ coordinate $a$. On projecting to $I(B,C)$ the path stays simple, since those cells have distinct $B$ coordinates. Therefore cells whose $B$ coordinates share a $C$ neighbour are already neighbours in $G(F,C)$. This also works with $D$.

The indicated $B$ states induce connected sets in each graph. The intersection of $G(B,C)$ and $G(B,D)$ is connected because $B,C,D$ display. The induced-set part of the intersection lemma shows $H[S_a]$ is connected. Similarly every $H[S_b]$ is connected. Hence $H$ connects the cells within each component of $I(A,B)$.

### A common bridge

In $I(F,C)$ the cells of each component $P,Q$ together with their $C$ neighbours form a connected subtree, since the cells are connected by chains of common $A$ or $B$ states. The two subtrees cover the tree and have no common $F$ vertex. They must intersect, since every edge belongs to one of them. Their intersection is connected and consists only of $C$ vertices. Thus exactly one $C$ state $c$ meets both components. Likewise there is one such $D$ state $d$.

Within either component of $I(A,B)$, the cells meeting $c$ form a connected set of edges. To see this, take two such edges and any intervening edge $e$ of the incidence tree. Cutting at $e$ and including $e$ in both halves gives two connected edge sets whose intersection consists just of $e$. Lift each to its $F$ cells together with all adjacent $C$ vertices of $I(F,C)$. Each lift is connected by the same chain argument. Their intersection contains $c$ and the cell $e$, with no other cell. Therefore $c$ meets $e$. The assertion for $d$ is identical.

Since $A,C,D$ display, the graph $G(A,C)\cap G(A,D)$ is connected. An edge crossing between $P$ and $Q$ in that graph must use the common neighbours $c$ and $d$. Consequently within **each** component some $A$ vertex belongs to both the edge set meeting $c$ and that meeting $d$. Likewise some $B$ vertex belongs to both by compatibility of $B,C,D$. These are different vertices of the bipartite tree. The path between them is nonempty and lies in both connected edge sets. It contains a cell meeting both $c$ and $d$.

Choose one such cell in $P$ and one in $Q$. They are adjacent in $H$, providing the required bridge. The construction above gives an $F$ spanning tree respecting both original characters. The $C,D$ choices already established are compatible with this tree and each other by the connected-pair rule. This constructs a display, contradicting the supposed failure and proving the bound.

## 10. All arities and row counts for three and four columns

Take $k=3$ or $k=4$ and sort the arities increasingly. Every arity is at least two since a constant cannot be essential. If $k=3$, two binary characters plus one other cannot form a minimal failure by the one-character criterion in §1. If $k=4$, at least two arities are at least four by §3. This proves $r_{k-1}\ge k$. Every character needs two nonsingleton states after duplicate rows are removed, since otherwise it imposes no condition. Thus $t\ge r_k+2$. The upper bounds are §9.

To attain all these possibilities start with the binary cycle core in §5 on $k-2$ jumps. Its two exceptional arities are both $k$. The inner length is three for the single jump when $k=3$. Take two gaps of length one for the two jumps when $k=4$. Both cases have $k+2$ taxa. Each jump isolates a pair of outer taxa. Its two port states each occur on exactly two taxa, and these four taxa are distinct.

For any one of the binary columns choose arbitrarily a desired initial arity between two and $k$. Achieve it on the same taxa by separating off singleton states from the complementary side of the pair. Use only taxa carrying neither port state. There are $k-2$ of these. One nonsingleton state is still the original pair, and the other still contains the remaining taxon of each port. The character therefore forces a split separating these two states, hence cutting both ports. All original jumps are still demanded in any display, so the family still fails. Each column deletion still works using the old pair splits and the additional pendant splits. The choices are independent for the different binary columns.

Write $b_i$ for these starting arities, with $b_{k-1}=b_k=k$ and $2\le b_i\le\min(k,r_i)$ on the other columns. To increase several arities in one step append a copy of one existing row with a fresh state exactly at each selected column. Every proper column restriction extends by placing the new taxon beside its copied one. The original rows still prevent a common display. The number of distinct rows increases by one.

For this starting vector any number of steps from $\max_i(r_i-b_i)$ up to $\sum_i(r_i-b_i)$ works. Begin by grouping the required increments by their index within each column, then separate individual increments from nonsingleton groups one by one. Choosing all $b_i$ largest gives the minimum $r_k+2$ rows. Lowering the starting arities one unit at a time increases the upper endpoint by one at each step, so no integer is missed. At the smallest starting vector the upper endpoint is $\sum_i r_i-3$ for $k=3$ and $\sum_i r_i-6$ for $k=4$. This completes Theorem 3.

## 11. Context and local checks

### Relation to other work

The connected-pair viewpoint in §9 is related to [Wu and Peng, source and verification materials](https://doi.org/10.5281/zenodo.24711094), particularly the connected-pair and three-column arguments. The block-graph argument reuses our 14 December local working note *Connected incidence, elimination and a component bound*, now making the connected-induced-set conclusion explicit. All necessary graph arguments appear in this paper.

The four-state literature and desk work include the five-taxon obstruction in §2, special arguments using two binary splits, and dimension and row bounds for restricted families. See [Lane Watkins, revision 6, 12 December 2026](https://open-author-production.up.railway.app/files/c1d12e2b-4760-4ee8-956f-fc56bbc739f3.pdf), [PR 312](https://github.com/lefttosolve-bio/left-to-solve-biology/pull/312), [PR 336](https://github.com/lefttosolve-bio/left-to-solve-biology/pull/336), [PR 551](https://github.com/npnelson/left-to-solve-biology/blob/c5944234af43d5e1e7b7199f03b7ad94632bdc61/notes/perfect-phylogeny-local-obstructions-four-states/npnelson-1.md) and [desk #8047](https://lefttosolve.com/api/desk/board?problem=perfect-phylogeny-local-obstructions-four-states&since=8046). Watkins proposes a uniform four-state upper bound and full arity for minimal five-column obstructions. Together those proposals imply the upper bound of four when at most two columns have four states and all others have at most three. See also the separate argument in [PR 1003](https://github.com/bigdog69-lab/left-to-solve-biology/blob/0f3b31c83b343c7892d6e26e64acff7526439f2a/notes/perfect-phylogeny-local-obstructions-four-states/bigdog69-lab-1.md). Our argument uses neither proposal.

Related mixed-arity and taxon checks include [Darby Bailey, desk #7361](https://lefttosolve.com/api/desk/board?problem=perfect-phylogeny-local-obstructions-four-states&since=7360), [s-d-h, #7682](https://lefttosolve.com/api/desk/board?problem=perfect-phylogeny-local-obstructions-four-states&since=7681) with [PR 661](https://github.com/lefttosolve-bio/left-to-solve-biology/pull/661), and [E-Allie, #8633](https://lefttosolve.com/api/desk/board?problem=perfect-phylogeny-local-obstructions-four-states&since=8632). The five-state and four-state catalogues there concern different restrictions on the characters or the number of taxa. The methods here permit two arbitrarily large arities and in Theorem 3 arbitrary arities for every column.

### Computational cross-checks

None of these checks is a premise of Theorems 1–3. They use exact arithmetic under common authorship, without Lean verification or independent nonauthor sign-off.

* **Global prohibitions.** A compatible triple of ordinary characters has at most seven distinct rows because the connected extensions change on at most six edges in total. On all such triples of distinct nonconstant characters labelled by their distinct joint rows, a trivalent-tree enumeration through seven taxa tested 7,228,594 globally consistent prohibition patterns allowing at most one prohibited split per ternary and none per binary. All 1,660,126 passing the pair tests admitted simultaneous resolutions. A second check used incidence forests and split choices. The global condition matters. On rows $000,100,010,121,212$, forbid the split isolating the fourth taxon only in the third character. The original triple and all restricted pairs display, but the restricted triple fails.
* **Decision test.** At six and seven taxa enumerate all unrooted binary trees and test state hulls directly. At a degree-three vertex, a state uses that vertex if and only if it meets at least two of the three branches. Reject a tree when two states of one character use a common vertex. This gives an independent display set for each partition. Group pairs of distinct exceptional partitions, each of arity four through $n-2$, up to taxon permutation. There are 13 and 107 pair types respectively. Against each pair test all subsets of one, two and three distinct ordinary binary or ternary partitions. One may discard supersets after any incompatible subfamily. Compatible instances and minimal failures agree with §4. On seven taxa with two arity-five exceptions and three ordinary characters, the counts of minimal failures on labelled taxa by $p=0,1,2,3$ were $655,200$, $332,640$, $52,920$, $2,520$ respectively.
* **Additional controls.** A recursive enumeration over the three branches at each vertex agreed with §4 in 4,800 seeded tests from five to ten taxa, including positive cases built from trees, altered cases and independent random partitions. It also checked 289 constructive resolutions. Dropping the ordinary triple checks, ignoring pair-forced demands and requiring every possible demand each give counterexamples. Appendix A includes small cases for these changes.
* **Sharpness constructions.** For $4\le a\le b\le10$, 357 feasible choices of $(a,b,l,p)$ produced 1,480 witnesses covering every allowed row count. The decision test checked each witness and every column deletion, with 10,129 decisions in total. The independent recursion repeated 1,343 of these decisions on all 221 witnesses having at most ten taxa. A separate enumeration of all binary split systems up to eight taxa checked the binary case against the full trivalent display sets.

## Appendix A. Small executable decision test

Save the following as a Python 3.10+ script and run with assertions enabled. Each argument character is a column of hashable state names. The supplied checks compare the decision algorithm and its constructive resolutions with an independent recursion on the leaf set. The recursion is included for small tests only. The decision procedure and the successive resolution algorithm are polynomial.

```python
"""Decision for complete characters X,Y of arbitrary arity and all others <=3.
Input as columns of hashable state names, no missing entries. Exact arithmetic.
"""
from itertools import combinations,product

def masks(column):
    states={}
    for i,v in enumerate(column):states[v]=states.get(v,0)|(1<<i)
    return list(states.values())

def forest(a,b,edges):
    p=list(range(a+b))
    def find(x):
        while p[x]!=x:
            p[x]=p[p[x]]
            x=p[x]
        return x
    for i,j in edges:
        i,j=find(i),find(a+j)
        if i==j:return False
        p[j]=i
    return True

def decision(X,Y,ordinary,mutation='',trace=None):
    n=len(X);assert n and len(Y)==n
    for q in ordinary:assert len(q)==n
    full=(1<<n)-1
    def split(x):return min(x,full^x)
    def cross(x,y):
        return bool(x&y and x&~y and y&~x and full&~(x|y))
    def compatible(*choices):
        return all(not cross(x,y)for a,b in combinations(choices,2)for x in a for y in b)
    A,B=masks(X),masks(Y)
    a,b=len(A),len(B)
    ai={x:i for i,x in enumerate(dict.fromkeys(X))}
    bi={y:i for i,y in enumerate(dict.fromkeys(Y))}
    F={(ai[x],bi[y])for x,y in zip(X,Y)}
    if not forest(a,b,F):return False
    options=[];demands={}
    for low in ordinary:
        S=tuple(map(split,masks(low)))
        assert 1<=len(S)<=3
        if len(S)==1:continue
        choices=[(S[0],)]if len(S)==2 else list(combinations(S,2))
        options.append(choices)
        for p in S:
            if p in demands:continue
            U=[i for i,t in enumerate(A)if t&p and t&~p]
            V=[i for i,t in enumerate(B)if t&p and t&~p]
            if len(U)>1 or len(V)>1:demands[p]=None
            else:
                E=set(product(U,V))-F
                demands[p]=E if forest(a,b,F|E) else None
    # The ordinary columns must first be compatible without prohibitions.
    if mutation!='skip_triples':
        for triple in combinations(options,3):
            if not any(compatible(*q)for q in product(*triple)):return False
    M=set()
    for size in (1,2):
        for test in combinations(options,size):
            unavoidable=None
            for q in product(*test):
                if not compatible(*q):continue
                cuts=[p for r in q for p in r]
                if any(demands[p]is None for p in cuts):continue
                D=set().union(*(demands[p]for p in cuts))
                if mutation=='take_all':M.update(D)
                unavoidable=D if unavoidable is None else unavoidable&D
            if unavoidable is None:return False
            if mutation!='skip_pair_demands'or size==1:M.update(unavoidable)
    if trace is not None:trace.update(forest=sorted(F),required=sorted(M))
    return forest(a,b,F|M)

def resolve(X,Y,ordinary):
    """A witness by successive binary replacement. Each mask is one cut side."""
    Q=list(ordinary)
    if not decision(X,Y,Q):return None
    selected=[]
    fixed=[]
    for i,c in enumerate(Q):
        states=masks(c)
        for r in combinations(states,len(states)-1):
            bits=[tuple(bool(p>>i&1)for i in range(len(X)))for p in r]
            if decision(X,Y,fixed+bits+Q[i+1:]):
                selected.append(r);fixed+=bits;break
        else:raise AssertionError
    return selected

from functools import cache

def explicit(columns):
    n=len(columns[0]);full=(1<<n)-1
    states=[]
    for q in columns:
        S=[]
        for value in set(q):
            z=sum(1<<i for i,x in enumerate(q)if x==value)
            if z&(z-1):S.append(z)
        if len(S)>1:states.append(S)
    @cache
    def dp(v):
        if v&(v-1)==0:return True
        left=v&(v-1);p=left
        while p:
            q=v^p;t=full^v
            if all(sum(bool(x&p)+bool(x&q)+bool(x&t)>1 for x in S)<=1 for S in states):
                if dp(p)and dp(q):return True
            p=(p-1)&left
        return False
    return dp(full^1)

def self_test():
    ordinary_failure=['00112','01021','00011']
    c='00000'
    assert decision(c,c,ordinary_failure,mutation='skip_triples')
    assert not decision(c,c,ordinary_failure)
    assert not explicit([c,c,*ordinary_failure])
    X,Y,S,D,G='0426208','5171339','1200001','0100001','0011000'
    assert decision(X,Y,[S,D,G],mutation='skip_pair_demands')
    assert not decision(X,Y,[S,D,G])
    assert not explicit([X,Y,S,D,G])
    assert not decision(X,Y,[S,G],mutation='take_all')
    assert decision(X,Y,[S,G]) and explicit([X,Y,S,G])
    R=resolve(X,Y,[S,G])
    assert explicit([X,Y]+[tuple(p>>i&1 for i in range(len(X)))for r in R for p in r])
    for L in ([S,D],[D,G],[S,G]):
        assert decision(X,Y,L) and explicit([X,Y,*L])
    for a,b in ((X,'0'*7),('0'*7,Y)):
        assert decision(a,b,[S,D,G]) and explicit([a,b,S,D,G])
    print('PASS')
if __name__=='__main__':self_test()
```

## Appendix B. Exact triples with one character of unbounded arity

Consider a triple $A,B,C$ of complete unordered characters on labelled taxa. The first two have at most four observed states each. The distinguished character $C$ may have any finite number $r\ge2$ of observed states. A minimal failure means that the triple is incompatible although every pair is compatible.

* Up to renaming taxa, states and characters there are **51** minimal failures that are also minimal under taxon deletion. Keeping $C$ distinguished gives 85 classes.
* Every minimal failure restricts to one on at most **eight taxa**, with at most **six states** in $C$. Both constants are sharp.
* The exact range of distinct joint rows is $r+2$ to $r+5$ for $r\ge3$, and $5$ to $7$ for $r=2$. Below is a single generating function for the labelled counts for every $r$ and every number of taxa, with a standalone verifier.

The bounds of eight and six refer to an incompatible restriction. The number of rows of the original triple is not bounded by a constant.

### B.1. A finite description

We use the definitions of §1 and remove duplicate rows.

Let $a,b$ be the arities of the first two characters, ordered so $2\le a\le b\le4$. Constants cannot participate in a minimal failure. Let $F$ be the set of occupied $A,B$ cells, viewed as the edges of the bipartite incidence graph on the states of $A,B$. This graph is a forest by compatibility. Indeed, if a cycle existed, restrict to one taxon per edge of that cycle. On $p,q$ states on its sides this gives $p+q$ distinct pairs. Connected extensions cut at most $(p-1)+(q-1)$ edges in total, leaving too few constant regions. Thus $m=|F|\le a+b-1\le7$.

Each state of $C$ is now a nonempty subset of $F$, its support, after duplicate full rows are removed. The bipartite incidence between the $F$ cells and the $C$ states is itself a forest. Otherwise take a simple cycle. Two consecutive cells on either side of any $C$ vertex must agree in $A$. If different, the rest of the cycle projects into the $A,C$ incidence forest as a walk joining these different neighbours without that $C$ vertex, impossible. They agree in $B$ by the same argument. The cells would be identical.

Call a support with size at least two active. The active supports are distinct since repeated copies would make a four-cycle. Define
$$
 s=\#\{\text{active supports}\},\quad
 u=\left|\bigcup_{M\ {\rm active}} M\right|,\quad
 e=\sum_{M\ {\rm active}}(|M|-1).
$$
When $s>0$ the active portion of the forest has $s+u$ vertices and $s+e$ edges. Hence $s\le e\le u-1\le m-1$. The number of distinct full rows is $r+e$.

### Compatibility against the large character

By §1, a noncrossing split system displays with $C$ exactly when no split cuts two of its states.

A character of arity $a$ is displayed by choosing a tree on its $a$ states and realizing the $a-1$ splits from cutting that tree. Necessity follows by contracting the connected state regions. Sufficiency follows because the splits separate every two distinct state subtrees. There is one tree choice for a binary character, three for a ternary and sixteen for four states. The latter are four stars and twelve paths.

Thus use the cells $F$ as taxa for the splits of $A,B$ and prohibit a split when it cuts two or more active supports of $C$. For $A,C$ and $B,C$ respectively, require a state tree avoiding prohibited splits. For the triple require both choices simultaneously, with no crossings between them. This is exact because each $F$ cell is occupied, and a singleton support can never be cut by one of these splits.

As a result all singleton supports beyond one at each cell missed by the active supports can be removed without changing compatibility of the triple or any pair. Any incompatible triple needs at least two active supports. A minimal failure that is also minimal under row deletion therefore has $r=s+m-u\le m-1\le6$. We only have to enumerate a finite set of active supports, adding one singleton on every uncovered cell.

### B.2. Enumeration

The verifier takes one representative of every $F$ under independent state permutations of $A,B$. It records its orbit size for use in counting. It precomputes all state-tree choices and all noncrossing combinations. It visits sets of active supports in increasing order of excess $|M|-1$, stopping at total excess $m-1$. A failed pair test cannot recover when further active supports are added, so that branch can stop. Every node still passing the pair tests but failing the joint test contributes to the count. Continuing past such a node is essential since column minimality does not require row minimality.

For the separate core calculation, complete that node by the indispensable singleton supports and test deletion of each row. Canonicalize first under state renaming with $C$ fixed, swapping $A,B$ if they have equal arity. For the unmarked classification try every row permutation, sorting the state classes within each column and then the columns. The stable representative is independent of the original names.

| $a,b$ | Forest orbits | Active failures | Core presentations | Nonzero weight cells |
|---|---:|---:|---:|---:|
| 2,2 | 2 | 0 | 0 | 0 |
| 2,3 | 3 | 2 | 2 | 1 |
| 2,4 | 4 | 19 | 2 | 4 |
| 3,3 | 7 | 52 | 10 | 7 |
| 3,4 | 12 | 1,074 | 31 | 17 |
| 4,4 | 27 | 21,579 | 151 | 40 |
| **Total** | **55** | **22,726** | **196** | **69** |

These are search counts, before correcting for residual symmetries. After reducing the 196 presentations there are 85 marked and 51 unmarked cores. Their unmarked distribution is

| Sorted arities | 5 rows | 6 rows | 7 rows | 8 rows |
|---|---:|---:|---:|---:|
| 233 | 1 | 0 | 0 | 0 |
| 244 | 0 | 0 | 1 | 0 |
| 333 | 3 | 0 | 0 | 0 |
| 334 | 0 | 1 | 0 | 0 |
| 344 | 0 | 7 | 3 | 0 |
| 345 | 0 | 0 | 1 | 1 |
| 444 | 0 | 0 | 8 | 0 |
| 445 | 0 | 0 | 19 | 5 |
| 446 | 0 | 0 | 0 | 1 |

The unique $446$ case, with the exceptional character **first** in the displayed words, is
$$
 000,\ 101,\ 210,\ 312,\ 421,\ 433,\ 532,\ 533.
$$
The counts of compatible unrooted binary topologies after deleting one row in order are $1,1,3,5,1,1,7,1$. Deleting a column gives $1,13,99$. The unreduced triple has none. This witnesses sharpness of both constants. Any minimal failure can be reduced to a core by repeated taxon deletion because compatibility of each pair persists under restriction.

### B.3. Labelled counts for all arities of the exceptional column

The characters $A,B$ are unordered. $C$ is distinguished, including when its arity ties one of the others. State names are always ignored. For a fixed $a,b,m,s,u,e$ let $w$ be the sum of the forest orbit sizes over all active failures with those parameters. No factor for renaming the active states is needed because their supports are distinct and generated as a set. Set $H=e^x-1$, $z=yH$. The answer on $n$ labelled taxa and distinguished arity $r$ is $n![x^n y^r]\Phi$, where
$$
 \Phi=\sum_{a,b,m,s,u,e}
 \frac{w}{a!b!(1+[a=b])}\,
 H^e z^s\exp(uz)(\exp(z)-1)^{m-u}.
$$

Each distinct full row receives a nonempty set of taxon names. Active states use $s+e$ rows and supply the factor $H^e z^s$. At each of the $u$ covered cells we may add any unordered set of singleton supports. At each missed cell the set must be nonempty. Finally remove the names of the $A,B$ states and the order of $A,B$ if their arities agree. Every state is observed and duplicate columns cannot occur in a minimal failure, so these divisions are exact on labelled taxa.

For arithmetic without series the summand with $j=r-s\ge m-u$ contributes
$$
 \frac{w(r+e)!}{a!b!(1+[a=b])\,j!}\,
 S(n,r+e)
 \sum_{l=0}^{m-u}(-1)^{m-u-l}\binom{m-u}{l}(u+l)^j .
$$
Here $S(n,t)$ denotes the Stirling number of the second kind. Cases with smaller $j$ contribute zero. For example at $r=5$ the full answer is
$$
 1\,983\,240 S(n,7)+221\,701\,200 S(n,8)
 +5\,215\,727\,160 S(n,9)+33\,453\,453\,600 S(n,10).
$$
The program also prints the 30 nonzero coefficients of $H^e z^s\exp(vz)$ obtained by expanding and combining the 69 weight cells. In the output these are the four entries after the word “weight”, in order $e,s,v,$ coefficient.

Every nonzero weight has $2\le e\le5$. At $r=2$ the smallest contributing excess is three. Positivity throughout the stated ranges also follows from a single example. The rows $000,010,100,121,211$ form a minimal failure of arities $3,3,2$, present in the census. Mark the binary column for $r=2$, giving initial excess three. For $r\ge3$ mark a ternary instead, giving initial excess two. Raise either unmarked arity one step at a time up to four, and raise the marked arity as required. Each step copies a row with one fresh state at the chosen column. Every compatible pair extends by attaching a sibling and the old rows still force failure. Unmarked increases add one to the excess, while marked increases preserve it.

### B.4. Checks and verifier

A separate local implementation used rectangular state margins over each $A,B$ incidence, independent forest checks and Prüfer state trees for all three columns, including the reduced $C$. It reproduced the 69 weights and the marked multiplicities of the 196 presentations. A separate recursion over rooted subdivisions of the labelled leaf set confirmed every unmarked core and every row and column deletion. For $r\le4$ the counts agree with a separate four-state census after multiplying by the number of possible marks of arity $r$. The 51 cores include 24 from that restricted census.

Run with assertions enabled. The program uses only the standard library and prints all 51 core representatives with their stabilizer sizes.

```python
"""Finite reduction for an arbitrary marked C and two columns of arity at most 4."""
from collections import Counter,defaultdict
from itertools import combinations,permutations
from math import comb,factorial
from functools import cache
from fractions import Fraction

def members(mask):
    while mask:
        b=mask&-mask;yield b.bit_length()-1;mask^=b

@cache
def trees(n):
    w=[1<<i for i in range(n)]
    if n<2:return ((),)
    if n==2:return ((1,),)
    stars=list(combinations(w,n-1))
    if n==3:return tuple(stars)
    assert n==4
    for j in (1,2,3):
        for a in (1,w[j]):
            for b in w[1:]:
                if b!=w[j]:stars.append((a,b,1|w[j]))
    return tuple(stars)

def crosses(p,q,full):
    return bool((p&q)and(p&~q)and(q&~p)and(full&~(p|q)))

def bases(a,b):
    orbits=set()
    for m in range(b,a+b):
        for e in combinations(range(a*b),m):
            if e in orbits:continue
            cells=tuple(divmod(x,b)for x in e)
            if len({i for i,j in cells})!=a or len({j for i,j in cells})!=b:continue
            rows={tuple(sorted(p[i]*b+q[j]for i,j in cells))
                  for p in permutations(range(a))for q in permutations(range(b))}
            orbits.update(rows)
            yield cells,len(rows)

def relation(cells):
    """Each bit stands for a different possible cut on the occupied cells."""
    m=len(cells);full=(1<<m)-1
    names={}
    def project(j):
        output=[]
        for T in trees(max(row[j]for row in cells)+1):
            bits=0
            for p in T:
                x=sum(1<<i for i,row in enumerate(cells)if p>>row[j]&1)
                s=min(x,full^x)
                bits|=1<<names.setdefault(s,len(names))
            output.append(bits)
        return output
    A=project(0);B=project(1)
    cuts=list(names)
    incompatible=[sum(1<<i for i,y in enumerate(cuts)if crosses(x,y,full))for x in cuts]
    both=set()
    for f in A:
        z=0
        for i in members(f):z|=incompatible[i]
        both.update(f|g for g in B if not(g&z))
    return A,B,both,cuts

def classify(bad,A,B,AB):
    if not any(not (bad&t)for t in A) or not any(not (bad&t)for t in B):return -1
    return 0 if any(not (bad&t)for t in AB)else 1

def display(R):
    # Direct recomputation on a row restriction.
    d=[{x:i for i,x in enumerate(sorted(set(v)))}for v in zip(*R)]
    cells=sorted(set((d[0][a],d[1][b])for a,b,c in R))
    A,B,AB,cuts=relation(cells)
    groups=[0]*len(d[2])
    for a,b,c in R:groups[d[2][c]]|=1<<cells.index((d[0][a],d[1][b]))
    bad=sum(1<<i for i,x in enumerate(cuts)if sum(bool(p&x and p&~x)for p in groups)>1)
    return any(not (bad&t)for t in AB)

def replay_core(cells,active):
    filled=0;R=[]
    for j,p in enumerate(active):
        filled|=p
        R.extend((*cells[x],j)for x in members(p))
    for i in members(((1<<len(cells))-1)^filled):R.append((*cells[i],len(active)+i))
    if all(display(R[:j]+R[j+1:])for j in range(len(R))):
        assert not display(R)
        return R
    return None

def search(a,b):
    weights=Counter();stats=Counter();cores=[]
    for F,w in bases(a,b):
        A,B,AB,cuts=relation(F)
        if not AB:continue
        stats['bases']+=1
        m=len(F)
        choices=sorted((p.bit_count()-1,p,
                        sum(1<<i for i,x in enumerate(cuts)if x&p and p&~x))
                       for p in range(1,1<<m)if p&(p-1))
        seen={}
        def rec(start,touched,forbidden,extra,occupied,active):
            for j in range(start,len(choices)):
                cost,p,hit=choices[j]
                e=extra+cost
                if e>=m:break
                stats['nodes']+=1
                bad=forbidden|(touched&hit)
                if bad not in seen:seen[bad]=classify(bad,A,B,AB)
                status=seen[bad]
                if status<0:continue
                stats['pairwise']+=1
                z=occupied|p;Q=active+(p,)
                if status:
                    stats['failures']+=1
                    s=len(Q);u=z.bit_count()
                    assert s<u
                    weights[m,s,u,e]+=w
                    R=replay_core(F,Q)
                    if R:
                        stats['core_presentations']+=1
                        cores.append(R)
                if e<m-1:rec(j+1,touched|hit,bad,e,z,Q)
        rec(0,0,0,0,0,())
    print(a,b,stats,'terms',len(weights),flush=True)
    return {'arity':[a,b],'weights':[[*key,w]for key,w in sorted(weights.items())],
            'stats':stats,'cores':cores}

def coefficient(block,r):
    """C distinguished, A,B unordered. Distinct rows first."""
    a,b=block['arity'];den=factorial(a)*factorial(b)*(1+(a==b))
    table=Counter()
    for m,s,u,e,w in block['weights']:
        j=r-s
        if j<m-u:continue
        count=sum((-1)**(m-u-l)*comb(m-u,l)*(u+l)**j for l in range(m-u+1))
        t=r+e
        table[t]+=Fraction(w*factorial(t)*count,den*factorial(j))
    assert all(x.denominator==1 for x in table.values())
    return {k:int(v)for k,v in sorted(table.items()) if v}

def normalize(R,fix):
    # Brute force all row permutations, sort column labels by occupied masks.
    n=len(R);blocks=[]
    for p in zip(*R):
        S=defaultdict(list)
        for i,z in enumerate(p):S[z].append(i)
        blocks.append(list(S.values()))
    best=None;aut=0
    for order in permutations([1<<i for i in range(n)]):
        q=[]
        for c in blocks:
            q.append(tuple(sorted(sum(order[i]for i in s)for s in c)))
        z=tuple(sorted(q[:2])+[q[2]]if fix else sorted(q))
        if best is None or z<best:best=z;aut=1
        elif z==best:aut+=1
    return best,aut

def words(key):
    V=[]
    for p in key:
        u=[0]*sum(s.bit_count()for s in p)
        for j,s in enumerate(p):
            for i in range(len(u)):
                if s>>i&1:u[i]=str(j)
        V.append(u)
    return [''.join(r)for r in zip(*V)]

def canonical_marked(R):
    # Enumerate names of A,B, leaving the distinguished column unordered.
    U=[]
    for j in range(3):
        U.append({x:i for i,x in enumerate(sorted(set(row[j]for row in R)))})
    T=[tuple(U[j][x]for j,x in enumerate(r))for r in R]
    a,b,c=map(len,U)
    best=None
    for p in permutations(range(a)):
        for q in permutations(range(b)):
            for swap in range(2 if a==b else 1):
                cells=[0]*c
                for x,y,z in T:cells[z]|=1<<(4*p[x]+q[y] if not swap else 4*q[y]+p[x])
                key=a,b,c,tuple(sorted(cells))
                if best is None or key<best:best=key
    return best

def run():
    blocks=[search(a,b)for a in range(2,5)for b in range(a,5)]
    compact=Counter();representatives={}
    for block in blocks:
        for R in block['cores']:
            representatives[canonical_marked(R)]=R
        a,b=block['arity'];den=factorial(a)*factorial(b)*(1+(a==b))
        for m,s,u,e,w in block['weights']:
            for j in range(m-u+1):
                compact[e,s,u+j]+=Fraction(w*comb(m-u,j)*(-1)**(m-u-j),den)
    for key,v in sorted(compact.items()):
        if v:print('weight',*key,v)
    print('weights',sum(bool(v)for v in compact.values()))
    h=Counter();seen=set()
    for R in representatives.values():
        key,stabilizer=normalize(R,False)
        if key in seen:continue
        seen.add(key)
        shape=''.join(map(str,sorted(map(len,key))))
        h[shape,len(R)]+=1
        print('core',shape,len(R),stabilizer,*words(key))
    print('marked',len(representatives),'unmarked',len(seen))
    print(sorted(h.items()))
    assert len(representatives)==85 and len(seen)==51
    for r in range(2,11):
        C=Counter()
        for block in blocks:C.update(coefficient(block,r))
        print('arity',r,dict(sorted(C.items())))
if __name__=='__main__':run()
```
