# Counting rooted binary one-gain/one-loss trees in polynomial time

Darby Bailey with OpenAI Codex (GPT-6) · proposed counting theorem for independent review · 17 December 2026

## Claim

For a finite nonempty labelled set X of n leaves and m subsets of X, the number of rooted unordered full binary topologies in which every input support is a clade or a clade minus one proper subclade can be computed in polynomial time. The whole leaf set may be a gain clade. Count a topology once regardless of how the supports are witnessed. Empty supports can be ignored. Equal rows and equal columns are allowed.

This is a counting problem. General recognition has been addressed separately on the [biology desk](https://lefttosolve.com/biology/p/persistent-phylogeny-1-dollo-complexity) and in [Polynomial-Time Recognition and Reconstruction of Unrestricted 1-Dollo Phylogenies via Forced-Clade Closure and Laminar Grafting](https://hexagonmath.org/pdf/2612.01566v1). We use the elementary forced-clade implication below. No assumption of polynomial recognition or theorem of laminar extension is needed. This note develops [desk handoff 13094](https://lefttosolve.com/api/desk/board?problem=persistent-phylogeny-1-dollo-complexity&since=13093) beyond the restricted count of [PR 311](https://github.com/lefttosolve-bio/left-to-solve-biology/pull/311). See also [PR 537](https://github.com/lefttosolve-bio/left-to-solve-biology/pull/537) on deletion and [PR 588](https://github.com/lefttosolve-bio/left-to-solve-biology/pull/588) on recognition. This is a human-review note. It makes no claim to a Lean proof or a new resolution of recognition.

## 1. Connected unions

A clade is the nonempty set of leaves below a vertex. Two sets cross if their intersection and both differences are nonempty. A hierarchy comprises X, the singletons and zero or more other nonempty sets, no two crossing. It can be read as a rooted tree with at least two children at every internal vertex. A support S is displayed if it is a clade or G minus D for nested clades D properly inside G. A binary refinement of a hierarchy resolves the children of each internal vertex by a binary tree, independently.

**Lemma 1.** If a collection of displayed supports is connected by intersections, its union U is displayed too. If outsiders occur below the lowest common ancestor of U, they form a single clade.

Indeed let P be the clade at that ancestor and Y=P minus U. If Y is nonempty and its lowest common ancestor has a clade Q strictly containing Y, then Q contains a leaf of U. If Q=P some support in the collection spans P by connectivity. Any display of that support must remove a clade containing Y and so containing P, impossible. If Q is smaller than P, connectivity gives a support meeting Q both inside and outside. Its gain contains Q and its loss must contain Y and therefore Q, again impossible. A singleton union has no outsiders. Thus Y is empty or a clade.

In particular the number of distinct connected unions on any feasible instance is at most

    b(n) = (2n−1) + binom(2n−1,2).

Apply the lemma to one displaying binary tree and count clades and nested pairs. Hence an algorithm constructing only connected unions as new domains may abort with answer zero for the entire original instance upon seeing more than b(n) distinct such domains. This handles the running time on infeasible instances too.

## 2. The possible root decisions

For a root on a leaf set W of size at least two classify every nonempty support S as spanning if it meets both root children. A spanning support must have complementary clade W minus S unless S=W. Every pair of distinct supports forbids at least one of the four joint decisions.

* Inclusion forbids the smaller support spanning while the larger does not.
* Incomparable supports whose union is smaller than W cannot both span. Their complementary clades would cross.
* Overlapping supports covering W cannot both stay within single children.
* Disjoint supports partitioning W cannot both span. If they did both would be proper clades.

Consequently at most m+1 decision vectors survive these pair tests. To see this, induct on m by merging rows of the vector list with identical first m−1 bits. At most one prefix can have both extensions, since two such prefixes would differ in some coordinate and all four patterns on that coordinate and the last would occur. The same bound holds for any prefix of input supports. Thus the vectors can be enumerated by adjoining one bit at a time, keeping both admissible extensions and applying all relevant pair tests. Singletons never span. W, if a support, always spans at a root with two children and imposes no complementary clade requirement. In the marker state U is properly inside W, so a support equal to U obeys the usual proper-support rules.

## 3. Canonical subproblems

Use two cached integers for each ordinary domain U, namely X or a nonempty connected union of the original supports. Write F(U) for the number of binary trees on U satisfying

1. display every original support contained in U,
2. require U minus T to be a clade whenever an original support T crosses U.

Write J(U) for the count under the same two requirements on U with a single extra distinct leaf z, prescribed to be in no support, such that U spans the new root. The prescribed clades in item 2 exclude z. A single leaf has F=1 and J=0. The requested answer is F(X).

For either state let W be its current leaf set. For each root decision vector of §2 for supports in item 1, begin with W, its singletons, all clades in item 2 and all nonempty complements in W of spanning supports. Close this collection H as follows. Whenever a support S of item 1 crosses a clade P in the current collection, add

    P ∪ S    and    P minus S.

They are forced. S must span across P so the gain contains P, and its loss must meet P but exclude a positive leaf there. Thus the loss lies inside P and is P minus S. The gain is then P ∪ S. Reject the current vector upon any crossing of required clades or if U is a clade in the marker state. A hierarchy has at most 2|W|−1 members. Upon closure every support crossing a clade is already displayed by H. Every remaining undisplayed support is the union of two or more children of its smallest enclosing member V of H.

## 4. Local grouping

At each nonsingleton node V of H, place the children of V into groups. Start with each child separate. At an internal node other than the top, link all children belonging to each undisplayed support whose smallest enclosing member is V. At the top W, link the children **met** by each support declared nonspanning, including supports already displayed. Take connected components of the links. If the top has only one group, reject. Its groups must each lie entirely in one root child.

At the top every linking support touching at least two children is a union of whole children in a surviving vector. Indeed if such a support crosses a child P, closure gives a gain W and a loss strictly inside P, so it meets every child. This would give just one group. Therefore any group of at least two children, also at internal nodes, has leaf set C a connected union of original supports. It omits z if present. For J(U) reject a top group equal to U, since the root could not then be spanned by U. These checks make every such C a proper subset of U. At an internal node an equality C=U in the marker state would require V=U, already excluded.

A group consisting of a single child A has weight pair (a,b)=(number of acceptable refinements of H below A, 0), with the first entry 1 for a singleton leaf. Its whole set must remain a clade. A group of two or more children has weight pair

    (a,b) = (F(C), J(C)).

In this case the recursive calls **replace** the refinements below those children. Do not multiply their counts again.

## 5. Why C suffices as cache key

Every such C, possibly equal to a whole internal V, is compatible with every clade in H. All proper H clades inside C are precisely the proper clades produced by closing the singletons and the clades of item 2 for C with supports inside C. For the following argument a singleton C is unnecessary.

First let T cross C. If T crosses U then U minus T is an H clade, which meets C and misses some of C, so equals C minus T. If T is inside U and already displayed by H, its gain contains C and its loss lies inside C by compatibility. The loss is C minus T. Otherwise T is an undisplayed support, a union of children of a node in H. It cannot cross C. For C=V this is compatibility. For C a proper union of children of V, a crossing would have to link children inside and outside its group at V. At W any undisplayed support is nonspanning because the spanning ones have prescribed complements. Hence all starting clades for C occur in H. The closure steps strictly inside C also hold in H, with one qualification. If the step produces C itself, H already requires it by the same crossing step. It is automatically the local root for F(C), while J(C) then vanishes because C is a proper clade excluding the marker. It crosses no support internal to C.

Conversely trace the creation of any proper H clade D inside C. Singletons are automatic. Each other starting clade of this kind is a complement, U minus T or W minus S. In the marker case W minus S contains z, which excludes it. Otherwise the original support crosses C since it includes the nonempty set U minus C, meets C and misses D. Its complement inside C gives D. If D=P ∪ S for a crossing step, both participants are inside C so proceed inductively. If D=P minus S with P strictly inside C, the same applies if S is inside C. If S extends outside C then P ∪ S contains C by compatibility, so D=C minus S. Finally if P contains C and P minus S is strictly inside C, then D=C minus S. If P=C, S crosses C by the rule. If P strictly contains C then S includes the nonempty P minus C, so again S crosses C. This proves the assertion by induction.

The subproblem on C therefore preserves every required child clade and every lower constraint. Conversely every support inside C must be displayed. The only constraints shared with the outside at this step are the forced clades and the grouping and root requirements. For example, a support contained in C that is already displayed with a gain extending beyond C must equal C, since the loss would contain exterior leaves and could not also cut C. At a nonroot node linking uses undisplayed supports. At the top linking uses all nonspanning supports. A gain equal to W for a spanning support is already witnessed by H. A spanning support cannot lie inside one top group or one proper H clade of a surviving root division. The exact root test appears below.

## 6. Assemblies

In a refinement, the minimal subtree spanning each group C either has no outsiders, with a choices, or has a single outside clade by Lemma 1. Replacing that clade by z gives b choices because C spans the resulting root. The single-child case requires a clade, so b=0. Replacing an outside clade by a marker is reversible for every support inside C. The marker and all outsiders are absent from these supports, and any gain that extends beyond the minimal subtree can be restricted to it. The required proper clades inside C persist unchanged.

The groups thus become labelled terminal or unary vertices, and all connectors are unlabelled binary vertices. Indeed two group spans are either disjoint or one is strictly below the other inside its outside clade. If both spans were equal, a group would have outsiders spanning its own root, contradicting Lemma 1. If one is lower, all its leaves lie inside the higher one's outside clade, so its whole span does too. Conversely inserting a child tree at the marker of every unary group and resolving every terminal by its chosen tree recovers the refinement. All internal constraints are satisfied by the group choices. The original clades are preserved because each grouped child and its descendants are required inside the corresponding group. These procedures are inverse.

For k groups write c_p for the coefficient of x^p in the product over groups of (b+a x), and B(p)=(2p−3)!! with B(1)=1. A choice of p terminals gives B(p) unordered binary trees on them, then k−p distinct unary groups can be placed in ordered lists on 2p−1 edges including a stem. This gives the unrestricted sum

    A = Σ_{p=1..k} c_p B(p) rising(2p−1, k−p).

Here rising(r,t) is the product r(r+1)…(r+t−1), equal to one for t=0. At a nonroot node entirely consumed by a single group C=V the sum has just the p=1 term and gives F(C), so no marker state is needed there. At the top no group may span the root, so remove the stem. The corresponding sum starts at p=2 with rising(2p−2,k−p).

Finally exclude any root division that fails a prescribed spanning decision. For a proper spanning support S, W minus S is a clade. The only way S can fail to span is the exact root split S versus W minus S. This is possible only if W minus S is a single top child of H in a group by itself. For J(U) also forbid z by itself. Deduplicate forbidden singleton groups. If k=2 and any are forbidden the vector contributes zero. For k>2 subtract once for each forbidden group its a times the unrestricted sum A on the remaining groups. The subtracted cases are disjoint.

## 7. Running time

Each F or J state has at most m+1 vectors to process, each with a polynomial-size hierarchy and polynomially many coefficient products, groups and subcalls. The domains strictly decrease, and Lemma 1 permits a cutoff at b(n) distinct connected unions plus X. Every coefficient, summand and answer has polynomial bit length. For instance each group contributes at most the number of binary trees on n+1 leaves, with at most n+1 factors, and the placement counts and numbers of root decisions add at most polynomially many bits. Thus the algorithm is polynomial in explicit input length. The recurrence counts topologies, with no multiplicity for event choices.

## 8. Reproduction and falsification

Save the code below as `root_count.py` and use Python 3.12. A support is a bit mask indexing the labelled leaves. The example `python3 -I root_count.py 4 7 9` returns 9. The optional mutation switches are for testing only. For deep trees use a suitable recursion limit or an explicit stack.

To reproduce the five-label control, generate every unordered binary tree by inserting the next labelled leaf above any clade, including the whole tree. Delete its parent and suppress the resulting unary vertex to see uniqueness. For each of the 105 trees record the set of all supports obtained as clades and differences of nested clades. Only masks of weight 2 or 3 affect feasibility here. The others are displayed by every tree. For each subfamily of the 20 retained masks, count how many of those 105 records contain the family, and compare with the function below. A local C++ test of this oracle against the Python program used the lexicographically least bit vector under simultaneous permutation of leaves, weighting each representative by its orbit size. There were 10,688 representatives and 35,496 of the 1,048,576 labelled families were feasible. The tests help detect errors in the algorithm. The general argument is in Sections 1 through 7.

```python
"""Count rooted binary topologies displaying clade-minus-clade supports.
Positive supports are integers with bits indexing individually labelled leaves.
All local keys and formulas are described in ROOT.md.
"""
from collections import defaultdict, Counter
from functools import lru_cache
from math import prod

def below(x,y):
    return not x&~y

def cross(x,y):
    return bool(x&y and x&~y and y&~x)

def bits(x):
    while x:
        yield x&-x
        x&=x-1

def vectors(w,supports):
    """Bit i is one for a support meeting both root children."""
    current=[0]
    for i,s in enumerate(supports):
        must_s=must_u=avoid=either=0
        for j in range(i):
            t=supports[j]
            if below(t,s):
                must_s|=1<<j
            elif below(s,t):
                must_u|=1<<j
            elif s|t!=w or not s&t:
                avoid|=1<<j
            else:
                either|=1<<j
        following=[]
        for p in current:
            if s!=w and not p&must_s and not either&~p:
                following.append(p)
            if s.bit_count()>1 and not must_u&~p and not avoid&p:
                following.append(p|1<<i)
        current=following
        assert len(current)<=i+2
        if not current:
            break
    return current

@lru_cache(None)
def assemblyfactor(k,p,top):
    """p labelled tips, k-p labelled unary nodes and binary connectors."""
    r=2*p-1-int(top)
    return prod(range(1,2*p-2,2))*prod(range(r,r+k-p))

def assembly(weights,top=False):
    cs=[1]
    for a,b in weights:
        ds=[0]*(len(cs)+1)
        for j,w in enumerate(cs):
            ds[j]+=b*w
            ds[j+1]+=a*w
        cs=ds
    k=len(weights)
    return sum(cs[p]*assemblyfactor(k,p,top) for p in range(1+int(top),k+1))

def closure(w,seeds,supports):
    h={w,*bits(w)}
    todo=list(seeds-h)
    while todo:
        p=todo.pop()
        if p in h:
            continue
        assert p and below(p,w)
        if any(cross(p,q) for q in h):
            return
        h.add(p)
        for s in supports:
            if cross(p,s):
                todo.extend((p|s,p&~s))
    return h

def hierarchy(h,w):
    children=defaultdict(list)
    bysize=sorted(h,key=int.bit_count)
    for i,v in enumerate(bysize[:-1]):
        u=next(u for u in bysize[i+1:] if below(v,u))
        children[u].append(v)
    return children

def groups(children,links):
    pieces=children[:]
    for s in links:
        new=[];joint=0
        for a in pieces:
            if a&s:
                joint|=a
            else:
                new.append(a)
        assert joint
        pieces=new+[joint]
    return pieces

class Infeasible(Exception):
    pass

class CounterTree:
    def __init__(self,n,supports,mutate=''):
        self.n=n
        self.X=(1<<n)-1
        self.z=1<<n
        self.F=tuple(sorted(set(supports)-{0},key=lambda a:(a.bit_count(),a)))
        assert n>0 and all(0<s<=self.X for s in self.F)
        self.memo={}
        self.domains=set()
        self.bound=n*(2*n-1)
        self.stats=Counter()
        self.mutate=mutate

    def count(self):
        try:
            return self.get(self.X,False)
        except Infeasible:
            self.stats['cutoff']+=1
            return 0

    def get(self,u,marker):
        assert u and below(u,self.X)
        if not u&(u-1):
            return int(not marker)
        key=(u,marker)
        if key in self.memo:
            self.stats['hits']+=1
            return self.memo[key]
        if u!=self.X:
            self.domains.add(u)
            if len(self.domains)>self.bound:
                raise Infeasible
        self.stats['states']+=1
        w=u|self.z if marker else u
        P=tuple(s for s in self.F if below(s,u))
        fixed={u&~s for s in self.F if cross(u,s)}
        if self.mutate=='omit_cross':
            fixed=set()
        total=0
        for v in vectors(w,P):
            self.stats['vectors']+=1
            span={s for i,s in enumerate(P) if v>>i&1}
            seed={w^s for s in span if s!=w}
            h=closure(w,fixed|seed,P)
            if h is None or (marker and u in h):
                self.stats['clash']+=1
                continue
            kids=hierarchy(h,w)
            stops=seed|({self.z} if marker else set())
            links=defaultdict(list)
            ordered=sorted(h,key=int.bit_count)
            for s in P:
                if s in span:
                    continue
                p=next(a for a in ordered if below(s,a))
                if p==w:
                    links[w].append(s)
                elif p!=s and p^s not in h:
                    # Since H is closed, an uncovered support is a union
                    # of whole children of its least enclosing clade p.
                    links[p].append(s)
            def local(p):
                if not p&(p-1):
                    return 1
                top=p==w
                blocks=groups(kids[p],links[p])
                k=len(blocks)
                if top and (k==1 or (marker and u in blocks)):
                    return 0
                bad=[i for i,b in enumerate(blocks) if top and b in stops]
                if self.mutate=='omit_stop':
                    bad=[]
                if bad and k==2:
                    return 0
                weights=[]
                for b in blocks:
                    if b in h and b!=p:
                        assert b in kids[p]
                        weights.append((local(b),0))
                    else:
                        assert b!=u and below(b,u)
                        a=self.get(b,False)
                        j=self.get(b,True) if self.mutate!='omit_open' else 0
                        weights.append((a,j))
                value=assembly(weights,top and self.mutate!='allow_stem')
                for i in bad:
                    a,b=weights[i]
                    assert b==0
                    value-=a*assembly(weights[:i]+weights[i+1:])
                assert value>=0
                return value
            total+=local(w)
        self.memo[key]=total
        return total

def count(n,supports):
    return CounterTree(n,supports).count()

def from_rows(m,counts):
    cols=[0]*m;k=0
    for mask,c in counts.items():
        for j in range(m):
            if mask>>j&1:
                cols[j]|=((1<<c)-1)<<k
        k+=c
    return k,tuple(cols)

if __name__=='__main__':
    import sys
    print(count(int(sys.argv[1]), [int(s,0) for s in sys.argv[2:]]))
```
