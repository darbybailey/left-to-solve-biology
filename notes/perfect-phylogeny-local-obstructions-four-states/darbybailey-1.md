# Counting compatible binary trees at the three-state and four-state boundary

Darby Bailey with OpenAI Codex (GPT-6) · 17 December 2026 · mathematical note for independent review

**Scope.** Fix complete, unordered characters on a common set of labelled leaves. We count distinct unrooted binary topologies on which every character is convex. A colour class must span a subtree vertex-disjoint from the subtrees of the other classes of that character. Labels stay distinct even when their rows agree. Count one topology once regardless of how many choices of ancestral states work.

* With at most three states, counting and unranking take deterministic polynomial time. Exact uniform sampling takes expected polynomial time when the count is positive.
* With four states, counting is #P-complete under polynomial-time Turing reductions, even for compatible inputs. In one version every character has exactly two singleton classes, the others have size at least two, and each taxon is a singleton at most three times. In another version every state has size at least h and every distinct row has multiplicity h for any fixed h≥2.

These concern the number of displays for the compatibility tests in the [four-state problem](https://lefttosolve.com/biology/p/perfect-phylogeny-local-obstructions-four-states). This is a supplementary research note. It supplies neither a six-column obstruction nor an answer to the locality question. See the [December 12 proposal of Watkins](https://projectdiderot.com/papers/bdae610e-cfa9-4403-a9c0-0e535b8a2eb1) on locality. No theorem here assumes that proposal.

**Prior work and credit.** This follows [desk handoff 13082](https://lefttosolve.com/api/desk/board?problem=perfect-phylogeny-local-obstructions-four-states&since=13081) on partial splits. Compare [ururk #351](https://github.com/lefttosolve-bio/left-to-solve-biology/pull/351), [#358](https://github.com/lefttosolve-bio/left-to-solve-biology/pull/358) and [Pe’er et al.](https://doi.org/10.1137/S0097539702406510) on compatibility. [Lam, Gusfield and Sridhar](https://doi.org/10.1137/090776305) and [Gysel, Lam and Gusfield](https://doi.org/10.1186/1748-7188-7-26) address three-state decision and construction. [PerfectPhy, section 3](https://www.mit.edu/~mcoulomb/resources/perfectphy.pdf) enumerates minimal labelled solutions, and [Palacios et al.](https://doi.org/10.1007/s00285-022-01748-w) study resolutions of a given perfect phylogeny. Minimal solutions may have overlapping sets of binary refinements. [Bordewich, Semple and Talbot](https://www.math.canterbury.ac.nz/~c.semple/papers/BST04.pdf) establish hardness for compatible partial triples and quartets. Our restrictions concern complete characters with bounded arity. We make no priority claim.

## Polynomial counting with at most three states

### Encoding

Fix an arbitrary leaf z. Remove it and place the root at its former neighbour, with inverse given by attaching z to the root. Write X for the remaining labels. Cases with fewer than three original labels are trivial. A clade includes a singleton and the entire rooted leaf set. Two subsets cross when they intersect and neither contains the other. Clades do not cross.

A binary character requires the clade not containing z. A ternary character has two classes A and B away from z. Put P=A∪B. Its condition is that **at least two of A, B, P are clades**. Indeed the three minimal connected subtrees spanning the classes must be vertex-disjoint. If they are, extend their colours into the remaining vertices, maintaining connectedness, and contract each colour. Two classes are leaves of the resulting three-vertex path, hence give splits separating each from the rest. Conversely two such splits isolate two classes, leaving the third connected between them. For the class containing z the corresponding rooted clade is P. Singleton states are allowed. Discard one-state columns and duplicates.

### Restrictions inside a clade

Mark X, the singletons, every required binary clade and all A, B, P. For a marked U define F(U) as the number of trees on U satisfying the following tests.

* A required clade crossing U gives zero. Retain required proper subsets of U.
* If P⊆U, keep the original two-of-three rule.
* Otherwise, if two or more terms of the triple cross U, return zero. If one crosses U, force the other terms strictly inside U as clades. Ignore terms equal to U, containing U or disjoint from U.

These are necessary local conditions given that U is a clade. They are sufficient at X. They need not guarantee an extension outside U. A singleton has value one.

For clarity, consider a partition of U into smaller blocks V to be displayed as clades. Suppose each locally forced proper clade lies in a block. For each triple with P⊊U suppose A and B separately lie in blocks. Triples with P=U will be resolved below by requiring a selected side also to lie in a block. Under these conditions the tests inside the blocks are exactly what is needed, independently of how their tops are joined.

To see this, a lower triple either lies entirely in one block or has its two sides in distinct blocks. In the latter case a side strictly smaller than its block is forced, since P crosses that block. A side equal to a block is automatic. This also enforces the original rule across the blocks. For P=U, a selected side Q strictly inside a block makes its complement cross that block, forcing Q. The other blocks lie in the complement. Binary requirements descend immediately. For an exterior triple with P not contained in U, first consider no crossing. Either P is disjoint from U or U lies within one side, so nothing further arises. With one crossing and a nonempty proper forced side Q inside U there are just two cases. If P crosses U, its intersection with U is Q and its other side is outside U. If a side crosses U, P contains U and Q is the part of U outside the crossing side. In either case the same crossing persists on a subblock containing Q properly, and all other subblocks impose no extra restriction. If there is no proper forced side, U is inside one side or disjoint from P and no test descends. This proves the asserted factorization for any such partition. It also proves necessity of the block tests for a valid tree displaying these blocks.

### Splits at the top of a state

Each distinct unordered split A|B with P=U requires at least one side as a clade. Enumerate vectors choosing one side of each, rejecting crossings between choices as soon as they arise. For any two distinct splits, some pair of sides crosses. Otherwise all four intersections are nonempty, which already gives a crossing, or one intersection is empty, in which case the complements of those disjoint sides cross since the splits are distinct. Thus the vectors on t splits number at most t+1. Indeed two different surviving prefixes could not both extend in both ways, as that would realize all four combinations on the new coordinate and a coordinate where they differ. Each step adds at most one prefix to the count.

For one vector impose all its chosen clades. A valid tree is counted twice exactly when it displays both sides of one split. Such a split must be the actual binary root cut and is unique. Subtract once for each pair of enumerated vectors differing in one position. If their differing sides are A,B the intersection requires the root cut A|B. It has size F(A)F(B) when all the edges defined next lie in individual sides, and zero otherwise. This follows by the factorization above and the necessity of the edge test below. No higher correction occurs.

### The component calculation

For a fixed vector, put a hyperedge on U for each forced proper clade, each chosen side, and each of A and B separately from every lower triple with P⊊U. Keep isolated vertices. Each edge must lie in one root child. Indeed if a lower side spans the root then neither it nor its proper union P can be a clade. Write C₁,…,Cₖ for the components. If k=1 and |U|>1 the vector contributes zero.

In a satisfying tree take the inclusion-maximal displayed members of the following list of proper subsets of U. Use singletons, forced and chosen clades, and all three terms of each lower triple. These maximal clades partition U. Every edge lies in one of them. A lower side is either displayed itself or is contained in its displayed union. Hence each entire component lies in a single maximal clade. Conversely the only listed set able to meet more than one component is a lower union P. Therefore each maximal clade is one component or the union of exactly two, with those two components precisely the two sides of that lower triple. In particular all components must be marked, even those not displayed.

On the components draw an ordinary simple graph with edge CD whenever a lower triple has sides C and D exactly. A maximal clade containing both components C,D must display at least one of them. If it displays both, treat them as individual blocks. Otherwise keep their union as a paired block. This decomposition is unique. In particular, a nondisplayed C incident with CD forces C∪D and D to be clades. A second neighbour E would force the crossing clade C∪E. Thus C has degree one. The only possible paired edges have a degree-one endpoint. These edges form disjoint stars and isolates.

A single block C has weight f_C=F(C). A paired block CD has weight

    w_CD = F(C∪D) − F(C)F(D).

Indeed the triple for CD forces at least one of C,D inside the union. Displaying both is exactly the direct root split there. Its count is the product by the block argument. Explicitly, each forced or selected edge inside C∪D is contained in C or D. A triple entering from outside the union forces only an internal side already lying in a component. Other triples whose union equals C∪D must also have sides C and D, since a lower side cannot straddle two components. Thus the subtraction is exact. Nonzero weights require a degree-one endpoint by the same crossing test, including when the neighbour lies outside C∪D.

Conversely select any matching of these star edges, use a paired tree for each selected edge and a single tree for each remaining vertex. Join the resulting units by an arbitrary rooted binary tree. The factorization proves validity. Each paired tree has exactly one nondisplayed component and this identifies its unique partner. A union of two displayed components arising incidentally in the joining tree is never counted as a pair. There is no overcount.

For each star S, including isolated vertices, form

    ∏_{C∈S} f_C + t ∑_{CD∈E(S)} w_CD ∏_{J∈S except C,D} f_J.

Multiply the polynomials. If the coefficient of t^s is h_s the vector contributes Σ_s h_s B(k−s), with B(j)=(2j−3)!! and B(1)=1, since these are the counts on j labelled units. This formula uses no division and permits zero weights.

### Complexity

All calls are on marked strictly smaller sets, including the union of each possible pair. For n ordinary labels and m columns there are at most n+3m+1 distinct states. Each uses polynomially many set operations, orientation tests, polynomial multiplications and exact integer sums and products. All counts have polynomial bit length. For example even listing all matchings abstractly adds only O(n log n) bits to the product of disjoint topology counts, and there are at most m+1 orientation vectors to sum. Memoization gives deterministic polynomial bit complexity. The desired answer is F(X).
## Unranking and exact sampling

### Canonical sides and paired blocks

At a marked domain U orient the distinct ternary pairs with P=U by choosing one side as a clade. Give each split A|B a fixed preferred side, say A if its bit mask is smaller. If the vector chooses the other side B, **exclude the root cut A|B**. The split constraint requires at least one side as a clade. When both are clades their partition is exactly the binary root division. Thus each tree chooses a unique vector, taking the preferred side in any ambiguity. All such choices are laminar since they are clades of the tree.

For each orientation vector the connected components are made as in the counting proof. Every forced proper clade, every selected side and each separate lower side is linked internally. Discard a vector when there is only one component at a nonsingleton node or any component is unmarked.

An ordinary component C used as its own block carries its usual tree family F(C). A paired block joins two components C,D from a lower pair whose union is strictly inside U. Replace its weight F(C∪D)−F(C)F(D) by **the state on C∪D that excludes the root cut C|D**. The defining ternary pair is present there. It forces one of C,D to be a clade. The extra exclusion imposes exactly one. Implement this by excluding that cut for both orientations in that state. The exclusion is local and is never inherited as an unrelated constraint. At most one extra call per original ternary pair is needed beyond the ordinary marked states.

Only edges with a degree-one endpoint can be paired, so these choices are disjoint stars. In each star choose no edge or exactly one edge. Each remaining component is used individually. The component lemma guarantees that different star choices cannot produce the same topology, since the nondisplayed component of a pair identifies its unique neighbour and hence the joining block.

### 2. Counting permitted skeletons

Every excluded root cut arises from a split for which one side S is a selected clade and hence a linking edge. It therefore suffices to forbid the tip labelled S as a direct root child in the tree joining the blocks. Indeed if the component containing S is larger than S, the root cut cannot occur. The same is true if that component is paired with another, since each joining block is a proper clade. Otherwise S is one whole terminal block, so the excluded cut occurs exactly when this block is a direct root child. This applies equally to the extra exclusion in paired states.

For each option within a star record h, the number of resulting units, and r, the number among them that are prohibited as direct root children. Its weight is the product of its smaller-state counts. Multiply the bivariate polynomials in these two counts across stars, retaining suffix coefficient tables. At fixed totals h and r, the number of legal joining trees is

    L(h,r) = (2h−3)!! − r(2h−5)!!  for h≥3,
    L(2,r) = 1 if r=0, 0 otherwise.

Only h≥2 occurs for a nonempty answer at a nonsingleton node. This is a nonnegative shape constant. Each excluded direct root tip has an arbitrary binary topology on the opposite side, and at h≥3 the exclusions are disjoint. Thus the total is a sum of nonnegative terms, the products of the corresponding coefficients and L(h,r).

### 3. Indexing a legal joining tree

A deterministic traversal orders the clades, including the root when allowed. For h=2 the unique permitted tree has the two tips. For h=1 only the unrestricted helper case is needed.

For h≥3 designate the last banned tip t if r>0, and otherwise the last tip in a fixed order. Delete it and suppress its former binary parent. Reversing this operation inserts t beside one clade of the smaller tree. The root clade may be chosen exactly when t is unrestricted.

* If the smaller tree obeys all its own bans, there are 2h−3−1[r>0] insertion positions. Divide by this number to select the predecessor index and the insertion position.
* Otherwise t was banned and the predecessor has exactly one exposed forbidden root tip. The only repair puts t beside that tip. Choose the exposed tip and an arbitrary binary tree on the remaining h−2 labels. With h=3 and both remaining tips forbidden there is no such repair, since the predecessor has two exposed forbidden tips.

These cases are disjoint, exhaustive and reversible because the deleted label was specified in advance. They give every joining tree a unique index.

### 4. Indexing the whole topology

Use cumulative lengths to pick the orientation vector and the totals h,r. Split the residual rank between the joining-tree index and an index into the coefficient at those totals. At each star, its options have lengths given by the product of their own weights with the suffix coefficient for the residual totals. Choose by cumulative length and split the resulting rank by integer division. Do the same for the independent smaller blocks, then substitute the indexed trees into the indexed joining skeleton. Recursion ends at clades of size one.

The marked sets and all paired exclusion states are polynomially many. The two coefficient indices are at most the number of leaves. Every value has polynomial bit length, since it counts assemblies of distinguishable subtrees on disjoint leaf sets, with at most polynomially many local choices per star. Each unranking call visits only selected alternatives, and its recursive blocks are proper subsets disjoint at each level. Both construction and individual unranking take polynomial time.

## Hardness with four states

Think of each binary column with exactly two missing entries as a complete four-state column with a separate singleton colour at each missing entry. In the construction both observed sides have size at least two. The column is convex exactly when some edge separates the two observed sides. Indeed two disjoint hulls can be separated by such an edge, and singleton leaves cannot lie in either hull. An all-zero observed anchor z is present in every column. As above, remove z and root at its neighbour. For positive set P and holes M the exact condition is that the lowest common ancestor of P has no descendant leaves outside P∪M. Its clade then gives the completed positive side. In particular repeated P with different M impose the intersection of their upper bounds. Distinct completions of the same tree carry no extra weight.

### Two holes encode partial injections

Use [Valiant's #P-completeness of the zero-one permanent](https://doi.org/10.1016/0304-3975(79)90044-6), equivalently counting perfect matchings in a balanced bipartite graph. An isolated vertex makes the requested count zero. To bound degrees by three, replace each positive-degree vertex v of degree h by a path on 2h−1 new vertices. Use its h odd positions as distinct ports for its original edges. In every perfect matching exactly one port is matched externally. The h−1 even positions must be paired internally to distinct odd positions, leaving one odd port. Once it is specified, the two remaining paths of even size have unique matchings. This is a bijection to the old perfect matchings.

Let G be this graph on an even number n of vertices. Introduce one ordinary leaf for each vertex. For every edge uv make a two-option gadget. Add 3−deg(v) one-option gadgets at each v. Thus each vertex has exactly three options incident to it. Write m for the total number of gadgets.

Each two-option gadget for uv has three new private leaves a,b,c and two columns, written as (positive set, hole set), with every unspecified entry zero.

    ({a,b}, {c,u})     ({b,c}, {a,v}).

Each one-option gadget for u starts identically except the second upper bound is just {a,b,c}. Implement that bound using two columns

    ({b,c}, {a,d})     ({b,c}, {a,e})

with fresh auxiliary leaves d,e, in place of the second column above. Intersecting the two upper bounds gives the required bound. Each column has two positives and two holes. Each private or auxiliary leaf has at most two holes, each ordinary vertex leaf exactly three. The designated anchor z and any extra neutral leaves are fully observed zeros.

For a gadget write C={a,b,c}. One of the two positive pairs must span C's lowest common ancestor. Therefore its clade is C itself, or C plus exactly one permitted endpoint. On C all three rooted binary topologies work. For C plus u the pair {a,b} necessarily spans the root and {b,c} must be a clade. Indeed u cannot be under the span of {b,c}, and its span cannot equal C since C spans C plus u. Contracting {b,c} leaves three labelled units of which the two units from C must span. Precisely two topologies work. The same count holds for v, when available.

Distinct gadget spans cannot nest since they have disjoint private triples and at most one outsider each. Thus every vertex leaf can be used at most once. Conversely any selection of gadgets injectively assigned to incident vertex leaves, followed by independent allowed internal choices and an arbitrary binary tree on the remaining units, gives a solution. This representation is unique by the actual spans. In particular the all-closed selection always works.

### Recovering perfect matchings

Let R_s count selections of s gadgets injectively assigned to allowed endpoints. Put K=n+m plus the number of auxiliary leaves, excluding the anchor. With t extra fully observed zero leaves the oracle returns exactly

    T_t = Σ_{s=0..min(n,m)} R_s 3^(m−s) 2^s B(K+t−s).

Query t=0 through min(n,m). Factoring out 3^(m−s) 2^s B(K−s) from column s leaves evaluations of

    p_t(q) = ∏_{j=0..t−1} (2q+2j−1)

at distinct q=K−s. These polynomials have degrees t and nonzero leading coefficients, so the interpolation matrix is invertible. Exact rational elimination has polynomial bit complexity by the polynomial bit bounds on entries and minors.

Let R(x)=Σ R_s x^s. In the reverse perspective each vertex either stays unused or picks one of its three incident gadgets with weight x. The forbidden collisions are the two endpoints of an original edge both choosing its gadget. By inclusion-exclusion, only sets of collisions that form a matching can contribute. Consequently

    R(x) = Σ_{M matching of G} (−x²)^|M| (1+3x)^(n−2|M|).

At x=−1/3 all nonperfect matchings disappear. Thus the permanent is exactly (−9)^(n/2) R(−1/3). The construction and oracle queries are polynomial size. Membership in #P follows by guessing a canonical encoding of the rooted labelled binary topology, for instance giving the two children in order of least label, then applying the span tests. No fillings are guessed.

## Strengthening. Every state can be large

Fix an integer h≥2. The same hardness holds for complete characters with exactly four states each, with every state containing at least h labels, and with every distinct row occurring exactly h times. All these instances are compatible. Labels continue to be distinguished when counting.

Start with the complete four-state instances above, on N labelled leaves, replacing each leaf u by a set U of four blocks of h labelled copies each. Keep all old columns constant within U. Add four columns for this U. For each edge ij of the cycle 12,23,34,41 use as states the union of blocks i and j, the other two blocks separately, and the entire outside of U. The rows of any one block coincide. Different blocks within U are distinguished by the cycle columns, and blocks in different copies of the gadget are also distinguished.

In any display the four merged-pair hulls make a connected set covering U, since successive pairs have a common block. Each avoids the hull of the outside, which is the same in every one of the four columns. Thus the split isolating U is forced. For any block, the two cycle edges avoiding it form a path on the other three blocks. The union of those two hulls covers those three blocks and avoids the chosen block's hull. Therefore on the unrooted restriction to U every individual block is separated from the others. Conversely these four pendant blocks in the restriction suffice for all four columns, provided U itself is separated. The path connecting any two of them avoids both remaining blocks. The outside attachment can be placed on any edge of the restriction to U.

There are exactly three unrooted binary arrangements of four pendant blocks. Each block has B(h) internal arrangements and each resulting restriction on 4h leaves has 8h−3 edges for reattaching the outside. Contracting the pendant sets U restores the original topology. Conversely expanding each contracted leaf independently preserves all old display conditions, because each whole set U has one colour in each old column. The number of expanded solutions per original tree is exactly

    [3 (8h−3) B(h)^4]^N.

This positive explicitly computable factor completes the reduction. For h=2 it is 39 per original leaf. A check by literal vertex hulls on all 135,135 rooted trees on eight leaves found 39 choices. Using just the three edges of a star instead permits 195 choices. Imposing all six edges gives 39 again.

## Reproduction

The mathematical claims rest on the arguments above. The following tests are for falsification. Run the three blocks separately as specified with Python 3.12 and assertions enabled. For deep input increase the recursion limit or use an explicit stack.

### Counting

Save as `count3.py`. The outgroup is implicit, and n is the number of other leaves. Each pair of nonempty disjoint bit masks gives the classes away from the outgroup. Binary characters supply fixed clade masks. Leave the mutation option at its default for correct results. For example `count(4, [(1,6)])` returns 5. Removing paired blocks gives 3.


```python
"""Count compatible binary leaf-labelled trees for complete <=3-state columns.
For each ternary column (A,B) are nonempty disjoint masks for its two classes
away from the distinguished outgroup. Binary columns go into fixed. n counts
ordinary labels only. No ancestral assignments or root choices are counted.
"""
from functools import lru_cache
from itertools import combinations
from math import prod

def sub(a,b):
    return a&b==a

def cross(a,b):
    return bool(a&b and a&~b and b&~a)

def orientations(splits):
    ways=[()]
    for j,ab in enumerate(splits):
        ways=[w+(a,) for w in ways for a in ab if all(not cross(a,b) for b in w)]
        assert len(ways)<=j+2
    return ways

def components(units,edges):
    parts=list(units)
    for e in edges:
        q=e
        fresh=[]
        for c in parts:
            if c&e:q|=c
            else:fresh.append(c)
        fresh.append(q)
        parts=fresh
    return sorted(parts)

def count(n,pairs,fixed=(),mutation='',stats=None):
    if n<1:raise ValueError('at least one ordinary label required')
    full=(1<<n)-1
    fixed=set(fixed)
    triples=set()
    for a,b in pairs:
        if a<=0 or b<=0 or a&b or a|b>full:raise ValueError('invalid ternary column')
        triples.add((min(a,b),max(a,b),a|b))
    if any(a<=0 or a>full for a in fixed):raise ValueError('invalid binary column')
    marked={1<<i for i in range(n)}|{full}|fixed|{s for t in triples for s in t}
    B=[1,1]
    for j in range(2,n+1):B.append(B[-1]*(2*j-3))

    @lru_cache(None)
    def F(u):
        assert u in marked
        if u&(u-1)==0:return 1
        units=[1<<i for i in range(n) if (u>>i)&1]
        lower=[]
        splits=[]
        edges=set()
        for q in fixed:
            if cross(q,u):return 0
            if q!=u and sub(q,u):edges.add(q)
        for a,b,p in triples:
            if p==u:
                splits.append((a,b))
            elif sub(p,u):
                lower.append((a,b))
                edges.update([a,b])
            else:
                misses=sum(cross(q,u) for q in (a,b,p))
                if misses>=2:return 0
                if misses==1:
                    edges.update(q for q in (a,b,p) if q!=u and sub(q,u))
        def assemble(vector):
            cs=components(units,edges.union(vector))
            k=len(cs)
            if k==1 or any(c not in marked for c in cs):return 0
            f={c:F(c) for c in cs}
            adjacent={c:set() for c in cs}
            for a,b in lower:
                if a in f and b in f:
                    adjacent[a].add(b)
                    adjacent[b].add(a)
            weights={}
            for a in cs:
                for b in adjacent[a]:
                    if a<b and min(len(adjacent[a]),len(adjacent[b]))==1:
                        w=F(a|b)-f[a]*f[b]
                        assert w>=0
                        if w:weights[a,b]=w
            if mutation=='drop_pairs':weights.clear()
            coeff=[1]
            for star in components(cs,[a|b for a,b in weights]):
                g=[c for c in cs if c&star]
                closed=prod(f[c] for c in g)
                opened=sum(w*prod(f[c] for c in g if c!=a and c!=b)
                           for (a,b),w in weights.items() if a&star)
                tmp=[0]*(len(coeff)+bool(opened))
                for i,v in enumerate(coeff):
                    tmp[i]+=v*closed
                    if opened:tmp[i+1]+=v*opened
                coeff=tmp
            return sum(v*B[k-i] for i,v in enumerate(coeff))
        ways=orientations(sorted(splits))
        total=sum(assemble(w) for w in ways)
        if mutation!='skip_intersections':
            for v,w in combinations(ways,2):
                diff=[(a,b) for a,b in zip(v,w) if a!=b]
                if len(diff)==1:
                    a,b=diff[0]
                    if all(sub(q,a) or sub(q,b) for q in edges.union(v)):
                        total-=F(a)*F(b)
        assert total>=0
        return total
    result=F(full)
    if stats is not None:
        stats.update(states=F.cache_info().currsize,marked=len(marked))
    return result
```

### Five-label control

Save alongside as `check_small.py` and run `python3 check_small.py`. Insert the next leaf beside any rooted clade. Each tree has a unique predecessor by deleting that leaf and suppressing its parent. Cutting any two distinct edges, including the stem to the outgroup, generates the displayed ternary characters. There are 15 trees, 15 non-universal partitions and 32,768 families after discarding universally displayed characters. Exactly 326 have a display, with 480 tree-family incidences in total. A separate comparison also passed on 7,208 seeded ternary and 3,000 mixed binary/ternary instances. These finite controls cannot establish the general theorem.


```python
"""Reproduce the exhaustive five-leaf example with literal edge cuts."""
from itertools import combinations
def trees(n):
    if n==1:
        yield (1,)
        return
    t=1<<(n-1)
    for data in trees(n-1):
        for c in data:
            yield (t,c|t)+tuple(q|t if q!=c and q&c==c else q for q in data)

def cuts(t):
    return {tuple(sorted((a&~b,b&~a) if not a&b else (a&b,a^b)))
            for a,b in combinations(t,2)}
def test(count):
    records=[cuts(t) for t in trees(4)]
    core=sorted(set.union(*records)-set.intersection(*records))
    assert len(core)==15 and len(records)==15
    total=feasible=0
    for m in range(1<<len(core)):
        f=[p for i,p in enumerate(core) if (m>>i)&1]
        expected=sum(set(f)<=r for r in records)
        assert count(4,f)==expected
        total+=expected
        feasible+=int(expected>0)
    assert (feasible,total)==(326,480)
    print('PASS',len(records),len(core),1<<len(core),feasible,total)
if __name__=='__main__':
    from count3 import count
    test(count)
```

### Deterministic unranking

Save as `sampler.py`. The same encoding is used. For example, `Family(4, [(1,6)]).unrank(0)` returns a nested pair representation with singleton bit masks at the tips. Attach z at its root. In a local independent comparison, the indexed trees were also tested against literal topology sets on small inputs.


```python
"""Positive recurrence and deterministic unranking on labelled binary trees.
The n ordinary leaves have one-bit labels 1,2,4,... . The outgroup is implicit.
A ternary column is the pair of its two non-outgroup classes, binary ones are fixed.
"""
from collections import Counter
from functools import lru_cache
from math import prod
from random import SystemRandom

def subset(a,b):
    return not a&~b

def cross(a,b):
    return bool(a&b and a&~b and b&~a)

def leaves(mask):
    while mask:
        yield mask&-mask
        mask&=mask-1

@lru_cache(None)
def binary(n):
    assert n>=1
    return prod(range(1,2*n-2,2))

def shapes(h,r):
    if h<2:return 0
    if h==2:return int(r==0)
    assert 0<=r<=h
    return binary(h)-r*binary(h-1)

def positions(t,stem):
    if stem:yield ()
    if isinstance(t,tuple):
        for i in (0,1):
            for sub in positions(t[i],True):yield (i,)+sub

def insert(t,path,leaf):
    if not path:return (t,leaf)
    i=path[0]
    if i==0:
        return insert(t[0],path[1:],leaf),t[1]
    return t[0],insert(t[1],path[1:],leaf)

def skeleton(labels,bans,rank):
    """Distinct terminal labels, excluding direct banned tips at the root."""
    h=len(labels);r=len(bans)
    if h==1:
        assert not r and not rank
        return labels[0]
    assert 0<=rank<shapes(h,r)
    if h==2:
        return labels[0],labels[1]
    item=bans[-1] if r else labels[-1]
    rest=tuple(i for i in labels if i!=item)
    forbidden=bans[:-1] if r else ()
    slots=2*h-3-int(bool(r))
    block=shapes(h-1,len(forbidden))*slots
    if rank<block:
        q,j=divmod(rank,slots)
        t=skeleton(rest,forbidden,q)
        return insert(t,list(positions(t,not r))[j],item)
    # Exactly one exposed prohibited tip on the predecessor.
    assert r>=2 and (h>3 or r<3)
    q,j=divmod(rank-block,binary(h-2))
    exposed=forbidden[q]
    other=skeleton(tuple(i for i in rest if i!=exposed),(),j)
    return (exposed,item),other

def substitute(t,parts):
    if isinstance(t,int):return parts[t]
    return tuple(substitute(c,parts) for c in t)

def orientations(options):
    rows=[()]
    for a,b in options:
        rows=[row+(s,) for row in rows for s in (a,b) if not any(cross(s,t) for t in row)]
    return rows

def partition(u,edges):
    parts=set(leaves(u))
    for e in edges:
        if not e:continue
        met={s for s in parts if s&e}
        parts-=met
        parts.add(sum(met))
    return sorted(parts)

class Leaf:
    def __init__(self,mask,count=1):
        self.mask=mask;self.count=count
    def unrank(self,i):
        assert i==0 and self.count==1
        return self.mask

ZERO=Leaf(0,0)

class Union:
    def __init__(self,values):
        self.values=values
        self.count=sum(p.count for p in values)
    def unrank(self,i):
        for v in self.values:
            if i<v.count:return v.unrank(i)
            i-=v.count
        raise IndexError

class Choice:
    """An option for one star. Zero or one designated pair is joined."""
    def __init__(self,nodes,forbidden):
        self.nodes=nodes
        self.count=prod(x.count for x in nodes.values())
        self.bans=tuple(sorted(forbidden.intersection(nodes)))
        self.units=len(nodes)
        self.r=len(self.bans)
    def draw(self,rank):
        t={}
        for q,x in self.nodes.items():
            rank,j=divmod(rank,x.count)
            t[q]=x.unrank(j)
        assert not rank
        return t

class Product:
    def __init__(self,stars):
        self.stars=stars
        D=[None]*(1+len(stars))
        D[-1]={(0,0):1}
        for i in range(len(stars)-1,-1,-1):
            c=Counter()
            for option in stars[i]:
                for (h,r),v in D[i+1].items():
                    c[h+option.units,r+option.r]+=v*option.count
            D[i]=dict(c)
        self.coeff=D
        self.count=sum(v*shapes(h,r) for (h,r),v in D[0].items())
    def unrank(self,i):
        assert 0<=i<self.count
        for (h,r),w in self.coeff[0].items():
            z=w*shapes(h,r)
            if i<z:break
            i-=z
        shape,i=divmod(i,w)
        inside={};bans=[]
        for j,star in enumerate(self.stars):
            for o in star:
                tail=self.coeff[j+1].get((h-o.units,r-o.r),0)
                z=o.count*tail
                if i<z:
                    rank,i=divmod(i,tail)
                    inside.update(o.draw(rank))
                    bans.extend(o.bans)
                    h-=o.units;r-=o.r
                    break
                i-=z
            else:
                raise AssertionError
        assert h==r==i==0
        q=skeleton(tuple(sorted(inside)),tuple(sorted(bans)),shape)
        return substitute(q,inside)

class Family:
    def __init__(self,n,pairs,fixed=()):
        if n<1:raise ValueError
        self.n=n;self.x=(1<<n)-1
        self.hard=set(fixed)
        self.pairs=sorted({(min(a,b),max(a,b))for a,b in pairs})
        if any(a<=0 or a>self.x for a in self.hard):raise ValueError
        if any(a<=0 or b<=0 or a&b or a|b>self.x for a,b in self.pairs):raise ValueError
        self.marked={self.x}|self.hard|set(leaves(self.x))|{s for a,b in self.pairs for s in (a,b,a|b)}
        self.cache={}
        self.root=self.get(self.x)
        self.count=self.root.count
    def get(self,u,avoid=None):
        key=u,avoid
        if key not in self.cache:
            self.cache[key]=self.node(u,avoid)
        return self.cache[key]
    def node(self,u,avoid):
        if not u&(u-1):return Leaf(u)
        if u not in self.marked:return ZERO
        if any(cross(f,u)for f in self.hard):return ZERO
        links={f for f in self.hard if f!=u and subset(f,u)}
        orient=[];lower=[]
        for a,b in self.pairs:
            p=a|b
            if p==u:
                orient.append((a,b))
            elif subset(p,u):
                links.update([a,b]);lower.append((a,b))
            else:
                conflict=[s for s in (a,b,p) if cross(s,u)]
                if len(conflict)>=2:return ZERO
                if conflict:
                    links.update(s for s in (a,b,p) if s!=u and subset(s,u))
        if avoid:assert avoid in orient
        plans=[]
        for vector in orientations(orient):
            forbidden={s for pair,s in zip(orient,vector) if pair[1]==s or pair==avoid}
            cs=partition(u,links.union(vector))
            if len(cs)<2 or any(c not in self.marked for c in cs):continue
            ordinary={c:self.get(c)for c in cs}
            degree=Counter()
            edges=[(a,b) for a,b in lower if a in ordinary and b in ordinary]
            for a,b in edges:
                degree[a]+=1;degree[b]+=1
            usable=[(a,b)for a,b in edges if min(degree[a],degree[b])==1]
            stars=[]
            for region in partition(u,list(cs)+[a|b for a,b in usable]):
                area=[c for c in cs if c&region]
                current={c:ordinary[c]for c in area}
                choices=[Choice(current,forbidden)]
                for a,b in usable:
                    if not a&region:continue
                    new={s:v for s,v in current.items()if s!=a and s!=b}
                    new[a|b]=self.get(a|b,(a,b))
                    choices.append(Choice(new,forbidden))
                choices=[o for o in choices if o.count]
                if not choices:break
                stars.append(choices)
            else:
                product=Product(stars)
                if product.count:plans.append(product)
        return Union(plans)
    def unrank(self,i):
        if not 0<=i<self.count:
            raise IndexError('Rank outside feasible range')
        return self.root.unrank(i)
    def sample(self,rng=None):
        if not self.count:raise ValueError('No displayed tree')
        return self.unrank((rng or SystemRandom()).randrange(self.count))
```
