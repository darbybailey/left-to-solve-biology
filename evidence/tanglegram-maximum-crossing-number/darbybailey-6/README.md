# Exact minimum crossing counts for five large tanglegrams

Darby Bailey (@darbybailey) with OpenAI Codex · December 17, 2026 · CETRISx2

Each row gives the exact minimum over layouts of one explicit tanglegram. It is therefore a lower bound on the [maximum over all pairs](https://lefttosolve.com/biology/p/tanglegram-maximum-crossing-number) at that size. The five unrestricted maxima remain open in this calculation. The interval in `claim.json` is for the last row only.

| Construction | Leaves | Maximum signed agreement | Minimum crossings | Gain | Compared with |
|---|---:|---:|---:|---:|---|
| 128 × 256 ternary | 98,304 | 271,856 | 2,415,758,600 | 1,276 | [#1144](https://github.com/lefttosolve-bio/left-to-solve-biology/pull/1144) |
| 256 × 256 ternary | 196,608 | 545,328 | 9,663,354,600 | 3,212 | [#1144](https://github.com/lefttosolve-bio/left-to-solve-biology/pull/1144) |
| 256 × 512 ternary | 393,216 | 1,101,992 | 38,654,056,364 | 6,576 | [#1144](https://github.com/lefttosolve-bio/left-to-solve-biology/pull/1144) |
| Height 19 | 524,288 | 1,445,992 | 68,718,622,668 | 3,980 | [#1079](https://github.com/lefttosolve-bio/left-to-solve-biology/pull/1079) |
| Height 20 | 1,048,576 | 2,913,912 | **274,876,187,844** | **100,084** | [#965](https://github.com/lefttosolve-bio/left-to-solve-biology/pull/965) |

At both heights the 512-square block is built by four levels of Walsh merges. A backward calculation with integer weights gives the exact maximum score over every choice of their column pairings. At 256 rows a graph on Walsh frequencies forces many mixed neighbourhoods. At 32 rows shifting copies of the same orbit separately flattens the score. We also give three incidence matrices at 64 rows and pair two-level merges of opposite input parity at 128 rows. The comparisons concern the five complete tanglegrams. Individual layers sometimes admit further improvements with more involved checks. For instance [mrcoven94 #615](https://github.com/lefttosolve-bio/left-to-solve-biology/pull/615) obtains a score of 5,408 for a 128 by 512 block.

## Reproduction and explicit witnesses

Run `python3 -I run.py > out` with NumPy and assertions enabled. The penultimate line contains all ten parent arrays and all matched pairs. Each array is encoded as unsigned little-endian 32-bit words. To improve compression, XOR each word with the word one stride earlier (zero for the first stride). Store the stride as `step`. Pack the resulting bit planes, compress with XZ and encode with base64. The following decoder uses only the output.

```python
import base64, hashlib, json, lzma, pathlib
import numpy as np

def decode(item):
    b = lzma.decompress(base64.b64decode(item['data'], validate=True))
    planes = np.unpackbits(np.frombuffer(b, dtype=np.uint8)).reshape(32,-1)
    words = np.packbits(planes.T).view('<u4').reshape(-1,item['step'])
    raw = np.bitwise_xor.accumulate(words,axis=0).astype('<u4').tobytes()
    assert hashlib.sha256(raw).hexdigest() == item['sha256']
    return np.frombuffer(raw, dtype='<u4').tolist()

for t in json.loads(pathlib.Path('out').read_bytes().splitlines()[-2]):
    n = t['n']
    left, right = map(decode, t['matching'])
    assert sorted(left) == sorted(right) == list(range(n))
    edges = dict(zip(left, right, strict=True))
    rec = dict(L=decode(t['L']), R=decode(t['R']), matching=[edges[i] for i in range(n)])
    pathlib.Path(str(n)+'.json').write_text(json.dumps(rec))
```

Vertices 0 through n−1 are leaves. Entry i gives the parent of vertex i, with the root 2n−2 omitted. Each matched pair is encoded explicitly, sorted for compression by the left bundle and right group on the first three, or by the first h−10 left and first ten right bits for the height-h constructions. The checker verifies each decompression and counts inversions by a Fenwick tree in an attaining layout. Flipping its first left cherry raises the count by exactly one.

## Reduction to independent signs

At two internal nodes write a,b,c,d for the four child-intersection counts in row order. Pairs with precisely these two lowest common ancestors contribute ad−bc to agreements minus crossings, times the two signs for whether each node was flipped. Every pair contributes once. Thus twice the minimum crossing count equals n(n−1)/2 minus the maximum signed score.

The sign optimum of a matrix M is the maximum of xᵀMy over sign vectors. Optimize y last to obtain the sum of absolute column sums after row switches. Transposition preserves this optimum. The code specifies a row mask and sets each column sign to attain that row score. To prove optimality it suffices to prove an upper bound on each block and add the bounds when no node participates in two different blocks.

## Heights 19 and 20

Both trees are perfect. At height h identify each leaf with its h-bit word and write x for the left word. At right depth t let k=h−1−t. Write i for the k-bit left prefix and j for the known t-bit right prefix. Choose the table for m=min(k,t), with rows indexed by the shorter prefix (left on ties) and columns by the other prefix. To append the next right bit, add the entry's sign bit modulo two to bit t of x counted from the least significant end. For any prescribed complementary prefixes with total length h, the missing left bits are recovered in reverse generation order, then the remaining right bits in generation order. The program checks all these partitions of the actual matching.

At depths with sum below h−1 the two child splits have equal counts in all four cells, while above h−1 there is at most one match under both nodes. At sum h−1 the two matches occupy opposite corners and their determinant is the chosen sign. Each depth participates in just one nonzero block, so all block optima are attained together. These prefix constructions follow [#965](https://github.com/lefttosolve-bio/left-to-solve-biology/pull/965) and [#1079](https://github.com/lefttosolve-bio/left-to-solve-biology/pull/1079).

| Rows | Height 19 columns | Score here | Score in #1079 | Height 20 columns | Score here | Score in #965 |
|---:|---:|---:|---:|---:|---:|---:|
|1|262144|262144|262144|524288|524288|524288|
|2|131072|131072|131072|262144|262144|262144|
|4|65536|98304|98304|131072|196608|196608|
|8|32768|71680|71680|65536|143360|143360|
|16|16384|51520|51520|32768|102960|102960|
|32|8192|36944|38048|16384|73724|131072|
|64|4096|27104|27104|8192|53888|65536|
|128|2048|22592|24576|4096|45184|65536|
|256|1024|15872|16384|2048|31744|32768|
|512|512|11528|12288|1024|23056|32768|

At height 19 each score occurs twice except the last. At height 20 all scores occur twice. A 256- or 512-row block at height 20 is a horizontal repetition of the corresponding block at height 19. Repeating the columns of a table multiplies its exact sign optimum by the number of repetitions.

## Three ternary constructions

The left tree has a perfect binary top on A groups. Each group is split as (0,(1,2)) into three bundles of B leaves each, with perfect binary subtrees. Reverse A and B for the right tree. Each group pair (i,j) matches three leaves, one per bundle on each side, via one of four permutations.

Uniform counts give zero determinants for top versus top or middle. Within a bundle there is just one leaf per opposite group, so bottom versus middle or bottom contributes zero. A top label with h bits is sent to the opposite bundle in reversed bit order. At bottom depth l the next bit is toggled according to the bundle, the previous l bits, and the first h−l−1 top bits. Any complementary prefixes with combined length h determine one match by recovering missing bits in reverse construction order. The code tests every partition. Therefore at depth sum h−1 two matches occupy opposite corners and the determinant equals the prescribed sign. At smaller sums all four counts agree and at larger ones the parent contains at most one match. Each top or bottom flip belongs to exactly one matrix. The middle flips are separate. All block maxima can therefore be attained simultaneously.

## Ternary designs carried over from #1144

For the group pair use the letter at i XOR (j mod A). The four permutations give symmetric two-by-two matrices M of signed pair contributions, computed directly from the three bundle comparisons. The middle consists of B/A adjacent copies of the same block H with entries M(i XOR j). Walsh characters diagonalize H into two-by-two matrices W(h), since substituting t = i XOR j separates the character. The program verifies positive semidefiniteness of P ± W(h) by diagonal entries and determinants at every frequency, with P = diag(28,20) at A = 128 and diag(44,28) at A = 256.

Thus D ± H are positive semidefinite for D the A-fold diagonal repetition of P. Apply D−H to x+y and D+H to x−y and add. For signs this gives 2xᵀHy ≤ xᵀDx + yᵀDy = 2A trace(P). The zero-frequency check gives equality with all positive signs on every copy. The resulting middle scores are 12,288, 18,432 and 36,864. The words were found by swapping letters to reduce spectral violations. Only their exact certificates matter.

## Small sign matrices and translated copies

For r rows and row mask x the optimal column signs give the score F(x) = Σ_c |r−2 popcount(x XOR c)|. Through eight rows we check every x. Repeating a column list multiplies its score by the number of repetitions.

For 16 and 32 rows a basic list comes from a subspace of bit masks. Given points p_i in a binary vector space, the mask for j has i-th bit p_i·j modulo two. At 16 rows the intermediate cases instead use masks of index XOR zero, one representative per complementary pair. At height 20 all 16-row masks modulo negation occur exactly once. Adjoining their negatives yields the full cube, so translation makes the score constant at 102,960. To reduce the maximum, take shifted copies of the basic list C. A shift m replaces every column c by c XOR m. For a family S of shifts the new objective is Σ_{m in S} F(x XOR m), so its maximum can be lower than |S| times the maximum of F. We chose shifts by searching on the quotient by the original translations. The check takes the resulting masks directly.

| Rows | Columns | Peak if repeated | Peak after shifts | Shift masks, decimal |
|---:|---:|---:|---:|---|
| 16 | 3072 | 9696 | 9672 | 0, 1, 10 |
| 32 | 1536 | 7188 | 7048 | 0, 3358383, 4109915 |
| 32 | 3072 | 14124 | 13960 | 0, 1908457, 1091810 |
| 32 | 6144 | 27924 | 27764 | 0, 1489156, 317888 |
| 32 | 8192 | 37232 | 36944 | 0, 5508, 1091381, 1094321 |
| 32 | 16384 | 74464 | 73724 | 0, 5508, 1091381, 1094321, 1865228, 1860488, 839993, 836797 |

For each shifted list the program forms the set with both signs adjoined and verifies that it has twice the length of the original list. A translation preserving this set preserves the objective, since adjoining the negative copies merely doubles the sum. The code checks each translation it uses on the entire set. Binary elimination on those translations permits clearing the pivot coordinates from highest to lowest. Every assignment of the remaining coordinates is checked. Signed 8-bit partial sums have absolute value at most 32, and the accumulated sums before further repetitions are at most 32·16384. Attaining scores are checked again with Python integers. The repeated peaks in the table are comparison controls from the original orbits.

## Two or four batches at 64 rows

At height 19, following #1079, use the 32-point Walsh matrix on each row half. For every pair of frequencies include both relative signs of the two stacked columns. Repeat this whole batch with row zero in each half reversed. For magnitudes u,v of their Walsh coefficients a pair contributes |u+v|+|u−v|=2 max(u,v). It is crucial to use the same signs on each input half for both batches.

To obtain the joint lists for one half, split its 32 input signs into halves of 16. Multiplication by a signed four-bit character on both halves translates both magnitude lists, including after reversal at zero. Normalize the first input at zero and the four basis vectors to +1. Simultaneous permutations of the four bits preserve the normalization and the joint lists. Take one lexicographically maximal first input under these permutations, with every second input possible. For first signed spectrum u and second magnitudes v, take |u±v| at each index in the first batch, and |u−2±v| in the second. The latter follows from the normalized sign at zero. The program finds 156 distinct pairs of sorted lists and tests every pair of such pairs, giving 27,104. A direct evaluation checks the attaining mask.

At height 20 include all four joint choices of whether to reverse row zero on each side. This makes the two reversals independent decisions in specifying a batch. The four batches still see the same input signs. On each of the 156 by 156 pairs of profiles, the program sums all four pairings instead of the two simultaneous choices. The bound is 53,888, attained by direct evaluation of the masks. Repeating the two height-19 batches twice would give 54,208.

## A bipartite graph on Walsh frequencies

The three ternary constructions have 64-row blocks with 768, 1536 and 3072 columns respectively. Divide the row signs into two vectors of length 32. Each half uses Walsh columns, the signs of the dot products over the binary field. Partition the 32 frequencies in each half into 16 bins of two, with a fixed permutation on each side specified by the program. Use a nonnegative integer matrix G of size 16. For an entry G_ij include all four pairs of frequencies in bins i and j, each with the two relative signs, repeated G_ij times. The three matrices are as follows, with J denoting all ones.

* At width 768 take (J−K⊗K)/2 with K=J−2I of size four.
* At width 1536 take J minus the cyclic incidence matrix for i−j in {0,1,4,6} modulo 16.
* At width 3072 take J plus the cyclic incidence matrix for i−j in {0,1,2,3,4,7,9,12} modulo 16.

For a pair of frequencies let a,b be half the absolute Walsh coefficients of their respective row signs. The pair of columns contributes 4 max(a,b) since |x+y|+|x−y|=2 max(|x|,|y|). Both a,b lie in {0,...,16}. For t=0 through 15 let u_t,v_t be the vectors of counts of a≤t and b≤t by bin. Then the exact score on those signs is

    4 (16·4 Σ_ij G_ij − Σ_t u_tᵀ G v_t).

The program checks the 40 possibilities for the vector of totals (Σ_i u_ti)_t, and likewise for v. Indeed split a length-32 sign vector into two halves of length 16 with Walsh magnitudes p,q. Its 32 magnitudes are p+q and |p−q| coordinatewise. The program enumerates all 2^16 sign vectors for each half. Multiplying both by a common Walsh character translates their frequencies. Permuting the four binary coordinates in both halves permutes frequencies together. We can thus place a maximum of p at zero and take p lexicographically greatest under bit permutations, while q runs over all possibilities.

For each pair of totals f,g at one threshold lower-bound uᵀ G v over the two boxes [0,2]^16 with these totals. For fixed v, fill the cheapest positions of u first. When f is even an optimum thus has u twice a subset indicator. For each such subset compute the 16 costs uᵀ G, repeat each twice, sort and sum the cheapest g values. Minimize over all subsets at this f. When f is odd, the optimum is at least the mean for adjacent even totals. For fixed v the partial sums are affine between consecutive even totals, so their midpoint is exactly the average. Taking the minimum over v now proves the lower bound by the average of the minima. Round upward by integrality. This bound may relax the placement of frequency values across different thresholds.

One refinement retains a shared choice. In the spectrum with 16 zeros and 16 values of four after division by two, u_0 through u_3 coincide. For any fixed v vectors, their combined cost is linear in this one common u. An optimum over the relaxed box again fills eight positions with two. For each common subset, minimize the four v costs separately before minimizing over the subset. All later thresholds on that side have total 32. Run the calculation also with the two sides interchanged and take the stronger bound for each pair of spectra.

The resulting upper bounds are 5344, 10496 and 20864. In the program, each specified bin assignment and the two integer masks give a lower bound by evaluation on the actual columns. They attain these upper bounds. The relaxation therefore loses nothing for these instances. The histogram and subset arithmetic fits in the indicated integer types. The largest 16-point Walsh entries have magnitude 16 and the largest incidence entry is two.

## Two Walsh merges for 128 rows

For two sign tables with equally many columns, pair their columns by a bijection. For every pair c,d include both stacked columns (c,d) and (−c,d). Start with four independent copies of the Walsh table of order 32. Merge the copies in pairs to two tables of order 64, then merge those to a table of order 128. The program supplies all three bijections explicitly.

For a length-32 Walsh spectrum write P(k) for the sum of its k largest absolute entries. In the preceding histogram notation,

    P(k) = 2 Σ_{t=0..15} min(k,32−f_t),

since f_t counts half-magnitudes at most t. Let the parity of a sign input be the number of minus signs modulo two. Each 32-point Walsh column has even weight, so every magnitude is congruent to twice this parity modulo four. Form

    J_p(a,t) = max [P(a)+P(a+t)]

over the spectra of parity p among the 40, using the same spectrum in both summands. At a merge of two 32-tables the output magnitudes from a paired input of magnitudes u,v are u+v and |u−v|. Select any k outputs. Among pairs with both outputs selected let a count those with u≥v and b the rest. Let t count pairs selected once. The sum from each double selection is 2 max(u,v) and from each single at most u+v. In the first list at most a entries are counted twice, with t disjoint entries counted once. Their total is at most P(a)+P(a+t). Likewise the second list gives at most P(b)+P(b+t). Thus the sum of the k largest magnitudes in one 64-table on a parity-p input is at most

    W_p(k) = max [J_i(a,t)+J_j(b,t)]   over 2(a+b)+t=k, a+b+t≤32, i XOR j=p.

After the final merge, the total absolute sum equals twice the sum of one larger member from each pair of magnitudes. For some k these come from k positions of the first table and 64−k positions of the second, so the result on a parity-p input is bounded by

    2 max [W_i(k)+W_j(64−k)]   over k=0,...,64 and i XOR j=p.

The bounds are 1408 for even and 1416 for odd. Pair two 128-square tables, constructed with separate column bijections, and negate row 9 of the second table (numbering from zero). For the same external signs the two tables now see opposite parities, so the total is at most 2824. A single mask attains 1416 on the first and 1408 on the second. Repeat these pairs and use a further first table for an odd number of copies. At 3, 6, 12, 16 and 32 copies the scores are 4240, 8472, 16944, 22592 and 45184.

## A Walsh incidence construction at 256 rows

The program checks both designs. The scores are 11,904 at width 768 and 15,872 at width 1024. Compare 12,192 and 16,256 from repeating the single 4,064 square of [dotneet #6733](https://github.com/dotneet/left-to-solve-biology/tree/08ad8bb3579bf583573928b729a3aa276db370b1/evidence/tanglegram-maximum-crossing-number/dotneet-2), also described by [mrcoven94 #615](https://github.com/lefttosolve-bio/left-to-solve-biology/pull/615). The nearest-axis cost and Walsh residue methods are adapted from those proofs. The incidence graphs and the method of forcing mixed neighbourhoods below are different.

Let d be 3 or 4. Split the input signs into two halves of length 128 and let a_i,b_j be the magnitudes of their ordinary, unnormalized Walsh transforms. A d-regular bipartite graph on 128 vertices per side gives the table. For each edge ij use the Walsh columns i and j stacked with both relative signs. The score after optimizing column signs is S=2 Σ_edges max(a_i,b_j). Define

    C(a,b)=a²+b²+256−32 max(a,b)
          =min{(a−16)²+b²,a²+(b−16)²}.
    E=Σ_edges C(a_i,b_j)=16(4096d−S).

The last identity uses Parseval, which gives 128² for either sum of squared magnitudes. We prove E≥2048d. Evaluation on the actual columns gives equality at the sign mask in the program, hence maximum score 3968d. One can also see the attaining pair by doubling a bent 64-sign input, using equal copies in one half and opposite copies in the other. The two magnitudes are 16 and 0 on complementary halves. Only the interchanged edges described next cost anything.

### The graph and the mixed neighbourhood test

Start with a 64 by 64 incidence matrix T formed by the identity and d−1 disjoint permutation matrices. Each base index i is doubled to (i,e), with e the seventh bit. Each base edge ij is lifted to the two edges from (i,e) to (j,e) except for 4d designated identity edges, lifted from (i,e) to (i,1−e). The program lists the permutations, the designations and the following finite checks.

For **any** Boolean labelling on one side given by a polynomial of degree at most three in the seven index bits, of weight between 36 and 68, there are at least 8d vertices on the opposite side with both labels in their neighbourhood. Call such vertices mixed.

To prove this, take the difference over the binary field between label values on (i,0) and (i,1). This is a polynomial of degree at most two in six variables. If nonconstant, the program checks the required number on the base graph. At any base vertex where the differences on its neighbours are not constant, at least one of its two lifts is mixed. Otherwise both lists of labels would be constant, forcing their componentwise differences to be constant. The check uses both T and its transpose and all 2^21−1 nonzero coefficient vectors on the nonconstant monomials. Complementing the difference bit everywhere does not affect the count. Each bit mask records disagreements with the identity neighbour and the union counts all the mixed base vertices.

If the difference is identically one, every base vertex yields two mixed lifts or none. The designated identity edges each lie in a separate six-edge cycle using the identity and the first other permutation. These cycles are vertex disjoint, by the explicit tests of the triples. If all the opposite vertices on such a cycle were unmixed, traversing their adjacent pairs would preserve the zero-bit labels except at the single designated edge, where the relation reverses. This contradicts returning to the starting vertex. Thus each cycle supplies two mixed lifts.

If the difference is identically zero, let f be the base labelling and k its weight, so 18≤k≤34. The program checks that the squared singular values of T on the orthogonal complement of constants are below L=29/4 for d=3 and L=11 for d=4. It checks positive leading minors of 4(LI−TᵀT) restricted to the basis e_i−e_63 by fraction-free elimination with exact divisions. Regularity gives the same bound for the transpose. With q=Tf, in the direction under consideration,

    Σ_i q_i(d−q_i) ≥ (d²−L) k(64−k)/64.

Indeed apply the norm bound to f−k/64. Every mixed base vertex accounts for at most floor(d²/4) and the others for zero. Each mixed base vertex gives two mixed lifts. Using k(64−k)≥18·46 and rounding the base count up gives at least 8d mixed lifts in both cases.

### Walsh residues

Write W for either signed transform, and R(W)=Σ_i min(|W_i|,||W_i|−16|)². We have E≥d(R(W)+R(V)) for the two transforms W,V. Suppose toward contradiction E<2048d, so both R values are below 2048.

The multilinear polynomial for a Walsh coefficient as a function of the frequency bits comes from expanding each character as a product of factors 1−2x_i. A nonconstant monomial of degree j<7 has coefficient divisible by 2^(j+1), since the sum over inputs containing those j coordinates has an even number of signs. The degree-seven coefficient is divisible by 128. Whenever a polynomial is divisible pointwise by a power of two, its multilinear coefficients are also divisible, by successive differences. We also use that a nonzero binary polynomial of degree at most j on seven bits has weight at least 2^(7−j). Indeed take a monomial of maximal degree and fix all other variables. It stays present on every resulting slice.

The resulting cases for W are as follows.

* If W is divisible by 16, its labels W/16 modulo two are cubic. Write W=16z. Then Σz²=64. No |z|≥4 is possible. If n_i counts entries of magnitude i in z, then n_2+4n_3≤7 by the R bound. The label weight is 64−4n_2−8n_3≥36 and at most 64.
* If W is divisible by eight but not 16, W/8 modulo two is a nonzero quadratic. At least 32 entries contribute 64 each to R, impossible.
* If W is divisible by four but not eight, W/4 modulo two is a nonzero affine function. At least 64 entries have magnitude four modulo eight and contribute at least 16 each to R, so R≥1024.
* Otherwise W is two modulo four everywhere. The function (W−2)/4 modulo two is affine. Multiply W by the signed character of this affine bit to make it two modulo eight everywhere. This is a translation and optional negation of the input and preserves all magnitudes. The bit (W−2)/8 modulo two is quadratic. If nonzero it marks at least 32 entries whose magnitudes are six or ten modulo 16. Each contributes at least 36 to R, all others at least four, giving R≥1536. In the remaining case W=2+16z has cubic labels z modulo two and R≥512. Also ΣW=±128 by inversion at zero. Hence Σz is −8 or −24 and Σz² is 64 or 68. For |z|=2 or 3 the excess in R over four per entry is at least 192 or 896 respectively. Larger magnitudes are impossible. Consequently n_2+4n_3≤7 and the label weight lies between 36 and 68.

### Paying for mixed vertices

The scalar tests in the code simply evaluate C on the even magnitudes 0 through 128. At a mixed vertex with magnitude x, take the least edge cost separately for each of the two labels on the neighbours and test all splits of d between the labels.

First suppose one transform is divisible by 16. Use its cubic labels. There are at least 8d mixed vertices on the other side. Mark exactly 8d of them and, on all unmarked vertices, use just the contribution of their own magnitudes to dR. The following bounds are for the sum of the d edge costs at each marked vertex. The last two columns record the resulting lower bound for E after adding the unmarked costs.

| Other transform | d=3 marked | d=4 marked | d=3 total | d=4 total |
|---|---:|---:|---:|---:|
| Divisible by 16 | 256 | 256 | 6144 | 8192 |
| Divisible by four, some four mod eight | 176 | 192 | 6144 | 8192 |
| Two mod four, some six or ten mod 16 | 172 | 208 | 6144 | 8192 |
| Magnitudes two or fourteen mod 16 | 204 | 208 | 6144 | 8192 |

For the second line at least 64−8d unmarked vertices contribute 16d each. For the third line each unmarked vertex contributes 4d and at least 32−8d of them contribute an additional 32d. In the fourth line each unmarked vertex contributes 4d. This excludes the first case.

If neither transform is divisible by 16, both R values cannot be at least 1024. Thus at least one transform has the form 2+16z after normalization. Apply the mixed test to its cubic labels. Label zero permits magnitudes 2 or 30 modulo 32, label one magnitudes 14 or 18 modulo 32. Each of the 8d marked vertices costs at least 182 for d=3, or 208 for d=4. Each unmarked vertex already costs at least 4d from these neighbours. When d=4 this suffices. When d=3 the other transform either contributes at least 12 more on each of the 104 unmarked vertices, or at least 48 more on at least 64−24=40 of them. This again gives E≥2048d. The contradiction finishes the proof.

## Four Walsh merges for the 512-square block

The largest sign optimum over **all** tables obtained from sixteen 32-square Walsh tables by four successive levels of the merge above is **11,528**. The pairings at different merges are arbitrary. The upper bound applies in particular to the ordinary 512-point Sylvester transform. Our attaining example uses other pairings.

Start with arbitrary row signs and column signs. Propagate the column signs from the root of the merge tree to its sixteen leaves. In one merge the parent signs or weights p and q contribute weights p−q and p+q to the corresponding two child columns, allowing swaps or sign changes. The two magnitudes are therefore |p|+|q| and ||p|−|q||. After the first step every weight is even. Divide all subsequent weights, starting with those two child lists, by two. This gives two binary magnitude lists of length 256 whose numbers of ones sum to 256. At the next three levels the maximum weights are 2, 4 and 8. Each step after the first doubles the sum of squared weights. Across the sixteen 32-row leaves the total squared weight is thus 2048.

For a leaf let a be its absolute Walsh spectrum and w the magnitude list of its weights. Rearrangement bounds its contribution, after division by two, by the dot product of a and w in decreasing order. Assign this leaf the deficit

    D = 3072 + Σ_i (24 w_i² − 17 a_i w_i).

This is nonnegative. Indeed, for each of the 40 absolute spectra, minimizing the summands separately over the integers 0 to 8 proves the inequality. The constants make the bound tight on several weight profiles. Writing β for the original signed score gives

    Σ D ≤ 16·3072 + 24·2048 − 17β/2 = 98304 − 17β/2.

Consequently any score at least 11,528 has total deficit at most 316. We can work only with small deficits.

A profile is the list of counts of weights of each magnitude, starting at zero. The program computes minimum deficits for parent profiles from those of their children. For two child entries of magnitudes i,j at a level with maximum r, the constraints are that i+j is even and at most r. The parent entries have magnitudes (i+j)/2 and |i−j|/2. These necessary conditions suffice for the upper bound even if one drops restrictions on signs.

* At 32 rows, enumerate all decreasing w with D≤112. Prune only when the terms already chosen plus the separate minima over remaining terms exceed the limit. Keep the least D for each profile.
* At 64 and 128 rows, combine child profiles up to total deficit 112. Group by the count of odd entries, which must agree. For each i from r down to 2, distribute the copies of i among all remaining j of matching parity at most r−i. All counts from zero up to available capacity are covered, omitting those leaving more copies than the later choices can hold. For i=0,1 the remaining matches are forced by parity. Record the minimum sum of child deficits for each output profile.
* The minimum at 128 rows is 68. This bound also applies to branches omitted by the cutoff, since every omitted branch costs over 112 and all deficits are nonnegative. A candidate with total deficit at most 316 must therefore have each of its four 128-row branches within 316−3·68=112. All relevant choices have been included.
* At 256 rows use the same rule with cutoff 224. The profile counts at sizes 32, 64, 128, 256 are 4857, 1450, 91 and 19. The two 256-row binary profiles must be reversals of each other. Minimizing their combined deficit gives 316.

This proves β≤11,528. For equality the program selects one minimizing pair, traces back the frequency matchings and pairs the actual columns accordingly. It verifies the resulting score directly from a 512-bit row mask on the completed matrix. The upper bound uses no assumption that the relaxations are attained.

## Attribution and source provenance

This adapts the trees, ternary designs, smaller binary tables and encoding in [Darby Bailey #1144](https://github.com/lefttosolve-bio/left-to-solve-biology/pull/1144), based on [commit 2aa8878](https://github.com/darbybailey/left-to-solve-biology/tree/2aa8878f1eb99408590e6994ff70c3ae0278fc0c/evidence/tanglegram-maximum-crossing-number/darbybailey-5). [Smart-turtle #1079](https://github.com/lefttosolve-bio/left-to-solve-biology/pull/1079) uses two coupled Walsh spectra for 64 rows, including a single-coordinate reversal in both halves, and a 32-square Latin-square submatrix of a 36-square Hadamard for larger blocks. The 64-row two-batch calculation follows #1079. The new 512-square construction uses the four levels of merges above.

The 98,304-leaf case takes the 16- and 32-row point sets from [dotneet #513](https://github.com/lefttosolve-bio/left-to-solve-biology/pull/513), also used by [mrcoven94 #575](https://github.com/lefttosolve-bio/left-to-solve-biology/pull/575). The three intermediate sizes use the index-XOR-zero 16-row subspace modulo negation. The four larger sizes use the two 32-point orbit sets from [mrcoven94 #615](https://github.com/lefttosolve-bio/left-to-solve-biology/pull/615) in native orbit order. The ternary approach builds on [woud420 #301](https://github.com/lefttosolve-bio/left-to-solve-biology/pull/301), the prefix constructions in [#260](https://github.com/lefttosolve-bio/left-to-solve-biology/pull/260) and [#294](https://github.com/lefttosolve-bio/left-to-solve-biology/pull/294), and desk #384. See also [Czabarka, Liu and Székely](https://arxiv.org/abs/2307.04309) for the underlying signed formulation.

The point sets are reproduced from [dotneet’s file at ae8027d](https://github.com/dotneet/left-to-solve-biology/blob/ae8027d3529f056f20ca4b3fcf64ce7e302c7e90/evidence/tanglegram-maximum-crossing-number/dotneet-1/run.py) and [mrcoven94’s file at e446211](https://github.com/mrcoven94/left-to-solve-biology/blob/e4462112b86cfd9a3839a8945cd6d68c41654e6c/evidence/tanglegram-maximum-crossing-number/mrcoven94-6/run.py). The 64-row incidence and histogram arguments draw on [dotneet #6733](https://github.com/dotneet/left-to-solve-biology/tree/08ad8bb3579bf583573928b729a3aa276db370b1/evidence/tanglegram-maximum-crossing-number/dotneet-2) and #615. The two-level merge extends the prefix-sum method of #513 to a different family. The four-level analysis adds a quadratic penalty on backward weights. Compare the random merged Walsh transforms in [sturdy4days #6392](https://github.com/sturdy4days/left-to-solve-biology/blob/35dc092b0e939ce5c0eae3c66f3a8224dd8dfb6b/notes/tanglegram-maximum-crossing-number/sturdy4days-25.md). The upper bounds and attaining signs are checked here without external computations.

This adaptation is distributed under [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/).
